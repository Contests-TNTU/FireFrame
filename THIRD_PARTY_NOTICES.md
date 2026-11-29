# Third-party notices

The [FireFrame code license](LICENSE) does not replace the terms below. Keep the relevant credits, license texts and notices with any components or data you redistribute.

## Software and model weights

- **Ultralytics YOLO.** The [segmentation example](backend/src/fire_geojson/README.md) loads an externally supplied `model.pt`. Ultralytics offers [AGPL-3.0 and Enterprise licensing](https://www.ultralytics.com/license). No weights are distributed here. Verify the origin and license of the specific weights before sharing them or using them in a commercial deployment; this repository grants no rights to them.
- **Runtime libraries.** The Python modules use NumPy, OpenCV (`opencv-python-headless`), Pillow, Rasterio, pyproj and Shapely. These and any native libraries bundled in their wheels retain their upstream licenses and notices. The web demo loads [Leaflet 1.9.4 (BSD-2-Clause)](https://github.com/Leaflet/Leaflet/blob/v1.9.4/LICENSE) from a CDN. Its Esri World Imagery and OpenStreetMap basemaps are external services; retain the map's visible provider credits and observe the providers' service terms.
- **Bundled development tools.** The imported skills have their own license files. See the [source and license inventory](.agents/SOURCES.md); retain those files and any notices inside the skills.

## Data and media

| Material | Credit and terms |
|---|---|
| Drone video frames and fire contours | Tiago F. R. Ribeiro, Fernando Silva, José Moreira and Rogério Luís de C. Costa, [BurnedAreaUAV Dataset v1.1](https://doi.org/10.5281/zenodo.7944963), 2023, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). FireFrame extracted and resized [video frames](data/drone/frames/) and generated georeferenced contours; the authors did not supply the FireFrame predictions. |
| Sentinel-2 scenes and derived imagery | Contains modified Copernicus Sentinel data 2019 (Torre do Pinhão) and 2022 (Sycan Marsh). [Copernicus Data Space terms and Sentinel data notice](https://dataspace.copernicus.eu/terms-and-conditions). |
| EFFIS burnt-area perimeter and buffer | Source: European Forest Fire Information System (EFFIS), European Commission Joint Research Centre. FireFrame normalised the coordinates and generated a separate buffer. The [EFFIS data license](https://forest-fire.emergency.copernicus.eu/about-effis/data-license) specifies CC BY 4.0 for EU-owned content unless otherwise indicated. |
| Weather, wind and historical fire danger | Source: Copernicus ERA5 via [Open-Meteo](https://open-meteo.com/). FireFrame derived weather layers and Fire Weather Index values. Open-Meteo distinguishes its [CC BY 4.0 data from the terms for using its API](https://open-meteo.com/en/terms). |
| Elevation and slope | Terrain layers produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved. See the [GLO-30 product license and attribution](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM). |
| Infrastructure at risk | [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright), [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). FireFrame selected features and added distance and risk categories. Keep attribution and applicable database share-alike terms with the [derived layer](data/satellite/pinhao_infrastructure_at_risk.geojson). |

The [satellite catalogue](data/satellite/README.md) identifies sources by layer. For [FLAME 3 validation material](.knowledge/data/validation-data.md), check the terms of the specific source release before redistributing its imagery or tracks.

**Publications and pitch materials.** The [ISPRS paper by Joutsalainen et al.](https://doi.org/10.5194/isprs-annals-X-2-W2-2025-81-2025) is © the authors, 2025, CC BY 4.0. Other publications (including the ENESA report), photographs, institutional logos and third-party media retain their respective notices; inclusion in the repository or presentation does not grant a separate right to reuse them.
