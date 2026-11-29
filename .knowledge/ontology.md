---
type: Ontology
title: FireFrame Ontology
description: Defines the core entities and relationships used to describe FireFrame's wildfire information and its trust signals.
tags: [ontology, domain-model, wildfire]
status: draft
sources:
  - id: product-context
    resource: /product/mvp.md
    title: MVP Product Context
  - id: reliability-model
    resource: /domain/reliability.md
    title: Reliability and Trust Model
  - id: processing-pipeline
    resource: /architecture/pipeline.md
    title: Processing Pipeline
  - id: data-contract
    resource: /data-products/odcs.md
    title: Open Data Contract Standard
  - id: data-product
    resource: /data-products/odps.md
    title: Open Data Product Standard
  - id: hackathon-edition
    resource: /hackathon/edition.md
    title: 12th CASSINI Hackathon - EU Space for Peace and Resilience
  - id: hackathon-evaluation
    resource: /hackathon/evaluation.md
    title: CASSINI Hackathon Evaluation Criteria
  - id: hackathon-rules
    resource: /hackathon/rules.md
    title: CASSINI Hackathon Participation and Submission Rules
---

# Purpose

This lightweight ontology gives the MVP and its knowledge documents a
shared vocabulary. It describes concepts visible in the repository and
the product idea; it is not a formal interchange schema.

# Core concepts

| Concept | Meaning |
|---|---|
| **Wildfire Event** | A real-world fire incident with a geographic extent and a time context. |
| **Observation** | A source-produced report about an event, such as a satellite perimeter, an aerial image, or a weather measurement. |
| **Data Source** | The sensor, dataset, service, or platform that produced an observation. |
| **Sensor Platform** | A platform that acquires observations, such as a satellite or UAV/drone. |
| **Geospatial Layer** | A collection of spatial features and properties representing one kind of observation or analysis. |
| **Fire Perimeter** | A polygon or set of polygons representing an observed or derived fire extent. |
| **Reliability Assessment** | A score and status describing the reliability of a particular signal or observation under a stated method. |
| **GNSS Position** | A platform location reported by satellite navigation and potentially subject to error or spoofing. |
| **Reference Imagery** | Georeferenced imagery used to compare a reported platform location with visual/geospatial evidence. |
| **Risk Asset** | Infrastructure or other mapped asset whose exposure is evaluated relative to a fire perimeter. |
| **Processing Run** | A particular execution of image segmentation, georeferencing, or reliability analysis that produces derived output. |

# Relationships

- A **Wildfire Event** is described by one or more **Observations**.
- An **Observation** is produced by a **Data Source**; where applicable, the source is hosted by a **Sensor Platform**.
- An **Observation** may be represented as a **Geospatial Layer** containing a **Fire Perimeter**.
- A **Reliability Assessment** applies to a specific observation or position and is meaningful only together with its method and evidence.
- A **GNSS Position** may be checked against **Reference Imagery** or observed camera motion to produce a **Reliability Assessment**.
- A **Processing Run** transforms source observations into derived layers or assessments.
- A **Risk Asset** can be associated with an event or perimeter by spatial proximity; proximity is not itself proof of damage.

## Modeling rules

1. Keep measured/source-reported values distinct from derived values and simulated test values.
2. Record source, capture/valid time, and spatial reference when the data provides them; never invent missing metadata.
3. Keep reliability scoped to the checked signal. A GNSS reliability score is not a confidence score for fire segmentation or perimeter accuracy.
4. Distinguish `unverified` (insufficient comparison evidence) from a low reliability score.
5. Treat satellite, UAV, weather, terrain, and infrastructure layers as different evidence types, not interchangeable ground truth.
6. Preserve uncertainty and provenance when multiple observations are combined; do not imply a fused operational product exists until implemented.

# Data product concepts

| Concept | Meaning in FireFrame |
|---|---|
| **Data Product** | An offering with a purpose, owner, consumers, and lifecycle. The **Open Data Product Standard (ODPS)** describes the product and its ports.[^data-product] |
| **Input Port / Output Port** | An input identifies a dependency the product consumes. An output identifies an interface a consumer can use, such as a delivery of fire perimeters or their provenance manifest. |
| **Data Contract** | A versioned agreement about a dataset interface: its schema, field meanings, quality rules, and service levels. The **Open Data Contract Standard (ODCS)** describes this agreement.[^data-contract] |
| **Data Consumer** | A party relying on a particular port and contract version, such as an insurer that needs to trace a perimeter to its source. |
| **Quality Rule / Test Result** | A rule states a checkable condition. A result records whether a named delivery met it, based on a measurement. Neither is an independent accuracy assessment. |

In the [proposed wildfire evidence product](data-products/wildfire-evidence.md), each output port version would reference one contract by ID. The product owner and its consumers would agree on changes to that interface. A delivered **Geospatial Layer** carries **Observations** from identifiable **Data Sources**; it may include a **Reliability Assessment** of a GNSS position. A passing contract test does not extend that assessment to the whole layer.

[^data-contract]: [ODCS concept and tagged schema](data-products/odcs.md).
[^data-product]: [ODPS concept and port definitions](data-products/odps.md).

# Contest concepts

These terms describe the hackathon in which FireFrame takes part, not
wildfire information.

| Concept | Meaning |
|---|---|
| **Hackathon Edition** | One numbered CASSINI Hackathon with its theme, challenges, locations, and timeline. |
| **Challenge** | A problem area defined by an edition; every submission links to at least one. |
| **Local Hackathon** | Stage 1 of an edition at one location; it selects one winning team. |
| **European Finals (Demo Day)** | Stage 2, where local winners pitch online for the overall prizes. |
| **Team** | 3-8 eligible participants with one coordinator. |
| **Submission** | A team's project page with the required package items, marked completed by the deadline. |
| **Award Criterion** | One of three equally weighted scoring dimensions, each worth 0-5 points. |

## Contest relationships

- A **Hackathon Edition** defines **Challenges** and **Award Criteria**, runs one **Local Hackathon** per location, and ends with the **European Finals**.
- A **Team** makes exactly one **Submission** at one **Local Hackathon**; the **Submission** links to at least one **Challenge**.
- Every **Submission** is scored against each **Award Criterion** at both stages.
- The winning **Submission** of each **Local Hackathon** goes to the **European Finals**.

## Contest modeling rules

1. Keep organiser requirements, cited to organiser sources, apart from the team's interpretation of them.
2. Give edition-specific facts a `stale_after` time, and record disagreements between organiser sources instead of choosing one silently.

# Links

See the [reliability model](domain/reliability.md), [processing pipeline](architecture/pipeline.md), and [MVP context](product/mvp.md). Contest terms are detailed in the [hackathon section](hackathon/index.md), especially the [edition overview](hackathon/edition.md), [evaluation criteria](hackathon/evaluation.md), and [rules](hackathon/rules.md).

