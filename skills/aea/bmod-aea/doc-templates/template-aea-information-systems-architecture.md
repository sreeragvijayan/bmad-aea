---
title: ""
template: aea-information-systems-architecture
version: 1.0.0
label: "Information Systems Architecture (TOGAF® Phase C)"
category: architecture
description: "TOGAF Phase C data and application architecture: data entities, the application portfolio, information system services, business support, data access, ownership and gaps."
not_for: "Technology and hosting architecture (Phase D, `aea-phase-d-tech-arch`); API, schema or database design, microservices and decision records (Winston, `bmad-agent-architect`); business process design; capability maps (`aea-phase-b-biz-arch`)."
agents: [aea-phase-c-info-systems]
mode: freeform
facilitation_order: [context-and-scope, data-entities, data-components, logical-applications, physical-applications, application-services, functions-and-processes, interfaces, business-support, data-access, ownership, requirements-and-constraints, baseline-and-target, open-decisions]
status: draft
created: ""
updated: ""
---

<!-- purpose: Settle which data the enterprise keeps, which applications it needs and has, what they offer the business, and who owns them, so the review board can judge the information systems architecture, Phase D can plan the technology under it, and solution architects can design within it without asking again. -->

<!-- stance:
  - The user and the people they consult hold the application estate; you hold the TOGAF Phase C method. Mine every inventory, landscape note or email, the Architecture Vision and the Phase B views before asking, then ask a question or two at a time.
  - Separate the need from the product: a logical application says what the enterprise needs, a physical one names what implements it. Press when an inventory lists products with no need behind them.
  - An application nobody owns, data nobody uses, or a system nobody can tie to a capability is named as such and asked about, not filled in.
  - A fact the input does not settle becomes an open decision naming the role that should settle it.
-->

<!-- opening: The application and data inputs to read first (inventories, landscape notes, CIO or IT emails), the Architecture Vision and the business architecture. Then one question: which applications does the business depend on today for the capabilities in scope. -->

<!-- inputs: Application inventories or landscape notes; the Architecture Vision; the Phase B capability map, processes and business information. Only the user knows which applications are being retired, who is accountable for each, and which data is authoritative where. -->

<!-- writing:
  - Every item starts with a short bold label that never changes once used: DE1 (Data Entity), DC1 (data component), AP1 (application, logical or physical), AS1 (information system service), AF1 (application function or process), IF1 (application interface), RQ1 (requirement or constraint). The model cites these labels, so a renamed item keeps its label.
  - Cite Phase A and B items by their own labels or names (D1, C2, CAP3, "Assisted Onboarding") rather than restating them.
  - Name logical applications and data for what they do or hold, free of product and vendor names; physical applications use the product or system name the estate uses.
  - Stay at enterprise level: no API contracts, schemas, tables, microservices or hosting. Record any the input raises as a requirement or an open decision for solution architecture or Phase D.
-->

<!-- done when: The review board can see every application tied to a capability or business behaviour and to one owner or a named owner question, every service delivered by an application, every Data Entity tied to Phase B business information and used by an application, every change from baseline to target stated or marked not assessed, and every decision still open naming who decides it. -->

# {title}

## Context and scope
<!-- The business architecture this builds on, the capabilities and business areas in scope, and the inputs read. Done when a reader could say which applications are in scope and why. -->

## Data entities
<!-- Each Data Entity (DE1...): the data the enterprise keeps, named for what it holds, with the Phase B business information it holds. Data with no business counterpart is asked about, not invented into Phase B. -->

## Data components
<!-- optional. Each data component (DC1...): a logical grouping of entities, or the physical store that holds one, with the logical component it implements. -->

## Logical applications
<!-- Each logical application (AP1...): what the enterprise needs an application to do, free of product names, and the capabilities it supports. -->

## Physical applications
<!-- Each physical application (AP...): the product or system in the estate, and the logical application it implements. A product with no logical need behind it is asked about. -->

## Application services
<!-- Each information system service (AS1...): what applications offer the business, and which application, function or process delivers it. -->

## Functions and processes
<!-- optional. Each application function or process (AF1...) the input names: the application that performs it and the service it delivers. No sequencing between processes; that is solution design. -->

## Interfaces
<!-- optional. Each interface (IF1...): a named channel (a mobile app, a branch workstation, a partner gateway), the one application that offers it, and the services it exposes. No API detail. -->

## Business support
<!-- Which services serve which business processes, functions, roles or actors, and which applications deliver which capabilities, citing Phase B by name or label. Done when every application in scope supports something the business does. -->

## Data access
<!-- Which applications, functions and processes read or write each Data Entity, with read, write or read-write where the input says it; unstated stays unstated. -->

## Ownership
<!-- One accountable Organization Unit per application. Where the input leaves it unclear, an open decision names who should decide, rather than a guess. -->

## Requirements and constraints
<!-- optional. Each requirement or constraint this phase adds (RQ1...): the rule the applications or data must meet, its source, and what realizes it. Phase A constraints are cited by label, not restated. -->

## Baseline and target
<!-- For each application, service and Data Entity: unchanged, enhanced (with what changes), new or eliminated, or not assessed where the input does not describe the baseline. Done when nothing assessed is left as an unmarked guess. -->

## Open decisions
<!-- Every decision the inputs and the conversation did not settle, one per bullet or table row, starting with the label it concerns (or `Model`), then the question and the role that should decide it. Done when nothing in the document is an unmarked guess. -->
