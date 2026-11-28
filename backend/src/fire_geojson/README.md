# Example of usage

Image and video used from [BurnedAreaUAV Dataset (v1.1) dataset](https://doi.org/10.5281/zenodo.7925619) with metadata included

## Image
```python
import json

from ultralytics import YOLO

from fire_geojson.fire_geojson import image_to_geojson

model = YOLO("model.pt")

geojson = image_to_geojson(image="uav_photo_1_metadata.jpg",
                           model=model,
                           lat=41.39384450,
                           lon=-7.61482756,
                           altitude=24.9,
                           heading=313.3,
                           gimbal_pitch=-28.9,
                           roll=0.0,
                           hfov=55.28
                           )
with open('uav_photo_1_metadata.geojson', 'w') as f:
    json.dump(geojson, f)
```

## Video
```python
import json
from fire_geojson.fire_geojson import video_to_geojson
from ultralytics import YOLO

model = YOLO("model.pt")

result = video_to_geojson(
    video="fire.mp4",
    model=model,
    start_time="2019-03-01T12:46:28+00:00",
    interval=10,
    lat=41.39384450,
    lon=-7.61482756,
    altitude=24.9,
    heading=313.3,
    gimbal_pitch=-28.9,
    roll=0.0,
    hfov=55.28
)

with open("fire_history.geojson", "w") as f:
    json.dump(result, f, indent=2)
```