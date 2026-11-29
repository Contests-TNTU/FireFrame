# FireFrame — MVP presentation

[Google Slides](https://docs.google.com/presentation/d/1OT_7nQadxnHjYuc9WD8F9Vv1F1Ocz0atBdA558AacbA/edit?usp=sharing) · [MVP video](https://youtu.be/Xpbw38R3nT4) · [Project README](../README.md)

English speaker copy for the 29 November 2026 pitch. Slides 1–9 follow the online presentation; slides 10–11 are hidden in the live deck and available for questions. Speaker notes are in Markdown source comments. The [README](../README.md) supplies the reproducible demo, prototype limits and pilot invitation.

## Slide 1 — FireFrame

**Not just where the fire is, but how much you can trust it.**

12th CASSINI Hackathon · Ivano-Frankivsk, Ukraine · 29 November 2026

Challenge #2: *Space-enabled crisis response and civil resilience*

<!-- Speaker notes:
A drone can film a real fire and still put it in the wrong place. We help a responder or claims reviewer see when the position behind a fire contour deserves a second look.
-->

---

## Slide 2 — The scale of EU wildfires

| Period | Area burnt in the EU-27 | Comparison |
|---|---:|---|
| Full year 2025 | 1.08 million ha | Nearly twice the 2006–2024 annual average |
| 2026 through 4 November | About 0.7 million ha | About 1.8 times the 2006–2025 average **to the same date** |

Source: JRC/EFFIS figures for fires of at least 30 ha, as cited on slide 2 of the online deck (2025 advance report, published 31 March 2026; situation update through 4 November 2026).

<!-- Speaker notes:
Those are EU figures. The map in the online presentation also covers areas outside the EU; its 2.24 million hectares in 2025 is not the EU-27 total. The question for responders is what they can learn about a particular fire, not just how much has burnt across Europe.
-->

---

## Slide 3 — A hotspot is not a fire edge

- **Satellite alert:** EFFIS reports hotspots roughly 2–3 hours after image acquisition. Detection pixels are 375 m for VIIRS and 1 km for MODIS: useful for finding a fire, not for tracing its edge.
- **Drone observation:** a camera can resolve the edge, but the contour inherits the drone's reported GNSS position. A wrong position moves a real observation on the map.

<!-- Speaker notes:
The delay is measured from satellite acquisition, not from ignition. Slide 3 cites EFFIS active-fire documentation and a regional example of GNSS interference: Lithuania's regulator reported 3 spoofing antennas in Kaliningrad in early 2025 and 36 in May 2026 (Reuters, 26 May 2026). That illustrates the concern; it is not evidence that the Portuguese demo flight was spoofed.
-->

---

## Slide 4 — How FireFrame checks a drone position

1. A YOLO segmentation model identifies fire pixels. Camera pose places the mask on the ground as a GeoJSON polygon.
2. A separate check compares a photo with a georeferenced orthophoto, or compares reported movement with camera movement between video frames.
3. Matched drone features can receive a `trust_rate` from 0 to 1. No comparison means `null` / `unverified`, not zero.

**The score is about the drone's position. It is not confidence in the fire mask, the EFFIS perimeter or the entire event.**

<!-- Speaker notes:
In the documented 15-minute video test, the first affected sample flagged a simulated 50 m position jump; none of the 300 preceding samples was flagged. There was no per-frame GNSS telemetry, so the baseline assumed a hovering drone. This tells us how the check behaved in that simulation, not how often it detects interference in the field.
-->

[Processing pipeline](../.knowledge/architecture/pipeline.md) · [Experiment and limitations](../backend/src/trust_rate/README.md)

---

## Slide 5 — Demo: one prescribed burn, three views

**Torre do Pinhão, Portugal · 1 March 2019.** [Watch the MVP](https://youtu.be/Xpbw38R3nT4) or [follow the replay in the repository](../README.md#explore-the-demo).

| When | Show | What it tells us |
|---|---|---|
| Before | [Fire Weather Index](../data/satellite/pinhao_fire_risk_7d.geojson) | Fire danger reconstructed from historical ERA5 weather, not a forecast issued before this burn. |
| During | [Drone fire history](../data/drone/fire_history.geojson) | Filter on `"frame_index" = 0`, then inspect a later frame. These contours come from [BurnedAreaUAV v1.1](https://doi.org/10.5281/zenodo.7944963); the stored file does not include GNSS scores. |
| After | [EFFIS perimeter](../data/satellite/pinhao_effis_burnt_area.geojson) and [Sentinel-2 comparison](../data/satellite/sentinel2_pinhao_ndvi_dnbr_comparison.png) | EFFIS maps **23 ha** of burnt area. The Sentinel-2 moderate-or-higher burn-severity core covers **20.96 ha**. These measure different things; neither establishes insured loss. |

<!-- Speaker notes:
Start with the weather before the burn, then move through the drone frames to see the changing edge. The online walkthrough illustrates a 500 m uncertainty zone; do not present that buffer as measured error for the EFFIS perimeter. Finish on the two post-fire layers: the reviewer can trace each to its source rather than averaging them into a single answer.
-->

---

## Slide 6 — Market and competition

- The online deck cites roughly **€2.5 billion in annual EU wildfire damage** (European Commission) and an insured share of **about 25% of EU natural-catastrophe losses** (EIOPA, September 2026). The second figure covers all natural catastrophes, not wildfires alone.
- The deck compares OroraTech (satellite fire detection), Satellites on Fire (alerts) and ICEYE (radar-based damage data). Allianz Spain's use of Satellites on Fire is an [example of insurers using fire data](../.knowledge/data-products/insurer-value.md), not a FireFrame customer.
- **What we can demonstrate:** a reviewer can check a drone's reported position against its imagery and inspect the contour alongside dated Copernicus evidence.

<!-- Speaker notes:
The comparison is about the decision each product supports, not an exhaustive audit of competitors. Our evidence today is the drone-position check. A reliability score for every source is a product goal, not a feature we can claim in this demo.
-->

---

## Slide 7 — Business model and the free pilot

**Our first customer would be an agricultural insurer covering fire damage to perennial crops.** Start with nut orchards, then other fruit orchards, vineyards and olive groves. A fire may cost a grower this year's harvest, the trees themselves or both; those are not necessarily covered by the same policy.

- **Proposed revenue:** insurers pay for evidence to support risk and claims reviews. Interested landholders subscribe **per hectare, per season**. The route to market is a free pilot, then an insurer partnership, then subscriptions through that partner.
- **Partner wanted:** a claims team that can select comparable historical fire claims, confirm what each policy covered and authorise use of the parcel boundaries.
- **Pilot test:** compare the usual workflow with the same workflow supported by FireFrame. Measure **median hours from first notice of loss to the first recorded decision on the next step** (site visit or request for evidence). Also compare handling cost per file, keeping escalations and missing-evidence cases in the results.

<!-- Speaker notes:
We are not asking an insurer to automate payouts. We are asking its claims lead to test whether a dated fire perimeter helps reviewers decide what to do next. We do not assume there will be savings. The adjuster still determines damage and applies the policy.
-->

[Pilot invitation and comparison method](../README.md#seeking-an-agricultural-insurance-pilot-partner)

---

## Slide 8 — Team

| Member | Role |
|---|---|
| Illia Dehodiuk | Product Lead |
| Maksym Farenyk | Business Developer |
| Roman Gashynskyi | AI / Computer Vision Engineer |
| Ihor Marchenko | Computer Vision & GNSS Spoofing Specialist |
| Vitaly Brevus | Team Coordinator & Business Consultant |
| Vladyslav Cherkashyn | Data Analyst |
| Dmytro Sokolov | Data Researcher |

<!-- Speaker notes:
The technical work has two distinct jobs: locating fire pixels and testing where those pixels belong on a map. Our data, product and business roles connect that evidence to a decision an insurer can test.
-->

---

## Slide 9 — Thank you: replay a claim with us

**If your team insures orchards or vineyards against fire, let's compare an initial claims review with and without FireFrame.**

**Coordinator:** Vitaly BREVUS · Rework-Space · Ternopil, Ukraine

[+38 067 324 6141](tel:+380673246141) · [sales@rework-space.com](mailto:sales@rework-space.com) · [www.rework-space.com](https://www.rework-space.com/)

[FireFrame repository](https://github.com/Contests-TNTU/FireFrame) · [MVP video](https://youtu.be/Xpbw38R3nT4)

<!-- Speaker notes:
Our next step is a free historical replay with an agricultural insurer. Please put your claims lead in touch with Vitaly if you would like to take part.
-->

---

## Slide 10 — Backup: evidence before, during and after a fire

| Decision | Relevant evidence |
|---|---|
| Before: where should a landholder pay attention? | EFFIS publishes fire-danger forecasts. The historical Portugal replay uses ERA5-derived fire danger instead. |
| During: where is the observed edge? | EFFIS active-fire hotspots give regional context. Drone polygons show the camera's view, with a GNSS check where comparison is possible. |
| After: which reported losses warrant inspection? | The dated EFFIS burnt-area perimeter and Sentinel-2 severity layer support review; neither establishes parcel damage or eligibility for payment. |

<!-- Speaker notes:
This is the product direction across the fire cycle. The repository has prepared layers and processing scripts, not a live ingestion or alerting service. Keep the date, source and meaning of each observation visible.
-->

---

## Slide 11 — Backup: earlier work on DroneSight

**DroneSight**, an earlier project, placed third in Ukraine at CASSINI 2024. The online deck credits [Rework-Space](https://rework-space.com/) and [Ternopil Ivan Puluj National Technical University](https://tntu.edu.ua/) for supporting DroneSight.

Related publication: V. Brevus, H. Brevus, R. Gashynskyi, A. Kashosi and R. Yuzefovych, “AI-driven multimodal data fusion for hazardous object detection in maritime and coastal environments,” *CEUR Workshop Proceedings*, 2025, pp. 277–283.

<!-- Speaker notes:
This is background on earlier multisensor work. The placement and publication belong to DroneSight; the FireFrame result presented today is the wildfire prototype and its documented GNSS experiment.
-->

---

## Pitch review and recommendations (rehearsal only)

**First change to make:** show the same drone frame twice. The fire pixels stay the same; the reported location changes. That comparison explains both the innovation and why someone reviewing a fire map should care.

| Priority · slides | What the jury may miss | Recommended change |
|---|---|---|
| 1 · 1, 4–5 | “Trust” sounds like a verdict on the whole map. The strongest result is in the speaker notes, while the downloadable contours have no scores attached. | Prepare two labelled outputs from the [documented GNSS experiment](../backend/src/trust_rate/README.md): baseline and simulated 50 m jump, using the same affected frame. Put the position status beside each contour. Caption the pair **“Simulated displacement; unchanged fire mask.”** Explain that the flag calls for a second location check, not rejection of the image. |
| 2 · 2–3, 5 | The EU totals establish scale, but not which decision the prototype improves or why Copernicus matters. The example is a prescribed burn, not an insurance claim. | Keep one scale figure. Introduce the reviewer's question before the replay: *“Is the drone contour reliable enough to prioritise this parcel for inspection?”* Show what EFFIS contributes (event extent), what Sentinel-2 adds (vegetation change) and what only the drone check tests (position). Label the parcel decision as an illustrative use, not a result from Portugal. |
| 3 · 4–5 | A successful jump test can sound like field accuracy. A reviewer also needs to know how often there is no usable comparison. | Put the limitation next to the result: the 50 m jump was simulated on an assumed hover. Contrast it with the separate FLAME 3 photo test: only **34 of 60** during-fire photos matched the reference. Show `unverified` as a legitimate outcome. |
| 4 · 6–7, 9 | EU losses and a competitor's insurer deployment show a problem, not demand for FireFrame. Two proposed revenue channels can obscure who should act first. | Lead with one buyer and one ask: an agricultural insurer's claims lead willing to replay comparable perennial-crop fire claims. Keep the landholder subscription as a later channel. Agree up front what reduction in median review time would justify a paid trial, without hiding escalations or added handling cost. |
| 5 · 8, 11 | A list of roles and a prior award does not show who delivered this prototype. | Have each presenter point to their contribution: a generated contour, a position-check result, a Copernicus layer or the pilot comparison. Keep the DroneSight award in backup. Have the source and licence of the segmentation weights ready before offering a fully reproducible rerun. |

These changes target the jury's [relevance, innovation and team criteria](../.knowledge/hackathon/evaluation.md) without adding slides to the live pitch.

## Likely jury questions and short answers

**1. What does FireFrame add if we already have EFFIS or a satellite alert service?**

An alert helps find an event. It does not tell a reviewer whether a particular drone contour was plotted where the camera actually saw it. We check the drone position and keep the result alongside the dated satellite evidence. That can complement an alert service; we are not claiming competitors lack this capability.

**2. Which European space data do you actually use? Does Galileo verify the position?**

In the Portugal replay, EFFIS supplies the burnt-area perimeter, Sentinel-2 imagery shows vegetation change, and ERA5 weather supports the historical fire-danger reconstruction. None supplies the drone's trust label. The demonstrated checks use a reference orthophoto or motion between video frames, not Galileo authentication or EGNOS. See the [layer catalogue](../data/satellite/README.md).

**3. If the score is 0.8, is the contour 80% accurate? What if smoke hides the ground?**

No. The score describes agreement between the reported drone position or movement and the imagery; it is not a calibrated probability. If the check cannot establish a match, it reports `null` / `unverified`. The reviewer should seek another observation rather than treating missing evidence as proof of spoofing. See the [score interpretation](../.knowledge/domain/reliability.md).

**4. Did you detect a real spoofing incident? How quickly did the prototype respond?**

No real attack is claimed. In the 15-minute video replay, a simulated 50 m jump was flagged at the first affected one-second sample; none of the 300 preceding samples was flagged. The video lacks per-frame GNSS telemetry. A next test would use independently referenced flight tracks and report missed detections, false alarms and unmatched frames separately.

**5. Why does one layer say 23 ha and another 20.96 ha? Which figure should an insurer use?**

EFFIS maps 23 ha of burnt extent; 20.96 ha is the Sentinel-2 **moderate-or-higher severity core**. The second figure answers a narrower question, so the difference is not a perimeter accuracy test. Neither figure tells us which trees died or what the policy covers. An adjuster can use both to plan an inspection.

**6. Can we run it live on our own drone today?**

You can inspect the [prepared replay](../README.md#explore-the-demo) now. Regenerating polygons requires footage, camera metadata and compatible model weights; position checks also need suitable reference imagery or comparable video motion. The MVP consists of scripts and prepared layers, not a deployed live alert service. The proposed first trial is a historical replay.

**7. Who would pay, and have you secured that customer?**

We are seeking an agricultural insurer that covers fire damage to perennial crops, starting with nut orchards. The claims lead would test whether the evidence helps decide when to send an adjuster. We are proposing a free pilot, not announcing a signed partner, validated price or proven savings.

**8. How would we know the pilot helped rather than just adding another map?**

Compare similar historical claims under the insurer's usual process and with FireFrame. Measure median hours from first notice of loss to the first recorded next step, such as a site visit or a request for evidence. Also compare cost per file and report escalated or incomplete cases. Agree the success threshold with the insurer before reviewing the results. See the [pilot measures](../.knowledge/data-products/insurer-value.md).

**9. What is FireFrame's work, and what did you reuse?**

Our prototype turns fire masks into georeferenced contours and links those contours to a separate position check. BurnedAreaUAV supplies source imagery; Copernicus supplies context layers; the segmentation workflow takes a supplied YOLO model. DroneSight is earlier work, not a FireFrame award. The [pipeline](../.knowledge/architecture/pipeline.md) shows those boundaries; we should not claim to have trained the weights during the hackathon without documenting their origin.
