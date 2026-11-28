"""Add the GNSS trust rate of the drone to drone GeoJSON (e.g. fire contours in data/drone).

The trust records come from one of:
  * spoofing_check.py --geojson   (drone photos vs a reference orthophoto), or
  * video_trust.py                (drone video: GNSS track vs visual odometry).
Each drone feature is linked to a record:
  1. by photo name, if the feature has a "photo" property;
  2. by "frame_index" (video frame), if both have it;
  3. otherwise by the closest "time" (ISO 8601) within --max-dt seconds.
Unlinked features get trust_rate = null and trust_status = "unverified".

New properties:
    trust_rate      0..1 or null   GNSS reliability of the drone position
    trust_status    ok | suspected_spoofing | unverified
    trust_photo     photo the rate was taken from (photo records)
    trust_dt_s      time difference to that record, seconds (0 when matched by photo/frame)
    gnss_offset_m   simulated shift of the reported GNSS position, m (video records)

--shift-by-gnss moves each geometry by the simulated GNSS shift: this is where the contour would
land on the map if the drone's GNSS were spoofed (the demo "wrong place" layer).

Usage:
    .venv/Scripts/python backend/src/trust_rate/add_trust_rate.py data/drone/fire_history.geojson --reliability outputs/video_trust_honest.json
    .venv/Scripts/python backend/src/trust_rate/add_trust_rate.py data/drone/fire_history.geojson --reliability outputs/video_trust_drift.json --shift-by-gnss --out outputs/fire_history_drift.geojson
    .venv/Scripts/python backend/src/trust_rate/add_trust_rate.py data/drone/fire_contours.geojson --reliability outputs/drone_reliability.geojson --spoof-offset 50
"""
from __future__ import annotations

import argparse
import bisect
import json
import math
from datetime import datetime, timezone
from pathlib import Path

M_PER_DEG_LAT = 111_320.0


def parse_time(value) -> datetime | None:
    """ISO 8601 -> aware datetime; a time without offset is taken as UTC."""
    if not value:
        return None
    try:
        t = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)


def load_reliability(path: Path, spoof_offset: float) -> list[dict]:
    """Trust records from video_trust.py (JSON with "frames") or spoofing_check.py --geojson.

    For photos one spoof scenario (--spoof-offset) is taken; unverified photos are stored only
    with offset 0, but they stay unverified in any scenario.
    """
    data = json.loads(path.read_text(encoding="utf-8"))
    if "frames" in data:
        return [{"photo": None, "frame_index": f["frame_index"], "time": parse_time(f["time"]),
                 "rate": f["trust_rate"], "status": f["status"],
                 "offset": (f["gnss_offset_e"], f["gnss_offset_n"])} for f in data["frames"]]

    points = [f.get("properties", {}) for f in data.get("features", [])
              if f.get("properties", {}).get("kind") == "reported_position"]
    offsets = sorted({p.get("spoof_offset_m") for p in points if p.get("status") != "unverified"})
    if spoof_offset not in offsets:
        raise SystemExit(f"No spoof_offset_m={spoof_offset:g} in {path}; available: {offsets}. "
                         "Re-run spoofing_check.py with --geojson-offsets including it.")
    return [{"photo": p.get("photo"), "frame_index": None, "time": parse_time(p.get("time")),
             "rate": p.get("reliability"), "status": p.get("status"), "offset": None}
            for p in points
            if p.get("status") == "unverified" or p.get("spoof_offset_m") == spoof_offset]


class Linker:
    """Finds the trust record for a drone feature: by photo, by frame_index, else by nearest time."""

    def __init__(self, records: list[dict], max_dt_s: float):
        self.by_photo = {r["photo"]: r for r in records if r["photo"]}
        self.by_frame = {r["frame_index"]: r for r in records if r["frame_index"] is not None}
        self.timed = sorted((r for r in records if r["time"]), key=lambda r: r["time"])
        self.times = [r["time"].timestamp() for r in self.timed]
        self.max_dt_s = max_dt_s

    def find(self, props: dict) -> tuple[dict, float] | None:
        rec = self.by_photo.get(props.get("photo")) or self.by_frame.get(props.get("frame_index"))
        if rec:
            return rec, 0.0
        t = parse_time(props.get("time"))
        if t is None or not self.times:
            return None
        ts = t.timestamp()
        i = bisect.bisect_left(self.times, ts)
        best = min((j for j in (i - 1, i) if 0 <= j < len(self.times)), key=lambda j: abs(self.times[j] - ts))
        dt = abs(self.times[best] - ts)
        return (self.timed[best], dt) if dt <= self.max_dt_s else None


def shift_coords(coords, east_m: float, north_m: float):
    """Move GeoJSON coordinates (any nesting) by east/north metres."""
    if isinstance(coords[0], (int, float)):
        lon, lat = coords[0], coords[1]
        return [lon + east_m / (M_PER_DEG_LAT * math.cos(math.radians(lat))),
                lat + north_m / M_PER_DEG_LAT, *coords[2:]]
    return [shift_coords(c, east_m, north_m) for c in coords]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("drone", type=Path, nargs="+", help="drone GeoJSON file(s) to extend")
    ap.add_argument("--reliability", type=Path, default=Path("outputs/drone_reliability.geojson"),
                    help="output of video_trust.py or spoofing_check.py --geojson")
    ap.add_argument("--spoof-offset", type=float, default=0,
                    help="photos only: spoof scenario from the reliability file, m (0 = honest GNSS)")
    ap.add_argument("--max-dt", type=float, default=5.0,
                    help="max time difference for linking by time, seconds")
    ap.add_argument("--shift-by-gnss", action="store_true",
                    help="move geometries by the simulated GNSS shift (where a spoofed drone puts them)")
    ap.add_argument("--out", type=Path, default=None,
                    help="output file (one input only); default <name>_trust.geojson next to the input")
    ap.add_argument("--inplace", action="store_true", help="overwrite the input files")
    args = ap.parse_args()
    if args.out and len(args.drone) > 1:
        raise SystemExit("--out works with one input file only")

    linker = Linker(load_reliability(args.reliability, args.spoof_offset), args.max_dt)
    for path in args.drone:
        fc = json.loads(path.read_text(encoding="utf-8"))
        counts = {"ok": 0, "suspected_spoofing": 0, "unverified": 0}
        for f in fc.get("features", []):
            props = f.setdefault("properties", {})
            hit = linker.find(props)
            rec, dt = hit if hit else (None, None)
            if rec is None or rec["rate"] is None:
                props.update(trust_rate=None, trust_status="unverified")
            else:
                props.update(trust_rate=rec["rate"], trust_status=rec["status"])
            props.update(trust_photo=rec["photo"] if rec else None,
                         trust_dt_s=round(dt, 1) if rec else None)
            if rec and rec["offset"] is not None:
                e, n = rec["offset"]
                props["gnss_offset_m"] = round(math.hypot(e, n), 1)
                if args.shift_by_gnss and (e or n) and f.get("geometry"):
                    f["geometry"]["coordinates"] = shift_coords(f["geometry"]["coordinates"], e, n)
            counts[props["trust_status"]] += 1
        out = path if args.inplace else args.out or path.with_name(f"{path.stem}_trust.geojson")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(fc, ensure_ascii=False), encoding="utf-8")
        print(f"{path} -> {out}: {sum(counts.values())} features, " +
              ", ".join(f"{k} {v}" for k, v in counts.items()))


if __name__ == "__main__":
    main()
