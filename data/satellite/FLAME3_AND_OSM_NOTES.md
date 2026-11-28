# Infrastructure at Risk (Portugal) & FLAME 3 Test Layers

This document describes the additional GeoJSON layers in `data/satellite/` prepared for Leaflet visualization and ML/spoofing validation.

## 1. Portugal Primary Demo — Infrastructure at Risk (`Torre do Pinhão`)

* **File:** `pinhao_infrastructure_at_risk.geojson`
* **Source:** OpenStreetMap via Overpass API (`https://overpass-api.de/api/interpreter`)
* **Area:** ~2.5 km bounding box around the `BurnedAreaUAV` fire center (`41.3915, -7.6135`)
* **Summary (426 features total):**
  * `power` (power lines, towers, substations): **41** (**13 within 1 km — high risk**)
  * `building`: **21** (**8 within 1 km — high risk**)
  * `road` (access & evacuation routes): **350** (**34 within 1 km — high risk**)
  * `water_source` (water bodies / hydrants): **11** (**3 within 1 km — high risk**)
  * `settlement` (nearby villages/hamlets): **3**
* **Properties per feature:** `osm_id`, `category`, `subtype`, `distance_to_fire_m`, `risk_level` (`high` <= 1 km, `medium` 1–2 km, `low` > 2 km), plus optional `name` and `voltage`.

## 2. FLAME 3 Secondary Test Layers (`Sycan Marsh` & `Hanna Hammock`)

Used for testing moving-UAV GPS trajectories, thermal/RGB pairs, and GNSS spoofing scenarios:

| File | Event | Contents |
|---|---|---|
| `sycan_uav_sample_track.geojson` | Sycan Marsh, OR (`2022-10-25..27`) | Moving UAV EXIF GPS sample points |
| `sycan_fire_risk_7d.geojson` | Sycan Marsh | 7-day pre-fire FWI (Copernicus ERA5) |
| `sycan_weather_wind.geojson` | Sycan Marsh | Hourly ERA5 weather & wind vector |
| `sycan_sentinel_passes.geojson` | Sycan Marsh | Copernicus Sentinel-2/3 CDSE STAC passes |
| `sentinel2_sycan_2022-10-29_rgb.png` / `_swir.png` / `_timeseries.png` | Sycan Marsh | Sentinel-2 L2A RGB & SWIR overlays |
| `hanna_fire_risk_7d.geojson` | Hanna Hammock, FL (`2023-02-26..28`) | 7-day pre-fire FWI (Copernicus ERA5) |
| `hanna_weather_wind.geojson` | Hanna Hammock | Hourly ERA5 weather & wind vector |
| `hanna_sentinel_passes.geojson` | Hanna Hammock | Copernicus Sentinel-2/3 CDSE STAC passes |
