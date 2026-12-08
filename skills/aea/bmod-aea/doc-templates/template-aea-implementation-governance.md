---
title: ""
template: aea-implementation-governance
version: 1.0.0
label: "Implementation Governance (TOGAF® Phase G)"
category: architecture
description: "TOGAF Phase G: how the build of the migration plan's work packages is held to the architecture: the architecture contract for each, compliance assessments against the transition and target architectures and the principles, dispensations granted, and change requests raised during the build, with who decides each."
not_for: "Code, design or test reviews of one system, and the solution design itself (Winston, `bmad-agent-architect`); project status reports, schedules, budgets or RAID logs (programme and delivery management); the Architecture Review Board's own charter (`aea-arb-charter`); change after the build is operating, drift and value realization (`aea-change-management`)."
agents: [aea-phase-g-governance]
mode: freeform
facilitation_order: [context-and-scope, architecture-contracts, compliance-assessments, dispensations, change-requests, requirements-and-constraints, open-decisions]
status: draft
created: ""
updated: ""
---

<!-- purpose: Settle whether what is being built still delivers the architecture the review board approved: which terms each work package's delivery team has agreed to, where the build complies and where it does not, which deviations are accepted and on what conditions, and which change requests go back to an earlier phase, so the board can act on the build without having been in it. -->

<!-- stance:
  - The user, the delivery teams and the review board hold the build's status, evidence and exceptions; you hold the TOGAF Phase G method. Mine the Migration Plan, the roadmap and work-package views, the ARB Charter's review gates, the Architecture Principles and any delivery or design-review notes before asking, then ask a question or two at a time.
  - Govern against the model, not against opinion: every contract term and every compliance finding cites the work package, deliverable, target element, Requirement, Constraint or Principle it concerns.
  - A deviation is either fixed, granted as a dispensation with an owner, conditions and an expiry, or an open decision; never left implicit.
  - A change request that alters the target architecture or a work package's scope or order is not settled here: name the phase that owns it (MP, TA, DA, BA or AV) and route it back.
-->

<!-- opening: The inputs to read first (the Migration Plan and `views/roadmap.md`, the ARB Charter's review gates and dispensation process, the Architecture Principles, delivery or design-review notes), and which work packages are in build now. Then one question: which work package is furthest from what the roadmap said it would deliver, and how anyone knows. -->

<!-- inputs: The Migration Plan and its work packages, deliverables and plateaus; the ARB Charter (review gates, decision rights, dispensation process); the Architecture Principles; solution designs or design-review outcomes from Winston; delivery status notes. Only the user knows the evidence each team has shown, which deviations the board has already accepted, and who may grant a dispensation. -->

<!-- writing:
  - Every item starts with a short bold label that never changes once used: AC1 (architecture contract), CC1 (contract condition), CA1 (compliance assessment), CF1 (compliance finding), DS1 (dispensation), CR1 (build-time change request), GR1 (governance requirement), GC1 (governance constraint). The model cites these labels, so a renamed item keeps its label.
  - Cite Migration Plan items by their labels (WP1, DL2, PL2, MR1), earlier phases' items by theirs (AP4, TS1, CAP3), principles by PR label and the board's gates and rights by ARB-G and ARB-D label, rather than restating them.
  - State each compliance finding as compliant, compliant with conditions, non-compliant or not yet assessable, with the evidence it rests on.
  - Stay at enterprise level: no code findings, no test results line by line, no schedule slips or budgets. Record any the input raises as a condition, a change request or an open decision for the programme or for solution design.
-->

<!-- done when: The review board can see, for every work package in build, an architecture contract naming its parties and terms; a compliance assessment of each against the target elements, requirements and principles it must meet, with the evidence; every deviation either fixed, dispensed with an owner, conditions and an expiry, or an open decision; every change request routed to the phase that owns it or decided here with a reason; and every decision still open naming who decides it. -->

# {title}

## Context and scope
<!-- The migration plan being governed, which work packages and plateaus are in build, the inputs read, the review gates that apply (ARB-G labels), and who governs. Done when a reader knows what is being built against which architecture. -->

## Architecture contracts
<!-- Each architecture contract (AC1...): the work package(s) it covers by WP label, the parties (the delivery organisation from Ownership in the Migration Plan, and the architecture function or board), and its conditions (CC1...): the target elements, requirements, constraints and principles the delivery must meet, cited by label. Done when every work package in build has one, or an open decision. -->

## Compliance assessments
<!-- Each assessment (CA1...): the work package or deliverable assessed, at which review gate, against which contract conditions, and its findings (CF1...), each compliant, compliant with conditions, non-compliant or not yet assessable, with the evidence. Done when every contract condition has been assessed or is scheduled for a named gate. -->

## Dispensations
<!-- Each dispensation or waiver (DS1...): the finding or condition it departs from, why, the conditions attached, who granted it under which decision right (ARB-D label), and when it expires or is reviewed. Done when every non-compliant finding is fixed, dispensed or an open decision. -->

## Change requests
<!-- Each change request raised during the build (CR1...): what it would change, why, its effect on the target architecture, work package scope or order, and its disposition: accepted within the contract, routed to the phase that owns it (MP, TA, DA, BA or AV), deferred to Phase H, or rejected, with the reason. Done when every request has a disposition or an open decision. -->

## Requirements and constraints
<!-- optional. Each governance requirement (GR1...) or constraint (GC1...) the model should carry: a contract condition, a dispensation's conditions, or a rule the remaining build must meet, and the work package or deliverable it binds. Earlier requirements and constraints are cited by label, not restated. -->

## Open decisions
<!-- Every decision the inputs and the conversation did not settle, one per bullet or table row, starting with the label it concerns (or `Model`), then the question and the role that should decide it. Done when nothing in the document is an unmarked guess. -->
