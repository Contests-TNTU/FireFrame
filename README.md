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

## Project overview

### 💎 Idea

**FireFrame — not just where the fire is, but how much you can trust it.**

**Problem.** Wildfires in the EU are breaking records: 1.08 million hectares burned in 2025, nearly double the long-term average. In July 2026, the Ávila fire became the largest ever recorded in Spain (\~50,000 ha), with almost 90,000 people evacuated. Data about a fire arrives from many sources at different speeds and with different accuracy. Satellite detections are hours old and coarse (375 m pixels or larger). Drones are precise, but their GNSS position can be spoofed, and spoofing in Europe is growing fast. Coordinators and insurers see scattered, conflicting data and don't know which source to trust.

**Solution.** FireFrame is a data layer that fuses fire observations from any source (Copernicus satellites, drones, aerostats, cameras) and gives every layer a reliability score. Aerial images go through our fire segmentation model and are georeferenced into fire polygons. These act as an independent second check of the satellite data (double validation). The position of each aerial platform is checked for spoofing: sudden GNSS jumps, mismatch with Sentinel-2 reference imagery, tether radius for aerostats. The output is a layered GeoJSON (satellite, aerial, fused). Each layer carries a timestamp, a source, a reliability score and the burnt area with its uncertainty.

**Who it's for.**

* **During a fire:** emergency services and forestry see where the fire is and which data they can rely on.
* **After a fire:** insurers get a verified event record (where, when, how much burned, and how sure we are) without sending an assessor to the field. This is especially valuable for parametric fire policies that pay out on burnt area, and for war-risk cases where the time and cause of a fire matter.

**Business model.** We sell trusted data, not hardware, through two channels:

* **Direct subscription** for agribusinesses, forest owners and other landholders. They pay a yearly subscription per monitored hectare and get fire alerts, verified event reports and API access.
* **Insurance partnerships on special terms.** We sign long-term contracts with insurers, who use FireFrame to check claims faster and support parametric fire policies. Partners get preferential pricing and a revenue share once the impact on claims is proven. They can also offer their policyholders a premium discount for using FireFrame monitoring, which brings new subscribers to us.

***

### 🛰️ EU space technologies

| Technology            | What we use                                                | Value for FireFrame                                                                                                       |
| --------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Copernicus EFFIS      | Burnt-area perimeters and fire danger (Fire Weather Index) | An independent, ready-made satellite layer for every fire. It is scored for reliability and compared with aerial data.    |
| Copernicus Sentinel-2 | Multispectral imagery (10–20 m)                            | A reference map to check that an aerial image really shows the claimed location. A mismatch lowers the reliability score. |

**How this brings value.** Copernicus gives free, Europe-wide, independent observations of every fire. This is the baseline that aerial data is validated against. Together with aerial images data they let FireFrame do what no single source can: say not only *where* the fire is, but *how much each piece of information can be trusted*.

### 🎯 Challenge

**We address Challenge #2: Space-enabled crisis response and civil resilience.**

* **Crisis response.** During a wildfire, decisions about evacuation and where to send crews depend on where the fire is right now. FireFrame shows the fire position and also how reliable each piece of data is. A stale satellite contour or a spoofed drone position is flagged before it misleads a decision.
* **Resilience against interference.** GNSS spoofing is growing across Europe. FireFrame treats position integrity as part of data quality, using cross-checks with Copernicus imagery. This keeps the common operational picture trustworthy even under interference.
* **Recovery.** Resilience includes recovering fast after a disaster. Verified, timestamped burnt-area data lets insurers settle claims and parametric payouts quickly. Forest owners, farmers and communities get money for recovery in days instead of weeks.

### 🤼 Team

| Name                 | Role                            |
| -------------------- | ------------------------------- |
| Illia Dehodiuk       | Team Lead / Map Visualization   |
| Maksym Farenyk       | Business Analyst / Presentation |
| Roman Gashynskyi     | AI Engineer                     |
| Ihor Marchenko       | GNSS Spoofing Specialist        |
| Vitaly Brevus        | Consultant                      |
| Vladyslav Cherkashyn | Data Researcher                 |
| Dmytro Sokolov       | Data Researcher                 |

### Agent configuration

Project skills and custom agent definitions belong in [`.agents/`](.agents/README.md).
