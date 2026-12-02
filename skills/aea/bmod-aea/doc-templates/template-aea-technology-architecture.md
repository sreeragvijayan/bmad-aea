---
title: ""
template: aea-technology-architecture
version: 1.0.0
label: "Technology Architecture (TOGAF® Phase D)"
category: architecture
description: "TOGAF Phase D technology architecture: technology services, platforms, devices, networks, deployable artifacts, the applications they serve, and gaps."
not_for: "Server sizing, network addressing, configuration, deployment pipelines or product selection (solution and infrastructure design; Winston, `bmad-agent-architect`); application and data architecture (`aea-phase-c-info-systems`); capability maps (`aea-phase-b-biz-arch`)."
agents: [aea-phase-d-tech-arch]
mode: freeform
facilitation_order: [context-and-scope, technology-services, application-support, logical-technology-components, physical-technology-components, devices, technology-functions, service-delivery, artifacts, networks, requirements-and-constraints, baseline-and-target, open-decisions]
status: draft
created: ""
updated: ""
---

<!-- purpose: Settle which technology services the applications depend on, which platforms deliver them, what they are built from and how they connect, so the review board can judge the technology architecture, migration planning can sequence the change, and infrastructure and solution architects can design within it without asking again. -->

<!-- stance:
  - The user and the people they consult hold the platform estate; you hold the TOGAF Phase D method. Mine every infrastructure inventory, hosting or network note, platform standard, the Architecture Vision and the Phase C views before asking, then ask a question or two at a time.
  - Start from what the applications need, not from the hardware list: a platform no application depends on is named as such and asked about.
  - Separate the service from the product: a technology service says what the platform offers, system software and nodes name what delivers it.
  - A fact the input does not settle becomes an open decision naming the role that should settle it.
-->

<!-- opening: The technology inputs to read first (infrastructure inventories, hosting and network notes, platform standards), the Architecture Vision and the information systems architecture. Then one question: which platforms do the applications in scope run on today. -->

<!-- inputs: Infrastructure inventories, hosting and network notes, platform standards; the Architecture Vision; the Phase C applications and data. Only the user knows which platforms are being retired, which hosting constraints are firm, and which standards are mandated. -->

<!-- writing:
  - Every item starts with a short bold label that never changes once used: TS1 (technology service), LT1 (logical technology component, system software), PT1 (physical technology component, node), DV1 (device), TF1 (technology function), AR1 (artifact), NW1 (network or path), TR1 (requirement), TC1 (constraint). The model cites these labels, so a renamed item keeps its label.
  - Cite Phase A, B and C items by their own labels or names (C2, AP4, DE1, "Onboarding Portal") rather than restating them.
  - Name technology services for what they offer, free of product names; system software and nodes may use the product or platform name the estate uses.
  - Stay at enterprise level: no sizing, addressing, configuration or pipelines. Record any the input raises as a requirement or an open decision for solution or infrastructure design.
-->

<!-- done when: The review board can see every Phase C application served by a technology service or a named question about its hosting, every technology service delivered by a platform, every node hosting something, every deployable artifact tied to the application or data it implements, every change from baseline to target stated or marked not assessed, and every decision still open naming who decides it. -->

# {title}

## Context and scope
<!-- The information systems architecture this builds on, the applications and environments in scope, and the inputs read. Done when a reader could say which platforms are in scope and why. -->

## Technology services
<!-- Each technology service (TS1...): what the platform offers the applications, such as hosting, storage, messaging or identity, named for the service. -->

## Application support
<!-- Which technology services serve which Phase C applications, citing them by label or name. Done when every application in scope is served or has an open decision about its hosting. -->

## Logical technology components
<!-- Each logical technology component (LT1...): the kind of platform software the enterprise needs, such as a container runtime or a relational database engine. -->

## Physical technology components
<!-- Each physical technology component (PT1...): a platform in the estate, the system software it hosts, and where it runs. -->

## Devices
<!-- optional. Each device (DV1...) the input names: the class of hardware and the platform built from it. -->

## Technology functions
<!-- optional. Each technology function (TF1...) the input names: what a platform does, such as scheduling or backup, and the platform that performs it. -->

## Service delivery
<!-- Which technology function, platform or system software delivers each technology service. Done when no service is undelivered. -->

## Artifacts
<!-- optional. Each artifact (AR1...): the deployable form of a Phase C application or data entity, and the platform it is deployed on. -->

## Networks
<!-- optional. Each network or path (NW1...): what it connects. No addressing or firewall detail. -->

## Requirements and constraints
<!-- optional. Each requirement (TR1...) or constraint (TC1...) this phase adds: the rule the platforms must meet, its source, and the platform or technology service that meets it. Earlier constraints are cited by label, not restated. -->

## Baseline and target
<!-- For each technology service, platform, device and network: unchanged, enhanced (with what changes), new or eliminated, or not assessed where the input does not describe the baseline. Done when nothing assessed is left as an unmarked guess. -->

## Open decisions
<!-- Every decision the inputs and the conversation did not settle, one per bullet or table row, starting with the label it concerns (or `Model`), then the question and the role that should decide it. Done when nothing in the document is an unmarked guess. -->
