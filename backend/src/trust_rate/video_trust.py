"""GNSS trust rate for a drone video: compare where GNSS says the drone moved with how the
camera really moved (visual odometry), per sampled frame.

  1. Sample frames like fire_geojson.video_to_geojson (frame_index = round(i * interval * fps)),
     so every fire contour has a trust record with the same frame_index and time.
  2. Visual motion: SIFT matches between consecutive sampled frames, RANSAC homography inliers
     projected to the ground with the camera pose (pinhole, flat ground); the median ground
     shift of the inliers is the camera step, summed into the visual track (east, north), m.
  3. Reported GNSS track: the drone hovers at the given position (honest). Attacks are simulated
     on top of it: "jump" (offset of --jump-m at --attack-at-s) or "drift" (--drift-mps from
     --attack-at-s on), in the --attack-dir-deg direction.
  4. discrepancy = |GNSS shift - visual shift|; trust_rate = reliability(discrepancy) from
     spoofing_check (1 up to 5 m, then exp(-(d-5)/20)); < 0.5 -> suspected_spoofing.

Visual odometry is computed once and cached (--motion), so trying scenarios is fast.

Usage:
    .venv/Scripts/python backend/src/trust_rate/video_trust.py --video fire.mp4
    .venv/Scripts/python backend/src/trust_rate/video_trust.py --video fire.mp4 --scenario drift --drift-mps 1
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path

import cv2
import numpy as np

from spoofing_check import reliability

# BurnedAreaUAV (Torre do Pinhão, 2019-03-01): same pose as data/drone/fire_history.geojson
DEFAULTS = dict(start_time="2019-03-01T12:46:28+00:00", lat=41.39384450, lon=-7.61482756,
                altitude=24.9, heading=313.3, gimbal_pitch=-28.9, hfov=55.28)
WORK_SCALE = 0.5      # frames are downscaled for feature matching
SKY_FRACTION = 0.35   # top part of the frame (horizon, far terrain) is not used
MAX_GROUND_M = 150    # ignore points farther than this from the drone


class GroundProjector:
    """Pixel -> ground offset (east, north) from the drone, metres. Same camera model as
    fire_geojson.mask_to_geojson: tilt = 90 + gimbal_pitch from nadir, no roll."""

    def __init__(self, width: int, height: int, altitude: float, heading: float,
                 gimbal_pitch: float, hfov: float):
        self.w, self.h, self.alt = width, height, altitude
        self.focal = width / (2 * math.tan(math.radians(hfov / 2)))
        self.yaw, self.tilt = math.radians(heading), math.radians(90 + gimbal_pitch)

    def __call__(self, xy: np.ndarray) -> np.ndarray:
        x = (xy[:, 0] - self.w / 2) / self.focal
        y = (self.h / 2 - xy[:, 1]) / self.focal
        forward = math.sin(self.tilt) + y * math.cos(self.tilt)
        den = math.cos(self.tilt) - y * math.sin(self.tilt)
        scale = np.where(den > 1e-3, self.alt / np.maximum(den, 1e-3), np.nan)
        east = scale * (x * math.cos(self.yaw) + forward * math.sin(self.yaw))
        north = scale * (forward * math.cos(self.yaw) - x * math.sin(self.yaw))
        g = np.column_stack((east, north))
        g[~(np.hypot(east, north) <= MAX_GROUND_M)] = np.nan
        return g


def visual_motion(video: Path, interval: float, cam: dict) -> list[dict]:
    """Camera ground step between consecutive sampled frames: frame_index, step_e, step_n, inliers."""
    cap = cv2.VideoCapture(str(video))
    if not cap.isOpened():
        raise SystemExit(f"Cannot open video {video}")
    fps = cap.get(cv2.CAP_PROP_FPS)
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    targets = []
    while (fi := round(len(targets) * interval * fps)) < n:
        targets.append(fi)
    project = GroundProjector(w, h, cam["altitude"], cam["heading"], cam["gimbal_pitch"], cam["hfov"])
    sift = cv2.SIFT_create(nfeatures=3000)
    sh, sw = int(h * WORK_SCALE), int(w * WORK_SCALE)
    mask = np.zeros((sh, sw), np.uint8)
    mask[int(sh * SKY_FRACTION):, :] = 255

    rows, prev, idx, k = [], None, 0, 0
    print(f"{video.name}: {n} frames, {fps:.3f} fps, {len(targets)} sampled every {interval} s")
    while k < len(targets):
        ok = cap.grab()
        if not ok:
            break
        if idx == targets[k]:
            _, frame = cap.retrieve()
            gray = cv2.cvtColor(cv2.resize(frame, (sw, sh)), cv2.COLOR_BGR2GRAY)
            kp, des = sift.detectAndCompute(gray, mask)
            step, inliers = (0.0, 0.0), 0
            if prev is not None:
                step, inliers = _ground_step(prev, (kp, des), project)
            rows.append({"frame_index": idx, "seconds": idx / fps, "step_e": step[0],
                         "step_n": step[1], "inliers": inliers})
            prev = (kp, des)
            k += 1
            if k % 100 == 0:
                print(f"  {k}/{len(targets)}")
        idx += 1
    cap.release()
    return rows


def _ground_step(prev, cur, project) -> tuple[tuple[float, float], int]:
    """Median ground shift of matched features; (nan, nan) when frames don't match."""
    (kp0, des0), (kp1, des1) = prev, cur
    nan = (float("nan"), float("nan"))
    if des0 is None or des1 is None:
        return nan, 0
    pairs = cv2.BFMatcher(cv2.NORM_L2).knnMatch(des0, des1, k=2)
    good = [m for m, n in (p for p in pairs if len(p) == 2) if m.distance < 0.75 * n.distance]
    if len(good) < 12:
        return nan, 0
    a = np.float32([kp0[m.queryIdx].pt for m in good]) / WORK_SCALE
    b = np.float32([kp1[m.trainIdx].pt for m in good]) / WORK_SCALE
    H, inl = cv2.findHomography(a, b, cv2.RANSAC, 3.0)
    if H is None:
        return nan, 0
    inl = inl.ravel().astype(bool)
    # the camera moved by +d when the same ground feature appears shifted by -d
    d = project(a[inl]) - project(b[inl])
    d = d[np.isfinite(d).all(axis=1)]
    if len(d) < 8:
        return nan, int(inl.sum())
    e, n = np.median(d, axis=0)
    return (float(e), float(n)), int(inl.sum())


def gnss_offset(t: float, args) -> tuple[float, float]:
    """Simulated shift of the REPORTED position from the true hover point at time t, m."""
    if args.scenario == "honest" or t < args.attack_at_s:
        return 0.0, 0.0
    dist = args.jump_m if args.scenario == "jump" else args.drift_mps * (t - args.attack_at_s)
    a = math.radians(args.attack_dir_deg)
    return dist * math.sin(a), dist * math.cos(a)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--video", type=Path, required=True)
    ap.add_argument("--interval", type=float, default=1.0, help="seconds between sampled frames")
    ap.add_argument("--start-time", default=DEFAULTS["start_time"])
    for k in ("lat", "lon", "altitude", "heading", "gimbal_pitch", "hfov"):
        ap.add_argument(f"--{k.replace('_', '-')}", type=float, default=DEFAULTS[k])
    ap.add_argument("--scenario", choices=["honest", "jump", "drift"], default="honest")
    ap.add_argument("--attack-at-s", type=float, default=300, help="attack start, seconds of video")
    ap.add_argument("--jump-m", type=float, default=50)
    ap.add_argument("--drift-mps", type=float, default=1.0)
    ap.add_argument("--attack-dir-deg", type=float, default=90, help="direction of the fake shift, deg from north")
    ap.add_argument("--motion", type=Path, default=Path("outputs/video_motion.csv"),
                    help="visual odometry cache; computed if missing")
    ap.add_argument("--out", type=Path, default=None, help="default outputs/video_trust_<scenario>.json")
    args = ap.parse_args()

    cam = {k: getattr(args, k) for k in ("altitude", "heading", "gimbal_pitch", "hfov")}
    if args.motion.exists():
        with open(args.motion, newline="") as fh:
            motion = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(fh)]
        print(f"Visual motion from cache {args.motion} ({len(motion)} frames)")
    else:
        motion = visual_motion(args.video, args.interval, cam)
        args.motion.parent.mkdir(parents=True, exist_ok=True)
        with open(args.motion, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(motion[0]))
            w.writeheader()
            w.writerows(motion)

    start = datetime.fromisoformat(args.start_time.replace("Z", "+00:00")).astimezone(timezone.utc)
    vis = np.zeros(2)
    frames, detected_at, lost = [], None, 0
    for r in motion:
        if math.isfinite(r["step_e"]) and math.isfinite(r["step_n"]):
            vis += (r["step_e"], r["step_n"])
        else:
            lost += 1
        t = r["seconds"]
        off = np.array(gnss_offset(t, args))
        d = float(np.hypot(*(off - vis)))
        rate = reliability(d)
        status = "ok" if rate >= 0.5 else "suspected_spoofing"
        if status != "ok" and detected_at is None and t >= args.attack_at_s:
            detected_at = t
        frames.append({"frame_index": int(r["frame_index"]),
                       "time": (start + timedelta(seconds=t)).isoformat(),
                       "gnss_offset_e": round(off[0], 2), "gnss_offset_n": round(off[1], 2),
                       "visual_e": round(vis[0], 2), "visual_n": round(vis[1], 2),
                       "discrepancy_m": round(d, 2), "trust_rate": rate, "status": status})

    honest = [f for f in frames if f["gnss_offset_e"] == 0 and f["gnss_offset_n"] == 0]
    false_alarms = sum(f["status"] != "ok" for f in honest)
    print(f"Scenario {args.scenario}: {len(frames)} frames, unmatched steps {lost}, "
          f"visual drift at the end {np.hypot(*vis):.1f} m")
    print(f"  false alarms before/without attack: {false_alarms}/{len(honest)}, "
          f"min trust {min(f['trust_rate'] for f in honest):.2f}" if honest else "")
    if args.scenario != "honest":
        print(f"  attack at {args.attack_at_s:.0f} s -> " + (
            f"detected at {detected_at:.0f} s ({detected_at - args.attack_at_s:.0f} s later)"
            if detected_at is not None else "NOT detected"))

    out = args.out or Path(f"outputs/video_trust_{args.scenario}.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    scenario = {k: getattr(args, k) for k in ("scenario", "attack_at_s", "jump_m", "drift_mps", "attack_dir_deg")}
    out.write_text(json.dumps({"video": args.video.name, "start_time": start.isoformat(),
                               "camera": {"lat": args.lat, "lon": args.lon, **cam},
                               "simulation": scenario, "detected_at_s": detected_at,
                               "frames": frames}, indent=1), encoding="utf-8")
    print(f"-> {out}")


if __name__ == "__main__":
    main()
