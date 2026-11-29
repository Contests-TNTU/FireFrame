# FireFrame

## Project overview

### 💎 Idea

**FireFrame — not just where the fire is, but how much you can trust it.**

**Problem.** Wildfires in the EU are breaking records: 1.08 million hectares burned in 2025, nearly double the long-term average. In July 2026, the Ávila fire became the largest ever recorded in Spain (\~50,000 ha), with almost 90,000 people evacuated. Data about a fire arrives from many sources at different speeds and with different accuracy. Satellite detections are hours old and coarse (375 m pixels or larger). Drones are precise, but their GNSS position can be spoofed, and spoofing in Europe is growing fast. Coordinators and insurers see scattered, conflicting data and don't know which source to trust.

**Solution.** FireFrame is a data layer that fuses fire observations from any source (Copernicus satellites, drones, aerostats, cameras) and gives every layer a reliability score. Aerial images go through our fire segmentation model and are georeferenced into fire polygons. These act as an independent second check of the satellite data (double validation). The position of each aerial platform is checked for spoofing: sudden GNSS jumps, mismatch with Sentinel-2 reference imagery, tether radius for aerostats. The output is a layered GeoJSON (satellite, aerial, fused). Each layer carries a timestamp, a source, a reliability score and the burnt area with its uncertainty.

**Who it's for.**

* **During a fire:** emergency services and forestry see where the fire is and which data they can rely on.
* **After a fire:** insurers get a verified event record (where, when, how much burned, and how sure we are) without sending an assessor to the field. This is especially valuable for parametric fire policies that pay out on burnt area, and for war-risk cases where the time and cause of a fire matter.

**Business model.** We sell trusted data, not hardware, through two channels:

* **Direct subscription** for agribusinesses, forest owners and other landholders. They pay a yearly subscription per monitored hectare and get fire alerts, verified event reports and API access.
* **Insurance partnerships on special terms.** We sign long-term contracts with insurers, who use FireFrame to check claims faster and support parametric fire policies. Partners get preferential pricing and a revenue share once the impact on claims is proven. They can also offer their policyholders a premium discount for using FireFrame monitoring, which brings new subscribers to us.

***

### 🛰️ EU space technologies

| Technology            | What we use                                                | Value for FireFrame                                                                                                       |
| --------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Copernicus EFFIS      | Burnt-area perimeters and fire danger (Fire Weather Index) | An independent, ready-made satellite layer for every fire. It is scored for reliability and compared with aerial data.    |
| Copernicus Sentinel-2 | Multispectral imagery (10–20 m)                            | A reference map to check that an aerial image really shows the claimed location. A mismatch lowers the reliability score. |

**How this brings value.** Copernicus gives free, Europe-wide, independent observations of every fire. This is the baseline that aerial data is validated against. Together with aerial images data they let FireFrame do what no single source can: say not only *where* the fire is, but *how much each piece of information can be trusted*.

### 🎯 Challenge

**We address Challenge #2: Space-enabled crisis response and civil resilience.**

* **Crisis response.** During a wildfire, decisions about evacuation and where to send crews depend on where the fire is right now. FireFrame shows the fire position and also how reliable each piece of data is. A stale satellite contour or a spoofed drone position is flagged before it misleads a decision.
* **Resilience against interference.** GNSS spoofing is growing across Europe. FireFrame treats position integrity as part of data quality, using cross-checks with Copernicus imagery. This keeps the common operational picture trustworthy even under interference.
* **Recovery.** Resilience includes recovering fast after a disaster. Verified, timestamped burnt-area data lets insurers settle claims and parametric payouts quickly. Forest owners, farmers and communities get money for recovery in days instead of weeks.

### 🤼 Team

| Name                 | Role                            |
| -------------------- | ------------------------------- |
| Illia Dehodiuk       | Team Lead / Map Visualization   |
| Maksym Farenyk       | Business Analyst / Presentation |
| Roman Gashynskyi     | AI Engineer                     |
| Ihor Marchenko       | GNSS Spoofing Specialist        |
| Vitaly Brevus        | Consultant                      |
| Vladyslav Cherkashyn | Data Researcher                 |
| Dmytro Sokolov       | Data Researcher                 |

### Agent configuration

Project skills and custom agent definitions belong in [`.agents/`](.agents/README.md).
