# Satellite, Fire Risk & Meteorology Layers — Torre do Pinhão, Portugal (`2019-03-01`)

Verified European (**Copernicus / ERA5**) GeoJSON (RFC 7946, `[lon, lat]`) and georeferenced Sentinel-2 L2A PNG overlays prepared for the primary FireFrame demo (`BurnedAreaUAV`, center `41.39384, -7.61483`).

---

## 1. Files in `data/satellite/`

| File | Features / Size | Layer Purpose |
|---|---:|---|
| `pinhao_fire_risk_7d.geojson` | 8 polygons | Daily 7-day pre-fire + fire-day **FWI** (`2019-02-22 .. 2019-03-01`, Copernicus ERA5 + Canadian FWI: `1.64 Very Low` → peak `5.54 Low` on `2019-02-26` → `3.82 Very Low` on `2019-03-01`) |
| `pinhao_effis_burnt_area.geojson` | 1 polygon | Official **Copernicus EFFIS WFS** burnt area (`id=18033`, `AREA_HA=23`, `COMMUNE=Torre do Pinhão`, `FIREDATE=2019-03-01`), axis-normalized to `[lon, lat]` |
| `pinhao_effis_error_zone.geojson` | 1 polygon | 500 m position-error buffer around the EFFIS burnt area (`effis_id`, `buffer_m`, `area_ha`), made by `scripts/make_effis_error_zone.py` |
| `pinhao_weather_wind.geojson` | 6 features | Hourly **Copernicus ERA5** weather (`11:00–15:00 UTC`, 1 h step: `12.2–14.7 °C`, `RH 58–68%`, cloud `52–80%`, rain `0.0 mm`, wind `1.4 → 16.6 km/h` shifting `N → NW → NE → E`) + `wind_spread_vector` at `13:00 UTC` |
| `pinhao_sentinel_passes.geojson` | 55 footprints | **CDSE STAC** overpass metadata (`5` `sentinel-2-l2a`, `25` `sentinel-3-sl-1-rbt-ntc`, `25` `sentinel-3-olci-1-efr-ntc`) |
| `pinhao_uav_drone.geojson` | 2 features | Reference `DJI Phantom 4 Pro` position (`uav_photo_2_metadata.JPG`, `12:48:57 UTC`, `24.9 m AGL` / `663.66 m ASL`, `GimbalPitch -28.9°`, `GimbalYaw -46.5°`) + estimated camera LOS ray (`45.1 m`) |
| `pinhao_kml_burn_cell.geojson` | 1 polygon | Ground-truth prescribed burn cell boundary from `BurnedAreaUAV` KML |
| `pinhao_terrain_dem_slope.geojson` | 541 features (`236 KB`) | **Copernicus DEM GLO-30 (30 m)** aggregated `~120 m` grid (`626.7–936.7 m` elev, slope `0.0–34.5°`, `uphill_dir`, `slope_fire_risk`: `5` Very Steep, `34` Steep, `292` Moderate, `209` Flat) + `uav_terrain_check` point (`730.2 m`, slope `3.1°`) |
| `copernicus_dem_pinhao_slope.png` | `240×240` | Georeferenced 30 m terrain slope + hillshade PNG overlay (`pinhaoBounds`) for `Leaflet L.imageOverlay` |
| `pinhao_burn_severity_dnbr_ndvi.geojson` | 103 features (`48 KB`) | **Sentinel-2A L2A** pre/post (`2019-02-24` vs `2019-03-16`) `60 m` cells with `dNBR >= 0.10`: Mod+ core scar **`20.96 ha`** (vs EFFIS `23 ha`), total `38.12 ha`, core NDVI drop **`0.585 → 0.318`** (`dNDVI +0.267`), USGS severity (`48` Low, `38` Mod-Low, `17` Mod-High) |
| `sentinel2_pinhao_dnbr_overlay.png` | `240×240` RGBA | Transparent-background georeferenced **dNBR Burn Severity** overlay (`pinhaoBounds`) for `Leaflet L.imageOverlay` |
| `sentinel2_pinhao_ndvi_dnbr_comparison.png` | 4-panel figure | Pre/Post NDVI, vegetation loss (`dNDVI`), and Burn Severity (`dNBR`) verification figure for agro-insurance / pitch |
| `sentinel2_pinhao_2019-03-01_rgb.png` | `240×240` | **Sentinel-2B L2A** True Color (10 m/px) on fire day (`11:33:35 UTC`, smoke plume visible ~73 min before UAV photos) |
| `sentinel2_pinhao_2019-03-01_swir.png` | `121×121` | **Sentinel-2B L2A** SWIR (`B12/B11/B04`, 20 m/px, `max B12=15092`, active flaming fronts glowing on the ridge) |
| `sentinel2_pinhao_2019-03-16_swir.png` | `120×120` | Post-fire SWIR burn scar (`2019-03-16`, `6.85%` cloud) |
| `sentinel2_pinhao_timeseries.png` | 6-panel figure | Side-by-side RGB + SWIR comparison: before (`2019-02-24`), during (`2019-03-01`), and after (`2019-03-16`) |

### Leaflet `L.imageOverlay` WGS84 Bounds (`2.4 × 2.4 km`, UTM 29N)
```javascript
const pinhaoBounds = [[41.38052, -7.628077], [41.402478, -7.598919]];
L.imageOverlay('/data/satellite/sentinel2_pinhao_2019-03-01_swir.png', pinhaoBounds, { opacity: 0.75 }).addTo(map);
```

---

## 2. Verified European API Queries (for Scheduler / Backend)

1. **Copernicus Data Space Ecosystem (CDSE) STAC — Sentinel-2 & Sentinel-3 passes:**
   - `POST https://stac.dataspace.copernicus.eu/v1/search`
   - Collections: `["sentinel-2-l2a", "sentinel-3-sl-1-rbt-ntc", "sentinel-3-olci-1-efr-ntc"]`, `bbox: [-7.65, 41.36, -7.58, 41.43]`, `datetime: "2019-02-22T00:00:00Z/2019-03-17T00:00:00Z"`.

2. **Sentinel-2 L2A Cloud-Optimized GeoTIFFs (HTTP Range crops):**
   - `POST https://earth-search.aws.element84.com/v1/search` (send a `User-Agent` header)
   - Assets: `visual` (`TCI.tif`), `swir22` (`B12.tif`), `swir16` (`B11.tif`), `red` (`B04.tif`).

3. **Copernicus EFFIS WFS — Burnt Area Polygons (GeoJSON):**
   - `GET https://maps.effis.emergency.copernicus.eu/effis?SERVICE=WFS&VERSION=1.0.0&REQUEST=GetFeature&TYPENAME=ms:modis.ba.poly.2019&BBOX=-7.65,41.36,-7.58,41.43&OUTPUTFORMAT=geojson`
   - **Caveats:** Must use `VERSION=1.0.0` and swap returned polygon vertices from `[lat, lon]` to `[lon, lat]`. (`GWIS WFS` `ms:gwis.globfire.finalperim` currently returns a server-side PostGIS SQL error.)

4. **Copernicus EFFIS / GWIS WMS — Operational Live FWI, Wind & Hotspots:**
   - EFFIS WMS: `https://maps.effis.emergency.copernicus.eu/effis` (`LAYERS=mf010.fwi`)
   - GWIS WMS: `https://maps.effis.emergency.copernicus.eu/gwis` (`LAYERS=ecmwf.fwi`, `ecmwf.anomaly`, `ecmwf.extra.wind.uv`, `all.hs.points`)
   - **Caveat:** Serves rolling current/forecast dates only (historical 2019/2022 queries return blank white PNGs; historical FWI is computed from ERA5).

5. **Copernicus ERA5 (via Open-Meteo Archive / Live Forecast):**
   - Historical: `https://archive-api.open-meteo.com/v1/archive?latitude=41.39384&longitude=-7.61483&start_date=2019-02-22&end_date=2019-03-01&hourly=temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m,wind_direction_10m,cloud_cover&timezone=UTC`
   - Live forecast (`1 h` step, also includes `visibility` in meters): `https://api.open-meteo.com/v1/forecast?...&hourly=...,visibility&forecast_days=7&timezone=UTC`

6. **Copernicus DEM GLO-30 (30 m Elevation & Slope COG) + Open-Meteo Elevation Fallback:**
   - Official 30 m COG (`float32`, DEFLATE + floating-point predictor=3, HTTP `Range` supported, no API key): `https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N41_00_W008_00_DEM/Copernicus_DSM_COG_10_N41_00_W008_00_DEM.tif`
   - Fast REST point-elevation fallback (90 m Copernicus DEM): `https://api.open-meteo.com/v1/elevation?latitude={lat}&longitude={lon}`
