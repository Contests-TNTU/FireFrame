---
type: Knowledge Base Guide
title: FireFrame Knowledge Base Guide
description: Navigation and authoring guidance for the FireFrame OKF knowledge bundle.
tags: [knowledge-base, okf]
status: stable
---

# FireFrame Knowledge Base

This directory is the project's knowledge bundle, organized as an
[Open Knowledge Format (OKF) v0.2](../specs/Knowledge/SPEC.md) corpus.
Start with the [bundle index](index.md); the [ontology](ontology.md)
defines the project vocabulary and relationships.

## Structure

- `product/` — MVP intent, scope, and product context.
- `domain/` — wildfire observation and reliability concepts.
- `architecture/` — implemented processing flows and boundaries.
- `data/` — curated demo and validation datasets.
- `data-products/` — ODCS and ODPS concepts, a proposed wildfire evidence delivery, and the insurer value and pilot hypotheses.
- `hackathon/` — conditions of the current CASSINI Hackathon edition:
  challenges, evaluation criteria, rules, the Ukraine stage, and
  submission recommendations.
- `references/` — reserved for copied, versioned external materials or
  run instructions when they are needed by the bundle.

Each directory has an `index.md` for progressive disclosure. Concept files
use YAML frontmatter with a required `type`, cite project sources in
`sources`, and link to related concepts using bundle-root paths.

## Maintenance

Use repository sources for FireFrame behavior and official organiser
sources for contest conditions. For data standards, cite the tagged
publisher schema and record when its version was checked. For insurance
market figures and third-party deployments, cite the original dated
publication and state its geography, period, metric, and units. Separate
standard requirements from proposed FireFrame policies, reported market
facts from business assumptions, and implemented behavior from the product
vision. Mark uncertain or evolving concepts `draft`, and
update the root [change log](log.md) when the bundle changes materially.
Give edition-specific contest facts a `stale_after` timestamp, record
discrepancies between organiser sources instead of resolving them
silently, and keep organiser requirements apart from team interpretation.
Do not duplicate large datasets or credentials in this bundle; describe
and link to their repository locations instead.