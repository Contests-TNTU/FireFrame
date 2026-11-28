"""Test 3: detect GNSS spoofing by matching a drone photo against a reference orthophoto.

Idea (FireFrame "reliability coefficient" for a drone):
  1. The drone reports its GNSS position in the photo metadata.
  2. We find where the photo really is by matching it (SIFT + RANSAC) to a georeferenced
     orthophoto of the area made earlier (e.g. the preburn survey).
  3. discrepancy = distance(reported position, visually matched position)
  4. reliability = 1 for discrepancy <= tolerance, decays to 0 as discrepancy grows.

The dataset photos have RTK-fixed GNSS (cm level), so they are ground truth. We simulate
spoofing by shifting the reported position by OFFSETS metres in a random direction and
check that the reliability drops.

Usage:
    .venv/Scripts/python backend/src/trust_rate/spoofing_check.py                          # plot 1 preburn photos vs preburn ortho
    .venv/Scripts/python backend/src/trust_rate/spoofing_check.py --photos "NADIRPlots/Hanna Hammock/plot 1/duringburn/raw_rgb_jpg"
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
from pathlib import Path

import cv2
import numpy as np
import rasterio
from rasterio.enums import Resampling
from rasterio.warp import transform as warp_transform

from common import camera_pose, capture_time

SITE = Path("NADIRPlots/Hanna Hammock/plot 1")
WORK_GSD = 0.20  # m/px used for matching (both images resampled to this)
OFFSETS = [0, 10, 25, 50, 100, 250, 500]


def reliability(discrepancy_m: float, tolerance_m: float = 5.0, scale_m: float = 20.0) -> float:
    """1.0 within tolerance, then exponential decay (e.g. 25 m -> 0.37, 50 m -> 0.11)."""
    return round(math.exp(-max(0.0, discrepancy_m - tolerance_m) / scale_m), 3)


class Ortho:
    """Reference orthophoto resampled to WORK_GSD, with SIFT features precomputed."""

    def __init__(self, path: Path, sift: cv2.SIFT):
        with rasterio.open(path) as src:
            f = src.res[0] / WORK_GSD
            h, w = int(src.height * f), int(src.width * f)
            rgb = src.read([1, 2, 3], out_shape=(3, h, w), resampling=Resampling.average)
            self.transform = src.transform * src.transform.scale(src.width / w, src.height / h)
            self.crs = src.crs
        self.gray = cv2.cvtColor(np.transpose(rgb, (1, 2, 0)), cv2.COLOR_RGB2GRAY)
        self.kp, self.des = sift.detectAndCompute(self.gray, (self.gray > 0).astype(np.uint8))

    def to_world(self, col: float, row: float) -> tuple[float, float]:
        return self.transform * (col, row)


def locate_photo(photo: Path, pose: dict, ortho: Ortho, sift: cv2.SIFT, matcher) -> tuple[float, float, int] | None:
    """Return (x, y, inliers) of the photo centre in ortho CRS, or None if no match."""
    rel_alt, focal_px = pose["rel_alt"], pose["focal_px"]
    img = cv2.imread(str(photo), cv2.IMREAD_GRAYSCALE)
    if img is None:
        return None
    # photo GSD = altitude / focal length (px); resample to WORK_GSD
    gsd = rel_alt / focal_px if math.isfinite(rel_alt) and math.isfinite(focal_px) else 0.02
    f = gsd / WORK_GSD
    img = cv2.resize(img, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)

    kp, des = sift.detectAndCompute(img, None)
    if des is None or len(kp) < 10:
        return None
    pairs = matcher.knnMatch(des, ortho.des, k=2)
    good = [m for m, n in (p for p in pairs if len(p) == 2) if m.distance < 0.75 * n.distance]
    if len(good) < 10:
        return None
    src = np.float32([kp[m.queryIdx].pt for m in good])
    dst = np.float32([ortho.kp[m.trainIdx].pt for m in good])
    # homography handles oblique (tilted-camera) photos; for nadir it reduces to ~similarity
    H, inl = cv2.findHomography(src, dst, cv2.RANSAC, 3.0)
    n_inl = int(inl.sum()) if inl is not None else 0
    if H is None or n_inl < 12:
        return None
    cx, cy = img.shape[1] / 2, img.shape[0] / 2
    col, row, w = H @ np.array([cx, cy, 1.0])
    x, y = ortho.to_world(col / w, row / w)
    return x, y, n_inl


def reported_xy(pose: dict, crs) -> tuple[float, float, float]:
    """Ground point the camera axis should hit, given the REPORTED GNSS position.

    For a nadir photo this is the drone position itself. For an oblique photo
    (gimbal pitch e.g. -62 deg) the image centre lies alt * tan(90 - |pitch|) metres
    ahead along the gimbal yaw. Returns (x, y, pitch_deg) in the ortho CRS.
    """
    lat, lon, alt, pitch, yaw = (pose[k] for k in ("lat", "lon", "rel_alt", "pitch", "yaw"))
    xs, ys = warp_transform("EPSG:4326", crs, [lon], [lat])
    ahead = alt * math.tan(math.radians(90 - abs(pitch)))
    # yaw: degrees clockwise from north; UTM grid north ~ true north here (ignore convergence)
    x = xs[0] + ahead * math.sin(math.radians(yaw))
    y = ys[0] + ahead * math.cos(math.radians(yaw))
    return x, y, pitch


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ortho", type=Path, default=SITE / "preburn" / "plot1_preburn_ortho.tif")
    ap.add_argument("--photos", type=Path, default=SITE / "preburn" / "raw_rgb_jpg")
    ap.add_argument("--every", type=int, default=4, help="take every N-th photo")
    ap.add_argument("--ground-alt", type=float, default=41.2,
                    help="ground GPS altitude, m; only for photos without XMP. Hanna Hammock: "
                         "AbsoluteAltitude - RelativeAltitude of the preburn photos = 41.2")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out", type=Path, default=Path("outputs/spoofing_check.csv"))
    ap.add_argument("--geojson", type=Path, default=None,
                    help="also write per-photo reliability as GeoJSON (for the demo map)")
    ap.add_argument("--geojson-offsets", type=float, nargs="*", default=[0, 50],
                    help="spoof offsets (m) to include in the GeoJSON")
    args = ap.parse_args()

    rng = random.Random(args.seed)
    sift = cv2.SIFT_create(nfeatures=8000)
    matcher = cv2.BFMatcher(cv2.NORM_L2)
    print(f"Loading reference ortho {args.ortho} at {WORK_GSD} m/px ...")
    ortho = Ortho(args.ortho, sift)
    print(f"  {ortho.gray.shape[1]}x{ortho.gray.shape[0]} px, {len(ortho.kp)} keypoints")

    photos = sorted(args.photos.glob("*.JPG"))[:: args.every]
    rows, matched, failed = [], 0, 0
    unverified: list[tuple[str, tuple[float, float]]] = []
    for p in photos:
        pose = camera_pose(p, args.ground_alt)
        if pose is None:
            failed += 1
            print(f"{p.name}: no GNSS position in metadata")
            continue
        rep = reported_xy(pose, ortho.crs)
        loc = locate_photo(p, pose, ortho, sift, matcher)
        if loc is None:
            failed += 1
            unverified.append((p.name, rep[:2]))
            print(f"{p.name}: no match (photo outside the ortho or scene changed too much)")
            continue
        matched += 1
        x, y, inl = loc
        rx, ry, pitch = rep
        view = "nadir" if abs(pitch) > 80 else "oblique"
        base = math.dist((rx, ry), (x, y))
        for off in OFFSETS:
            ang = rng.uniform(0, 2 * math.pi)
            spoofed = (rx + off * math.cos(ang), ry + off * math.sin(ang))
            d = math.dist(spoofed, (x, y))
            rows.append({"photo": p.name, "view": view, "gimbal_pitch": pitch, "inliers": inl,
                         "spoof_offset_m": off, "discrepancy_m": round(d, 2), "reliability": reliability(d),
                         "_reported": spoofed, "_matched": (x, y)})
        print(f"{p.name}: {view:7} pitch={pitch:6.1f}  inliers={inl:4}  honest-GNSS discrepancy={base:6.2f} m")

    if not rows:
        raise SystemExit("Nothing matched - check --ortho / --photos")

    print(f"\nMatched {matched}/{matched + failed} photos")
    for view in ("nadir", "oblique"):
        vrows = [r for r in rows if r["view"] == view]
        if not vrows:
            continue
        print(f"\n[{view}] {len(vrows) // len(OFFSETS)} photos")
        print(f"{'spoof offset, m':>16} {'median discrepancy, m':>22} {'mean reliability':>17} {'flagged (<0.5)':>15}")
        for off in OFFSETS:
            sub = [r for r in vrows if r["spoof_offset_m"] == off]
            med = float(np.median([r["discrepancy_m"] for r in sub]))
            rel = float(np.mean([r["reliability"] for r in sub]))
            flagged = sum(r["reliability"] < 0.5 for r in sub)
            print(f"{off:>16} {med:>22.2f} {rel:>17.3f} {flagged:>9}/{len(sub)}")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", newline="") as fh:
        fields = [k for k in rows[0] if not k.startswith("_")]
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"\nPer-photo results: {args.out}")

    if args.geojson:
        write_geojson(args.geojson, rows, unverified, args.geojson_offsets, ortho.crs, args.photos)


def write_geojson(path: Path, rows: list[dict], unverified, offsets, crs, photos_dir: Path) -> None:
    """Point = position the drone REPORTED (possibly spoofed); LineString = reported -> where
    the image really is. Unmatched photos get reliability null ("unverified")."""

    def ll(x: float, y: float) -> list[float]:
        lon, lat = warp_transform(crs, "EPSG:4326", [x], [y])
        return [round(lon[0], 7), round(lat[0], 7)]

    feats = []
    for r in rows:
        if r["spoof_offset_m"] not in offsets:
            continue
        t = capture_time(photos_dir / r["photo"])
        props = {
            "time": t.isoformat() if t else None,
            "source": "drone_gnss",
            "photo": r["photo"], "view": r["view"],
            "spoof_offset_m": r["spoof_offset_m"],
            "discrepancy_m": r["discrepancy_m"],
            "reliability": r["reliability"],
            "status": "ok" if r["reliability"] >= 0.5 else "suspected_spoofing",
        }
        rep_ll, match_ll = ll(*r["_reported"]), ll(*r["_matched"])
        feats.append({"type": "Feature", "geometry": {"type": "Point", "coordinates": rep_ll},
                      "properties": {**props, "kind": "reported_position"}})
        feats.append({"type": "Feature",
                      "geometry": {"type": "LineString", "coordinates": [rep_ll, match_ll]},
                      "properties": {**props, "kind": "discrepancy"}})
    for name, (x, y) in unverified:
        t = capture_time(photos_dir / name)
        feats.append({"type": "Feature", "geometry": {"type": "Point", "coordinates": ll(x, y)},
                      "properties": {"time": t.isoformat() if t else None, "source": "drone_gnss",
                                     "photo": name, "spoof_offset_m": 0, "reliability": None,
                                     "status": "unverified", "kind": "reported_position"}})
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"type": "FeatureCollection", "features": feats}), encoding="utf-8")
    print(f"GeoJSON: {path} ({len(feats)} features)")


if __name__ == "__main__":
    main()
