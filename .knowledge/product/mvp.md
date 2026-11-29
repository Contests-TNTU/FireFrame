---
type: Product Concept
title: FireFrame MVP Product Context
description: Describes the hackathon MVP vision and separates it from capabilities currently evidenced in the repository.
tags: [product, mvp, cassini, crisis-response]
status: draft
sources:
  - id: readme
    resource: ../../README.md
    title: FireFrame project overview
  - id: geojson-readme
    resource: ../../backend/src/fire_geojson/README.md
    title: Fire polygon generation examples
  - id: trust-readme
    resource: ../../backend/src/trust_rate/README.md
    title: GNSS trust prototype documentation
---

# Product intent

FireFrame is a data-trust layer for wildfire response: it aims to bring
together observations from satellites, UAVs, and other sources and make
the origin, age, uncertainty, and reliability of each layer visible.[^readme]
The idea aligns with the CASSINI Ukraine hackathon challenge on
space-enabled crisis response and civil resilience, as described in the
project overview.[^readme]

## Users and value

- **Response teams and forestry services** need a timely map of fire
  observations and an indication of which signals may be stale or
  unreliable.
- **Insurers and landholders** may use traceable, timestamped fire
  evidence to support post-fire assessment and recovery workflows.

The [wildfire evidence product](../data-products/wildfire-evidence.md)
shows how an insurer could trace a perimeter to its source. The
[insurer value concept](../data-products/insurer-value.md) describes
candidate underwriting, prevention, and claims decisions and how to test
their value. These are intended uses, not evidence of deployed customer
workflows, partnerships, or proven savings.

## MVP focus

The repository currently provides prototypes and prepared data for:

1. Turning aerial imagery or sampled video frames into georeferenced fire
   polygons.
2. Demonstrating a GNSS reliability score using image-to-orthophoto
   alignment or video motion comparison.
3. Exploring these results alongside curated Copernicus, weather,
   terrain, and infrastructure layers.

The README describes a broader goal of fused, source-aware GeoJSON. The
repository snapshot documents processing scripts and demo datasets, but
does not establish that a live multi-source ingestion service, deployed
map application, automated alerting, insurer workflow, or production
fusion pipeline is already implemented.[^geojson-readme][^trust-readme]

## Product principles

- Show provenance and time context with each observation.
- Keep a reliability score scoped to the signal and method that produced it.
- Make lack of verification visible rather than converting it into a
  misleading score.
- Keep the demo reproducible with prepared datasets and explicit
  assumptions.

## Sources

[^readme]: FireFrame overview in the repository root README.
[^geojson-readme]: Usage and output examples in the fire GeoJSON module README.
[^trust-readme]: Method descriptions and limitations in the trust-rate README.

Related concepts: [ontology](../ontology.md), [reliability model](../domain/reliability.md), [data overview](../data/index.md), [hackathon challenges](../hackathon/challenges.md), [insurer value](../data-products/insurer-value.md).
