# FireFrame — MVP Presentation v0.1.0 (Markdown working draft)

**Source:** [MVP_Presentation_0.1.0.pdf](MVP_Presentation_0.1.0.pdf), 10 slides.
**Purpose:** an editable text version of the deck for further research and improvement.
**Status:** draft. Figures, competitor comparisons, and capability statements below are reproduced as they appear in the deck. They have not been independently verified, and proposed functionality is not evidence of a current FireFrame capability.

Each slide lists the deck content first, followed by research notes for the next revision.

---

## Slide 1 — Title

> 12th CASSINI Hackathon
>
> # FireFrame
>
> **Not just where the fire is, but how much you can trust it.**
>
> Challenge #2: Space-enabled crisis response and civil resilience

**Research notes**

- Confirm that the challenge wording matches the official challenge text.

---

## Slide 2 — The problem: Fires in the EU are breaking records

> **2025 — 1.08 M ha** burnt in the EU. A record, nearly double the 2006–2024 average.
>
> **2026, to 4 Nov — 704,000 ha.** About 1.8 times the 20-year average for the same date.
>
> Map: Copernicus EMS, Europe, Middle East and North Africa (2.24 M ha, 23,180 fires). Numbers on the right: EU only.
>
> Sources: JRC, Copernicus

**Research notes**

- Verify each figure against the cited dataset (EFFIS/JRC) and record the exact publication or extraction date.
- Keep the Europe–Middle East–North Africa map totals separate from the EU-only figures.
- Document the baseline used for each comparison ("2006–2024 average" vs "20-year average").

---

## Slide 3 — The problem: Fires are detected. Not always trusted.

> **Satellites · first alert** | **Aerial platforms · refine the edge**
>
> **2–3 h** — typical delay before a satellite detection arrives.
>
> **375 m+** — detection pixel, at best. Too coarse for the fire edge.
>
> **12×** more Russian GPS spoofing antennas in Kaliningrad since 2025 (3 → 36).
>
> *Knowing where is not enough. We need to know how much to trust it.*
>
> Sources: EFFIS / Copernicus EMS; Lithuanian regulator via Reuters, 2026

**Research notes**

- Define what "delay" measures (overpass to alert, acquisition to publication, etc.) and which satellite product it refers to.
- Confirm the sensor and product behind the 375 m pixel claim.
- Verify the antenna count and date range from a primary source.
- Explain how regional GNSS spoofing affects the reliability of a specific FireFrame observation, without implying it validates fire data.

---

## Slide 4 — The solution: From prediction to proof. Every layer scored.

> FireFrame is an end-to-end solution: one trusted data layer for the whole fire cycle.

| Before | During | After |
|---|---|---|
| **Predict** | **Respond** | **Prove** |
| Fire risk forecast, with its confidence | Fire position, double-validated and checked for spoofing | Verified burnt area for insurers and recovery |

**Research notes**

- These are product claims in the deck. Mark risk forecasting, live monitoring, spoofing checks, and "verified burnt area" as proposed until they are implemented and validated.
- A mapped burnt-area perimeter does not by itself establish insured-asset damage or claim eligibility. Define what "verified" means and who verifies it.
- Compare with the current MVP scope in the [knowledge base](../../.knowledge/product/mvp.md).

---

## Slide 5 — Under the hood: How FireFrame builds trust.

> **Satellite and aerial in one place.** Copernicus products are used as they are. Drone and aerostat images are processed by FireFrame.
>
> **Reliability score per layer.** Based on data age, position integrity, and model confidence.
>
> **Position check.** Flags suspected GNSS spoofing or camera shift and lowers that layer's score.

**Research notes**

- Define the score: inputs, formula, calibration, thresholds, and behaviour when an input is missing.
- Keep freshness, geolocation integrity, model confidence, and fire-boundary accuracy distinguishable; one must not silently stand in for another.
- Align terminology with the existing [reliability model](../../.knowledge/domain/reliability.md).

---

## Slide 6 — Market & competition: Others show the fire. We score the trust.

> **€2.5B** yearly wildfire damage in the EU.
>
> **Only ~25%** of natural-catastrophe losses in the EU are insured.

| Company | Satellite data | Aerial data | Fire risk forecast | Verified burnt area | Reliability score per layer |
|---|:-:|:-:|:-:|:-:|:-:|
| OroraTech (Germany) · satellite thermal detection | Yes | No | Yes | Yes | Partial |
| Hightek (Italy) · aircraft-mounted imaging and AI | Yes | Yes | No | No | No |
| ICEYE (Finland) · radar satellite damage data for insurers | Yes | No | No | Partial | No |
| **FireFrame** | **Yes** | **Yes** | **Yes** | **Yes** | **Yes** |

> Coverage from public vendor materials. Sources: European Commission; EIOPA, Sep 2026

**Research notes**

- Add claim-level links and dates for each vendor capability, using consistent feature definitions.
- Treat the FireFrame "Yes" entries as target positioning, not delivered capability.
- Verify the €2.5B and ~25% figures: geography, period, denominator, and definition.
- Consider adding competitors relevant to the insurer segment (for example, Satellites on Fire, which is already cited in the knowledge base's [insurer value concept](../../.knowledge/data-products/insurer-value.md)).

---

## Slide 7 — Demo: See it work.

> *[Placeholder: live demo or screen recording]*

**Research notes**

- Replace the placeholder with a reproducible demo of existing functionality.
- Clearly label mock data, prepared outputs, and proposed workflows.

---

## Slide 8 — Business model & next steps: Two ways we earn. Insurers bring the clients.

| Insurers — Partnership | Farms & forest owners — Subscription |
|---|---|
| Pay for data to price policies and settle claims | Pay per hectare, per season |
| Long contract at a lower price | Before: fire risk for their land |
| Introduce us to their farm and forest clients | During: where the fire is, checked for spoofing |

> **Next steps:** Free pilot → Insurer partner → Their clients subscribe

**Research notes**

- This is a go-to-market hypothesis, not a confirmed buyer, price, partnership, or service.
- Validate the payer, procurement path, willingness to pay, and value measures through insurer and landowner interviews.
- Reconcile pricing with the illustrative per-hectare model in the [business brief](../../data/business/README.md).
- Do not promise spoofing checks until their scope and measured performance are established.

---

## Slide 9 — Team: The people behind FireFrame.

| Name | Role |
|---|---|
| Illia Dehodiuk | Product/Team Lead · Map Visualization |
| Maksym Farenyk | Business Development · Presentation |
| Roman Gashynskyi | AI/ML Engineer |
| Ihor Marchenko | Earth Observation & Geospatial Engineer |
| Vitaly Brevus | Business Consultant |
| Vladyslav Cherkashyn | Data Researcher |
| Dmytro Sokolov | Data Researcher |

**Research notes**

- Confirm that names, roles, and consent for public presentation are current before reuse.

---

## Slide 10 — Closing

> **Thank you.**
>
> *[QR code: link to the demo or repository]*
>
> *[email] · [link to demo or repository]*

**Research notes**

- Fill in the QR destination and contact details only after the public demo or repository link is confirmed.

---

## Revision checklist

- [ ] Add claim-level links and publication dates for the fire-area, detection-delay, pixel-size, spoofing, wildfire-loss, and insured-loss statistics; record definitions and geographic scope.
- [ ] Validate the competitor table against dated vendor sources using consistent feature definitions; revise or remove unsupported entries.
- [ ] Mark every proposed FireFrame feature as such until implementation and validation evidence exist, especially risk forecasting, live alerts, layer scoring, spoofing checks, and "verified burnt area".
- [ ] Define measurable pilot outcomes and validate the insurer and landowner business model through customer discovery.
- [ ] Replace the demo, QR, and contact placeholders with checked public destinations; confirm team details before publication.
