---
title: "Migration Plan: Digital Customer Onboarding (business architecture only)"
template: aea-migration-plan
version: 1.0.0
label: "Migration Plan (TOGAF Phases E and F)"
category: architecture
status: draft
created: "2026-12-07"
updated: "2026-12-07"
sources:
  - ../../architecture-vision.md
  - ../../architecture/views/gap-analysis.md
---

# Migration Plan: Digital Customer Onboarding (business architecture only)

Northbridge Financial (fictional). A capability-gap roadmap built on the Phase B gap analysis in `../../architecture/` alone: there is no application or technology architecture yet, so this plans the change in what the business must be able to do, not in systems. The order and dates come from the vision's objectives ([architecture-vision.md](../../architecture-vision.md)). It was drafted without a working session: everything the vision does not settle is under [Open decisions](#open-decisions).

## Context and scope

- Plans the enhanced capabilities, value stream stages, processes and the Digital Channel Operation function of the Phase B gap analysis.
- Horizon: to end FY27. O1.2 (account in under 10 minutes) is due Q2 FY27, O2.1 (KYC re-inspection) Q4 FY27, O1.1 and O3.1 end FY27.
- Out of scope: systems and platforms (Phases C and D are not done), schedules and budgets.

## Gaps consolidated

- **GAP1** Identity checked per line to verified once (PL1 to PL2): Identity Verification, Verify Customer Identity, the Verify stage.
- **GAP2** Web form and back-office queue to digital for every journey (PL1 to PL2): Application Capture, Onboard SME Customer, Digital Channel Operation, the Apply stage.
- **GAP3** Manual, inconsistent screening to consistent due diligence (PL2 to PL3): Customer Due Diligence, Screen Customer for KYC/AML, Compliance Management, the Approve stage.
- **GAP4** Slow provisioning to opening in minutes (PL2 to PL3): Account Provisioning, Provision Account, Customer Onboarding, the Activate stage and the Onboard Customer stream.

## Plateaus

- **PL1** Baseline. Onboarding as the vision's process note describes it: web form, back-office queue, manual identity check per line, manual sanctions screen, emailed hand-offs.
- **PL2** Verified once, applied digitally (Q2 FY27). Customers apply digitally on every journey and are verified once, reused across lines.
- **PL3** Digital, compliant onboarding (end FY27, target). Consistent due diligence passes the re-inspection, and a standard account opens in minutes.

## Work packages

- **WP1** Verify once. One identity verification reused across retail, SME and wealth (GAP1).
- **WP2** Digital application for every journey. Every application completable digitally, with branches, brokers and relationship managers assisting (GAP2).
- **WP3** Consistent due diligence. One KYC/AML screening and risk rating applied consistently, evidenced for the regulator (GAP3).
- **WP4** Fast provisioning. Account provisioning that supports opening in under 10 minutes without changing core banking (GAP4).

## Deliverables

- **DL1** Verification reused across lines (WP1): realizes Identity Verification and Verify Customer Identity.
- **DL2** Digital applications live (WP2): realizes Application Capture and Onboard SME Customer.
- **DL3** Consistent screening in place (WP3): realizes Customer Due Diligence, Screen Customer for KYC/AML and Compliance Management, and meets the AML/CTF Act constraint.
- **DL4** Accounts open in minutes (WP4): realizes Account Provisioning, Provision Account and Customer Onboarding.

## Ownership

- WP2: Digital Channels, which runs the website and app.
- WP3: Financial Crime Compliance, which sets KYC/AML policy and runs screening.
- WP4: Group Operations, which provisions accounts.
- WP1: not settled; it follows the Identity Verification ownership dispute.

## Sequencing and milestones

- WP1, then WP2 and WP3; WP2, then WP4. Applications reuse the shared verification, screening runs on a verified identity, and provisioning in minutes needs a digital application to start from.
- PL1, then PL2 (Q2 FY27), then PL3 (end FY27).
- **IE1** Regulator's KYC re-inspection (Q4 FY27). Follows WP3.

## Coverage

Every enhanced element of the Phase B gap analysis is delivered by a work package, through a deliverable or the gap it closes. Elements whose gap Phase B did not assess (acquisition, lead management, product selection, customer information management) are not planned until it is.

## Open decisions

| Label | Question | Decides |
|---|---|---|
| WP1 | Does Group Operations or Financial Crime Compliance carry out WP1? It follows the Identity Verification ownership dispute. | Chief Executive |
| PL2 | Can a standard account open in under 10 minutes by Q2 FY27 (O1.2) before WP4 is done, or does O1.2 move to end FY27? | Head of Retail Banking |
