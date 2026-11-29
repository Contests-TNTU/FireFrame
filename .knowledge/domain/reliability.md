---
type: Reliability Model
title: Reliability and Trust Model
description: Explains the repository's GNSS reliability prototypes and how to interpret their scores and statuses.
tags: [reliability, gnss, spoofing, uncertainty]
status: draft
sources:
  - id: trust-readme
    resource: ../../backend/src/trust_rate/README.md
    title: GNSS trust-rate methodology and results
  - id: trust-code
    resource: ../../backend/src/trust_rate/add_trust_rate.py
    title: Trust score attachment implementation
---

# Scope

The documented prototype estimates the reliability of a drone's reported
GNSS position. This is not a general confidence score for the fire mask,
fire perimeter, satellite product, or the whole event.

# Methods

## Photo against reference orthophoto

The photo workflow compares a camera-derived reported location with a
location estimated by matching the aerial image to a georeferenced
orthophoto. The documented score is:

```text
d <= 5 m:       reliability = 1.0
d > 5 m:        reliability = exp(-(d - 5) / 20)
```

Here `d` is the distance between reported and image-aligned locations in
meters. The documented status is `ok` for scores at least `0.5`,
`suspected_spoofing` below `0.5`, and `unverified` when image alignment
cannot be performed.[^trust-readme]

## Video against visual motion

The video workflow compares GNSS displacement with camera motion estimated
between frames. It documents simulated `jump` and `drift` scenarios. Its
assumptions include a stationary baseline GNSS track in the demo and
accumulating visual-odometry error; results therefore demonstrate a
prototype test, not operational detection performance.[^trust-readme]

# Interpretation

- `reliability` is a method-specific scalar in the range 0–1.
- `ok` means the score meets the prototype threshold; it does not certify
  that every drone observation is correct.
- `suspected_spoofing` is a flag for a discrepancy, not proof of malicious
  interference.
- `unverified` means the workflow could not establish a comparison. It
  must not be interpreted as either a high or zero reliability score.
- Reported validation figures are tied to the dataset, reference imagery,
  simulation, and assumptions documented in the source.

The attachment script writes `trust_rate`, `trust_status`, and matching
metadata onto GeoJSON feature properties; unmatched features receive
`trust_rate: null` and `trust_status: "unverified"`.[^trust-code]

# Limitations

Reference imagery must be sufficiently current and visually comparable.
The source documentation notes that smoke, shadow, lighting, image
resolution, camera pose assumptions, and accumulated odometry error can
limit matching. It also notes that Sentinel-2-scale imagery is coarser
than the orthophoto validation reference and has not been validated by
these reported experiments.[^trust-readme]

## Sources

[^trust-readme]: Prototype methods, thresholds, results, and limitations in `backend/src/trust_rate/README.md`.
[^trust-code]: Feature matching and `unverified` behavior in `backend/src/trust_rate/add_trust_rate.py`.

Related concepts: [ontology](../ontology.md), [processing pipeline](../architecture/pipeline.md).
