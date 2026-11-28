# Plan: the value of wildfire evidence to agricultural insurers

**Status:** Implemented, 2026-11-28. The documentation and acceptance updates are complete; no product launch or insurer pilot is claimed. Acceptance is tracked in the [knowledge checklist](../requirements-checklist.md#completed-documentation-changes).

**Destination:** Implemented at [`.knowledge/data-products/insurer-value.md`](../../../.knowledge/data-products/insurer-value.md), alongside [Wildfire Evidence for Insurers](../../../.knowledge/data-products/wildfire-evidence.md). The topic answers *which insurer decision might change, and what would make the service worth buying?* Port definitions, provenance rules, and technical release checks remain in the existing topic.

## What the topic should explain

The [business brief](../../../data/business/README.md) proposes starting with nut orchards, then testing the case for other fruit trees, olive groves, and vineyards. A fire can destroy both this season's crop and trees that took years to become productive. That gives the insurer two different exposures to investigate. Whether either is insured depends on the policy; a mapped perimeter proves neither tree mortality nor a covered loss.

| Insurer decision | Proposed value | How a pilot could test it |
|---|---|---|
| Before a fire: which concentrations of insured orchards deserve a prevention review? | An underwriter could compare authorised parcel boundaries and sums insured with historical fire evidence to prioritise site visits. This indicates exposure, not a calibrated probability or premium. | On the same portfolio, compare analyst hours needed to produce an exposure shortlist with and without the evidence. Report parcels that could not be matched. |
| During a fire: which policyholders should the prevention team contact first? | A dated observation near an insured parcel could prompt a human to confirm the location and prioritise outreach. Live detection and notifications are proposed capabilities, not part of the current post-fire delivery. | In a replay, compare observation-to-reviewed-contact time and the share of flagged parcels later found outside the affected area. Faster contact alone does not establish avoided loss. |
| After a fire: which claims need an adjuster on site first? | A reviewer could use the perimeter and its provenance manifest to prepare a visit and identify conflicting or missing evidence, rather than reconstructing each source from scratch. The adjuster still determines damage and applies the policy. | Compare median hours from first notice of loss to initial triage, and handling cost per comparable file, with the insurer's usual workflow. Keep escalations and missing-evidence cases in the comparison. |

### Market evidence to carry forward

Treat the brief as a research lead. For each number retained in the topic, cite the original publisher, geography, reporting period, unit, and what was counted. Use **FireFrame** for the repository product; the brief uses **AntuFrame** for the proposed business.

- **Spain: proposed commercial entry.** [ENESA's 2025 report](https://www.mapa.gob.es/dam/mapa/contenido/enesa/columna-derecha/documentos_2026/abril/def_memoria_enesa_2025_09042026.pdf), annex table 8, line 310 (*Frutos secos*, PDF p. 25), records **129,403.54 insured hectares** and **EUR 419,865,209.17 in insured capital**. These support the brief's rounded figures of 129,404 ha and EUR 419.87 million. Insured capital is not premiums, wildfire payouts, or an addressable software budget. The EU-wide **EUR 6 billion** estimate in the brief concerns agricultural insurance in 2024 including subsidies, not FireFrame revenue.
- **Ukraine: proposed pilot; Portugal: technical demo.** The brief identifies [INGO's perennial-planting insurance](https://ingo.ua/services/agro-riziki/strahuvannya-bagatorichnih-nasadzhen) as a reason to interview an insurer about pre-visit triage, not as evidence of a partnership. Verify tree-death versus harvest coverage and permissible data collection for a pilot. Do not infer orchard coverage from Ukraine's premium subsidy or treat the [Pinhão demo](../../../.knowledge/data/pinhao-demo.md) as an insured orchard or customer deployment.
- **Evidence of demand, not of FireFrame performance.** [Allianz Spain's September 2026 account](https://prensa.allianz.es/news/allianz-supera-los-1-2-millones-de-avisos-preventivos-a-clientes-ante-los-incendios-forestales-de-este-verano-d6155-6fae7.html) distinguishes **728 platform notifications** from **over 1.2 million preventive customer communications** in its work with Satellites on Fire. This shows an insurer used satellite observations to prioritise outreach; it does not quantify prevented damage, unique customers, or demand for FireFrame specifically.

### What would justify the subscription?

Use the **illustrative** portfolio in section 6 of the brief. At 10,000 ha and EUR 10,000 insured per hectare, exposure is **EUR 100 million**. At the assumed EUR 3/ha/year, the **annual subscription is EUR 30,000**. That is the insurer's direct-fee break-even: documented handling savings plus *attributable* avoided insured losses would need to reach EUR 30,000/year before integration and operating costs. It is not a quoted price or a forecast. The brief's 20-client illustration yields EUR 600,000 in **vendor** annual recurring revenue, not insurer savings.

For a pilot, agree a comparison cohort and record processing time, cost per file, site visits, and any implementation costs. Measure operational savings separately from avoided losses; without a credible comparison for the latter, report them as **not established**. Ask prospective buyers about wildfire's share of perennial-crop claims, willingness to pay, competing tariffs and local adoption, and whether their policies cover the trees themselves. Do not infer answers from premium volume.

## Implementation steps

- [x] T001 [Plan:1.1] **Check the evidence.** Use [the business brief](../../../data/business/README.md), especially sections 2–4 and 6–9, to trace each retained external claim to a primary source. Record its period and scope; label a figure as brief-reported or omit it if the original does not support it. Separate reported facts, team recommendations, and model assumptions.
- [x] T002 [Plan:2.1] **Write the business topic.** After T001, create `.knowledge/data-products/insurer-value.md` in English with `status: draft`, the decision table, the geographic roles, and the limits above. Cite `../../data/business/README.md` in its OKF `sources` and attach footnotes to primary-source claims. Link to the [existing insurer delivery](../../../.knowledge/data-products/wildfire-evidence.md) rather than redefining ODCS or ODPS.
- [x] T003 [Plan:2.2] **Make the buying decision testable.** In the same topic, show the exposure and break-even calculations, distinguish buyer savings from vendor revenue, and specify a baseline, unit, and decision owner for each pilot measure. Keep crop damage, coverage, payout, price, and ROI unconfirmed unless independently evidenced.
- [x] T004 [Plan:3.1] **Publish after review.** Link the topic from the [Data products index](../../../.knowledge/data-products/index.md), [MVP context](../../../.knowledge/product/mvp.md), and existing insurer delivery. Update the [bundle guide](../../../.knowledge/README.md) and REQ-003 to allow dated market sources, and record the addition in the [log](../../../.knowledge/log.md). Recount the bundle, check links and footnotes, then update the [snapshot](../current-state.md) and [acceptance checklist](../requirements-checklist.md). Do not change runtime code or mark a pilot as delivered.

## Requirement mapping and implementation evidence

| Requirement | Plan items | Evidence |
|---|---|---|
| REQ-011 — Insurer decisions and capability boundaries | 2.1, 2.2 | [Decision table and capability boundary](../../../.knowledge/data-products/insurer-value.md#insurance-decisions-this-evidence-could-support); the MVP and delivery concepts distinguish proposals from current functionality. |
| REQ-012 — Market evidence and its limits | 1.1, 2.1 | [Market context](../../../.knowledge/data-products/insurer-value.md#market-context-and-entry-assumptions) cites the local ENESA report, Allianz's dated account, and the INGO page as an unverified lead. |
| REQ-013 — Economics and publication | 2.2, 3.1 | [Illustrative economics](../../../.knowledge/data-products/insurer-value.md#subscription-economics-an-illustrative-buyer-test), root-to-topic index path, and the acceptance records in the [checklist](../requirements-checklist.md). |
