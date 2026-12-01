# Architecture Vision: Digital Customer Onboarding

_Sample input for testing `aea-phase-b-biz-arch`. Northbridge Financial is fictional._

## 1. Context and drivers

Northbridge Financial is a mid-sized financial services firm (about 2,400 staff, 900,000 customers) offering retail banking, SME banking and wealth management.

- **D1 Customer attrition at onboarding.** 38% of applicants abandon account opening before completion; digital-native competitors open accounts in minutes.
- **D2 Regulatory pressure.** The regulator's 2026 review found inconsistent KYC evidence across business lines and requires remediation by Q4 FY27.
- **D3 Cost to serve.** Branch-assisted onboarding costs about 4x the digital channel, and 70% of applications still need manual review.

## 2. Goals and objectives

- **G1 Grow the customer base profitably.**
  - O1.1 Raise the onboarding completion rate from 62% to 85% by end FY27.
  - O1.2 Open a standard retail account in under 10 minutes end to end, 90% of the time, by Q2 FY27.
- **G2 Be compliant by design.**
  - O2.1 Pass the regulator's KYC re-inspection in Q4 FY27 with no material findings.
- **G3 Reduce cost to serve.**
  - O3.1 Cut manual review of applications from 70% to 25% by end FY27.

## 3. Principles and constraints

- **Principle: One customer, one identity.** A customer is verified once and that verification is reused across retail, SME and wealth.
- **Principle: Digital first, assisted where needed.** Every journey can be completed digitally; branches and contact centre assist rather than own the journey.
- **Constraint:** KYC and AML checks must meet the national AML/CTF Act; customer identity data stays in-country.
- **Constraint:** No change to the core banking platform in this initiative.

## 4. Stakeholders

Chief Executive (sponsor), Chief Risk Officer, Head of Retail Banking, Head of SME Banking, Head of Wealth, Head of Group Operations, Chief Information Officer, the regulator.

## 5. Scope

In scope: onboarding of new retail, SME and wealth customers through digital, branch and broker channels. Out of scope: lending origination and credit decisioning, existing-customer servicing.

## 6. Target business capabilities

The business must be able to:

- **Customer Acquisition**, with the sub-capabilities **Lead Management** and **Product Selection & Offer**.
- **Customer Onboarding**, with **Application Capture**, **Identity Verification**, **Customer Due Diligence** (KYC/AML screening and risk rating) and **Account Provisioning**.
- **Customer Information Management**, keeping one verified customer record.
- **Compliance Management**, evidencing KYC for audit and regulators.

## 7. Value stream: Onboard Customer

Stages, in order:

1. **Discover & Choose:** the prospect finds and selects a product.
2. **Apply:** the applicant provides personal or business details and documents.
3. **Verify:** identity and documents are verified and due-diligence screening is run.
4. **Approve:** the application is accepted or referred for review.
5. **Activate:** the account is opened and the customer can transact.

Process note from the current state, for context only: applications today go from the web form to a back-office queue, then a manual identity check, then a sanctions screen, then a supervisor sign-off, each handed over by email.

## 8. Organisation

- **Retail Banking** runs retail acquisition and product offers.
- **SME Banking** runs SME relationships.
- **Wealth Management** runs wealth client acquisition.
- **Group Operations** runs back-office processing, including account provisioning.
- **Financial Crime Compliance** (within Risk) sets KYC/AML policy and runs screening.
- **Digital Channels** (within Technology) runs the website and mobile app.

Ownership of identity verification is disputed: Group Operations performs the checks today, but Financial Crime Compliance argues it should own the capability end to end. SME onboarding is currently handled partly by SME Banking relationship managers and partly by Group Operations.

## 9. Known technology needs (for later phases)

- An identity verification service with document and biometric checks.
- An e-signature capability for account agreements.
- A customer master data store holding the single verified record.
