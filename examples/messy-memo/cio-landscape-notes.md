_Sample input for testing `aea-phase-c-info-systems`. Northbridge Financial and every system named here are fictional._

**From:** CIO
**To:** Head of Architecture
**Re:** onboarding, the systems side (sorry this is long)

Hi,

You asked what we've actually got. Off the top of my head, so check with the teams:

Online banking is the app plus the website, built in-house, Retail runs it. "Onboarding" today is really just a web form inside it that drops the application into a queue for Ops. Customers can't finish on the phone, they get an email asking them to come into a branch or post documents. Retail wants a proper mobile journey in it.

Wealth has their own onboarding tool from a small vendor. Contract ends next year and frankly nobody will miss it. If the new journey covers wealth customers we turn it off.

Identity checks run through the IDV product we license. Ops are the ones using it day to day but Risk holds the contract and the licence, so Risk owns it on paper. It does the document and face check fine. The problem is the evidence: some of it stays in the IDV product, and the rest ends up in a shared spreadsheet Ops keep (yes, a spreadsheet, the regulator would love that). Business Banking and Wealth each keep their own copies. I want one place for KYC evidence that every line reads from, and I want the spreadsheet gone.

Core banking: new, do not touch, CEO has been very clear. Ops run it day to day. Account setup has to go through it and it's where the customer record really lives. I think. CRM also keeps customer details. Marketing bought CRM years ago and I honestly don't know who owns it now, or what it's for in onboarding beyond sending the welcome email. Someone needs to decide which one is the master for customer data.

Branch staff use the branch workstation, which is just a screen on top of the onboarding queue. Brokers email us PDFs, which is not great.

What I'd want from this:
- one onboarding application that the phone, the branch and (one day) brokers all use
- verify once, keep the evidence in one place, reuse it across retail, business banking and wealth
- no new core, everything plugs into the one we have
- don't let anyone sneak in a full microservices rebuild, that's a solution conversation for later

Happy to go through it properly next week.

CIO
