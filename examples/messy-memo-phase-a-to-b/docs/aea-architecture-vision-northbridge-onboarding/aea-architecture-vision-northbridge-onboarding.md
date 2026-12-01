---
title: "Architecture Vision: Digital Onboarding and KYC"
template: aea-architecture-vision
version: 1.0.0
label: "Architecture Vision (TOGAF Phase A)"
category: architecture
status: draft
created: "2026-11-30"
updated: "2026-11-30"
sources:
  - ../../ceo-memo.md
---

# Architecture Vision: Digital Onboarding and KYC

Northbridge Financial. Commissioned by the CEO's memo "onboarding — we need to fix this" ([ceo-memo.md](../../ceo-memo.md)), addressed to ExCo and the Head of Architecture. This vision was drafted without a working session: everything the memo does not settle is listed under [Open decisions](#open-decisions) with the role that should decide it.

## Context and problem

- Customers who start an application often give up before finishing, and those who finish wait days for an account. Neobanks open accounts in minutes, and the bank is losing younger customers to them.
- The regulator has written that the bank's KYC evidence is inconsistent across retail, business banking and wealth, and has set the end of next financial year as the deadline to fix it, with unspecified consequences if it is missed. Risk holds the letter; this vision has not seen it.
- Most applications are still handled by a person at some point, which keeps onboarding costly.
- Who owns identity checks is disputed: Risk wants to run them centrally; Operations says it already does them well.

**Why now.** The regulator's deadline is fixed, and the CEO must take a plan with real numbers to the board in Q1.

**Cost of doing nothing.** Regulatory consequences after the deadline, continued loss of applicants and younger customers to neobanks, and onboarding costs that stay high. The memo gives no figure for any of these.

## Stakeholders

- **S1** CEO. Commissioned this work and takes the plan to the board in Q1. Cares about fixing onboarding, the regulator's deadline, lower cost and real numbers for the board. Stake: sponsor (whether the CEO signs as sponsor is an open decision).
- **S2** Board. Receives the plan in Q1. Cares about a plan backed by real numbers, and will not accept another core banking replacement. Stake: approver of the plan.
- **S3** ExCo. Addressees of the memo. Concerns not stated. Stake: consulted.
- **S4** Head of Architecture. Asked to turn the memo into a plan. Stake: responsible for the architecture work.
- **S5** Retail Banking. One of the three lines with inconsistent KYC evidence. Concerns not yet heard. Stake: affected, consulted.
- **S6** Business Banking. One of the three lines with inconsistent KYC evidence. Concerns not yet heard. Stake: affected, consulted.
- **S7** Wealth. One of the three lines with inconsistent KYC evidence. Concerns not yet heard. Stake: affected, consulted.
- **S8** Operations. Handles most applications by hand today and says it already runs identity checks well. Stake: affected, consulted.
- **S9** Risk. Holds the regulator's letter and wants to run identity checks centrally. Stake: affected, consulted.
- **S10** CIO. Named by the CEO as someone to consult. Concerns not yet heard. Stake: consulted.
- **S11** Finance. Asked to come back with cost targets. Stake: consulted; owns the cost measures.
- **S12** Regulator. Requires consistent KYC evidence by the end of next financial year. Stake: external authority.
- **S13** Applicants and customers. Want to open an account quickly, end to end on their phone. Stake: affected.
- **S14** Brokers. Bring applicants to the bank; the CEO wants them to help onboarding, not get in its way. Stake: affected.

## Drivers

- **D1** Applicants abandon onboarding. Too many people who start an application give up. Evidence: estimates of a third and of 40% of applicants, neither confirmed; the figure is disputed.
- **D2** Completed applications are slow. Applicants who finish wait days for an account. Evidence: the CEO's statement; no measured figure.
- **D3** Neobanks onboard faster and win younger customers. Neobanks open accounts in minutes, and the bank is losing younger customers to them. Evidence: the CEO's statement; no market figure.
- **D4** Regulator's KYC finding. The regulator's letter says KYC evidence is inconsistent across retail, business banking and wealth, and must be fixed by the end of next financial year. Evidence: the regulator's letter, held by Risk.
- **D5** Onboarding is manual and costly. Most applications are still handled by a person. Evidence: Operations' report to the CEO; no figure.

## Goals

- **G1** Digital onboarding across channels. Customers can complete onboarding end to end on their phone, and branches and brokers help them rather than get in the way. Answers D1, D2, D3.
- **G2** Verify a customer once, reuse it everywhere. KYC evidence is consistent across retail, business banking and wealth, and a verified customer is not verified again. Answers D4.
- **G3** Lower onboarding cost. Fewer applications need a person to handle them. Answers D5.
- **G4** Be the best bank to join in our market. Customer satisfaction with joining the bank goes up. Answers D1, D3.

## Objectives

Under G1:

- **O1.1** Fewer applicants abandon onboarding. Unmeasured: no baseline (a third or 40%), target or date yet.
- **O1.2** Applicants get an account faster than today's wait of days. Unmeasured: no target time or date yet.

Under G2:

- **O2.1** KYC evidence is consistent across retail, business banking and wealth. Measure: the regulator's finding is closed by the end of next financial year; what the regulator will accept as closed is in its letter, which Risk holds.
- **O2.2** Customers verified once are not verified again by another line. Unmeasured: no measure, target or date yet.

Under G3:

- **O3.1** Onboarding costs less, with fewer applications handled by a person. Unmeasured: Finance is to come back with the cost targets.

Under G4:

- **O4.1** Customer satisfaction with onboarding goes up. Unmeasured: the satisfaction measure itself is not chosen.

## Scope

**In scope**

- Onboarding of new customers, from starting an application to an open account, for retail, business banking and wealth.
- Channels: customers' phones (digital, end to end), branches and brokers.
- Identity verification and KYC evidence across the three lines, including reusing one verification everywhere.
- The manual handling of applications in onboarding.

**Out of scope**

- Replacing core banking (C1).
- Credit decisions and the lending programme (C2).

**Edges not yet settled** (see [Open decisions](#open-decisions))

- Whether existing customers opening a further product, in another line, are in scope.
- Whether fixing KYC evidence covers the existing customer book or only new onboarding.
- Whether identity verification for lending applicants is in, given credit decisions are out.

**Time horizon.** The KYC objective is due by the end of next financial year; the plan goes to the board in Q1. No horizon is set for the other objectives.

## Principles

No principles are adopted yet. The memo suggests three candidates for the sponsor and Head of Architecture to adopt, reword or drop (see [Open decisions](#open-decisions)): be "customer-obsessed"; verify a customer once and reuse it everywhere; branches and brokers help the customer, never stand in the way.

## Constraints

- **C1** No core banking replacement. The architecture works with the current core banking platform. Source: the CEO; the bank has just replaced it and will not return to the board for another.
- **C2** Credit decisions are excluded. Lending is a separate programme; this work does not change how credit is decided. Source: the CEO.

## Capabilities in scope

- **CAP1** Customer Onboarding. Taking an applicant from first contact to an open account, through any channel. Serves G1, G3, G4 (O1.1, O1.2, O3.1, O4.1).
- **CAP2** Identity Verification. Establishing that a customer is who they claim to be, to the standard KYC requires. Serves G2, G1 (O2.1, O2.2).
- **CAP3** Customer Identity Management. Keeping a customer's verified identity and KYC evidence so every line can rely on and reuse it. Serves G2 (O2.1, O2.2).

## Risks

Likelihood, impact and the owner of each risk are not yet assessed (see [Open decisions](#open-decisions)).

- The dispute between Risk and Operations over who owns identity checks delays the KYC work past the regulator's deadline.
- The board receives the plan in Q1 without the cost and customer measures it asked for, because Finance's targets and the satisfaction measure are not yet set.
- Neither abandonment figure is reliable, so progress on O1.1 cannot be shown.

## Open decisions

- S1: Is the CEO the sponsor who signs the Statement of Architecture Work, or is it delegated? Decides: CEO.
- S5: What does Retail Banking need from this change? Decides: Head of Retail Banking.
- S6: What does Business Banking need from this change? Decides: Head of Business Banking.
- S7: What does Wealth need from this change? Decides: Head of Wealth.
- S10: What does the CIO need from this change? Decides: CIO.
- O1.1: What is the abandonment baseline (a third or 40%), and what target and date should it reach? Decides: CEO.
- O1.2: What time to open an account should onboarding reach, and by when? Decides: CEO.
- O2.1: What exactly does the regulator's letter require, and on what date does the deadline fall? Decides: Risk.
- O2.2: How is reuse of a verification measured, and to what target and date? Decides: CEO.
- O3.1: What are the cost targets and dates for onboarding? Decides: Finance.
- O4.1: How is customer satisfaction with onboarding measured, and to what target and date? Decides: CEO.
- CAP2: Who owns identity verification: Risk, centrally, or Operations? Decides: CEO.
- model: Are existing customers opening a further product in scope, and does the KYC fix cover the existing customer book? Decides: CEO.
- model: Is identity verification for lending applicants in scope, given credit decisions are out? Decides: CEO.
- model: Which of the candidate principles does the architecture adopt? Decides: Head of Architecture.
- model: What are the likelihood, impact and owner of each risk? Decides: Head of Architecture.

## Target vision

Northbridge onboards a customer in any line, end to end on their phone or with a branch or broker helping, verifies them once and reuses that verification across retail, business banking and wealth, with fewer applications handled by hand, on the current core banking platform and without touching credit decisions. The regulator's KYC finding is closed by the end of next financial year; the other targets wait on the decisions above.

| Goal | Answers | Objectives | Capabilities |
|---|---|---|---|
| G1 Digital onboarding across channels | D1, D2, D3 | O1.1, O1.2 | CAP1, CAP2 |
| G2 Verify once, reuse everywhere | D4 | O2.1, O2.2 | CAP2, CAP3 |
| G3 Lower onboarding cost | D5 | O3.1 | CAP1 |
| G4 Best bank to join | D1, D3 | O4.1 | CAP1 |

```mermaid
flowchart LR
  D1[D1 Abandonment] --> G1
  D2[D2 Slow completion] --> G1
  D3[D3 Neobank speed] --> G1
  D1 --> G4
  D3 --> G4
  D4[D4 Regulator's KYC finding] --> G2
  D5[D5 Manual cost] --> G3
  G1[G1 Digital onboarding] --> O11[O1.1] & O12[O1.2]
  G2[G2 Verify once] --> O21[O2.1] & O22[O2.2]
  G3[G3 Lower cost] --> O31[O3.1]
  G4[G4 Best bank to join] --> O41[O4.1]
```

## Assumptions

- S1: the CEO is recorded as sponsor because the memo commissions the work; who signs is open.
- S2: the board is recorded as the plan's approver because the CEO takes it there in Q1.
- CAP1 to CAP3: the capability names are the architecture's wording of the memo's aims, not the memo's own terms.
