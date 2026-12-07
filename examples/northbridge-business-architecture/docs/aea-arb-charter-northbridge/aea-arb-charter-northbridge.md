---
title: "Architecture Review Board Charter: Northbridge Financial"
template: aea-arb-charter
version: 1.0.0
label: "Architecture Review Board Charter (TOGAF Preliminary Phase)"
category: architecture
status: draft
created: "2026-12-07"
updated: "2026-12-07"
sources:
  - ../../architecture-vision.md
---

# Architecture Review Board Charter: Northbridge Financial

Northbridge Financial (fictional). Drafted from the Architecture Vision ([architecture-vision.md](../../architecture-vision.md)), whose principles and stakeholders it applies. The vision names no review board, so this draft proposes one and lists everything the vision does not settle under [Open decisions](#open-decisions) with the role that should decide it. It was drafted without a working session.

## Mandate and authority

The board keeps architecture decisions across retail, SME and wealth consistent with the enterprise's principles and with the architecture model, so that an initiative's design can be approved once and not argued line by line. It acts for the Chief Executive, the sponsor named in the vision. Whether it binds or only advises is ARB-D1's open decision.

## Scope

- In scope: initiatives that change a business capability, a value stream, an application or a platform shared by more than one business line; any change to the principles "One customer, one identity" and "Digital first, assisted where needed".
- Out of scope: lending origination and credit decisioning (out of the vision's scope); changes inside one team's system that touch no shared capability, which go to that team's design review.

## Membership

- Chair: Chief Information Officer.
- Standing members: Chief Risk Officer (or Financial Crime Compliance for KYC/AML items), Head of Retail Banking, Head of SME Banking, Head of Wealth, Head of Group Operations.
- Adviser: the chief enterprise architect, who prepares each review from the architecture model and its check report.
- Quorum: the chair and three standing members, one of them from Risk.
- A member whose own unit's proposal is under review takes part but does not decide it.

## Decision rights

- **ARB-D1** Approves architecture visions and roadmaps for in-scope initiatives. Proposed as binding; see open decisions.
- **ARB-D2** Grants or refuses a dispensation from a principle, for a stated period.
- **ARB-D3** Decides which unit owns a disputed capability when the vision leaves it open, such as Identity Verification, and records the decision in the model.
- **ARB-D4** Advises, without deciding, on technology choices inside an approved architecture; those stay with solution design.
- The chair holds the casting vote on ARB-D1 to ARB-D3.

## Review gates

- **ARB-G1** Vision gate: before an initiative's scope is committed. The team brings its Architecture Vision; the board returns approved, approved with conditions, or rejected.
- **ARB-G2** Architecture gate: before a business, application or technology architecture is used for design. The team brings the architecture and a check report with no errors; open questions are tabled with their owners.
- **ARB-G3** Roadmap gate: before work packages are funded. The team brings the migration plan; the board approves the order and the owners of the work packages.
- **ARB-G4** Dispensation gate: whenever a team wants to deviate from a principle.

## Compliance and dispensations

Compliance is judged against the two vision principles and the vision's constraints (AML/CTF Act, identity data in-country, no core banking change). A team requests a dispensation through ARB-G4 with the principle, the reason and the period; the board decides under ARB-D2. Every dispensation is recorded with its expiry and reviewed when it lapses.

## Escalation

A decision the requesting team disputes goes to the Chief Executive, whose decision is final.

## Records and the model

The board's decisions are minuted. A condition that binds the architecture is recorded in the model as a Requirement or Constraint, and an item the board leaves open as an open question naming the role that owns it, so the next review starts from the model.

## Cadence and review

Monthly, with urgent items taken by the chair and two members between meetings. The charter is reviewed after its first year.

## Open decisions

| Label | Question | Decides |
|---|---|---|
| ARB-D1 | Are the board's approvals binding, or advisory to the Chief Executive? | Chief Executive |
| ARB-D3 | Does the board settle the Identity Verification ownership dispute between Group Operations and Financial Crime Compliance, or does the Chief Executive? | Chief Executive |
| Membership | Should Digital Channels (within Technology) sit on the board as a standing member? | Chief Information Officer |
| ARB-G2 | Does a check report with pending warnings but no errors pass the architecture gate? | Chief Information Officer |
