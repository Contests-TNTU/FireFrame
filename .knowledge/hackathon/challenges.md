---
type: Challenge Catalogue
title: CASSINI Hackathon Challenges (12th Edition)
description: The three project directions of the 2026 edition, the EU space components teams may use, and how FireFrame positions itself.
tags: [hackathon, challenges, copernicus, galileo, egnos]
status: draft
stale_after: 2026-12-02T19:00:00Z
sources:
  - id: cassini-central
    resource: https://www.cassini.eu/hackathons/
    title: CASSINI Hackathons central page, challenge and EU Space sections
  - id: taikai-categories
    resource: https://taikai.network/cassinihackathons/hackathons/space-for-peace-resilience/categories
    title: TAIKAI challenge (category) descriptions
  - id: cassini-ukraine
    resource: https://www.cassini.eu/hackathons/ukraine
    title: CASSINI Hackathon Ukraine page
  - id: rules-of-contest
    resource: https://www.cassini.eu/hackathons/sites/default/files/2024-09/Rules%20of%20Contest%20-%20Cassini%20Hackathons%20Prize%20after%20Corrigendum%201.pdf
    title: Rules of Contest - CASSINI Hackathons Prize (after Corrigendum 1)
    last_modified: 2024-08-22T14:37:51Z
  - id: readme
    resource: ../../README.md
    title: FireFrame project overview
  - id: reliability-model
    resource: /domain/reliability.md
    title: Reliability and Trust Model
---

# Requirement

Each submission must explain its link with the hackathon theme and with
at least one challenge.[^rules-of-contest] Solutions should use EU space
programme services and data (Galileo, Copernicus, GOVSATCOM, and others)
and promote synergies among them; synergies with non-space deep
technologies are allowed. Proposals should show commercial and social
benefit, impact, and a clear market uptake.[^rules-of-contest]

# Challenges

Every challenge asks for products, devices, or services that use
European space data, information, and signals from Copernicus and
Galileo.[^cassini-central][^taikai-categories] The central page and
TAIKAI describe the same challenges with different emphasis, so both are
listed.

## Challenge #1: Cybersecurity for space-based strategic enablers

- **Problem.** Galileo and Copernicus are vital for positioning,
  navigation, surveillance, and monitoring. As reliance grows, they are
  more exposed to cyberattacks and interference, especially in conflict
  zones.[^cassini-central][^taikai-categories]
- **Central page asks to:** validate signals, identify anomalies using
  Earth observation data, and help improve cybersecurity across
  Europe.[^cassini-central]
- **TAIKAI asks to:** strengthen the cybersecurity and resilience of
  critical infrastructures and services, detect and mitigate cyber
  threats, and ensure the continuity and reliability of space-enabled
  capabilities.[^taikai-categories]

## Challenge #2: Space-enabled crisis response and civil resilience

- **Problem.** War, instability, and humanitarian emergencies threaten
  safety, infrastructure, and basic services. Humanitarian actors, first
  responders, and civil authorities rely on real-time, trusted
  information.[^cassini-central][^taikai-categories]
- **Central page asks to:** map conflict damage using Earth observation
  data, support routes for goods and people using Galileo, and enhance
  the safety and resilience of civilian infrastructure.[^cassini-central]
- **TAIKAI asks to:** improve situational awareness, support emergency
  response operations, enhance civil resilience, and enable informed
  decisions during crises and humanitarian emergencies.[^taikai-categories]

## Challenge #3: Countering transnational crime and terrorism with space data

- **Problem.** Conflicts weaken state control and create room for arms
  trafficking, smuggling, organised crime, and extremist networks that
  cross borders.[^cassini-central][^taikai-categories]
- **Central page asks to:** monitor borders and critical infrastructure,
  detect smuggling routes and patterns, and strengthen the safety and
  resilience of European nations.[^cassini-central]
- **TAIKAI asks to:** detect, monitor, and analyse activities linked to
  transnational crime and terrorism, support threat assessment, and
  enhance authorities' capabilities to prevent and respond.[^taikai-categories]

# EU space components

| Domain | Component | Role named by organisers |
|---|---|---|
| Earth observation | Copernicus | EU Earth observation programme; information services from satellite and in-situ data |
| Satellite navigation | Galileo | European GNSS for improved positioning and timing |
| Satellite navigation | EGNOS | European SBAS that improves GNSS performance |
| Secure connectivity | IRIS² | Constellation for governmental and business communications |
| Secure connectivity | GOVSATCOM | Secure governmental satellite communications for security- and safety-critical missions |
| Space situational awareness | EU SST | Information on objects in orbit, the space environment, and threats from space |

Source: "EU Space" section of the central page.[^cassini-central] The
relevance criterion names Copernicus, Galileo, and EGNOS explicitly; see
[evaluation criteria](evaluation.md).

# Ukraine-specific emphasis

The Ukrainian organisers link the theme to the government's WINWIN
Strategy (2024) on entrepreneurial skills, technological competencies,
and applied innovation in space technologies. They suggest ventures that
support communications, protect critical infrastructure, or optimise
emergency routing.[^cassini-ukraine]

# FireFrame alignment

This section is the team's interpretation, not an organiser statement.

| Challenge | FireFrame link | Evidence status |
|---|---|---|
| #2 - primary | A trusted, timestamped fire picture for responders, and verified burnt-area records for recovery and insurance. | Declared in the README.[^readme] Prototype scope is in the [MVP context](../product/mvp.md). |
| #1 - secondary | Position integrity of aerial platforms is cross-checked with Copernicus imagery, which matches "validate signals, identify anomalies using Earth observation data". | A GNSS reliability prototype exists;[^reliability-model] it is not a general cyber-defence product. |
| #3 | No direct link. | - |

The README names Copernicus EFFIS and Sentinel-2 as the EU space data in
use. It does not claim Galileo or EGNOS use.[^readme]

## Sources

[^cassini-central]: Challenge descriptions and "EU Space" section on the central CASSINI page.
[^taikai-categories]: Challenge #1-#3 descriptions on TAIKAI.
[^cassini-ukraine]: "Local Relevance" section of the Ukraine page.
[^rules-of-contest]: Rules of Contest, sections 2 and 3.2.2.
[^readme]: "EU space technologies" and "Challenge" sections of the repository README.
[^reliability-model]: Scope of the GNSS reliability prototype.

Related concepts: [evaluation criteria](evaluation.md), [recommendations](recommendations.md), [ontology](../ontology.md).
