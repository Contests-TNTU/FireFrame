---
type: Dataset Collection
title: Torre do Pinhão Demo Data
description: Catalogs the prepared satellite, UAV, weather, terrain, burn-severity, and infrastructure layers for the Portugal demo.
tags: [data, portugal, pinhao, copernicus]
status: draft
sources:
  - id: satellite-readme
    resource: ../../data/satellite/README.md
    title: Satellite and meteorology layer catalog
  - id: additional-layers
    resource: ../../data/satellite/FLAME3_AND_OSM_NOTES.md
    title: Infrastructure and secondary test layer notes
  - id: fire-data
    resource: ../../data/drone/fire_history.geojson
    title: BurnedAreaUAV-derived drone fire history
---

# Overview

Torre do Pinhão, Portugal, is documented as the primary FireFrame demo
area, centered near `41.39384, -7.61483`. The prepared data combines
Copernicus-derived contextual layers with UAV-related fire geometry and
reference imagery.[^satellite-readme][^fire-data]

# Layer families

| Family | Examples | Notes |
|---|---|---|
| Fire extent | EFFIS burnt area, KML burn cell, UAV fire history | Different sources and definitions; do not assume their geometries are identical. |
| Burn severity | Sentinel-2 dNBR/NDVI-derived cells and overlays | Pre/post imagery analysis; the source notes a 20.96 ha moderate-plus core and 38.12 ha total analyzed area, versus a 23 ha EFFIS polygon. |
| Satellite context | Sentinel-2 imagery and Sentinel-2/3 pass footprints | Prepared historical scene and overpass information. |
| Fire danger and weather | Seven-day FWI and hourly ERA5-derived weather/wind | Historical context rather than a live forecast for this event. |
| Terrain | Copernicus DEM slope/elevation grid | Contextual terrain features. |
| Infrastructure | OpenStreetMap buildings, roads, power, water, and settlements | Distance-based risk categories in the documented layer; proximity does not assert damage. |
| UAV context | Drone position and camera line-of-sight features | Reference metadata for the demo. |

The filenames, counts, temporal coverage, source APIs, and caveats are
cataloged in the linked data README files.[^satellite-readme][^additional-layers]

# Data-use cautions

- GeoJSON coordinates are expected in `[longitude, latitude]` order where
  documented; the EFFIS source notes that returned vertices required
  normalization.
- EFFIS, dNBR-derived burn severity, UAV-derived polygons, and the KML
  burn cell represent different evidence and must retain their source
  labels.
- Live EFFIS/GWIS WMS endpoints documented in the source serve rolling
  current/forecast periods; historical FWI is instead described as
  computed from ERA5.
- Inspect each file's properties and timestamps before comparing or
  combining layers.

## Sources

[^satellite-readme]: `data/satellite/README.md` catalogs the Pinhão layers and API details.
[^additional-layers]: `data/satellite/FLAME3_AND_OSM_NOTES.md` documents the infrastructure and secondary layers.
[^fire-data]: `data/drone/fire_history.geojson` is the repository's stored drone fire-history data.

Related concepts: [validation datasets](validation-data.md), [processing pipeline](../architecture/pipeline.md), [ontology](../ontology.md).
