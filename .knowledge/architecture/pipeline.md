---
type: Architecture Overview
title: FireFrame Processing Pipeline
description: Summarizes the repository's documented image-to-GeoJSON and GNSS trust processing paths.
tags: [architecture, geospatial, processing]
status: draft
sources:
  - id: fire-geojson
    resource: ../../backend/src/fire_geojson/fire_geojson.py
    title: Fire mask georeferencing and video processing
  - id: yolo-mask
    resource: ../../backend/src/fire_geojson/yolo_mask.py
    title: Segmentation mask extraction
  - id: trust-readme
    resource: ../../backend/src/trust_rate/README.md
    title: Trust pipeline documentation
  - id: trust-attach
    resource: ../../backend/src/trust_rate/add_trust_rate.py
    title: Trust feature attachment implementation
---

# Implemented flows

## Aerial image to fire polygons

1. A supplied YOLO-compatible model predicts a segmentation mask.
2. The image workflow converts the mask pixels to ground coordinates using
   camera location, height, heading, field of view, tilt, and roll.
3. The resulting geometries are projected to WGS84 and emitted as GeoJSON
   features with pixel-area metadata and a collection-level area total.
4. The video workflow samples frames at a configured interval, invokes the
   image workflow, and adds frame time and index to generated features.[^fire-geojson][^yolo-mask]

## GNSS trust

The trust-rate tools document two separate analysis paths: photo location
against a reference orthophoto, and GNSS movement against video-derived
camera motion. `add_trust_rate.py` associates a trust record to a fire
feature by photo name, frame index, or nearest timestamp within the
configured window, then adds trust properties to that feature.[^trust-readme][^trust-attach]

## Curated context layers

Prepared layers in `data/satellite/` provide contextual observations and
analyses such as EFFIS burnt area, Sentinel passes and imagery, weather,
fire danger, terrain, burn severity, and nearby infrastructure. They are
repository data assets; the available documentation does not describe a
live ingestion scheduler or automatic runtime fusion service.

# Boundaries and assumptions

- Fire-mask georeferencing depends on externally supplied model and
  camera parameters; the conversion code does not itself verify those
  inputs.
- A generated fire polygon, the GNSS reliability assessment, and an
  authoritative event perimeter are distinct things.
- Prepared contextual layers are documented for visualization and
  analysis, not as interchangeable ground truth.
- The root README describes a multi-source fusion product direction.
  Treat live fusion, alerting, and production service deployment as
  future/undocumented until implementation is present.

## Sources

[^fire-geojson]: `fire_geojson.py` contains mask georeferencing, image-to-GeoJSON, and video frame processing.
[^yolo-mask]: `yolo_mask.py` extracts semantic or instance segmentation masks from model output.
[^trust-readme]: Trust analysis methods and documented assumptions.
[^trust-attach]: GeoJSON feature linking and trust property behavior.

Related concepts: [reliability model](../domain/reliability.md), [data catalog](../data/index.md), [ontology](../ontology.md).
