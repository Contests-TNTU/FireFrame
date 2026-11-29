---
type: Data Standard
title: Open Data Contract Standard (ODCS)
description: How to describe a dataset interface and distinguish a quality commitment from evidence that a delivery met it.
tags: [odcs, data-contract, data-quality]
status: draft
sources:
  - id: tutorial
    resource: https://learn.datacontract.com/en/
    title: Data Contracts in Practice
  - id: odcs-release
    resource: https://github.com/bitol-io/open-data-contract-standard/releases/tag/v3.2.0
    title: Bitol ODCS v3.2.0 release
  - id: odcs-schema
    resource: https://raw.githubusercontent.com/bitol-io/open-data-contract-standard/v3.2.0/schema/odcs-json-schema-v3.2.0.json
    title: Bitol ODCS v3.2.0 JSON Schema
---

# What the consumer can check

A **data contract** describes a dataset interface in terms a producer and its consumers can agree on and test. For a fire perimeter, the geometry type alone is not enough: a consumer also needs to know which observation it represents, when it was valid, and what a missing trust score means. ODCS describes that interface; [ODPS](odps.md) describes the product that offers it.[^tutorial]

**Version checked on 2026-11-28:** Bitol's latest published ODCS release was **v3.2.0**. Its schema requires `apiVersion`, `kind` (`DataContract`), `id`, and `version`. `apiVersion` selects the standard; `version` identifies the producer's contract revision. `schema` describes objects and properties, `quality` rules can apply to an object or property, and `slaProperties` describes service levels such as freshness. `team` and `support` identify who handles questions and changes.[^odcs-release][^odcs-schema]

## Compatibility and evidence

For FireFrame, assess compatibility from the consumer's perspective. Changing an area field from hectares to square metres breaks its meaning even if its numeric type is unchanged. Propose a new contract and port version, document the conversion, test consumers against it, and agree on migration before retiring the old version. Adding an optional field is compatible only with consumers that can ignore it. This is a proposed release policy, not a version-number rule imposed by ODCS.

Validating a contract against the Bitol schema checks the **document**. Testing a particular delivery against its rules checks the **data**. Record the delivery ID, contract version, measured value, and test outcome together. Neither result independently verifies where the fire was or what damage it caused. The [wildfire evidence example](wildfire-evidence.md#proposed-release-checks) shows the difference.

## Sources

[^tutorial]: [Data Contracts in Practice: the two standards](https://learn.datacontract.com/en/).
[^odcs-release]: [Bitol release record](https://github.com/bitol-io/open-data-contract-standard/releases/tag/v3.2.0).
[^odcs-schema]: [Tagged JSON Schema](https://raw.githubusercontent.com/bitol-io/open-data-contract-standard/v3.2.0/schema/odcs-json-schema-v3.2.0.json) for field names and required properties.

Related concepts: [ontology](../ontology.md#data-product-concepts), [reliability model](../domain/reliability.md).
