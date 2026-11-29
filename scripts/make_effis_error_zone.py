#!/usr/bin/env python3
"""Buffer the satellite (EFFIS) burnt-area perimeter by its position error for the map.

EFFIS perimeters are mapped from 20-250 m MODIS/Sentinel imagery, so the real fire edge can lie
hundreds of metres away. The buffer is exact (Shapely), computed in a local metric projection.

Input:  data/satellite/pinhao_effis_burnt_area.geojson
Output: data/satellite/pinhao_effis_error_zone.geojson (one Polygon per EFFIS feature,
        properties: effis_id, buffer_m, area_ha)

Requires shapely (pip install shapely).

Usage:
    python scripts/make_effis_error_zone.py --distance 500
"""

import argparse
import json
import math
from pathlib import Path

import numpy as np
from shapely import transform
from shapely.geometry import mapping, shape

ROOT = Path(__file__).resolve().parent.parent
EARTH_R = 6378137.0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", nargs="?", default=ROOT / "data/satellite/pinhao_effis_burnt_area.geojson", type=Path)
    parser.add_argument("--output", default=ROOT / "data/satellite/pinhao_effis_error_zone.geojson", type=Path)
    parser.add_argument("--distance", type=float, default=500, help="buffer distance, metres")
    parser.add_argument("--digits", type=int, default=6, help="coordinate decimals (6 ≈ 0.1 m)")
    args = parser.parse_args()

    data = json.loads(args.input.read_text())
    features = []
    for f in data["features"]:
        geom = shape(f["geometry"])
        lon0, lat0 = geom.centroid.x, geom.centroid.y
        kx = math.radians(1) * EARTH_R * math.cos(math.radians(lat0))
        ky = math.radians(1) * EARTH_R
        origin, scale = np.array([lon0, lat0]), np.array([kx, ky])

        zone_m = transform(geom, lambda xy: (xy - origin) * scale).buffer(args.distance, quad_segs=32)
        zone = transform(zone_m, lambda xy: xy / scale + origin)
        coords = json.loads(json.dumps(mapping(zone)), parse_float=lambda v: round(float(v), args.digits))
        features.append({
            "type": "Feature",
            "properties": {
                "effis_id": f["properties"].get("id"),
                "buffer_m": args.distance,
                "area_ha": round(zone_m.area / 10000, 1),
            },
            "geometry": coords,
        })

    args.output.write_text(json.dumps({"type": "FeatureCollection", "features": features}, separators=(",", ":")) + "\n")
    print(f"{len(features)} zone(s), buffer {args.distance:g} m -> {args.output}")


if __name__ == "__main__":
    main()
