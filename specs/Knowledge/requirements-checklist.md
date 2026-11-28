# FireFrame Knowledge Base Acceptance Checklist

**What was checked:** the [current-state specification](current-state.md) against the working tree based on commit `f92fae0`, including the data products section.
A mark of `[x]` means the snapshot met the criterion. It does not assign the OKF `verified` trust tier to any document.

| Requirement | How to repeat the check | Snapshot result |
|---|---|---|
| [x] REQ-001 | Open the [index](../../.knowledge/index.md), visit each section, and compare its contents with the file list produced by the command below. For a directory link, open its `index.md`. | Version `0.2`; all 6 sections and all 17 concepts were found. Each concept is within two links of the root. |
| [x] REQ-002 | Set aside the `index.md` files and `log.md`. Parse the YAML at the start of each concept and compare its fields with REQ-002. | 17 concept metadata blocks: 1 `stable`, 16 `draft`. Of the 7 indexes, only the root has frontmatter; the log has none. |
| [x] REQ-003 | Resolve each `sources` entry and match each footnote label to an entry in the same document. For example, in the [ontology](../../.knowledge/ontology.md), `/domain/reliability.md` resolves to the [reliability model](../../.knowledge/domain/reliability.md) relative to the bundle root, not the Git repository root. Check external URLs with a request such as `curl -s -o /dev/null -L -w '%{http_code}\n' https://www.cassini.eu/hackathons/ukraine`. | All 70 entries resolved: 34 point to local files and 36 to external sources (18 distinct URLs, all HTTP 200 on 2026-11-28). The 18 external entries with `last_modified` cover TAIKAI tabs with update dates, the rules PDF, and the list of Horizon Europe associated countries. Every footnote has a matching source. The guide has no `sources` list. |
| [x] REQ-004 | Compare the relationships in the [ontology](../../.knowledge/ontology.md) with the values in the [reliability model](../../.knowledge/domain/reliability.md). | A score below `0.5` means `suspected_spoofing`. If there is no matching record, `trust_rate` is `null` and the status is `unverified`. Both statuses refer to the position. |
| [x] REQ-005 | Compare the [MVP context](../../.knowledge/product/mvp.md) with the [processing pipeline](../../.knowledge/architecture/pipeline.md), then compare the two descriptions in the [data catalogue](../../.knowledge/data/index.md). | Live data fusion is not presented as an implemented service. The Pinhão area estimates come from different sources (dNBR core: 20.96 ha; EFFIS: 23 ha). FLAME 3 is described as validation data. |
| [x] REQ-006 | Follow the link from the [guide](../../.knowledge/README.md) to the [log](../../.knowledge/log.md). Separately, check the concept frontmatter for a `verified` key. | Three entries dated `2026-11-28` record creation and the addition of the Hackathon and Data products sections. None of the 17 concepts has a `verified` key. |
| [x] REQ-007 | Read the concepts in the [Hackathon section](../../.knowledge/hackathon/index.md) and check each part of REQ-007 against their tables and subsections. | [Challenges](../../.knowledge/hackathon/challenges.md): 3, each with the wording from the central page and TAIKAI. [Evaluation](../../.knowledge/hackathon/evaluation.md): 3 criteria worth 0–5 points each at 33% each; maximum 15; ties are broken by criterion 1, then criterion 2. [Rules](../../.knowledge/hackathon/rules.md): eligibility, 4 groups of exclusions, and 9 submission items. [Overview](../../.knowledge/hackathon/edition.md): 10 timeline entries in UTC and Kyiv time. [Ukraine](../../.knowledge/hackathon/ukraine.md): prizes of EUR 750/500/250 plus USF credits, METALAB, WINWIN, and 14 mentors. [Resources](../../.knowledge/hackathon/resources.md): 7 central and 6 selected local recordings. [Recommendations](../../.knowledge/hackathon/recommendations.md): separate “Organiser guidance” and “FireFrame actions” sections and a nine-row submission checklist. |
| [x] REQ-008 | Check `stale_after` in the frontmatter of the seven Hackathon concepts and locate the “Known discrepancies” sections. | All 7 have `stale_after: 2026-12-02T19:00:00Z`. The [overview](../../.knowledge/hackathon/edition.md) records the deadline time zone and the scope of the rules PDF. The [rules](../../.knowledge/hackathon/rules.md) record the date used for the minimum age of 18 and the scope of the PDF. |
| [x] REQ-009 | Compare the ontology and the two standards concepts with the tagged Bitol schemas. | ODCS v3.2.0 and ODPS v1.1.0 checked on 2026-11-28. The proposed port policy distinguishes FireFrame's contract reference requirement from ODPS's optional `contractId`. |
| [x] REQ-010 | Follow the insurer scenario and inspect each proposed release check. | The example traces two Pinhão observations, separates delivery from provenance, and identifies which thresholds need consumer agreement. |

## Completed: ODCS and ODPS in the knowledge base

These checks accept the **documentation**, not a data delivery or an insurer-facing service.

- [x] The [ontology](../../.knowledge/ontology.md#data-product-concepts) distinguishes contracts, products, consumers, and ports. The [ODCS](../../.knowledge/data-products/odcs.md) and [ODPS](../../.knowledge/data-products/odps.md) concepts cite the tutorial or tagged Bitol sources and explain version and compatibility choices.
- [x] The root index links to [Data products](../../.knowledge/data-products/index.md); its three concepts declare OKF metadata and sources, and the [log](../../.knowledge/log.md) records the addition.
- [x] The [insurer example](../../.knowledge/data-products/wildfire-evidence.md) identifies consumers, proposed responsibilities and ports, provenance, time and spatial references, and the limits of post-fire evidence.
- [x] The [release checks](../../.knowledge/data-products/wildfire-evidence.md#proposed-release-checks) specify what to measure for a single delivery, including missing timestamps and unmatched records. Time coverage, freshness, and acceptable perimeter error still require consumer agreement.
- [x] The example distinguishes a proposed commitment, a measurement, a passing test, and independent verification. It makes no claim of certification, a production SLA, or proof of asset damage.
- [x] Internal links, anchors, footnotes, and source references resolve. The new concepts are `draft`, with no claim of independent verification.

To reproduce the working tree file list, including uncommitted additions, run this command from the repository root:

```sh
git ls-files --cached --others --exclude-standard -- .knowledge/
```

Once the changes are committed, pin the snapshot by using `git ls-tree -r --name-only <commit> -- .knowledge/` instead and recording the commit in the [current-state specification](current-state.md).

## Planned: insurer value for perennial crops

The [English implementation plan](insurer-value/plan.md) uses the [business brief](../../data/business/README.md) to extend the [insurer evidence topic](../../.knowledge/data-products/wildfire-evidence.md). These are **future documentation checks**, not results from an insurer pilot or part of the accepted snapshot above.

- [ ] REQ-011 — Explain how an agricultural insurer could prioritise exposure reviews, policyholder outreach, and post-fire inspections. Name a decision owner and a measurable comparison for each; distinguish proposed monitoring from the current prototype.
- [ ] REQ-012 — Attribute market figures and third-party deployments to dated sources. Distinguish Spain as a candidate commercial market, Ukraine as a candidate pilot, and Portugal as the demo; imply no FireFrame customer relationship.
- [ ] REQ-013 — Reproduce the brief's illustrative EUR 30,000 annual subscription and the insurer's break-even condition. Keep insured exposure, vendor revenue, and unproven savings separate. Verify navigation, citations, and the refreshed snapshot before accepting the topic.
