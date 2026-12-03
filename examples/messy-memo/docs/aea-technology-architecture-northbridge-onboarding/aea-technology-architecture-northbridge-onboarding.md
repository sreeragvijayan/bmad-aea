---
title: "Technology Architecture: Digital Onboarding and KYC"
template: aea-technology-architecture
version: 1.0.0
label: "Technology Architecture (TOGAF Phase D)"
category: architecture
status: draft
created: "2026-12-02"
updated: "2026-12-02"
sources:
  - ../../infrastructure-notes.md
  - ../aea-information-systems-architecture-northbridge-onboarding/aea-information-systems-architecture-northbridge-onboarding.md
---

# Technology Architecture: Digital Onboarding and KYC

Northbridge Financial. Built on the Information Systems Architecture and the model in `../../architecture/`, from the Head of Infrastructure's notes "onboarding, what it runs on" ([infrastructure-notes.md](../../infrastructure-notes.md)). It was drafted without a working session: everything the notes do not settle is listed under [Open decisions](#open-decisions) with the role that should decide it.

## Context and scope

- In scope: the platforms under the Phase C applications for CAP1 Customer Onboarding, CAP2 Identity Verification and CAP3 Customer Identity Management.
- Out of scope: server sizing, network addressing, configuration and deployment pipelines (solution and infrastructure design).
- Inputs read: the Head of Infrastructure's notes, the Information Systems Architecture and the Phase C model.

## Technology services

- **TS1** Application Hosting. Runs the bank's in-house applications in containers.
- **TS2** Relational Data Service. Keeps structured data, such as the KYC evidence, on bank-controlled hosting.
- **TS3** Core Banking Hosting. Runs the core banking platform as it runs today.

## Application support

- TS1 serves AP1 Digital Onboarding, AP2 Identity Verification and AP6 Online Banking.
- TS2 serves AP1 Digital Onboarding and AP2 Identity Verification.
- TS3 serves AP3 Core Banking.
- AP4 CRM and AP5 IDV Product: hosting not known (see open decisions). AP7 Wealth Onboarding Tool is being eliminated and gets no platform.

## Logical technology components

- **LT1** Container Runtime.
- **LT2** Relational Database Engine.
- **LT3** Core Banking Platform Software.

## Physical technology components

- **PT1** Onboarding Platform. Hosts LT1 and bundles LT2, in the bank's data centre.
- **PT2** Core Banking Host. Hosts LT3, unchanged.

## Devices

- **DV1** Rack Server. The pair of servers PT1 is built from.

## Technology functions

- **TF1** Workload Scheduling. Places and restarts containers on PT1; it delivers TS1.

## Service delivery

- TS1 by TF1. TS2 by LT2. TS3 by PT2.

## Artifacts

- **AR1** Digital Onboarding Image. The deployable form of AP1, deployed on PT1.
- **AR2** KYC Evidence Schema. The deployable form of DE1, deployed on LT2.

## Networks

- **NW1** Data Centre LAN. Connects PT1 and PT2.
- **NW2** Core Banking Link. The dedicated link from PT1 to PT2.

## Requirements and constraints

- **TR1** The onboarding platform survives the loss of one server. Met by PT1.
- **TC1** KYC evidence stays on bank-controlled hosting. Met by TS2.
- Phase B's "Accounts are opened on the current core banking platform" is met by PT2; Phase C's RQ1 (one KYC store) is met by TS2.

## Baseline and target

- New: TS1, TS2, LT1, PT1, DV1, TF1, AR1, AR2, NW2.
- Unchanged: TS3, LT3, PT2, NW1.
- Not assessed: LT2 (the notes do not say whether a relational engine is already licensed).

## Open decisions

- **AP5** Is the IDV product hosted by the vendor, and does that meet TC1 for the evidence it keeps? Risk.
- **AP4** Where is CRM hosted, and who runs it? CIO.
- **LT2** Which relational database engine, and is it already licensed? Head of Infrastructure.
