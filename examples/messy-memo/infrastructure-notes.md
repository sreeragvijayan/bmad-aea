_Sample input for testing `aea-phase-d-tech-arch`. Northbridge Financial and every platform named here are fictional._

**From:** Head of Infrastructure
**To:** Head of Architecture
**Re:** onboarding, what it runs on

Quick version, ask if you need more:

Everything we build in-house runs in our own data centre. For the new onboarding app the platform team wants one onboarding platform: a container runtime on a pair of rack servers, so we can lose a server without the journey going down. It would host the onboarding app and the KYC evidence database.

The KYC evidence database is a relational database on that same platform. Risk is firm that KYC evidence stays on bank-controlled hosting: no vendor cloud for that data.

Core banking sits on its own host in the same data centre, unchanged. The onboarding platform talks to it over a dedicated link, not the general LAN.

Online banking already runs on the container runtime, so it moves onto the onboarding platform as well.

What I don't know: where the IDV product runs (I think the vendor hosts it, Risk has the contract), and where CRM lives since Marketing bought it. Someone should find out before we promise anything.

Head of Infrastructure
