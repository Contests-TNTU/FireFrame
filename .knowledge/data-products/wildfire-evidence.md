---
type: Product Concept
title: Wildfire Evidence for Insurers
description: Proposed post-fire delivery for claims reviewers, with source-labelled perimeters, a provenance manifest, and testable release criteria.
tags: [data-product, insurance, wildfire, provenance, data-quality]
status: draft
sources:
  - id: product
    resource: /product/mvp.md
    title: FireFrame MVP Product Context
  - id: pinhao
    resource: /data/pinhao-demo.md
    title: Torre do Pinhão Demo Data
  - id: reliability
    resource: /domain/reliability.md
    title: Reliability and Trust Model
  - id: odps
    resource: /data-products/odps.md
    title: Open Data Product Standard
  - id: odcs
    resource: /data-products/odcs.md
    title: Open Data Contract Standard
---

# A proposed delivery, not a claims decision

An insurer reviewing a reported loss needs to inspect **which source placed a fire near the property, and when**. A landholder or forestry analyst may use the same evidence to plan a site visit. The proposed product would deliver source-labelled observations for post-fire review, not a live alert, parcel-level damage determination, or recommendation to pay a claim. FireFrame currently documents prototypes and prepared datasets, not an operating insurance service.[^product]

For example, the Pinhão demo reports a 23 ha EFFIS perimeter and a 20.96 ha moderate-plus core derived from dNBR. An analyst should be able to trace each figure to its source and method, not average the two or interpret their difference as a measurement error. Neither establishes that a particular asset was damaged.[^pinhao]

## Product and port boundaries

Following ODPS, the proposed **product owner** would agree intended uses, access, change notices, and retirement dates with consumers. A **data steward** would investigate missing lineage and failed deliveries. Both roles and the support channel still need assignment; no response time is promised. The proposed interfaces below are logical ports, not deployed endpoints. The [insurer value concept](insurer-value.md) describes the business decisions and pilot measures these evidence deliveries might support.[^odps]

| Port | Proposed content and contract boundary |
|---|---|
| Inputs: source perimeters and derived observations | Keep EFFIS, dNBR, and UAV observations distinguishable. Preserve source identifiers, editions or processing runs, observation times and their precision where available. Do not invent missing upstream contract IDs. |
| Output: `fire-perimeters` | GeoJSON features with an observation ID, evidence type, geometry, and a reference to provenance in the same delivery. Distinguish the observation's valid time from publication time; document WGS84 longitude/latitude order and area units. An optional UAV position assessment is not a segmentation score. |
| Output: `evidence-manifest` | For each observation, identify the source artifact and its version or immutable snapshot, capture/valid time or interval, derivation method or run for derived data, and limitations. Join it to the perimeter by delivery ID and observation ID. Record the applicable contract version for each output. |

## Proposed release checks

These are candidate ODCS rules for a **single delivery**, not measurements or agreed service levels. Apply structural checks to every record. For coverage, report the numerator and denominator; for freshness, report how many records were eligible and how many lacked exact times. If there are no eligible records, report *not measurable*, not a pass.[^odcs]

| Requirement | How a consumer or steward would check it | Proposed target or decision |
|---|---|---|
| Schema and coordinates | Parse the GeoJSON; check declared geometry type, coordinate order against the source reference, and longitude/latitude bounds in degrees. | Zero invalid features. Passing is not a positional accuracy estimate. |
| Provenance completeness | Join each feature to the same delivery's manifest; check for a resolvable source and version/snapshot, and a method or run for derived features. Count unmatched features. | Zero features without lineage; flag the delivery for correction otherwise. |
| Time coverage | Count features with a parseable capture/valid time or interval divided by all features (%). Preserve source precision; distinguish unknown time from publication time. | Minimum coverage to be agreed with consumers. Report unknowns separately. |
| Freshness | For observations with an exact valid timestamp, subtract it from publication time in UTC and report the maximum age in hours. Report interval-only observations separately; flag negative ages as inconsistent. | Maximum age for the intended post-fire use to be agreed with insurers; no live-feed SLA. |
| Position assessment | For the documented GNSS method, require a score in `[0, 1]`: `ok` at or above `0.5`, `suspected_spoofing` below it. For unmatched UAV features, require `trust_rate: null` and `trust_status: "unverified"`; do not score non-UAV layers. | Zero inconsistent score/status pairs. A missing comparison is not zero trust.[^reliability] |
| Perimeter uncertainty | If reporting positional error, compare the boundary with an independent, time-matched reference of the same extent definition. Record the reference, comparison method, and distance statistic in metres. Without a comparable reference, report accuracy as not assessed. | Method and maximum acceptable error to be agreed with consumers. A GNSS score or difference between EFFIS and dNBR area is not a substitute. |

Keep the **commitment** (for example, no orphaned perimeter features), **measurement** (unmatched count for this release), and **test result** (pass/fail against that rule) as separate entries in a delivery report. A passing join proves traceability, not the truth of the upstream observation. An independent accuracy claim would need separate reference evidence, a method, and a reviewer. No such claim or certification is made here.

## Sources

[^product]: [MVP context](../product/mvp.md) for intended users and prototype boundaries.
[^pinhao]: [Pinhão demo](../data/pinhao-demo.md) for area estimates and the limits of proximity evidence.
[^reliability]: [Reliability model](../domain/reliability.md) for method-specific GNSS scores and unmatched records.
[^odps]: [ODPS](odps.md) for product scope, responsibilities, and ports.
[^odcs]: [ODCS](odcs.md) for interface semantics, quality rules, and service levels.

Related concepts: [ontology](../ontology.md#data-product-concepts), [insurer value](insurer-value.md), [processing pipeline](../architecture/pipeline.md).
