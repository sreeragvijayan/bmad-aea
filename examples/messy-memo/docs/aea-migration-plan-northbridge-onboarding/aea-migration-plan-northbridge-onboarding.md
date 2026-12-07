---
title: "Migration Plan: Digital Onboarding and KYC"
template: aea-migration-plan
version: 1.0.0
label: "Migration Plan (TOGAF Phases E and F)"
category: architecture
status: draft
created: "2026-12-07"
updated: "2026-12-07"
sources:
  - ../../transformation-office-notes.md
  - ../../ceo-memo.md
  - ../../cio-landscape-notes.md
  - ../../architecture/views/gap-analysis.md
---

# Migration Plan: Digital Onboarding and KYC

Northbridge Financial. Built on the gap analysis of Phases B to D in `../../architecture/`, from the Transformation Office's note "onboarding, what order we do this in" ([transformation-office-notes.md](../../transformation-office-notes.md)), with the deadlines in the CEO memo and the CIO's notes. It was drafted without a working session: everything the notes do not settle is listed under [Open decisions](#open-decisions) with the role that should decide it.

## Context and scope

- Plans the change for CAP1 Customer Onboarding, CAP2 Identity Verification and CAP3 Customer Identity Management, across the business, application and technology architectures.
- Horizon: from now to the end of next financial year for the regulatory work (MC1), and beyond it for the digital journey. No dates finer than that are set.
- Out of scope: schedules, budgets and team plans (the programme), and the solution design of each work package (System Architect).
- The roadmap goes to the board in Q1 (IE1).

## Gaps consolidated

- **GAP1** Scattered KYC evidence to one record (PL1 to PL2): DE1 KYC Evidence Record (enhanced), DC1 KYC Evidence Store (new), DC2 Operations KYC Spreadsheet (eliminated), KYC Evidence Keeping (enhanced), AP5 IDV Product (enhanced), CAP3 (enhanced), the Verify Identity stage (enhanced).
- **GAP2** Checks per line to one verification (PL1 to PL2): CAP2 (enhanced), Identity Checking (enhanced), the Identity Verification service (new), AS2 Identity Check (enhanced), AP2 Identity Verification (enhanced), Operations (enhanced).
- **GAP3** No in-house application platform to the onboarding platform (PL1 to PL2): TS1 Application Hosting, TS2 Relational Data Service, LT1 Container Runtime, PT1 Onboarding Platform, DV1 Rack Server (all new).
- **GAP4** Manual onboarding to digital onboarding (PL2 to PL3): CAP1 (enhanced), Digital Self-Service Onboarding (new), Manual Application Handling (enhanced), AP1 Digital Onboarding (new), AS1 Application Capture (new), AP6 Online Banking (enhanced), the Account Opening service (enhanced), the Start Application and Open Account stages (enhanced), AP7 Wealth Onboarding Tool (eliminated).

AS3 KYC Evidence Retrieval (new) belongs with GAP1 and is delivered by WP2.

## Plateaus

- **PL1** Baseline. Onboarding as today: manual handling, checks run per line, KYC evidence split across the IDV product, the Operations spreadsheet and each line's copies, and the Wealth tool.
- **PL2** One KYC record. The onboarding platform is live, every line reads KYC evidence from one store and identity is verified once; the spreadsheet is gone. The bank could stop here and meet the regulator.
- **PL3** Digital onboarding (target). Applicants complete onboarding on their phone end to end, branches and brokers assist, and the Wealth tool is switched off.

## Work packages

- **WP1** Onboarding platform. Stand up the bank-hosted platform the KYC store and the digital journey need (GAP3). Build on the existing container runtime.
- **WP2** KYC evidence store. Create one store, migrate the evidence into it and retire the Operations spreadsheet (GAP1).
- **WP3** Single identity verification. Verify each customer once and reuse the result across retail, business banking and wealth (GAP2). Reuse the licensed IDV product.
- **WP4** Digital onboarding journey. The end-to-end journey on the phone, using the shared identity check (GAP4).
- **WP5** Wealth tool retirement. Switch off the Wealth onboarding tool once the journey covers wealth customers (GAP4).

## Deliverables

- **DL1** Onboarding platform live (WP1): realizes TS1, TS2, LT1 and PT1.
- **DL2** KYC evidence store live (WP2): realizes DC1, DE1, AS3 and CAP3, and meets RQ1 (one store).
- **DL3** Identity verified once (WP3): realizes AP2, AP5, AS2, the Identity Verification service and CAP2.
- **DL4** Digital onboarding live (WP4): realizes AP1, AS1, AP6, the Digital Self-Service Onboarding and Manual Application Handling processes, the Account Opening service and CAP1, and meets G1 (onboarding end to end on the phone).
- **DL5** Wealth tool switched off (WP5): marks PL3 reached.

## Ownership

- WP2: Operations, who keep the evidence today (inferred from the note).
- WP4: Retail Banking.
- WP5: Wealth.
- WP1 and WP3: not settled (see open decisions).

## Sequencing and milestones

- **IE1** Board approves the roadmap (Q1). Starts WP1.
- WP1, then WP2, then WP3, then WP4, then WP5. The KYC store needs the bank-hosted platform (TC1), the shared verification needs the store, and the digital journey reuses the shared check. WP4 also needs WP1's hosting.
- **IE2** KYC remediation complete. Follows WP3 and marks PL2 reached; due by the end of next financial year (MC1).
- **IE3** Wealth vendor contract ends (next year). Starts WP5.
- PL1, then PL2, then PL3.

## Requirements and constraints

- **MC1** KYC remediation complete by the end of next financial year. Source: the regulator's letter, through the CEO memo. Met by WP2 and WP3.

## Coverage

Every new and enhanced element of Phases B to D is delivered by a work package, through a deliverable or through the gap the work package closes. The Operations unit, the business functions, the value stream stages and the rack server have no deliverable of their own and are covered through GAP1 to GAP4.

## Open decisions

| Label | Question | Decides |
|---|---|---|
| WP1 | Which unit builds and runs the onboarding platform? The platform team is not its own unit in the model. | CIO |
| WP3 | Does Risk or Operations carry out single identity verification? It follows the open question on who owns identity checks. | CEO |
| IE1 | Does the board approve the roadmap in Q1 before Finance has set the cost targets? | Chief Financial Officer |
| WP5 | Can the Wealth tool go when the contract ends, if WP4 does not yet cover wealth customers by then? | Head of Wealth |
