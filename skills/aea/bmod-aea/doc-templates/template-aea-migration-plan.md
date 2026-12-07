---
title: ""
template: aea-migration-plan
version: 1.0.0
label: "Migration Plan (TOGAF® Phases E and F)"
category: architecture
description: "TOGAF Phases E and F: the opportunities and solutions that close the gaps of Phases B to D, grouped into work packages with their deliverables, sequenced through transition architectures (plateaus) and milestones, with who carries each out."
not_for: "Project schedules, budgets, sprint plans or resource plans (programme and delivery management); solution design, cutover runbooks or technology selection for one work package (Winston, `bmad-agent-architect`); the gap analysis itself (Phases B to D own each element's `gap`)."
agents: [aea-phase-ef-migration]
mode: freeform
facilitation_order: [context-and-scope, gaps-consolidated, plateaus, work-packages, deliverables, ownership, sequencing-and-milestones, requirements-and-constraints, coverage, open-decisions]
status: draft
created: ""
updated: ""
---

<!-- purpose: Settle how the enterprise gets from the baseline to the target the earlier phases described: which units of change close which gaps, what each one delivers, who carries it out, through which stable intermediate states and in what order, so the review board can approve the roadmap and each work package can be handed to solution design with its scope already agreed. -->

<!-- stance:
  - The user and the sponsors they consult hold priorities, funding appetite and dependencies; you hold the TOGAF Phase E and F method. Mine the gap analysis and candidate roadmap components of Phases B to D, the Statement of Architecture Work and any programme or portfolio notes before asking, then ask a question or two at a time.
  - Start from the gaps, not from projects the organisation already wants to run: a work package that closes no gap is named as such and asked about, and a new or enhanced element no work package delivers is a hole in the plan.
  - A transition architecture is a state the enterprise could stop at and still operate; one that could not is a milestone, not a plateau.
  - Order by dependency and value, and say why; a sequence the input does not settle becomes an open decision naming who should settle it.
-->

<!-- opening: The inputs to read first (the gap analysis and its candidate roadmap components, the Architecture Vision and Statement of Architecture Work, programme or portfolio notes), and who approves the roadmap. Then one question: which change has to land first because everything else depends on it. -->

<!-- inputs: The Phase B-D gap analysis and candidate roadmap components; the Architecture Vision, its objectives and constraints; the Statement of Architecture Work; programme, portfolio or funding notes. Only the user knows the priorities, the funding horizon, the hard deadlines and which organisation will carry out each piece of work. -->

<!-- writing:
  - Every item starts with a short bold label that never changes once used: PL1 (plateau: baseline, transition or target), GAP1 (gap between two plateaus), WP1 (work package), DL1 (deliverable), IE1 (implementation event or milestone), MR1 (migration requirement), MC1 (migration constraint). The model cites these labels, so a renamed item keeps its label.
  - Cite Phase A to D items by their own labels or names (CAP3, AP4, TS1, "KYC Engine") rather than restating them.
  - State each work package's purpose in one sentence, the gaps it closes, what it delivers, who carries it out, what must come before it, and what it unlocks.
  - Stay at enterprise level: no dates finer than a quarter, no budgets, no team plans and no solution design. Record any the input raises as a requirement, a constraint or an open decision for the programme or for solution design.
-->

<!-- done when: The review board can see every new or enhanced element of Phases B to D delivered by a work package or named as an open decision, every work package with at least one deliverable and someone to carry it out, every plateau a state the enterprise could operate in, the order of plateaus and work packages with the reason for it, every gap between two named plateaus, and every decision still open naming who decides it. -->

# {title}

## Context and scope
<!-- The architecture this plans for (vision, Phases B to D), the horizon, the inputs read, and who approves the roadmap. Done when a reader knows what is being migrated and over what period. -->

## Gaps consolidated
<!-- The gaps of Phases B to D brought together, citing each element by label or name with its gap value. Group related ones; name each group that becomes a Gap element (GAP1...) with the two plateaus it lies between. Done when every new, enhanced or eliminated element is in a group or named as out of scope. -->

## Plateaus
<!-- Each plateau (PL1...): baseline, each transition architecture and the target, with what holds in it and why the enterprise could operate there. Done when the plateaus are in order. -->

## Work packages
<!-- Each work package (WP1...): its purpose, the gaps it closes, and the solution approach in a sentence (reuse, buy, build, retire), without designing it. -->

## Deliverables
<!-- Each deliverable (DL1...): what a work package produces, and the target element or plateau it brings about. Done when every work package has at least one. -->

## Ownership
<!-- Who carries out each work package: an organization unit, actor or role from Phase B. Done when each has one or an open decision. -->

## Sequencing and milestones
<!-- The order of work packages and plateaus, with the reason (dependency, value, risk, a constraint); each milestone or external event (IE1...) that starts or follows a work package or marks a plateau reached. Quarters at most. -->

## Requirements and constraints
<!-- optional. Each migration requirement (MR1...) or constraint (MC1...): a rule the migration must meet, such as no outage at cutover or a regulatory deadline, and the work package or deliverable that meets it. Earlier constraints are cited by label, not restated. -->

## Coverage
<!-- Which new or enhanced elements no work package delivers yet, and why. Done when each is delivered, deferred with a reason, or an open decision. -->

## Open decisions
<!-- Every decision the inputs and the conversation did not settle, one per bullet or table row, starting with the label it concerns (or `Model`), then the question and the role that should decide it. Done when nothing in the document is an unmarked guess. -->
