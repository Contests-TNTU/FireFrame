---
type: Guidance
title: Key Recommendations for the CASSINI Hackathon Submission
description: Organiser guidance mapped to the award criteria, FireFrame-specific actions derived from it, and a checklist of the submission package against repository evidence.
tags: [hackathon, recommendations, submission, pitch]
status: draft
stale_after: 2026-12-02T19:00:00Z
sources:
  - id: rules-of-contest
    resource: https://www.cassini.eu/hackathons/sites/default/files/2024-09/Rules%20of%20Contest%20-%20Cassini%20Hackathons%20Prize%20after%20Corrigendum%201.pdf
    title: Rules of Contest - CASSINI Hackathons Prize (after Corrigendum 1)
    last_modified: 2024-08-22T14:37:51Z
  - id: taikai-overview
    resource: https://taikai.network/cassinihackathons/hackathons/space-for-peace-resilience
    title: TAIKAI hackathon page, Overview tab ("Judging criteria")
    last_modified: 2026-11-16T09:19:23Z
  - id: taikai-rules
    resource: https://taikai.network/cassinihackathons/hackathons/space-for-peace-resilience/rules
    title: TAIKAI hackathon page, Rules tab
    last_modified: 2026-09-28T09:13:11Z
  - id: cassini-ukraine
    resource: https://www.cassini.eu/hackathons/ukraine
    title: CASSINI Hackathon Ukraine page
  - id: cassini-big-ideas
    resource: https://www.cassini.eu/hackathons/big-ideas-campaign
    title: CASSINI Big Ideas Campaign page
  - id: readme
    resource: ../../README.md
    title: FireFrame project overview
  - id: mvp
    resource: /product/mvp.md
    title: FireFrame MVP Product Context
  - id: trust-requirements
    resource: ../../backend/src/trust_rate/requirements.txt
    title: Python dependencies of the GNSS trust-rate module
  - id: geojson-readme
    resource: ../../backend/src/fire_geojson/README.md
    title: Fire polygon generation examples
---

# How to read this

- **Organiser guidance** restates what the organisers ask for, with
  sources.
- **FireFrame actions** and the **submission checklist** are the team's
  interpretation. They are not organiser requirements.

# Organiser guidance

| # | Guidance | Criterion or rule |
|---|---|---|
| 1 | Name at least one challenge and explain the link with the theme.[^rules-of-contest] | Relevance |
| 2 | Use Copernicus, Galileo, and/or EGNOS data and signals and explain how.[^taikai-overview] Synergies among EU space components, and with non-space deep tech, are encouraged.[^rules-of-contest] | Relevance |
| 3 | Show what is new compared with products already on the market, and that a viable business case exists.[^taikai-overview] Proposals should show commercial and social benefit, impact, and a clear market uptake.[^rules-of-contest] | Innovativeness |
| 4 | Show that the team's technical, business, and creative skills match the project.[^taikai-overview] The best teams mix backgrounds.[^cassini-ukraine] | Quality of the team |
| 5 | Write all code during the weekend; reuse only public or openly licensed APIs, SDKs, frameworks, and libraries.[^taikai-rules] | Eligibility |
| 6 | Submit before the deadline in case of IT issues, and mark the application as completed.[^rules-of-contest] | Eligibility |
| 7 | Be ready to pitch live in English if the team reaches the European Finals.[^rules-of-contest] | Stage 2 |
| 8 | Turn satellite imagery into timely, trustworthy insights that help decision-makers act ("Nobody Is Waiting for Your Map"), and validate problem-solution fit.[^cassini-big-ideas] | Session advice |

Ties are broken on relevance first and innovativeness second, so these
two criteria decide close results.[^rules-of-contest]

# FireFrame actions

## Relevance

- Open the summary with "Challenge #2: Space-enabled crisis response and
  civil resilience", which the README already declares.[^readme]
- Mention the secondary link to Challenge #1 (GNSS position integrity
  cross-checked with Copernicus imagery) as a supporting capability, not
  as a cyber-defence product.
- Name each Copernicus product - EFFIS burnt areas and Fire Weather
  Index, Sentinel-2 imagery - and say how it feeds the reliability
  score.[^readme]
- The relevance question names Galileo and EGNOS, but FireFrame does not
  claim to use them.[^readme] Mention Galileo signals (for example,
  Galileo OSNMA authentication as a spoofing input) only if they are
  actually implemented by the deadline.

## Innovativeness

- Lead with the difference from existing fire maps: not only where the
  fire is, but how much each layer can be trusted.[^readme]
- Present the business model: per-hectare subscriptions for landholders,
  and insurance partnerships for faster claims and parametric
  policies.[^readme]
- Keep prototype and vision apart, as in the [MVP context](../product/mvp.md),
  so the jury sees what was built this weekend.[^mvp]

## Quality of the team

- The README lists 7 members, within the 3-8 limit, with roles in AI,
  GNSS spoofing, map visualisation, data research, and business.[^readme]
  Tie each role to a part of the demo.
- Name the team coordinator explicitly; the README names a team lead but
  not a coordinator.[^readme]

## Compliance and logistics

- **Fresh code.** Keep the commit history as evidence of weekend work.
  At the time of writing, the earliest commit (2026-11-26) contains only
  `.gitignore` and a one-line README, and code commits start on
  2026-11-28. Check with `git log --reverse --date=iso --format='%ad %h %s'`.
- **Model weights.** The fire segmentation examples load a `model.pt`
  file with Ultralytics YOLO, and its origin is not documented.[^geojson-readme]
  State where the weights come from and under which licence, or that
  they were trained during the weekend.
- **Deadline.** Submit by 15:00 Kyiv time (13:00 UTC). That satisfies
  both readings of "15h00" and the TAIKAI deadline of 16:00 Kyiv; see
  [edition timeline](edition.md#known-discrepancies). Confirm with the
  local agenda from METALAB.
- **Mentors by topic.**[^cassini-ukraine] GNSS spoofing and security:
  Ruslan Kurtveliiev, Maks Vyshnovskyi, Volodymyr Yakovlev. EO and GIS
  for crises: Roman Sizo, Darina Shandyba, Oleksandr Melnyk, Viktor
  Putrenko. Deep learning: Dr. Richárd Ádám Vécsey. Product and
  business: Aleksandra Legosteva, Yura Kyryliv. IP and technology
  transfer: Maryna Zenova. Defence and space systems: João Santos.
- **If the team wins.** Plan Galileo/Copernicus/EUSPA branding on the
  product page, and have each member ready to send the award documents
  within five working days; see [rules](rules.md#after-a-provisional-win).

# Submission checklist

| # | Package item | Repository evidence | Status |
|---|---|---|---|
| 1 | Summary, max 2 pages | README sections "Idea", "Who it's for", "Business model"[^readme] | Condense into at most 2 pages. |
| 2 | Team coordinator | README team table: Illia Dehodiuk, Team Lead[^readme] | Confirm the coordinator; the prize is paid to this person. |
| 3 | Members and roles | README team table, 7 members[^readme] | Ready. |
| 4 | Video or screen capture | None in the repository | Optional; record a short demo if time allows. |
| 5 | Link with theme and challenge | README "Challenge" section (#2)[^readme] | Add one sentence on the theme "EU Space for Peace and Resilience". |
| 6 | Use of space data and signals | README "EU space technologies" table (EFFIS, Sentinel-2)[^readme] | Ready; add Galileo or EGNOS only if used. |
| 7 | APIs, SDKs, frameworks, libraries | numpy, opencv-python-headless, pillow, rasterio[^trust-requirements]; Ultralytics YOLO[^geojson-readme] | Compile one list for all modules and add the model weights' origin. |
| 8 | Unique hardware | README names drones, aerostats, and cameras as data sources[^readme] | List the platforms actually used, or state none. |
| 9 | GitHub link | This repository | Optional; make sure evaluators can open it. |

Package items come from the [rules](rules.md#submission-package).[^rules-of-contest]

## Sources

[^rules-of-contest]: Rules of Contest, sections 2, 3.2.2, 3.2.3, and 4.5.
[^taikai-overview]: TAIKAI Overview tab, section 6 "Judging criteria".
[^taikai-rules]: TAIKAI Rules tab, "Fresh code only".
[^cassini-ukraine]: Ukraine page: "Who can participate?" and mentors.
[^cassini-big-ideas]: Big Ideas page: Ukraine session by Roman Sizo and Germany session on problem-solution fit.
[^readme]: Repository README: idea, business model, EU space technologies, challenge, and team.
[^mvp]: Separation of MVP evidence from product vision.
[^trust-requirements]: Pinned dependencies of the trust-rate module.
[^geojson-readme]: Usage examples that load `model.pt` with Ultralytics YOLO.

Related concepts: [evaluation criteria](evaluation.md), [rules](rules.md), [challenges](challenges.md), [Ukraine stage](ukraine.md).
