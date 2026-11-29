#!/usr/bin/env python3
"""Compact the UAV fire-history GeoJSON for the browser.

Input:  data/drone/fire_history.geojson  (per-frame active-fire polygons, ~100 MB)
Output: data/drone/fire_history.min.json (simplified polygons grouped by frame)

Each output frame holds:
  t          seconds since the first frame
  time       ISO timestamp (UTC)
  active_m2  summed area of the polygons detected in this frame
  burned_m2  cumulative union area of all polygons up to this frame (raster estimate)
  polygons   list of polygons, each a list of rings of [lon, lat]
  trust_rate   lowest GNSS trust rate (0..1) of the frame's polygons, or null if unverified
  trust_status suspected_spoofing | ok | unverified (worst status of the frame's polygons)
               (both come from backend/src/trust_rate/add_trust_rate.py)

Uses only the Python standard library.
"""

import argparse
import json
import math
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EARTH_R = 6378137.0


def parse_time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


class LocalProjection:
    """Equirectangular projection in metres around a reference point (fine at a ~100 m scale)."""

    def __init__(self, lon0, lat0):
        self.lon0 = lon0
        self.lat0 = lat0
        self.kx = math.radians(1) * EARTH_R * math.cos(math.radians(lat0))
        self.ky = math.radians(1) * EARTH_R

    def to_xy(self, lon, lat):
        return (lon - self.lon0) * self.kx, (lat - self.lat0) * self.ky


def simplify(points, tolerance):
    """Iterative Douglas-Peucker on a list of (x, y, (lon, lat)) tuples."""
    if len(points) <= 4:
        return points
    keep = [False] * len(points)
    keep[0] = keep[-1] = True
    stack = [(0, len(points) - 1)]
    tol2 = tolerance * tolerance
    while stack:
        start, end = stack.pop()
        ax, ay = points[start][0], points[start][1]
        bx, by = points[end][0], points[end][1]
        dx, dy = bx - ax, by - ay
        seg2 = dx * dx + dy * dy
        best, best_d = -1, tol2
        for i in range(start + 1, end):
            px, py = points[i][0], points[i][1]
            if seg2 == 0:
                d = (px - ax) ** 2 + (py - ay) ** 2
            else:
                u = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / seg2))
                d = (px - ax - u * dx) ** 2 + (py - ay - u * dy) ** 2
            if d > best_d:
                best, best_d = i, d
        if best >= 0:
            keep[best] = True
            stack.append((start, best))
            stack.append((best, end))
    return [p for p, k in zip(points, keep) if k]


def simplify_ring(ring, proj, tolerance, digits):
    if len(ring) > 1 and ring[0] == ring[-1]:
        ring = ring[:-1]
    pts = [(*proj.to_xy(lon, lat), (lon, lat)) for lon, lat in ring]
    if len(pts) < 3:
        return None
    # Split the closed ring at the point farthest from the start so both halves simplify well.
    far = max(range(len(pts)), key=lambda i: (pts[i][0] - pts[0][0]) ** 2 + (pts[i][1] - pts[0][1]) ** 2)
    first = simplify(pts[: far + 1], tolerance)
    second = simplify(pts[far:] + [pts[0]], tolerance)
    out = first[:-1] + second
    if len(out) < 4:
        return None
    coords = [[round(p[2][0], digits), round(p[2][1], digits)] for p in out]
    coords[-1] = coords[0]
    return coords


def ring_spans(ring_xy, cell, width, height):
    """Even-odd scanline fill: {row: [(col_start, col_end), ...]} for cell centres inside the ring."""
    ys = [p[1] for p in ring_xy]
    row_min = max(0, int(min(ys) / cell))
    row_max = min(height - 1, int(max(ys) / cell) + 1)
    n = len(ring_xy)
    spans = {}
    for row in range(row_min, row_max + 1):
        y = (row + 0.5) * cell
        xs = []
        for i in range(n):
            x1, y1 = ring_xy[i]
            x2, y2 = ring_xy[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        cols = []
        for a, b in zip(xs[0::2], xs[1::2]):
            c0 = max(0, int(math.ceil(a / cell - 0.5)))
            c1 = min(width - 1, int(math.floor(b / cell - 0.5)))
            if c1 >= c0:
                cols.append((c0, c1))
        if cols:
            spans[row] = cols
    return spans


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", nargs="?", default=ROOT / "data/drone/fire_history.geojson", type=Path)
    parser.add_argument("--output", default=ROOT / "data/drone/fire_history.min.json", type=Path)
    parser.add_argument("--tolerance", type=float, default=0.12, help="simplification tolerance in metres")
    parser.add_argument("--cell", type=float, default=0.1, help="raster cell size (m) for cumulative area")
    parser.add_argument("--digits", type=int, default=7, help="coordinate decimals (7 ≈ 1 cm)")
    args = parser.parse_args()

    data = json.loads(args.input.read_text())
    features = [f for f in data["features"] if (f.get("geometry") or {}).get("type") in ("Polygon", "MultiPolygon")]
    if not features:
        raise SystemExit("No polygon features found")

    def polygons_of(geometry):
        return [geometry["coordinates"]] if geometry["type"] == "Polygon" else geometry["coordinates"]

    lons, lats = [], []
    for f in features:
        for poly in polygons_of(f["geometry"]):
            for lon, lat in poly[0]:
                lons.append(lon)
                lats.append(lat)
    proj = LocalProjection(min(lons), min(lats))
    max_x, max_y = proj.to_xy(max(lons), max(lats))
    width = int(max_x / args.cell) + 2
    height = int(max_y / args.cell) + 2
    burned = bytearray(width * height)
    burned_cells = 0

    frames = {}
    for f in features:
        p = f["properties"]
        frames.setdefault((p.get("frame_index", 0), p["time"]), []).append(f)
    ordered = sorted(frames.items(), key=lambda kv: (parse_time(kv[0][1]), kv[0][0]))
    t0 = parse_time(ordered[0][0][1])

    out_frames = []
    vertices_in = vertices_out = 0
    for (frame_index, time), feats in ordered:
        polygons = []
        active = 0.0
        for f in feats:
            active += float(f["properties"].get("area_m2") or 0)
            for poly in polygons_of(f["geometry"]):
                rings = []
                for i, ring in enumerate(poly):
                    vertices_in += len(ring)
                    simplified = simplify_ring(ring, proj, args.tolerance, args.digits)
                    if simplified is None:
                        if i == 0:
                            break
                        continue
                    rings.append(simplified)
                    vertices_out += len(simplified)
                if rings:
                    polygons.append(rings)

                # Cumulative burned mask: outer ring only (a cell that burned once stays burned).
                ring_xy = [proj.to_xy(lon, lat) for lon, lat in poly[0]]
                for row, cols in ring_spans(ring_xy, args.cell, width, height).items():
                    base = row * width
                    for c0, c1 in cols:
                        for c in range(base + c0, base + c1 + 1):
                            if not burned[c]:
                                burned[c] = 1
                                burned_cells += 1

        rates = [f["properties"]["trust_rate"] for f in feats if f["properties"].get("trust_rate") is not None]
        statuses = {f["properties"].get("trust_status") or "unverified" for f in feats}
        status = next((s for s in ("suspected_spoofing", "ok") if s in statuses), "unverified")

        out_frames.append({
            "t": round((parse_time(time) - t0).total_seconds(), 3),
            "time": time,
            "frame_index": frame_index,
            "active_m2": round(active, 2),
            "burned_m2": round(burned_cells * args.cell * args.cell, 2),
            "trust_rate": min(rates) if rates else None,
            "trust_status": status,
            "polygons": polygons,
        })

    result = {
        "source": args.input.name,
        "start": ordered[0][0][1],
        "end": ordered[-1][0][1],
        "bbox": [min(lons), min(lats), max(lons), max(lats)],
        "simplify_tolerance_m": args.tolerance,
        "frames": out_frames,
    }
    args.output.write_text(json.dumps(result, separators=(",", ":")))
    size_mb = args.output.stat().st_size / 1e6
    print(f"{len(features)} polygons in {len(out_frames)} frames; vertices {vertices_in} -> {vertices_out}; "
          f"final burned {out_frames[-1]['burned_m2']} m²; wrote {args.output} ({size_mb:.1f} MB)")


if __name__ == "__main__":
    main()
