---
type: Product Concept
title: Wildfire Intelligence Value for Agricultural Insurers
description: Proposed insurer decisions, evidence-led market context, and a testable business case for wildfire intelligence for perennial crops.
tags: [insurance, agriculture, wildfire, business-value, perennial-crops]
status: draft
sources:
  - id: business-brief
    resource: ../../data/business/README.md
    title: AntuFrame business and market analysis
  - id: enesa-2025
    resource: ../../data/business/media/def_memoria_enesa_2025_09042026.pdf
    title: Local copy of ENESA 2025 agricultural insurance report, Annex Table 8
  - id: ingo-perennial-insurance
    resource: https://ingo.ua/services/agro-riziki/strahuvannya-bagatorichnih-nasadzhen
    title: INGO perennial planting insurance page cited by the business brief
  - id: allianz-wildfire
    resource: https://prensa.allianz.es/news/allianz-supera-los-1-2-millones-de-avisos-preventivos-a-clientes-ante-los-incendios-forestales-de-este-verano-d6155-6fae7.html
    title: Allianz Spain account of 2026 wildfire prevention communications
---

# Insurance decisions this evidence could support

The proposed buyer is an agricultural insurer that needs to prioritize risk reviews, communicate with exposed policyholders, and prepare post-fire claim triage. The initial commercial hypothesis is protection of **perennial agricultural assets**: nut orchards first, then other fruit trees, vineyards, and olive groves. A fire can threaten both a current harvest and trees that took years to become productive. Whether those losses are covered depends on each policy; a mapped fire perimeter does not establish tree mortality, damage, or eligibility for a claim.[^business-brief]

| Decision window | Proposed insurer value | Pilot measure |
|---|---|---|
| Before a fire | Combine authorised parcel boundaries and portfolio data with historical fire evidence to prioritize exposure reviews and prevention visits. This is a review shortlist, not a calibrated risk probability or premium recommendation. | Underwriting lead compares analyst hours needed to prepare the same portfolio shortlist with and without the evidence; report parcel-match coverage separately. |
| During a fire | A dated observation near an insured parcel could prompt a human reviewer to verify the location and prioritize outreach. FireFrame does not currently document a live detection, monitoring, or customer-notification service. | Prevention lead replays historical events and measures elapsed time from observation to reviewed contact, plus how many contacted parcels are later judged outside the affected area. The replay does not prove that damage was prevented. |
| After a fire | A claims reviewer can use source-labelled perimeters and a provenance manifest to prepare a field visit and identify conflicting or missing evidence before assigning an adjuster. The adjuster still determines damage and applies the policy. | Claims operations lead compares median hours from first notice of loss to initial triage and handling cost per comparable file against the insurer's usual workflow. Include escalations and missing-evidence cases. |

These are proposed workflows, not existing FireFrame integrations. The [wildfire evidence delivery concept](wildfire-evidence.md) defines the logical ports, source traceability, time and spatial fields, and candidate per-delivery checks. Its checks establish whether a delivery meets stated rules; they do not prove that an upstream observation is true or that an insured asset was damaged.

## Market context and entry assumptions

**Spain is a candidate commercial market, not a proven FireFrame market.** ENESA's 2025 report, Annex Table 8, line 310 (*Frutos secos*, PDF page 25), records **129,403.54 insured hectares** and **EUR 419,865,209.17 in insured capital** for Spanish nut crops. The first figure is insured area and the second is insured capital. Neither is wildfire-specific exposure, premium revenue, addressable software spend, or proof of willingness to buy.[^enesa-2025]

The business brief proposes **Ukraine as a potential pilot market** and names INGO as a possible insurer to investigate because it lists insurance for perennial plantings. This is a lead for customer discovery, not evidence of a partnership or agreed pilot. Before shaping a trial, the team must verify directly which policies cover tree death versus harvest loss, how fire claims are assessed, what parcel and policy data can lawfully be shared, and whether the insurer will sponsor a comparison. The cited insurer page could not be independently retrieved for this snapshot, so no coverage or service-time detail from it is asserted here.[^business-brief][^ingo-perennial-insurance]

**Portugal is the technical demonstration context**, not an insured orchard portfolio or customer deployment. The Pinhão dataset contains an EFFIS perimeter and a distinct dNBR-derived burn-severity layer. Their area or geometry must not be presented as a policy loss, verified orchard damage, or a customer result.[^business-brief]

An insurer's deployment elsewhere shows that the workflow category is commercially plausible, not that FireFrame has equivalent performance or demand. Allianz Spain reported that its collaboration with Satellites on Fire generated **728 platform notifications** from June 2026 and that Allianz sent **more than 1.2 million preventive customer communications** during summer 2026. It separately reported 126 activations of response plans. These are different operational counts; the communication volume is not the number of unique customers, prevented losses, or a FireFrame outcome.[^allianz-wildfire]

## Subscription economics: an illustrative buyer test

The business brief's model assumes **10,000 hectares** monitored at **EUR 3 per hectare per year**, for a subscription fee of **EUR 30,000 per year**. At the additional assumed insured value of **EUR 10,000 per hectare**, the portfolio represents **EUR 100 million of insured exposure**. These are scenario inputs, not an offered price, market quote, or forecast.[^business-brief]

The insurer's direct-fee break-even condition is:

```text
documented annual handling-cost savings
+ attributable annual reduction in insured losses
>= EUR 30,000 subscription fee
```

This threshold excludes onboarding, integration, internal review, and other operating costs; include them in a full business case. Until a credible comparison supports the loss-reduction term, report it as **not established** and test operational savings separately. The brief's 20-customer calculation gives **EUR 600,000 in vendor annual recurring revenue** at the same assumed price and portfolio size. Vendor revenue is not the buyer's savings.[^business-brief]

For a pilot, agree a baseline portfolio or comparison period and name the decision owner before testing. Record analyst hours per exposure review, parcel-match coverage, time to human-reviewed outreach, time to initial claim triage, site visits, and cost per comparable file. Document exclusions and policy types. Prospective-customer interviews must still establish wildfire's share of perennial-crop claims, willingness to pay, competitor pricing, local adoption, and coverage for the trees themselves.[^business-brief]

## Sources

[^business-brief]: Sections 1–9 of `data/business/README.md` present the beachhead segment, market-entry hypotheses, competitor example, product priorities, and explicitly illustrative price and portfolio model. The brief's AntuFrame proposal is not evidence that these capabilities or customer relationships exist for FireFrame.
[^enesa-2025]: [ENESA 2025 report](https://www.mapa.gob.es/dam/mapa/contenido/enesa/columna-derecha/documentos_2026/abril/def_memoria_enesa_2025_09042026.pdf), Annex Table 8, line 310, *Frutos secos*, PDF page 25.
[^ingo-perennial-insurance]: [INGO perennial planting insurance](https://ingo.ua/services/agro-riziki/strahuvannya-bagatorichnih-nasadzhen), identified by the business brief as a customer-discovery lead. Verify policy details with the insurer before relying on them.
[^allianz-wildfire]: [Allianz Spain, 10 September 2026](https://prensa.allianz.es/news/allianz-supera-los-1-2-millones-de-avisos-preventivos-a-clientes-ante-los-incendios-forestales-de-este-verano-d6155-6fae7.html), reporting its 2026 work with Satellites on Fire.

Related concepts: [wildfire evidence delivery](wildfire-evidence.md), [MVP context](../product/mvp.md), [Pinhão demo data](../data/pinhao-demo.md).
