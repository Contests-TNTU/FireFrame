---
type: Dataset Collection
title: Secondary Validation Data
description: Describes the BurnedAreaUAV and FLAME 3 materials documented for testing georeferencing and GNSS trust prototypes.
tags: [data, validation, flame3, burnedareauav]
status: draft
sources:
  - id: fire-geojson-readme
    resource: ../../backend/src/fire_geojson/README.md
    title: BurnedAreaUAV usage examples
  - id: trust-readme
    resource: ../../backend/src/trust_rate/README.md
    title: Trust prototype datasets and experiments
  - id: layer-notes
    resource: ../../data/satellite/FLAME3_AND_OSM_NOTES.md
    title: FLAME 3 contextual layer notes
---

# BurnedAreaUAV

The fire GeoJSON examples use image and video metadata from the
BurnedAreaUAV dataset (v1.1). The repository stores a derived
`data/drone/fire_history.geojson`; source documentation describes how
images or video can be processed into georeferenced fire polygons.[^fire-geojson-readme]

# FLAME 3

The trust-rate documentation uses FLAME 3 imagery and orthophotos at
Hanna Hammock, Florida, to test photo-to-orthophoto matching and
simulated GNSS offsets. Secondary prepared layers also cover Sycan Marsh,
Oregon, including UAV sample tracks, weather, fire danger, and satellite
passes.[^trust-readme][^layer-notes]

# Interpretation and limits

- These are prototype and validation materials, not a representative
  evaluation across all wildfire locations, sensors, or operating
  conditions.
- Reported hit rates and errors are experiment-specific and depend on the
  chosen orthophoto, camera pose, image conditions, and simulated attack.
- Some source imagery is not stored in the repository; the trust README
  notes that the FLAME 3 archive must be obtained and unpacked separately.
- Secondary US datasets help test methods but do not replace the
  Portugal-focused demo layers.

## Sources

[^fire-geojson-readme]: Example usage and dataset attribution in the fire GeoJSON README.
[^trust-readme]: Trust-rate README describes FLAME 3 experiments, outputs, and limitations.
[^layer-notes]: `FLAME3_AND_OSM_NOTES.md` lists the Sycan Marsh and Hanna Hammock context layers.

Related concepts: [Pinhão demo data](pinhao-demo.md), [reliability model](../domain/reliability.md).
