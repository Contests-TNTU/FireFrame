#!/usr/bin/env python3
"""Save the UAV video frame of every fire_history frame as a small JPEG for the map popup.

Input:  data/drone/fire_history.min.json  (frame_index of each frame)
        the BurnedAreaUAV video (original_prescribed_burn_video.mp4)
Output: data/drone/frames/frame_<frame_index:06d>.jpg

Frames are read sequentially (grab/retrieve), so frame_index is the exact position in the video,
as in fire_geojson / video_trust.py.

Requires opencv-python-headless (see backend/src/trust_rate/requirements.txt).

Usage:
    python scripts/extract_fire_frames.py --video ~/Downloads/BurnedAreaUAV_dataset/MP4_video/original_prescribed_burn_video.mp4
"""

import argparse
import json
from pathlib import Path

import cv2

ROOT = Path(__file__).resolve().parent.parent


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--video", type=Path, required=True)
    parser.add_argument("--history", type=Path, default=ROOT / "data/drone/fire_history.min.json")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "data/drone/frames")
    parser.add_argument("--width", type=int, default=480, help="output width in px (height keeps the aspect)")
    parser.add_argument("--quality", type=int, default=70, help="JPEG quality 0-100")
    args = parser.parse_args()

    wanted = sorted({fr["frame_index"] for fr in json.loads(args.history.read_text())["frames"]})
    args.out_dir.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(str(args.video))
    if not cap.isOpened():
        raise SystemExit(f"Cannot open {args.video}")
    saved = total_bytes = 0
    index = 0
    for target in wanted:
        while index < target:
            if not cap.grab():
                raise SystemExit(f"Video ended at frame {index}, before {target}")
            index += 1
        ok, frame = cap.read()
        index += 1
        if not ok:
            raise SystemExit(f"Cannot read frame {target}")
        h, w = frame.shape[:2]
        small = cv2.resize(frame, (args.width, round(h * args.width / w)), interpolation=cv2.INTER_AREA)
        path = args.out_dir / f"frame_{target:06d}.jpg"
        cv2.imwrite(str(path), small, [cv2.IMWRITE_JPEG_QUALITY, args.quality, cv2.IMWRITE_JPEG_OPTIMIZE, 1])
        saved += 1
        total_bytes += path.stat().st_size
    cap.release()
    print(f"{saved} frames -> {args.out_dir} ({total_bytes / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
