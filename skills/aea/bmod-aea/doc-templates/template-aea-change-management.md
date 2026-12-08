---
title: ""
template: aea-change-management
version: 1.0.0
label: "Architecture Change Management (TOGAF® Phase H)"
category: architecture
description: "TOGAF Phase H: what operating the architecture shows (drift from the target, value and capability realized or not) and each architecture change request triaged as incremental evolution, a targeted update to the phase that owns it, or the trigger for a new ADM cycle, with who decides each."
not_for: "Build-time compliance of a work package still being delivered (`aea-implementation-governance`); incident, problem or IT service change management for one system; product backlogs or release plans; the new cycle's vision itself (`aea-architecture-vision`); solution design for a change (Winston, `bmad-agent-architect`)."
agents: [aea-phase-h-change-mgmt]
mode: freeform
facilitation_order: [context-and-scope, drift-observations, value-realization, change-requests, triage, requirements-and-constraints, open-decisions]
status: draft
created: ""
updated: ""
---

<!-- purpose: Settle whether the architecture the enterprise is now operating still serves its drivers and goals, and what to do about each change pressing on it: absorb it as incremental evolution, send it to the phase that owns the affected part of the model, or start a new ADM cycle, so the board decides change deliberately rather than by accumulation. -->

<!-- stance:
  - The user and the business and operational stakeholders they consult hold the real-world signals: what drifted, what value arrived, what is now asked for; you hold the TOGAF Phase H method. Mine the model and its views, the Architecture Vision's goals and outcomes, the Migration Plan, Phase G's governance records and any operational, performance or strategy notes before asking, then ask a question or two at a time.
  - Measure against the model: drift is a difference between what operates and a named target element, plateau, requirement or principle, and value is judged against a named goal or outcome.
  - Triage by impact, not by size of request: a change that alters no element is incremental; one that alters a phase's elements goes back to that phase; one that changes drivers, goals, scope or principles triggers a new cycle.
  - A trigger the input does not settle becomes an open decision naming who should decide it; never start a new cycle by default.
-->

<!-- opening: The inputs to read first (the model's views, the Architecture Vision's goals and outcomes, the Migration Plan and Phase G's governance records, operational and strategy notes), and who decides on architecture change. Then one question: what has changed in the business or its technology since the target was approved that the model does not yet show. -->

<!-- inputs: The current model and its views; the Architecture Vision's drivers, goals and outcomes; the Architecture Principles; the Migration Plan; Phase G's contracts, dispensations and change requests; operational, performance, value or strategy notes. Only the user knows what the enterprise now operates, which benefits arrived, and who may authorise a new ADM cycle. -->

<!-- writing:
  - Every item starts with a short bold label that never changes once used: DR1 (drift observation), VR1 (value-realization observation), CR1 (architecture change request), CT1 (triage decision), HR1 (change requirement), HC1 (change constraint). The model cites these labels, so a renamed item keeps its label.
  - Cite earlier items by their own labels (G2, O1, PR3, CAP3, AP4, TS1, WP2, PL2, DS1) rather than restating them.
  - Give each change request one triage outcome: incremental evolution (no model change, or one this phase records), targeted update (name the phase: PR, AV, BA, DA, TA, MP or IG), or new ADM cycle (name what triggers it), with the reason.
  - Stay at enterprise level: no incident tickets, release notes or solution designs. Record any the input raises as a requirement, a constraint or an open decision for the owning team.
-->

<!-- done when: The review board can see every drift observation tied to the target element, plateau, requirement or principle it departs from; every value observation tied to the goal or outcome it measures; every change request with one triage outcome, the phase or cycle it goes to and the reason; whether a new ADM cycle is recommended and what triggers it; and every decision still open naming who decides it. -->

# {title}

## Context and scope
<!-- The architecture under change management (which plateau the enterprise has reached), the period reviewed, the inputs read, and who decides on architecture change and on starting a new cycle. Done when a reader knows what is being reviewed and by whom. -->

## Drift observations
<!-- Each drift observation (DR1...): what operates differently from the model, the target element, plateau, requirement or principle it departs from (by label), the evidence, and whether it is tolerated, to be corrected, or a sign the target is wrong. Done when each has an assessment or an open decision. -->

## Value realization
<!-- Each value observation (VR1...): the goal, outcome or capability it measures (by label), what was expected, what has been realized, and the evidence. Done when every goal or outcome the plateau reached was meant to deliver has an observation, or is named as not yet measurable. -->

## Change requests
<!-- Each architecture change request (CR1...): who raised it, what it asks for, the driver behind it (new regulation, strategy, technology, a drift or value observation by label, a Phase G change request deferred here), and the elements it would touch. -->

## Triage
<!-- Each triage decision (CT1...): the change request it disposes of, the outcome (incremental evolution, targeted update to a named phase, or new ADM cycle), the reason, and who decided. End with whether a new ADM cycle is recommended, what triggers it, and the Request for Architecture Work it would start from. Done when every change request has one outcome or an open decision. -->

## Requirements and constraints
<!-- optional. Each change requirement (HR1...) or constraint (HC1...) the model should carry now: a rule the evolving architecture must meet, and the element or work package it binds. Earlier requirements and constraints are cited by label, not restated. -->

## Open decisions
<!-- Every decision the inputs and the conversation did not settle, one per bullet or table row, starting with the label it concerns (or `Model`), then the question and the role that should decide it. Done when nothing in the document is an unmarked guess. -->
