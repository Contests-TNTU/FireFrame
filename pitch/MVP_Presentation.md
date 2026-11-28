# FireFrame — MVP Presentation (revised draft, based on v0.1.0)

| | |
|---|---|
| **Based on** | [MVP_Presentation_0.1.0.pdf](media/MVP_Presentation_0.1.0.pdf) and its [Markdown snapshot](media/MVP_Presentation_0.1.0.md) |
| **Grounded in** | [Evaluation criteria](../.knowledge/hackathon/evaluation.md), [pitch recommendations](../.knowledge/hackathon/recommendations.md), [challenges](../.knowledge/hackathon/challenges.md), [MVP scope](../.knowledge/product/mvp.md), [reliability model](../.knowledge/domain/reliability.md), [Pinhão demo data](../.knowledge/data/pinhao-demo.md), [validation data](../.knowledge/data/validation-data.md), [insurer value](../.knowledge/data-products/insurer-value.md), [wildfire evidence product](../.knowledge/data-products/wildfire-evidence.md), [trust-rate results](../backend/src/trust_rate/README.md) |
| **Format** | 15 text-only slides. Recommended speaker text is in HTML comments under each slide, hidden when the Markdown is rendered. The appendix is preparation material, not additional slides. |
| **Delivery** | Live, in English. Target: about 5 minutes; per-slide timing is in the notes. The official pitch length is not in the knowledge base, so this is an assumption (see [Appendix B](#b-timing)). |
| **Status** | Working draft. Replace every `[to confirm]` and check the claims in [Appendix C](#c-claims-to-verify-before-publishing) before the pitch. |

**Ground rule:** the slides show what the prototype does today. Everything else is labelled *next*, *proposed*, or *illustrative*.

**Score boundary:** the implemented score assesses the drone's reported GNSS position only. It is not a confidence score for a fire mask, perimeter, satellite layer, or entire event. Reliability assessment across all layers is a product goal, not an implemented capability.

---

## Slide 1 — Title

**FireFrame**

**Not just where the fire is, but how much you can trust it.**

- Challenge #2: Space-enabled crisis response and civil resilience
- Supporting link to Challenge #1: GNSS position integrity of aerial data
- 12th CASSINI Hackathon · EU Space for Peace and Resilience · Ukraine

<!--
Speaker notes (~15 s):
FireFrame addresses Challenge #2: crisis response and civil resilience. Our goal is to make wildfire evidence easier to trust. Today, we demonstrate drone-position checks alongside Copernicus context.
-->

---

## Slide 2 — Problem: one fire, several costly decisions

- **During a fire:** responders need to decide where to send crews and which communities or assets may be exposed.
- **After a fire:** insurers need to reconcile conflicting observations before preparing a field visit.
- **For perennial crops:** fire threatens both this year's harvest and trees that took years to become productive.

**A fire map is evidence for a decision, not proof of damage.**

<!--
Speaker notes (~20 s):
During a fire, responders decide where to send crews. Afterwards, an insurer must reconcile the evidence before sending an adjuster. In an orchard, fire threatens years of growth, not just one harvest. A perimeter helps focus the review, but does not establish damage.
-->

---

## Slide 3 — Problem: a precise-looking polygon can be in the wrong place

- **Different sources describe different things:** a satellite burnt-area perimeter, a burn-severity layer, and a drone fire mask are not interchangeable.
- **Drone georeferencing depends on position and camera parameters.** A false GNSS position can move a real observation to the wrong location.
- **No comparable imagery means no position check.** Missing evidence must remain visible.

**First question: can we support the drone's reported position?**

<!--
Speaker notes (~20 s):
Satellite burnt area, burn severity and a drone fire mask answer different questions. Even a detailed drone polygon can be misplaced if its GNSS position is wrong. We start with that specific problem: checking the reported position, and making a missing comparison explicit.
-->

---

## Slide 4 — Who decides, and what they need

| Who | Decision | What they need |
|---|---|---|
| Response teams, forestry services | Where to send crews; whom to evacuate | Current fire position, with stale or suspect layers flagged |
| Agricultural insurers | Which parcels to review, whom to warn, which claims to triage first | Timestamped, source-labelled evidence they can audit |
| Landholders: orchards, vineyards, olive groves | Protect trees and harvest; support a claim | A record of where and when the fire was |

**Nobody is waiting for another map. They are waiting for a decision they can defend.**

<!--
Speaker notes (~15 s):
A crew commander needs fresh observations. An insurer needs auditable evidence. An orchard owner needs a record. These are the needs we aim to test: not another map, but support for a defensible decision.
-->

---

## Slide 5 — Solution: FireFrame, a trust layer for wildfire data

- **Built:** aerial imagery → segmentation → georeferenced fire polygons.
- **Built:** a drone GNSS-position score from photo-to-orthophoto matching or video-motion comparison, attached to matched UAV features.
- **No matching check:** `trust_rate: null`, `trust_status: unverified` — neither trusted nor zero trust.
- **Prepared demo:** separate Copernicus, weather and terrain layers alongside UAV evidence; no reliability scores for those context layers.
- **Planned:** source/time/provenance reporting and reliability assessment across all layers, using separately validated methods.

<!--
Speaker notes (~20 s):
Today we turn aerial images into polygons and attach a drone-position score where a comparison exists. Without one, the feature is unverified. Copernicus layers provide separate context, not scored inputs. Assessing reliability across all layers is our roadmap, not something this prototype already does.
-->

---

## Slide 6 — EU space data: concrete inputs to the prepared demo

| Copernicus input | Current role |
|---|---|
| EFFIS burnt area | Source-labelled perimeter for side-by-side review, not ground truth for every observation |
| Sentinel-2 L2A | dNBR burn-severity analysis and fire-day imagery |
| Sentinel-2/3 passes (Copernicus Data Space Ecosystem, STAC) | Historical overpass metadata for the event window |
| ERA5 weather and Fire Weather Index (computed from ERA5) | Historical fire-danger and wind context, not a live forecast |
| Copernicus DEM | Terrain and slope context |

Plus non-space technology: drone imagery, YOLO fire segmentation, OpenStreetMap infrastructure.

**Today:** these layers provide context; the score checks drone GNSS only. **Next:** validate Sentinel-2 as a position-check reference.

<!--
Speaker notes (~20 s):
Copernicus gives the demo its context: EFFIS burnt area, Sentinel-2 burn severity and imagery, overpass metadata, ERA5 weather and terrain. None receives the drone GNSS score. Our photo tests use drone orthophotos; using Sentinel-2 as the position-check reference still needs validation.
-->

---

## Slide 7 — How it works: the drone-position check

1. **Generate polygons:** aerial frame → supplied YOLO-compatible model → fire mask → GeoJSON, using camera parameters.
2. **Compare position:** photo against a reference orthophoto, or GNSS displacement against video-derived motion.
3. **Score the GNSS–visual discrepancy *d* (metres):** *d* ≤ 5 → 1.0; otherwise exp(−(*d* − 5) / 20).
4. **Attach to UAV features:** `ok` at ≥ 0.5; `suspected_spoofing` below 0.5; `unverified` with a null score if no comparison can be linked.

**A method-specific GNSS score, not a probability of correct fire detection.** A discrepancy flag is not proof of an attack.

<!--
Speaker notes (~20 s):
The camera parameters place a segmentation mask on the ground. Separately, we compare reported position or movement with imagery. The score falls as disagreement grows. Below one half, we flag a discrepancy; without a comparison, it is unverified. This does not validate the mask or certify an attack.
-->

---

## Slide 8 — Evidence: reported results on simulated GNSS attacks

*Repository-reported experiments; all attacks simulated.*

- **Video, BurnedAreaUAV:** 902 samples over 15 min. Simulated stationary GNSS baseline: **0 false alarms**.
- **50 m jump:** flagged at the first affected 1 s sample. **1 m/s drift:** flagged after **22 s**.
- **Photos, FLAME 3:** **86/88 matched comparisons** flagged a simulated 25 m offset (RTK baseline).
- **Coverage:** only **34/60 during-fire photos** matched; the rest could not be checked.

**Limits:** not field validation. Small offsets, smoke and odometry drift limit checks. Photo reference: drone orthophoto; Sentinel-2 unvalidated.

<!--
Speaker notes (~25 s):
The repository reports a fifty-metre jump flagged at the first affected video sample, with no false alarms on the simulated stationary baseline. Photo tests flagged eighty-six of eighty-eight matched comparisons at twenty-five metres. But only thirty-four of sixty during-fire photos matched. Missing matches and simulated tracks limit these results; this is not field validation.
-->

---

## Slide 9 — Demo: Torre do Pinhão, Portugal, 1 March 2019

A prescribed burn with Copernicus context. **Prepared-data replay, not live monitoring or a deployed map service:**

1. **Context:** Sentinel-2 fire-day imagery, EFFIS perimeter and historical ERA5 weather.
2. **Aerial:** 902 video frames become 4,675 fire contours over time.
3. **GNSS labels:** baseline, 4,675 `ok`; simulated 50 m jump, 3,267 `suspected_spoofing`. Position assessments, not independent fire validations.
4. **Compare:** EFFIS burnt area **23 ha**; Sentinel-2 dNBR moderate-plus core **20.96 ha**. Different extent definitions: retain both, never average them.

**A position flag is not fire or damage verification.**

<!--
Speaker notes (~30 s):
Imagine replaying this prescribed burn in Portugal. Sentinel-2 captured smoke before the drone observations. The video produces almost five thousand contours. In the documented baseline, their GNSS labels are ok; after a simulated fifty-metre jump, over three thousand are flagged. That changes the position assessment, not the segmentation. EFFIS and dNBR give different extents, twenty-three and about twenty-one hectares. We keep both as distinct evidence, not a certified loss.

Preparation, not spoken: add a recording link only after recording and checking this replay. This slide is a text walkthrough until then; do not imply an available live map application.
-->

---

## Slide 10 — Market: insurers already use fire intelligence

**Category evidence:** Allianz Spain with Satellites on Fire reported **728 platform notifications** and **over 1.2 million preventive communications** in summer 2026.

| Player | Focus |
|---|---|
| Satellites on Fire | Satellite fire detection and notifications |
| Saturnalia | Earth observation for agricultural insurance |
| Smartway | Satellite data, AI and insurance automation |
| AXA Climate (SWIFTT) | NBR-based detection for parametric forest cover |
| **FireFrame** | **Today: drone GNSS-position checks. Proposed: provenance-led insurer evidence and reliability assessment across layers.** |

*Business-brief comparison, not an exhaustive feature audit. Counts are Allianz's, not FireFrame traction or proven loss reduction.*

<!--
Speaker notes (~20 s):
Allianz's work with Satellites on Fire shows insurers use this category. Others already serve agricultural insurance with Earth observation. Our proposed distinction is explicit drone-position checks with traceable evidence for review. We still need customer interviews and a competitive comparison; this is not proof of exclusive features or FireFrame demand.
-->

---

## Slide 11 — Business model: start with perennial-crop insurers

- **Target buyer:** perennial-crop insurers; nut orchards first.
- **Proposed revenue:** per-hectare annual subscription; insurer partnerships as a route to farm clients.
- **Illustrative scenario:** 10,000 ha × €3/ha/year = **€30k/year**. 20 such customers ≈ €600k vendor ARR, not a forecast.
- **Fee-only break-even:** documented savings + attributable loss reduction ≥ €30k/year. Integration costs extra; loss reduction unproven.
- **Markets:** Spain, **129,404 insured nut-crop ha**, **€419.9 M insured capital** (ENESA 2025); Ukraine, potential pilot; Portugal, technical demo.

*Illustrative price, not proven savings. Insured capital is not wildfire exposure or software spend. No FireFrame customers or partnerships claimed.*

<!--
Speaker notes (~25 s):
Our target buyer is a perennial-crop insurer. At an illustrative three euros per hectare, ten thousand hectares means thirty thousand euros a year. Savings must cover that fee plus integration costs; loss reduction is not established. Spain's insured nut-crop area offers a discovery starting point, not proof of our addressable market.
-->

---

## Slide 12 — Proposed delivery: evidence an insurer could audit

- **Open Data Product Standard (ODPS v1.1.0):** proposed ownership and two logical outputs:
  - `fire-perimeters`: GeoJSON, observation ID/time, evidence type, provenance link;
  - `evidence-manifest`: source/version, time, derivation method, limitations.
- **Open Data Contract Standard (ODCS v3.2.0):** proposed schema, provenance, time, freshness and UAV GNSS score/status checks.
- **Report failures and unmeasurable checks.** Agree service levels with consumers.

**Design only:** no deployed ports, automated checks or quality guarantees. Non-UAV layers would not receive the GNSS score. Traceability is not proof of damage; the adjuster decides.

<!--
Speaker notes (~20 s):
For a pilot, we propose a data product: fire perimeters plus a source and method manifest. ODPS describes the product; ODCS would define delivery checks. This is design work, not a deployed service. Traceability would help review, but the adjuster would still determine damage.
-->

---

## Slide 13 — Built vs next: a measured path to an insurer pilot

| Today: prototype or documentation | Next: implementation and validation |
|---|---|
| Aerial imagery → GeoJSON | Historical-event review workflow |
| Drone GNSS checks; simulated attacks | Validate on real tracks and with Sentinel-2 references |
| Curated Copernicus context | Live ingestion and map application |
| ODPS/ODCS design only | Implement ports/checks; validate methods for assessing other layers |

**Pilot gate:** compare analyst hours, reviewed-outreach time and claim-triage time against an insurer's baseline.

**Vision:** decision-ready evidence throughout the fire cycle. **Not built:** live alerts, risk forecasting, reliability scores for all layers, certified burnt area.

<!--
Speaker notes (~20 s):
Built today: polygon generation, drone-position checks and prepared context data. The data-product contract remains a design. Next come stronger validation, traceable deliveries and a historical-event pilot with an insurer. We would measure review effort and triage time against its baseline before claiming business value.
-->

---

## Slide 14 — Team

| Member | Role | Suggested demo ownership |
|---|---|---|
| Illia Dehodiuk | Team Lead, Map Visualization | Map and layers |
| Roman Gashynskyi | AI Engineer | Fire segmentation → polygons |
| Ihor Marchenko | GNSS Spoofing Specialist | Reliability score, attack tests |
| Vladyslav Cherkashyn | Data Researcher | Copernicus and validation data |
| Dmytro Sokolov | Data Researcher | Copernicus and validation data |
| Maksym Farenyk | Business Analyst, Presentation | Insurer case, pitch |
| Vitaly Brevus | Consultant | Methodology and review |

Seven people covering AI, GNSS, geospatial data and business. Demo assignments proposed; team coordinator to confirm before submission.

<!--
Speaker notes (~15 s):
Our seven-person team spans the prototype's needs: Illia leads map work; Roman, AI; Ihor, GNSS; Vladyslav and Dmytro, data research; Maksym, the business case; Vitaly, methodology. Together, these skills connect the demonstration to a testable customer proposition.

Preparation, not spoken: confirm demo ownership, consent to publication and the designated team coordinator. Team lead does not automatically mean submission coordinator.
-->

---

## Slide 15 — Closing: our ask

**FireFrame: not just where the fire is, but how much you can trust it.**

- **We are looking for** an agricultural insurer or civil-protection partner to replay historical fires with us in a pilot.
- **We welcome** introductions to insurers' claims and underwriting teams in Spain and Ukraine.
- **Pilot agreement:** select historical events, name a decision owner, and agree baseline measures.
- **Code:** github.com/Contests-TNTU/FireFrame

**Thank you.**

<!--
Speaker notes (~15 s):
FireFrame starts with drone-position checks and aims for evidence people can review. We invite an insurer or civil-protection partner to test that value on historical fires, with an agreed baseline and decision owner. Thank you.

Preparation, not spoken: [to confirm] repository access for the jury and the coordinator's preferred contact. Add the contact only with approval.
-->

---

## Appendix — not part of the slide deck

### A. Evaluation criteria coverage

The jury scores three criteria from 0 to 5, each weighted 33%; ties are broken on relevance first, then innovativeness ([evaluation](../.knowledge/hackathon/evaluation.md)).

| Criterion | Slides | Message for the jury |
|---|---|---|
| Relevance: link to the theme and Challenge #2; use of EU space data | 1, 2, 3, 6, 9 | Crisis-response use case; Copernicus context with explicit product roles; experimental drone-position checks |
| Innovativeness and business case | 5, 7, 8, 10, 11, 12, 13 | Scoped GNSS prototype and proposed traceable deliveries; insurer target with an illustrative fee-only break-even and pilot measures |
| Quality of the team | 14 | Seven members; roles mapped to suggested demo responsibilities; skills match AI, GNSS, geospatial data and business |

Because relevance breaks ties, slides 6 and 9 must stay concrete: name the product, say what it does in the demo.

### B. Timing

| Slides | Time |
|---|---|
| 1–4 (title, problem, users) | ~1:10 |
| 5–9 (solution, space data, method, evidence, demo) | ~1:55 |
| 10–13 (market, business, data product, roadmap) | ~1:25 |
| 14–15 (team, ask) | ~0:30 |
| **Total** | **~5:00** |

Assumption: about 5 minutes, including the spoken text walkthrough on slide 9. A recording would replace that walkthrough, not add to it. If the slot is shorter, present slides 1, 3, 5, 6, 8, 9, 10, 11, 14 and 15 (~3:25 at the suggested timings), and retain slides 2, 4, 7, 12 and 13 as backup. Rehearse and shorten further for a three-minute limit.

### C. Claims to verify before publishing

The following claims from the root README or earlier deck were removed from the slides and speaker text because the knowledge base does not substantiate them. They are not needed for the current problem statement. Reintroduce only after checking dated sources and definitions.

| Excluded claim | Former location | Current source label | Required before reuse |
|---|---|---|---|
| 1.08 M ha burnt in the EU in 2025, nearly double the 2006–2024 average | 2 | README; v0.1.0 deck (JRC, Copernicus) | Link the EFFIS/JRC publication and its date; state the baseline period |
| Ávila fire, ~50,000 ha, largest in Spain, ~90,000 evacuated | 2 | README | Add a primary source |
| 2–3 h satellite alert delay | 3 | v0.1.0 deck | Define the interval measured and the product |
| 375 m+ detection pixel | 3 | README; v0.1.0 deck | Name the sensor and product |
| 12× spoofing antennas in Kaliningrad (3 → 36) | 3 | v0.1.0 deck (Lithuanian regulator via Reuters, 2026) | Link the article and its date |

Also excluded for the same reason: €2.5B yearly EU wildfire damage, the ~25% insured share of natural-catastrophe losses, the 704,000 ha 2026 year-to-date figure, and the OroraTech / Hightek / ICEYE capability grid.

Evidence for retained content:

| Slides | Basis and boundary |
|---|---|
| 1–7, 13 | [MVP scope](../.knowledge/product/mvp.md), [pipeline](../.knowledge/architecture/pipeline.md), [reliability model](../.knowledge/domain/reliability.md): processing scripts and GNSS checks, not live fusion or reliability scores for all layers |
| 2, 4, 10–11, 15 | [Insurer value](../.knowledge/data-products/insurer-value.md): buyer and pilot hypotheses, separately attributed market counts, illustrative economics |
| 8–9 | [Trust-rate results](../backend/src/trust_rate/README.md): repository-reported experiments, not rerun or independently field-validated for this deck. Photo totals sum three matched-comparison groups: 18+35+33 = 86 detected at 25 m, out of 19+35+34 = 88; the during-fire group matched 34/60 photos. |
| 6, 9 | [Pinhão demo](../.knowledge/data/pinhao-demo.md), [satellite catalog](../data/satellite/README.md), [validation-data caveats](../.knowledge/data/validation-data.md): historical layers, different extent definitions, dataset-specific results |
| 10 | [Business brief](../data/business/README.md): competitor focus, not proof that alternatives lack equivalent features |
| 12–13 | [Wildfire evidence product](../.knowledge/data-products/wildfire-evidence.md): proposed logical ports and checks, not deployed endpoints or quality guarantees |
| 14 | [Project team](../README.md#-team): listed roles; proposed demo assignments and coordinator need team confirmation |

### D. Q&A preparation

| Likely question | Answer |
|---|---|
| Do you use Galileo or EGNOS? | Not in the current prototype. Position integrity is checked against imagery. Mention Galileo signal authentication (for example OSNMA) only if it is implemented by the deadline. |
| Does every layer have a reliability score? | No. Only the drone GNSS-position method produces the documented score, attached to UAV features with matching evidence. Copernicus and other context layers are not scored. Broader layer-specific assessment is planned and needs separate validation. |
| Does `ok` prove the fire mask or location is correct? | No. It means the GNSS discrepancy meets the method's threshold. It does not validate segmentation or certify a perimeter; `suspected_spoofing` is not proof of malicious interference. |
| Is your burnt area "verified"? | No. The demo keeps EFFIS (23 ha) and Sentinel-2 dNBR (20.96 ha) as distinct source-labelled evidence. The insurer delivery is proposed; an adjuster would still determine damage and apply the policy. |
| Why can't you detect a 5 m spoof? | Method noise is 3–6 m, so offsets under about 10 m are not detectable today. Multi-frame and physics checks are next. |
| Will Sentinel-2 work as the reference? | Not yet validated. At 10 m per pixel the detection threshold is expected to be coarser than with the drone orthophoto; this needs testing. |
| Is the GNSS track real? | The video's honest track is simulated as a hover and all attacks are simulated. The FLAME 3 photos carry RTK GNSS, used as the honest baseline. |
| Where do the segmentation weights come from? | [to confirm: origin and licence of `model.pt`, or trained during the hackathon] |
| How is this different from Satellites on Fire? | Their documented focus is satellite detection and notifications. FireFrame demonstrates drone GNSS-position checks alongside curated Copernicus context; a provenance-led insurer delivery is proposed. This could be complementary, but no claim is made that competitors lack similar capabilities. |
| Are ODPS/ODCS delivery checks running? | No. The repository documents a proposed product and candidate contract checks. Ports, automated checks and consumer-agreed service levels remain to be implemented. |
| How will an insurer know it is worth paying for? | A pilot with a named decision owner and baseline: analyst hours per exposure review, time to reviewed outreach, time to initial claim triage, cost per comparable file. |
| Was the code written during the hackathon? | The commit history is the evidence; see the compliance notes in the [pitch recommendations](../.knowledge/hackathon/recommendations.md). |

### E. Changes from v0.1.0

- 10 → 15 slides, ordered for the jury: problem → users → solution → space data → method → evidence → demo → market → business → data product → roadmap → team → ask.
- Speaker notes added to every slide, about 5 minutes in total.
- "Predict / Respond / Prove" replaced by the built-vs-next table and a vision line: risk forecasting, live monitoring and "verified burnt area" are not in the prototype.
- GNSS scores scoped explicitly in the solution, space-data, method, demo and Q&A text. Broader reliability assessment and contract-based deliveries remain proposed.
- Unsourced fire and interference statistics removed from the opening; the problem now leads with decisions and the supported technical limitation.
- New slides: users and decisions, EU space data, how it works, measured spoofing results, Pinhão demo walkthrough, data as a product.
- Competitor grid replaced by players documented in the business brief; the FireFrame row separates today's prototype from proposed positioning.
- Business slide now uses the knowledge-base beachhead, market figures and illustrative break-even.
- Team roles aligned with the root README; coordinator and demo ownership marked for confirmation.
- Demo is a text-only historical replay story, not a claim of an available app. Recording and contact preparation remain in comments; links to the PDF and the knowledge base fixed.

### F. Revision checklist

- [ ] Confirm the official pitch time limit; trim using the short version in [Appendix B](#b-timing).
- [ ] Name the team coordinator (the contact point towards EUSPA) on slide 14.
- [ ] Confirm each member's role, demo ownership and consent to be named publicly.
- [ ] If supplying the optional recording, replay the Pinhão workflow and verify it matches slide 9 before adding a link.
- [ ] Document the origin and licence of the segmentation model weights (`model.pt`).
- [ ] Confirm the repository is public before showing its link on slide 15.
- [ ] Keep the excluded claims in [Appendix C](#c-claims-to-verify-before-publishing) out of the pitch unless sourced.
- [ ] Rehearse in English to the time limit, including the slide 9 walkthrough or its replacement recording.
