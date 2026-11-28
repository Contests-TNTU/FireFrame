import math
from datetime import datetime, timezone, timedelta
from io import BytesIO

import cv2
import numpy as np
from PIL import Image
from pyproj import Transformer
from rasterio.features import shapes
from shapely import get_parts, transform
from shapely.geometry import mapping, shape
from shapely.geometry.polygon import orient
from shapely.ops import transform as project

from yolo_mask import predict_mask


def read_image(source, mode):
    if isinstance(source, Image.Image):
        return source.convert(mode)
    if isinstance(source, (bytes, bytearray, memoryview)):
        source = BytesIO(source)
    with Image.open(source) as image:
        return image.convert(mode)

def mask_to_geojson(mask, *, lat, lon, altitude, heading, hfov=None, dfov=None,
                    tilt=0, roll=0):
    mask = np.asarray(mask)
    foreground = mask >= (0.5 if mask.max() <= 1 else 128)
    height, width = mask.shape
    span, fov = (width, hfov) if hfov is not None else (math.hypot(width, height), dfov)
    focal = span / (2 * math.tan(math.radians(fov / 2)))
    yaw, pitch, bank = np.radians([heading, tilt, roll])
    local = f"+proj=aeqd +lat_0={lat} +lon_0={lon} +ellps=WGS84 +units=m"
    to_gps = Transformer.from_crs(local, "EPSG:4326", always_xy=True)

    def pixel_to_ground(xy):
        x = (xy[:, 0] - width / 2) / focal
        y = (height / 2 - xy[:, 1]) / focal
        right = x * np.cos(bank) + y * np.sin(bank)
        up = y * np.cos(bank) - x * np.sin(bank)
        forward = np.sin(pitch) + up * np.cos(pitch)
        scale = altitude / (np.cos(pitch) - up * np.sin(pitch))
        east = scale * (right * np.cos(yaw) + forward * np.sin(yaw))
        north = scale * (forward * np.cos(yaw) - right * np.sin(yaw))
        return np.column_stack((east, north))

    features = []
    for outline, _ in shapes(foreground.astype("uint8"), mask=foreground):
        for patch in get_parts(shape(outline).buffer(0)):
            ground = transform(patch, pixel_to_ground)
            geographic = orient(project(to_gps.transform, ground), sign=1)
            features.append({
                "type": "Feature",
                "id": len(features) + 1,
                "geometry": mapping(geographic),
                "properties": {"area_m2": ground.area, "fire_pixels": round(patch.area)},
            })
    return {
        "type": "FeatureCollection",
        "features": features,
        "total_area_m2": sum(f["properties"]["area_m2"] for f in features),
        "camera": {
            "latitude": lat, "longitude": lon, "height_agl_m": altitude,
            "heading_deg": heading % 360, "tilt_from_nadir_deg": tilt, "roll_deg": roll,
            "horizontal_fov_deg": math.degrees(2 * math.atan(width / (2 * focal))),
            "width_px": width, "height_px": height, "height_source": "provided_agl",
        },
    }


def image_to_geojson(image, model, lat, lon, altitude, heading,
                    hfov=None, dfov=None, tilt=0, gimbal_pitch=None, roll=0):
    mask = predict_mask(model, image)
    if gimbal_pitch is not None:
        tilt = 90 + gimbal_pitch
    return mask_to_geojson(mask, lat=lat, lon=lon, altitude=altitude, heading=heading,
                           hfov=hfov, dfov=dfov, tilt=tilt, roll=roll)


def video_to_geojson(video, model, start_time, interval=1, metadata_at=None, **camera):
    if isinstance(start_time, str):
        start_time = datetime.fromisoformat(start_time.replace("Z", "+00:00"))
    if start_time.utcoffset() is None:
        raise ValueError("start_time must include a timezone")
    start_time = start_time.astimezone(timezone.utc)

    if not math.isfinite(interval) or interval <= 0:
        raise ValueError("interval must be positive")

    cap = cv2.VideoCapture(str(video))
    features = []

    try:
        if not cap.isOpened():
            raise ValueError("Cannot open video")

        fps = cap.get(cv2.CAP_PROP_FPS)
        if not math.isfinite(fps) or fps <= 0:
            raise ValueError("Invalid video FPS")
        if interval * fps < 1:
            raise ValueError("interval is shorter than a video frame")

        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        i = 0
        while True:
            frame_index = round(i * interval * fps)
            if frame_count > 0 and frame_index >= frame_count:
                break
            if not cap.set(cv2.CAP_PROP_POS_FRAMES, frame_index):
                raise ValueError("Cannot seek to video frame")
            ok, frame = cap.read()
            if not ok:
                break

            seconds = frame_index / fps
            time = (start_time + timedelta(seconds=seconds)).isoformat()
            image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            params = {**camera, **(metadata_at(seconds) if metadata_at else {})}
            result = image_to_geojson(image, model, **params)

            for feature in result["features"]:
                feature["id"] = len(features) + 1
                feature["properties"].update(time=time, frame_index=frame_index)
                features.append(feature)
            i += 1
    finally:
        cap.release()

    return {
        "type": "FeatureCollection",
        "features": features
    }