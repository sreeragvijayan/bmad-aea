---
title: "Statement of Architecture Work: Digital Onboarding and KYC"
template: aea-statement-of-architecture-work
version: 1.0.0
label: "Statement of Architecture Work (TOGAF Phase A)"
category: architecture
status: draft
created: "2026-11-30"
updated: "2026-11-30"
sources:
  - ../aea-architecture-vision-northbridge-onboarding/aea-architecture-vision-northbridge-onboarding.md
  - ../../ceo-memo.md
---

# Statement of Architecture Work: Digital Onboarding and KYC

This statement contracts the architecture work implied by the [Architecture Vision](../aea-architecture-vision-northbridge-onboarding/aea-architecture-vision-northbridge-onboarding.md), and cites it by label. It was drafted without the sponsor or the architecture team present, so no date, team member or budget below has been agreed. Everything still to agree is listed under [Sign-off](#sign-off) with the role that settles it.

## Request and background

- **Requested by:** the CEO, in a memo to ExCo and the Head of Architecture after a board session: "Can architecture turn this into a proper plan?"
- **Why:** applicants abandon onboarding (D1), completed applications are slow (D2), neobanks are winning younger customers (D3), the regulator has found the bank's KYC evidence inconsistent (D4), and onboarding is manual and costly (D5).
- **Goals served:** digital onboarding across channels (G1), verify once and reuse everywhere (G2), lower onboarding cost (G3), best bank to join (G4).
- **Why now:** the CEO takes a plan with real numbers to the board in Q1, and the regulator's deadline is the end of next financial year (O2.1).

## Scope

The engagement covers the whole of the vision's scope: G1 to G4, their objectives O1.1 to O4.1, and capabilities CAP1 to CAP3, for retail, business banking and wealth, across phone, branch and broker channels.

**Left out, as in the vision:** core banking replacement (C1); credit decisions and the lending programme (C2).

**Not yet settled:** the vision's scope edges (existing customers taking a further product, the existing customer book, KYC for lending applicants) are open decisions for the CEO. This statement follows whatever they decide.

## Approach

| ADM phase | Runs in this engagement | Reason |
|---|---|---|
| Preliminary | Not decided | Whether the bank's architecture principles and governance are already in place is not known. |
| A: Architecture Vision | Yes, in progress | The vision is drafted; its open decisions are still to settle. |
| B: Business Architecture | Yes | Models the capabilities in scope, value streams, ownership and gaps from the vision. |
| C: Information Systems Architectures | Not decided | Needed if the board plan must say which systems change; for the sponsor to decide. |
| D: Technology Architecture | Not decided | As for C, within C1 (no core banking replacement). |
| E: Opportunities and Solutions | Not decided | Needed if the board's "real numbers" include a costed roadmap; for the sponsor to decide. |
| F to H | Not decided | Migration planning, implementation governance and change management follow only if E runs. |

## Deliverables

| Deliverable | ADM phase | Format |
|---|---|---|
| Architecture Vision | A | Document, plus the motivation and strategy layers of the architecture model |
| Statement of Architecture Work | A | Document (this one) |
| Business Architecture: capability map, value streams, capability ownership, gap analysis | B | Model layers, rendered views, ArchiMate exchange file |
| Deliverables of C to H | C to H | Not defined until the sponsor decides which of those phases run |

## Roles and responsibilities

| Role | Architecture Vision | Statement of Architecture Work | Business Architecture (B) |
|---|---|---|---|
| CEO, sponsor (S1) | Accountable | Accountable, signs | Accountable |
| Head of Architecture (S4) | Responsible | Responsible | Responsible |
| Architecture review board | Consulted, judges | Informed | Approves |
| Retail Banking, Business Banking, Wealth (S5 to S7) | Consulted | Informed | Consulted |
| Operations, Risk (S8, S9) | Consulted | Informed | Consulted |
| CIO (S10) | Consulted | Informed | Consulted |
| Finance (S11) | Consulted, sets cost targets (O3.1) | Informed | Informed |
| Board (S2) | Informed, through the Q1 plan | Informed | Informed |

Whether the CEO is the sponsor, whether the bank has an architecture review board and who sits on it, and who in the architecture team does the work are open (see [Sign-off](#sign-off)).

## Plan

| Milestone | Date | Depends on |
|---|---|---|
| Architecture Vision drafted | 2026-11-30 (done) | CEO memo |
| Vision's open decisions settled | Not agreed | The CEO, Risk, Finance and line heads answering them |
| Statement of Architecture Work signed | Not agreed | Sponsor named; approach and plan agreed |
| Phase B Business Architecture complete | Not agreed | Vision settled; ownership of identity verification decided (CAP2) |
| Plan to the board | Q1, as the CEO requires; exact date not set | Phase B; Finance's cost targets (O3.1); the other objectives' measures |
| Regulator's KYC finding closed | End of next financial year (O2.1) | Outside this engagement's delivery; the architecture must support it |

## Risks

| Risk to the architecture work | Owner | Mitigation |
|---|---|---|
| Risk and Operations dispute ownership of identity checks, stalling Phase B ownership of CAP2. | Head of Architecture | Put the decision to the CEO early, as the vision's open decision on CAP2. |
| The regulator's letter is held by Risk and not yet seen, so O2.1's acceptance is unknown. | Head of Architecture | Request the letter from Risk before Phase B. |
| Five stakeholder groups (S5 to S7, S10, ExCo) have not yet been heard. | Head of Architecture | Hold the consultations the CEO asked for before settling the vision. |
| The architecture team's capacity is unknown. | Head of Architecture | Confirm the team before the plan's dates are agreed. |

## Acceptance criteria

| Deliverable | Accepted when | By |
|---|---|---|
| Architecture Vision | Every goal traces to a driver and every objective has a measure or an owner for one; the model check for Phase A shows no errors and the model lines up with the vision; the sponsor confirms it. | Sponsor, then the architecture review board |
| Statement of Architecture Work | The sponsor signs it, with no item left open under Sign-off that blocks the plan. | Sponsor |
| Business Architecture (B) | The model check for Phase B shows no errors; every capability in scope has one owner or an open question naming who decides; the review board approves it. | Architecture review board |

## Sign-off

Not signed. Sponsor and architecture lead: open until the items below are settled.

Open items:

- Who signs as sponsor: the CEO, or a delegate? Settles: CEO.
- Which of the Preliminary phase and phases C to H this engagement runs. Settles: sponsor, with the Head of Architecture.
- Whether an architecture review board exists for this work, and who sits on it. Settles: Head of Architecture.
- Who in the architecture team does the work, and their capacity. Settles: Head of Architecture.
- Dates for every milestone except the vision draft, including which Q1 the board meeting falls in and its date. Settles: CEO, with the Head of Architecture.
- Budget for the architecture work: the memo names none. Settles: sponsor.
- The vision's open decisions, each with its own deciding role, listed in the vision.

## Assumptions

- Phases A and B are taken as committed because the vision exists and Phase B is the module's next step; the CEO's memo names no phases.
- The RACI rows other than the CEO and the Head of Architecture are inferred from the memo's list of whom to consult, not agreed with those groups.
- The Head of Architecture is taken as owner of the risks to the architecture work, as the role the memo asked to produce the plan.
- Acceptance criteria reuse the module's Phase A and Phase B check bars; the sponsor has not agreed them.
