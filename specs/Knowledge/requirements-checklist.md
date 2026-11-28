# FireFrame Knowledge Base Acceptance Checklist

**What was checked:** the [current-state specification](current-state.md) against the working tree based on commit `a929e01`, when the `hackathon/` section had not yet been committed.
A mark of `[x]` means the snapshot met the criterion. It does not assign the OKF `verified` trust tier to any document.

| Requirement | How to repeat the check | Snapshot result |
|---|---|---|
| [x] REQ-001 | Open the [index](../../.knowledge/index.md), visit each section, and compare its contents with the file list produced by the command below. For a directory link, open its `index.md`. | Version `0.2`; all 5 sections and all 14 concepts were found. Each concept is within two links of the root. |
| [x] REQ-002 | Set aside the `index.md` files and `log.md`. Parse the YAML at the start of each concept and compare its fields with REQ-002. | 14 concept metadata blocks: 1 `stable`, 13 `draft`. Of the 6 indexes, only the root has frontmatter; the log has none. |
| [x] REQ-003 | Resolve each `sources` entry and match each footnote label to an entry in the same document. For example, in the [ontology](../../.knowledge/ontology.md), `/domain/reliability.md` resolves to the [reliability model](../../.knowledge/domain/reliability.md) relative to the bundle root, not the Git repository root. Check external URLs with a request such as `curl -s -o /dev/null -L -w '%{http_code}\n' https://www.cassini.eu/hackathons/ukraine`. | All 57 entries resolved: 27 point to local files and 30 to external sources (12 distinct URLs, all HTTP 200 on 2026-11-28). The 18 external entries with `last_modified` cover TAIKAI tabs with update dates, the rules PDF, and the list of Horizon Europe associated countries. Every footnote has a matching source. The guide has no `sources` list. |
| [x] REQ-004 | Compare the relationships in the [ontology](../../.knowledge/ontology.md) with the values in the [reliability model](../../.knowledge/domain/reliability.md). | A score below `0.5` means `suspected_spoofing`. If there is no matching record, `trust_rate` is `null` and the status is `unverified`. Both statuses refer to the position. |
| [x] REQ-005 | Compare the [MVP context](../../.knowledge/product/mvp.md) with the [processing pipeline](../../.knowledge/architecture/pipeline.md), then compare the two descriptions in the [data catalogue](../../.knowledge/data/index.md). | Live data fusion is not presented as an implemented service. The Pinhão area estimates come from different sources (dNBR core: 20.96 ha; EFFIS: 23 ha). FLAME 3 is described as validation data. |
| [x] REQ-006 | Follow the link from the [guide](../../.knowledge/README.md) to the [log](../../.knowledge/log.md). Separately, check the concept frontmatter for a `verified` key. | Two entries dated `2026-11-28` record the bundle's creation and the addition of the Hackathon section. None of the 14 concepts has a `verified` key. |
| [x] REQ-007 | Read the concepts in the [Hackathon section](../../.knowledge/hackathon/index.md) and check each part of REQ-007 against their tables and subsections. | [Challenges](../../.knowledge/hackathon/challenges.md): 3, each with the wording from the central page and TAIKAI. [Evaluation](../../.knowledge/hackathon/evaluation.md): 3 criteria worth 0–5 points each at 33% each; maximum 15; ties are broken by criterion 1, then criterion 2. [Rules](../../.knowledge/hackathon/rules.md): eligibility, 4 groups of exclusions, and 9 submission items. [Overview](../../.knowledge/hackathon/edition.md): 10 timeline entries in UTC and Kyiv time. [Ukraine](../../.knowledge/hackathon/ukraine.md): prizes of EUR 750/500/250 plus USF credits, METALAB, WINWIN, and 14 mentors. [Resources](../../.knowledge/hackathon/resources.md): 7 central and 6 selected local recordings. [Recommendations](../../.knowledge/hackathon/recommendations.md): separate “Organiser guidance” and “FireFrame actions” sections and a nine-row submission checklist. |
| [x] REQ-008 | Check `stale_after` in the frontmatter of the seven Hackathon concepts and locate the “Known discrepancies” sections. | All 7 have `stale_after: 2026-12-02T19:00:00Z`. The [overview](../../.knowledge/hackathon/edition.md) records the deadline time zone and the scope of the rules PDF. The [rules](../../.knowledge/hackathon/rules.md) record the date used for the minimum age of 18 and the scope of the PDF. |

## Planned: ODCS and ODPS in the knowledge base

**Status:** Planned work, not part of the verified snapshot above.
**Basis:** [Data Contracts in Practice](https://learn.datacontract.com/en/) distinguishes the Open Data Contract Standard (ODCS), which describes a dataset's interface, from the Open Data Product Standard (ODPS), which describes the product that offers those interfaces through output ports. A data contract makes agreements about schema, semantics, quality, responsibilities, and service levels explicit, machine-readable, and testable.

### Scope of the planned change

1. Extend the [ontology](../../.knowledge/ontology.md) with definitions of **Data Contract (ODCS)** and **Data Product (ODPS)** and the relationships between them. A product has a purpose, an owner, and a lifecycle. Its ports declare inputs and outputs. An output port offers data under one or more versioned contracts. Link consumers and their requirements to the relevant port and contract.
2. Add a `data-products/` section to `.knowledge/` with an `index.md` and concepts covering ODCS, ODPS, and their application to FireFrame. Explain how the standards differ, their key terms, versioning and compatibility rules, and how contracts relate to products. Summarise rather than reproduce the standards.
3. Describe the proposed FireFrame data product for insurers and other consumers as a concept, not a deployed service. Identify its possible scope, intended consumers, ownership and support responsibilities, and ports for wildfire data and evidence of its provenance.
4. Define testable quality and trust requirements: field schema and semantics, time and spatial references, completeness, freshness, source provenance and version, validation methods, uncertainty, and known limitations. Give the unit and threshold for each metric where applicable; flag any threshold that consumers still need to agree on.
5. Distinguish a contractual commitment from a measured value, a passing test, and independent verification. Using ODCS and ODPS does not by itself establish that a source is trustworthy or an observation is accurate. GNSS `reliability` assesses a specific signal using a specific method.
6. Before documenting the details, check the current standard versions, official schemas, and rules against Bitol's sources. Record the date of the check and cite the sources using OKF conventions. Do not present the tutorial's online store examples as a FireFrame contract.

### Acceptance criteria for the planned change

- [ ] The ontology defines ODCS and ODPS, distinguishes an interface contract from a product description, and explains how ports relate to contracts consistently across both concepts.
- [ ] The root index links to `data-products/`; its concepts have the required OKF metadata, sources, and links, and the log records the change.
- [ ] An example for an insurer defines the scope of the product and its data, their provenance, time and spatial references, quality checks, and explicit limitations.
- [ ] Each quality requirement can be tested or measured. Thresholds awaiting agreement are marked as such, not presented as achieved.
- [ ] The documents do not claim contractual guarantees, certification, independent verification, or a production-ready service for insurers without supporting evidence.
- [ ] Links, anchors, footnotes, and `sources` entries have been checked. Document statuses do not overstate the level of verification.

To reproduce the working tree file list, including uncommitted additions, run this command from the repository root:

```sh
git ls-files --cached --others --exclude-standard -- .knowledge/
```

Once the changes are committed, pin the snapshot by using `git ls-tree -r --name-only <commit> -- .knowledge/` instead and recording the commit in the [current-state specification](current-state.md).
