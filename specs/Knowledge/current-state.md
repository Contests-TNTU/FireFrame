# FireFrame Knowledge Base: Current-State Specification

**Snapshot:** 2026-11-28, working tree based on commit `a929e01`. At the time of the snapshot, the `hackathon/` section and the related changes to the guide, ontology, log, and MVP context had not yet been committed. **Scope:** the [`.knowledge/` bundle](../../.knowledge/).
This document describes what a reader or agent can find in the bundle at that point in time.
[SPEC.md](SPEC.md) defines OKF v0.2; the [acceptance checklist](requirements-checklist.md) explains how to check the files against that format and this specification.

## Scope and contents

The snapshot covers all 21 files in the bundle: 6 indexes, 1 log, and 14 concept documents.
The linked code, images, GeoJSON files, and hackathon organisers' pages are sources, not part of the bundle. The guide reserves `references/` for future material; the directory does not exist in this snapshot.

| Entry point | What readers will find |
|---|---|
| [Root index](../../.knowledge/index.md) | The [guide](../../.knowledge/README.md) explains how to maintain the bundle. The [ontology](../../.knowledge/ontology.md) defines wildfire and contest terms and their relationships. The [log](../../.knowledge/log.md), linked from the guide, records the bundle's creation and expansion. |
| [Product](../../.knowledge/product/index.md) | The [MVP context](../../.knowledge/product/mvp.md) identifies FireFrame's intended users, what the prototype demonstrates, and what remains a proposal for the CASSINI Hackathon. |
| [Domain](../../.knowledge/domain/index.md) | The [reliability model](../../.knowledge/domain/reliability.md) explains what each method checks: matching a photo to a reference orthophoto, or comparing GNSS displacement with camera motion in video. |
| [Architecture](../../.knowledge/architecture/index.md) | The [processing pipeline](../../.knowledge/architecture/pipeline.md) explains how masks become georeferenced polygons, how a GNSS assessment is attached to a GeoJSON feature, and where the prepared layers fit. |
| [Data](../../.knowledge/data/index.md) | [Torre do Pinhão](../../.knowledge/data/pinhao-demo.md) describes the main demo in Portugal. The [validation data](../../.knowledge/data/validation-data.md) document explains how the experiments use BurnedAreaUAV and FLAME 3 and what those experiments can establish. |
| [Hackathon](../../.knowledge/hackathon/index.md) | Conditions for the 12th CASSINI Hackathon and its Ukrainian stage: the [overview and timeline](../../.knowledge/hackathon/edition.md), [three challenges](../../.knowledge/hackathon/challenges.md), [evaluation criteria](../../.knowledge/hackathon/evaluation.md), [rules and submission package](../../.knowledge/hackathon/rules.md), [Ukrainian stage](../../.knowledge/hackathon/ukraine.md), and [learning resources](../../.knowledge/hackathon/resources.md). The [recommendations](../../.knowledge/hackathon/recommendations.md) distinguish organiser guidance from the team's interpretation. |

## User scenarios

| Priority and reader | Starting point → action → expected outcome |
|---|---|
| P1 — Hackathon participant preparing a demo | Opens the root index → follows the link to the MVP context → can identify polygon extraction from aerial imagery as a prototype capability without presenting real-time data fusion as an implemented service. |
| P1 — Hackathon participant preparing a submission | Opens the Hackathon section → reads the evaluation criteria, rules, and recommendations → can identify the three criteria worth 0–5 points each (15 total), the tie-break order (relevance, then innovativeness), the nine submission items, and the deadline of 2026-11-29 at 14:00 UTC (16:00 Kyiv time). Can explain why the team aims to submit by 15:00 Kyiv time. |
| P2 — Analyst interpreting `trust_rate: null` | Finds a perimeter with no matching trust record → consults the reliability model → reads `unverified` as a position that could not be checked, not as zero trust, proof of spoofing, or a measure of segmentation quality. |
| P3 — Editor checking data provenance | Notices different area estimates in the Portuguese demo → reads the layer descriptions and follows the `satellite-readme` footnote to the source with the same ID → can distinguish the EFFIS perimeter from the area derived using a dNBR threshold. |

## Snapshot requirements

| ID | What the reader must be able to find in this snapshot |
|---|---|
| REQ-001 | The root index links to five section indexes. All 14 concepts are reachable either directly from the root or through those indexes. The root index declares `okf_version: "0.2"`. |
| REQ-002 | Each concept has YAML frontmatter with a nonempty `type`, plus `title`, `description`, `tags`, and `status`. The guide is `stable`; the other 13 concepts are `draft`. Section indexes and the log have no frontmatter. |
| REQ-003 | In the ontology and section concepts, each `sources` entry points either to repository material or to an official hackathon organiser page or document at an absolute URL. A leading `/` in `sources[].resource` denotes the bundle root; relative paths resolve from the document. External entries include `last_modified` when the source publishes a modification date. Each footnote used to attribute a claim has a matching `sources[].id`. The guide links to the standard in the text instead. |
| REQ-004 | The ontology distinguishes an event, an observation, a source, a geospatial layer, and a reliability assessment. The GNSS score assesses a position, not whether a fire occurred. A missing assessment is distinct from a low numeric score. |
| REQ-005 | The product and architecture documents distinguish existing prototypes and prepared data from the product vision. The data catalogue distinguishes the main demo from validation experiments and does not present different perimeters as a single ground-truth fire boundary. |
| REQ-006 | The guide links to a dated change log that records the bundle's creation and the addition of the Hackathon section. Document status, claim provenance, and independent verification are distinct: none of the concepts in this snapshot has a `verified` field, including the `stable` guide. |
| REQ-007 | The Hackathon section covers the three challenges and their expected outcomes according to both organiser sources; the three evaluation criteria, their scores, weights, maximum total and tie-break order; eligibility, exclusions and the nine submission items; the timeline in UTC and Kyiv time; local prizes, organisers and mentors for the Ukrainian stage; and learning resources. The recommendations distinguish organiser guidance from the team's interpretation and map the submission items to existing repository artifacts. |
| REQ-008 | All seven Hackathon concepts have `stale_after: 2026-12-02T19:00:00Z`, the end of the contest. They record rather than silently resolve discrepancies between organiser sources: the submission deadline's time zone, the scope of the rules PDF for earlier editions, and the date by which participants must be 18. |

## Acceptance criteria

- **Navigation:** Each of the 14 concepts is reachable within two links from the root index via the indexes.
- **Provenance:** Of the 57 `sources` entries, 27 point to existing local files and 30 refer to external sources (12 distinct URLs). All 12 URLs returned HTTP 200 on 2026-11-28. A reachable source is not independent verification of its contents.
- **Interpretation:** Readers can complete all four scenarios using the bundle alone, without running a model, downloading external data, or visiting the organisers' websites.
- **Freshness:** After `stale_after`, the Hackathon concepts must be reviewed again or marked as archived.

The file counts, statuses, and indexes describe this FireFrame snapshot; they are not universal OKF requirements. This specification does not assess model quality, plan new features, or provide an official interpretation of the contest rules.
