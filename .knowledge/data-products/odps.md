---
type: Data Standard
title: Open Data Product Standard (ODPS)
description: How to describe a product's purpose, ownership, consumers, and versioned interfaces.
tags: [odps, data-product, ports]
status: draft
sources:
  - id: odps-release
    resource: https://github.com/bitol-io/open-data-product-standard/releases/tag/v1.1.0
    title: Bitol ODPS v1.1.0 release
  - id: odps-schema
    resource: https://raw.githubusercontent.com/bitol-io/open-data-product-standard/v1.1.0/schema/odps-json-schema-v1.1.0.json
    title: Bitol ODPS v1.1.0 JSON Schema
  - id: ports
    resource: https://github.com/bitol-io/open-data-product-standard/blob/v1.1.0/docs/product-information.md
    title: Bitol ODPS v1.1.0 product information and port definitions
---

# Finding the right interface

A **data product** is an offering with a purpose, an accountable team, and a lifecycle. Its description helps a consumer decide whether it is fit for a particular use, find the right output, and know whom to contact when it changes. The [data contract](odcs.md) describes the selected output's interface, not the whole product.

**Version checked on 2026-11-28:** Bitol's latest published ODPS release was **v1.1.0**. The JSON Schema requires `apiVersion`, `kind` (`DataProduct`), and `id` at the top level. Product `version` is distinct from `apiVersion`. Fields such as `description`, `status`, `team`, and `support` describe the offering rather than the records it delivers.[^odps-release][^odps-schema]

| Port | Meaning | Example in the proposed FireFrame product |
|---|---|---|
| Input port | A dependency the product consumes. | A source-labelled fire perimeter and its observation metadata. |
| Output port | An interface the product offers to consumers. | A claims reviewer reads the perimeter delivery and follows its evidence reference to the provenance manifest. |

In the v1.1.0 schema, each input or output port entry requires a `name`; `version` and the singular `contractId` are optional. Bitol documents a separate output entry for each port version, identified by name and version. Do not put an array of output contracts in `contractId`; `inputContracts` on an output describes **upstream dependencies** instead.[^ports][^odps-schema]

For FireFrame, the proposed publication policy is stricter: identify the contract and its version for every offered output. One stable product can then serve consumers migrating between two versions of the same interface. Consumers should select a documented port version rather than assume the newest definition is compatible. This is a design choice, not a claim that the ports are running.

## Sources

[^odps-release]: [Bitol release record](https://github.com/bitol-io/open-data-product-standard/releases/tag/v1.1.0).
[^odps-schema]: [Tagged JSON Schema](https://raw.githubusercontent.com/bitol-io/open-data-product-standard/v1.1.0/schema/odps-json-schema-v1.1.0.json) for product and port properties.
[^ports]: [Bitol product information](https://github.com/bitol-io/open-data-product-standard/blob/v1.1.0/docs/product-information.md) for port versioning and dependencies.

Related concepts: [ontology](../ontology.md#data-product-concepts), [wildfire evidence example](wildfire-evidence.md).
