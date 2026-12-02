---
title: "Information Systems Architecture: Digital Onboarding and KYC"
template: aea-information-systems-architecture
version: 1.0.0
label: "Information Systems Architecture (TOGAF Phase C)"
category: architecture
status: draft
created: "2026-12-02"
updated: "2026-12-02"
sources:
  - ../../cio-landscape-notes.md
  - ../aea-architecture-vision-northbridge-onboarding/aea-architecture-vision-northbridge-onboarding.md
---

# Information Systems Architecture: Digital Onboarding and KYC

Northbridge Financial. Built on the Architecture Vision and the Phase B business architecture in `../../architecture/`, from the CIO's notes "onboarding, the systems side" ([cio-landscape-notes.md](../../cio-landscape-notes.md)). It was drafted without a working session: everything the notes do not settle is listed under [Open decisions](#open-decisions) with the role that should decide it.

## Context and scope

- In scope: the applications and data behind CAP1 Customer Onboarding, CAP2 Identity Verification and CAP3 Customer Identity Management, for retail, business banking and wealth.
- Out of scope: credit decisions (C2), any core banking replacement (C1), API contracts, data schemas, microservices and hosting (solution architecture and Phase D).
- Inputs read: the CIO's notes, the Architecture Vision, and the Phase B model (processes, functions, services and the KYC Evidence business information).

## Data entities

- **DE1** KYC Evidence Record. A customer's identity evidence and verification result, held once and reused by every line. Holds Phase B's KYC Evidence.
- **DE2** Customer. A customer's details as the bank holds them. No Phase B business information covers it (see open decisions).
- **DE3** Account Application. An applicant's application from first capture to account setup. No Phase B business information covers it (see open decisions).

## Data components

- **DC1** KYC Evidence Store. The one logical store of KYC Evidence Records every line reads from.
- **DC2** Operations KYC Spreadsheet. The shared spreadsheet that holds part of the evidence today; a physical form of DC1, to be retired.

## Logical applications

- **AP1** Digital Onboarding. Captures and progresses an application through any channel: phone, branch, and later brokers. Supports CAP1.
- **AP2** Identity Verification. Checks identity once and keeps and serves the evidence. Supports CAP2 and CAP3.
- **AP3** Core Banking. Sets up accounts and holds the customer record. Unchanged (C1).
- **AP4** Customer Relationship Management. Keeps customer contact details and sends the welcome email; its place in onboarding is unclear.

## Physical applications

- **AP5** IDV Product. The licensed identity verification product; implements AP2.
- **AP6** Online Banking. The in-house app and website; its onboarding form implements AP1 today.
- **AP7** Wealth Onboarding Tool. The vendor tool Wealth uses; contract ends next year.

## Application services

- **AS1** Application Capture. Takes an application from the applicant or the branch. Delivered by AP1 through AF2.
- **AS2** Identity Check. Checks a customer's documents and face to the KYC standard. Delivered by AP2.
- **AS3** KYC Evidence Retrieval. Gives every line the evidence already held for a customer. Delivered by AF1.
- **AS4** Account Setup. Opens the account in core banking. Delivered by AP3.

## Functions and processes

- **AF1** Evidence Management. Performed by AP2: stores, updates and serves KYC Evidence Records. Delivers AS3.
- **AF2** Application Capture. Performed by AP1: records the application. Delivers AS1.

## Interfaces

- **IF1** Mobile Channel. The online banking app's onboarding journey; offered by AP6, exposes AS1.
- **IF2** Branch Workstation. The screen branch staff use; offered by AP1, exposes AS1.

## Business support

- AS1 serves Digital Self-Service Onboarding and Assisted Onboarding.
- AS2 serves Identity Checking and Digital Self-Service Onboarding.
- AS3 serves KYC Evidence Keeping.
- AS4 serves Digital Self-Service Onboarding, Assisted Onboarding and Manual Application Handling.
- AP1 delivers CAP1; AP2 delivers CAP2 and CAP3. AP1 uses AS2, and passes applications to AP2 and AP3.

## Data access

- AP2 reads and writes DE1; AF1 reads it.
- AP3 writes DE2; AP4 reads it.
- AF2 writes DE3; AP3 reads it.

## Ownership

- Retail Banking owns AP1 and AP6 (Retail runs online banking).
- Risk owns AP2 and AP5 (Risk holds the IDV contract and licence; Operations use it day to day).
- Operations owns AP3 (Operations run core banking day to day).
- Wealth owns AP7 until it is retired.
- AP4: owner unknown (see open decisions).

## Requirements and constraints

- **RQ1** Every line reads KYC evidence from one store. Source: the CIO. Met by AP2. Refines the vision's requirement for one reusable KYC record, which DE1 meets.
- C1 (no core banking replacement) is met by keeping AP3 unchanged.

## Baseline and target

- AP1 new; AP2 enhanced (one evidence store, reused); AP3 unchanged; AP4 not assessed.
- AP5 enhanced (keeps all evidence, not some); AP6 enhanced (full mobile journey); AP7 eliminated.
- AS1 new; AS2 enhanced; AS3 new; AS4 unchanged.
- DE1 enhanced (from scattered copies to one record); DE2 and DE3 not assessed.
- DC1 new; DC2 eliminated.

## Open decisions

- DE2: Is core banking or CRM the master for customer data, and which Phase B business information does the Customer entity hold? Decides: CIO.
- DE3: Phase B has no business information for the account application; should it add one? Decides: Head of Architecture.
- AP4: Who owns CRM, and which onboarding capability, if any, does it support? Decides: CIO.
- Model: Do brokers get their own channel into AP1, or keep emailing documents? Decides: Head of Retail Banking.
