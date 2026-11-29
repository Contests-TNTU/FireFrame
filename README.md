# FireFrame

**A drone can film a real fire and still put it in the wrong place.** FireFrame compares the drone's reported position with evidence from its camera, then lets responders and insurers inspect the resulting fire contours alongside Copernicus observations.

**12th CASSINI Hackathon · Ivano-Frankivsk, Ukraine · 29 November 2026**

Challenge #2: *Space-enabled crisis response and civil resilience*

[MVP presentation (Google Slides)](https://docs.google.com/presentation/d/1OT_7nQadxnHjYuc9WD8F9Vv1F1Ocz0atBdA558AacbA/edit?usp=sharing) · [Explore the demo data](#explore-the-demo) · [GNSS experiment results](backend/src/trust_rate/README.md) · [Knowledge base](.knowledge/index.md)

## Explore the demo

**Torre do Pinhão, Portugal · 1 March 2019.** Follow a prescribed burn from the conditions before ignition to the evidence available afterwards. These are historical layers, not a live feed. You can inspect the satellite images and the EFFIS perimeter directly in the repository; no model, API key, or drone is needed.

![Sentinel-2 true-colour and shortwave-infrared images of Torre do Pinhão before, during and after the burn](data/satellite/sentinel2_pinhao_timeseries.png)

Contains modified Copernicus Sentinel data 2019. See [data credits](THIRD_PARTY_NOTICES.md#data-and-media).

| When | What to open | What to look for |
|---|---|---|
| Before | [Fire Weather Index](data/satellite/pinhao_fire_risk_7d.geojson) | Compare `date` and `fwi` over the week leading up to the burn. This reconstruction uses Copernicus ERA5 weather; it is not a forecast issued in 2019. |
| During | [Drone fire history](data/drone/fire_history.geojson) | Open this large file locally in QGIS and filter on `"frame_index" = 0` to see the first frame's contours. Change the frame index to follow the fire edge. These are time-stamped polygons derived from [BurnedAreaUAV](https://doi.org/10.5281/zenodo.7944963); this file does not yet include GNSS scores. |
| After | [EFFIS burnt-area perimeter](data/satellite/pinhao_effis_burnt_area.geojson) and [Sentinel-2 burn-severity comparison](data/satellite/sentinel2_pinhao_ndvi_dnbr_comparison.png) | EFFIS records **23 ha**. The moderate-or-higher severity core derived from Sentinel-2 covers **20.96 ha**. One measures mapped extent, the other a change in vegetation; neither measures insured loss. |

## What the prototype checks

The [segmentation module](backend/src/fire_geojson/README.md) takes a drone image or sampled video frame, a YOLO model, and camera pose. It projects the fire mask onto the ground and writes polygons in GeoJSON. A separate [GNSS check](backend/src/trust_rate/README.md) tests whether the reported position is consistent with the imagery: it matches a photo to a georeferenced orthophoto, or compares reported movement with camera movement between video frames.

The check can attach a `trust_rate` from 0 to 1 to a polygon. **It scores the drone's position, not the fire mask or the satellite perimeter.** A discrepancy flags a position for review; it does not prove spoofing. Where no comparison is available, the result is `null` / `unverified`, not zero.

**One result:** in the documented 15-minute video test, a simulated 50 m GNSS jump was flagged immediately, with no flags in the 300 baseline samples before the jump. The baseline assumes a hovering drone because the video lacks per-frame GNSS telemetry. This is a simulation result, not a field detection rate. See the [experiment setup and limitations](backend/src/trust_rate/README.md) to reproduce it with the source footage. Regenerating fire contours also requires separate model weights and camera metadata.

## Who would use it?

- **Response teams and forestry services** could use a recent drone contour to refine a coarse satellite observation, while seeing when the drone position needs a second check.
- **Landholders** are the proposed subscription customers, paying per hectare per season. The initial focus is perennial crops: an orchard fire can cost both this year's harvest and trees that took years to grow.
- **Agricultural insurers** could use dated fire perimeters to decide which reported losses need a site visit. The adjuster, not FireFrame, assesses damage and applies the policy. A free pilot is the proposed first step towards a partnership and subscriptions for interested clients.

The MVP provides processing scripts and prepared layers. Live ingestion, automated alerts and reliability scores for other sources are [product goals](.knowledge/product/mvp.md), not features of this demo.

## Seeking an agricultural insurance pilot partner

Our ideal customer is an insurer that specialises in agriculture and writes fire cover for **perennial crops**: nut orchards first, then other fruit orchards, vineyards and olive groves. We are looking for a claims team that can select comparable historical fire claims, confirm whether each policy covers the harvest, the planting itself or both, and authorise the use of the relevant parcel boundaries.

**How we would measure value:** the insurer's claims lead would compare its usual review process with the same process supported by FireFrame's dated fire perimeters. The primary measure is **median hours from first notice of loss to the first recorded decision on the next step** (for example, scheduling a site visit or requesting more evidence). We would also compare handling cost per file and report cases with missing evidence or escalations rather than excluding them. The pilot would test whether FireFrame saves time; no savings are assumed.

See the [insurer use cases and pilot measures](.knowledge/data-products/insurer-value.md) or [contact the coordinator](#coordinator-contact) to discuss a pilot.

## Repository guide

| Path | Contents |
|---|---|
| [`backend/src/`](backend/src/) | Python modules for [fire-mask georeferencing](backend/src/fire_geojson/) and [GNSS scoring](backend/src/trust_rate/). |
| [`data/`](data/) | [Drone contours](data/drone/), [satellite, weather and terrain layers](data/satellite/README.md), [business research](data/business/) and [scientific references](data/science/). |
| [`pitch/`](pitch/) | Local pitch draft and earlier presentation materials. The Google Slides link above is the MVP presentation. |
| [`.knowledge/`](.knowledge/index.md) | Navigable guides to the [pipeline](.knowledge/architecture/pipeline.md), [trust model](.knowledge/domain/reliability.md), [datasets](.knowledge/data/index.md), evidence products and hackathon criteria. |
| [`specs/`](specs/) | Knowledge-base specification, requirements and planning documents. |
| [`.agents/`](.agents/README.md) and [`.github/`](.github/) | Agent and skill definitions (`.agents/`); repository instructions and GitHub discovery paths (`.github/`). |

## Team

| Member | Role |
|---|---|
| Illia Dehodiuk | Product Lead |
| Maksym Farenyk | Business Developer |
| Roman Gashynskyi | AI / Computer Vision Engineer |
| Ihor Marchenko | Computer Vision & GNSS Spoofing Specialist |
| Vitaly Brevus | Team Coordinator & Business Consultant |
| Vladyslav Cherkashyn | Data Analyst |
| Dmytro Sokolov | Data Researcher |

### Coordinator contact

**Vitaly BREVUS** · Rework-Space · Ternopil, Ukraine

- Phone: [+38 067 324 6141](tel:+380673246141)
- Email: [sales@rework-space.com](mailto:sales@rework-space.com)
- Website: [www.rework-space.com](https://www.rework-space.com/)

## License

The original FireFrame application code in [`backend/`](backend/), [`frontend/`](frontend/) and [`scripts/`](scripts/) is licensed under the [GNU Affero General Public License, version 3 only](LICENSE) (`AGPL-3.0-only`).

This grant does not cover third-party software or skills, datasets and derived map layers, model weights, publications, pitch media or logos. See [Third-party notices](THIRD_PARTY_NOTICES.md) for attribution and applicable terms. Where no separate permission is stated, do not assume that an asset may be redistributed.
