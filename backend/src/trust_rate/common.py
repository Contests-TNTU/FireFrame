"""Shared helpers for the GNSS spoofing check (photo metadata: pose and capture time)."""
from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

from PIL import Image

# Hanna Hammock (Florida) is in US Eastern time; in February that is EST (UTC-5).
# The drone camera clock stores local time without an offset, so we treat it as EST.
#
# The dataset README says image timestamps are "4 hours behind the actual time". For the
# 2023-02-28 plot 1/2 photos that does NOT fit the evidence (checked 2026-11-26):
#   * camera+4h as UTC  -> preburn photos (camera 07:53) at 06:53 EST, sun 2.9 deg below the
#     horizon, yet they are bright daylight shots (1/80-1/240 s, ISO 100);
#   * camera+4h as EST  -> sun azimuth 159 deg, but tree shadows in the preburn ortho lie on a
#     ~117-128 deg axis (morning); postburn photos would fall at sunset; and NASA FIRMS would
#     see the fire ~3 h before ignition;
#   * camera = EST      -> FIRMS VIIRS sees fire 0.47 km away at 18:13 UTC (13:13 EST), inside
#     the plot 2 burn (12:41-13:32), and 0.24 km away at 19:01 UTC (FRP 35 MW), between the
#     end of the burn and the postburn photos. Consistent.
# So camera time = EST. CAMERA_CLOCK_OFFSET_H stays configurable in case another day differs.
EST = timezone(timedelta(hours=-5))
CAMERA_CLOCK_OFFSET_H = 0.0

_XMP_RE = re.compile(rb"<x:xmpmeta.*?</x:xmpmeta>", re.S)


def read_dji_xmp(path: Path) -> dict[str, str]:
    """Return drone-dji:* XMP fields (Autel/DJI style) as a dict of strings."""
    with open(path, "rb") as fh:
        head = fh.read(512_000)
    m = _XMP_RE.search(head)
    if not m:
        return {}
    xmp = m.group(0).decode("utf-8", errors="ignore")
    return dict(re.findall(r'drone-dji:(\w+)="([^"]*)"', xmp))


def _dms(v) -> float:
    d, m, s = (float(x) for x in v)
    return d + m / 60 + s / 3600


def camera_pose(path: Path, ground_alt_m: float | None = None) -> dict | None:
    """Reported pose of a drone photo: lat, lon, rel_alt (m), pitch, yaw (deg), focal_px.

    Prefers the DJI/Autel XMP block. Falls back to plain EXIF (some photos, e.g. the
    Hanna Hammock during-burn set, have no XMP): then altitude above ground is
    GPSAltitude - ground_alt_m and the camera is assumed to look straight down.
    """
    x = read_dji_xmp(path)
    if "GpsLatitude" in x:
        return {
            "lat": float(x["GpsLatitude"]),
            "lon": float(x.get("GpsLongtitude") or x["GpsLongitude"]),  # DJI typo is real
            "rel_alt": float(x["RelativeAltitude"]),
            "pitch": float(x.get("GimbalPitchDegree", "-90")),
            "yaw": float(x.get("GimbalYawDegree", "0")),
            "focal_px": float(x.get("CalibratedFocalLength", "nan")),
        }
    try:
        exif = Image.open(path).getexif()
    except OSError:
        return None
    gps, sub = exif.get_ifd(0x8825), exif.get_ifd(0x8769)
    if 2 not in gps or 4 not in gps or ground_alt_m is None or 6 not in gps:
        return None
    lat = _dms(gps[2]) * (-1 if gps.get(1) == "S" else 1)
    lon = _dms(gps[4]) * (-1 if gps.get(3) == "W" else 1)
    focal_px = float("nan")
    if sub.get(0x920A) and sub.get(0xA20E) and sub.get(0xA210) in (2, 3):
        per_mm = float(sub[0xA20E]) / (25.4 if sub[0xA210] == 2 else 10.0)
        focal_px = float(sub[0x920A]) * per_mm
    return {"lat": lat, "lon": lon, "rel_alt": float(gps[6]) - ground_alt_m,
            "pitch": -90.0, "yaw": 0.0, "focal_px": focal_px}


def capture_time(path: Path, clock_offset_h: float | None = None) -> datetime | None:
    """EXIF DateTimeOriginal of an image, interpreted as EST, plus clock_offset_h hours
    (default CAMERA_CLOCK_OFFSET_H) to correct a wrong camera clock."""
    try:
        exif = Image.open(path).getexif()
    except OSError:
        return None
    raw = exif.get_ifd(0x8769).get(0x9003) or exif.get(0x0132)
    if not raw:
        return None
    t = datetime.strptime(str(raw).strip(), "%Y:%m:%d %H:%M:%S").replace(tzinfo=EST)
    off = CAMERA_CLOCK_OFFSET_H if clock_offset_h is None else clock_offset_h
    return t + timedelta(hours=off)
