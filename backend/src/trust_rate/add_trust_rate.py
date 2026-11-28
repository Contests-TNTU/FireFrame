"""Add the GNSS trust rate of the drone to drone GeoJSON (e.g. fire contours in data/drone).

Each drone feature is linked to a spoofing_check result for the photo it was made from:
  1. by photo name, if the feature has a "photo" property;
  2. otherwise by the closest "time" (ISO 8601) within --max-dt seconds.
Unlinked features get trust_rate = null and trust_status = "unverified".

New properties:
    trust_rate    0..1 or null   GNSS reliability of the drone position (spoofing_check.py)
    trust_status  ok | suspected_spoofing | unverified
    trust_photo   photo the rate was taken from
    trust_dt_s    time difference to that photo, seconds (0 when matched by name)

Usage:
    .venv/Scripts/python backend/src/trust_rate/spoofing_check.py --every 2 --geojson outputs/drone_reliability.geojson
    .venv/Scripts/python backend/src/trust_rate/add_trust_rate.py data/drone/fire_contours.geojson
    .venv/Scripts/python backend/src/trust_rate/add_trust_rate.py data/drone/*.geojson --spoof-offset 50   # demo: simulated spoofing
"""
from __future__ import annotations

import argparse
import bisect
import json
from datetime import datetime, timezone
from pathlib import Path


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
    """Per-photo records from spoofing_check.py --geojson for one spoof scenario.

    Unverified photos are stored only with offset 0, but they stay unverified in any scenario.
    """
    fc = json.loads(path.read_text(encoding="utf-8"))
    points = [f.get("properties", {}) for f in fc.get("features", [])
              if f.get("properties", {}).get("kind") == "reported_position"]
    offsets = sorted({p.get("spoof_offset_m") for p in points if p.get("status") != "unverified"})
    if spoof_offset not in offsets:
        raise SystemExit(f"No spoof_offset_m={spoof_offset:g} in {path}; available: {offsets}. "
                         "Re-run spoofing_check.py with --geojson-offsets including it.")
    return [{"photo": p.get("photo"), "time": parse_time(p.get("time")),
             "rate": p.get("reliability"), "status": p.get("status")}
            for p in points
            if p.get("status") == "unverified" or p.get("spoof_offset_m") == spoof_offset]


class Linker:
    """Finds the spoofing_check record for a drone feature: by photo name, else by nearest time."""

    def __init__(self, records: list[dict], max_dt_s: float):
        self.by_photo = {r["photo"]: r for r in records if r["photo"]}
        self.timed = sorted((r for r in records if r["time"]), key=lambda r: r["time"])
        self.times = [r["time"].timestamp() for r in self.timed]
        self.max_dt_s = max_dt_s

    def find(self, props: dict) -> tuple[dict, float] | None:
        rec = self.by_photo.get(props.get("photo"))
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


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("drone", type=Path, nargs="+", help="drone GeoJSON file(s) to extend")
    ap.add_argument("--reliability", type=Path, default=Path("outputs/drone_reliability.geojson"),
                    help="output of spoofing_check.py --geojson")
    ap.add_argument("--spoof-offset", type=float, default=0,
                    help="spoof scenario to take from the reliability file, m (0 = honest GNSS)")
    ap.add_argument("--max-dt", type=float, default=5.0,
                    help="max time difference for linking by time, seconds")
    ap.add_argument("--inplace", action="store_true",
                    help="overwrite the input files instead of writing <name>_trust.geojson")
    args = ap.parse_args()

    linker = Linker(load_reliability(args.reliability, args.spoof_offset), args.max_dt)
    for path in args.drone:
        fc = json.loads(path.read_text(encoding="utf-8"))
        counts = {"ok": 0, "suspected_spoofing": 0, "unverified": 0}
        for f in fc.get("features", []):
            props = f.setdefault("properties", {})
            hit = linker.find(props)
            if hit is None or hit[0]["rate"] is None:
                props.update(trust_rate=None, trust_status="unverified",
                             trust_photo=hit[0]["photo"] if hit else None,
                             trust_dt_s=round(hit[1], 1) if hit else None)
            else:
                rec, dt = hit
                props.update(trust_rate=rec["rate"], trust_status=rec["status"],
                             trust_photo=rec["photo"], trust_dt_s=round(dt, 1))
            counts[props["trust_status"]] += 1
        out = path if args.inplace else path.with_name(f"{path.stem}_trust.geojson")
        out.write_text(json.dumps(fc, ensure_ascii=False), encoding="utf-8")
        print(f"{path} -> {out}: {sum(counts.values())} features, " +
              ", ".join(f"{k} {v}" for k, v in counts.items()))


if __name__ == "__main__":
    main()
