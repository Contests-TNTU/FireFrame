# FireFrame

Step-by-step Leaflet story of the **Torre do Pinhão (Portugal) prescribed fire on 2019-03-01**, from the BurnedAreaUAV dataset. The timeline goes from the pre-fire danger, to the satellite detection, to the UAV arriving on site, to the fire spreading frame by frame.

## Run

The page loads data with `fetch`, so it must be served over HTTP (it cannot be opened as `file://`). Serve the repository root, because the page reads `../data/`:

```bash
python3 -m http.server 8000
```

Open <http://localhost:8000/frontend/>. Leaflet 1.9.4 loads from unpkg, so the page needs an internet connection.

## Story

**Play** runs all stages in order and stops on the final *Explore* stage. You can also jump to a stage in the stepper, scrub with the slider, or use ◀ / ▶ to step. The speed selector applies to fire playback only (10–120× real time).

| # | Stage | What is shown | Data |
|---|---|---|---|
| 1 | Fire danger (02-22 → 03-01) | Daily FWI cell coloured by EFFIS danger class, steep / very steep slope cells, FWI bar chart; orange warning banner on the peak-danger days (FWI class Low or higher) | `pinhao_fire_risk_7d.geojson`, `pinhao_terrain_dem_slope.geojson` |
| 2 | Satellite detection (11:21 UTC) | Red "fire detected" alert banner, pulsing detection marker, EFFIS burnt-area perimeter and its ±500 m error zone (Sentinel-2 images are shown only in step 6) | `pinhao_sentinel_passes.geojson`, `pinhao_effis_burnt_area.geojson`, `pinhao_effis_error_zone.geojson` |
| 3 | UAV on site (12:48 UTC) | UAV arrow marker pointing along the camera heading (gimbal yaw) and camera line of sight, zoom to the burn | `pinhao_uav_drone.geojson` |
| 4 | Fire spread (12:46 → 13:01 UTC) | Cumulative burned area (dark), active fire front of the current frame (bright), wind arrow, cumulative-area chart | `data/drone/fire_history.min.json`, `pinhao_weather_wind.geojson` |
| 5 | Burned land (02-24 → 03-16) | Sentinel-2 dNBR burn severity overlay only; burned / core-scar area and NDVI drop | `sentinel2_pinhao_dnbr_overlay.png`, `pinhao_burn_severity_dnbr_ndvi.geojson` |
| 6 | Explore all layers | Every layer at once with an on-map layer list (Sentinel-2 SWIR / true colour, post-fire SWIR 2019-03-16, dNBR burn severity overlay, EFFIS, FWI, slopes, UAV, ±500 m satellite error zone, final UAV burned area and fire front) for comparing satellite and UAV data | all of the above + `sentinel2_pinhao_2019-03-16_swir.png`, `sentinel2_pinhao_dnbr_overlay.png` |

Satellite and weather files live in `data/satellite/` (see [`data/satellite/README.md`](data/satellite/README.md)).

The satellite error zone is a 500 m buffer around the EFFIS perimeter: EFFIS is mapped from 20–250 m imagery, so the real fire edge can be hundreds of metres away (the UAV fire lies about 200 m outside the perimeter, but inside the zone). Regenerate it with a different distance (needs `shapely`):

```bash
python3 scripts/make_effis_error_zone.py --distance 500
```

The wind arrow (top right) points **downwind**. Speed and direction are interpolated between the hourly ERA5 values, with circular interpolation for direction.

## UAV fire data

`data/drone/fire_history.geojson` holds one active-fire polygon set per video frame: 902 frames about 1 s apart, with properties `time`, `frame_index`, `area_m2`, `fire_pixels` and the GNSS trust fields (`trust_rate`, `trust_status`, … from `backend/src/trust_rate/add_trust_rate.py`). It is about 96 MB, so the browser loads a compact version instead. Regenerate it whenever the source file changes:

```bash
python3 scripts/prepare_fire_history.py data/drone/fire_history.geojson \
  --output data/drone/fire_history.min.json   # options: --tolerance 0.12 --cell 0.1 --digits 7
```

The script needs only the Python standard library. It:

- groups polygons by frame;
- simplifies rings with Douglas–Peucker (tolerance in metres);
- computes the cumulative burned area (`burned_m2`) on a 0.1 m raster;
- keeps the frame's GNSS trust (`trust_rate` = lowest of its polygons, `trust_status`).

Click the active fire on the map to see the frame details, its GNSS trust and the video frame. The frame images (`data/drone/frames/frame_<frame_index>.jpg`, 480 px, ~21 MB) are cut from the BurnedAreaUAV video; regenerate them with OpenCV:

```bash
python3 scripts/extract_fire_frames.py --video path/to/original_prescribed_burn_video.mp4   # options: --width 480 --quality 70
```

In the browser, the cumulative burned area is drawn by stacking every past frame on one canvas pane, so no polygon union is needed.

## Code layout

```
frontend/index.html            page layout (stepper, player, card)
frontend/css/style.css         styles
frontend/src/styles.js          palette, geo helpers (area, bearing), number formatting
frontend/src/popup.js           generic feature popup
frontend/src/stages.js          data URLs, layers and the 6 story stages, wind control
frontend/src/app.js             map, panes, data loading, player / autoplay
scripts/prepare_fire_history.py  UAV GeoJSON → fire_history.min.json
scripts/extract_fire_frames.py   UAV video → data/drone/frames/*.jpg (popup images)
scripts/make_effis_error_zone.py EFFIS perimeter → pinhao_effis_error_zone.geojson (satellite error zone)
```

To add or change a stage, edit `FF.buildStory` in `frontend/src/stages.js`. Each stage defines:

- `layers` — the layers to show;
- `steps` and `label(i)` — the timeline steps;
- `stepMs()` and `holdMs` — autoplay timing;
- `enter()` and `exit()` — optional setup and cleanup;
- `render(i)` — returns the card HTML for step `i`.
