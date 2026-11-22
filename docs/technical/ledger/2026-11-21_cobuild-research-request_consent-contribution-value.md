# Filed: CoBuild Montana's research request to Lemma (consent, contribution and shared value, with the CRM addendum)

**Filed by R1, 21 November 2026, through the Steward.** Source: `cobuild-site/docs/lemma-research-request.md` (CoBuild's repository, under `iM/activeProjects/ownYourSystemsDesign/`), sha256 prefix `a50f51499225a405`. **This copy is the version Lemma works from; CoBuild's file is the original, and if it changes again, refile it here.** Worked as **PC-64**, walk item (c) in `docs/coordination/SPRINT_STATUS.md`. **The text below is CoBuild's, reproduced exactly.** Lemma's answers go to `corpus/syntheses/`; only ratified nodes may be cited in anything CoBuild publishes.

---

# Research request to Lemma: consent, contribution, and shared value

*From CoBuild Montana, for the Lemma research team. Draft 2, 21 November 2026. Replaces the request of 21 November that asked only for engagement analytics and privacy practice.*

## What we are asking for, in one paragraph

CoBuild is designing its own member and communications platform (the "Hub") and wants its data system built on one principle: **data belongs to the people and organizations who create it.** They consent first, using free, prior, and informed consent. With that consent, CoBuild learns from their data whether its ways of engaging the community actually improve people's lives. We then record which decisions that data informed and what value resulted. And we share that value back in proportion to each contribution. **Money moves the same way:** membership fees coming in, and value shared back out, should run on open, user-owned financial infrastructure that works in any currency and anywhere in the world, not on a single payment company or a single currency. We want research that tells us how to do each step well, what already exists to build on, and where the gaps are. We will publish whatever we build as an open protocol that any community can use for free, adapted locally through community co-design wherever it is used.

**None of this exists yet.** Today the website only records which page a form was sent from, the referring site, and campaign tags; membership is free, and donations go through our fiscal sponsor's Donorbox page. This research comes before the Hub is designed, so the design can follow it.

## Words used here

- **Free, prior, and informed consent (FPIC):** a standard from Indigenous rights law. *Free* means no pressure or reward that compromises the choice. *Prior* means asked before anything happens. *Informed* means the person understands the use. It also means people can say no, and can change their answer later.
- **Contributor:** anyone who creates data CoBuild uses: a person, a household, an organization, a business, a tribe or other collective.
- **Value:** whatever the community itself says counts. That includes money, and it also includes sustenance: food, water, shelter, energy, health, time, and the strength of relationships.
- **Open payment rails:** ways of moving money that anyone can build on without permission and that are not tied to one company, bank or currency. Examples to examine include the Interledger Protocol and its Open Payments standard (stewarded by the Interledger Foundation) and blockchain-based wallets and tokens.

## The chain we want to make traceable

| Link | What happens | What must be recorded |
|---|---|---|
| **1. Consent** | A contributor agrees to a specific use, at a specific scope, for a specific time | Who consented, to what, when, and how to withdraw |
| **2. Contribution** | The contributor creates data: a form, an RSVP, a check-in, a map listing, field data from a food or energy project | Where each piece of data came from, under which consent |
| **3. Decision** | CoBuild uses that data to change how it engages, which programs it runs, or where money goes | Which data informed which decision, and who decided |
| **4. Value** | The decision produces results, as defined by the community | What changed in people's physical wellbeing and resilience, not just digital metrics |
| **5. Return** | Value is shared back in proportion to what each contribution added, in money or in kind, over open payment rails where it is money | How the share was worked out, and that it reached the contributor |

**The chain is also a feedback loop.** What we learn at links 3 and 4 changes how we engage at link 1. The point is to learn *with* the community, so each person's voice measurably shapes what CoBuild does, and to strengthen each person's agency and resilience, and that of their family and community.

**It must work at every scale:** a single event RSVP, a working group, the Deep Dives map, and programs on the ground such as food systems and energy systems built across partners.

## Research questions

**A. Consent.** How should FPIC work for data, not just land and resources? What do Indigenous data sovereignty frameworks (the CARE Principles, OCAP) and "dynamic consent" models from health research teach us? How does consent work for organizations and collectives, not just individuals? How do consent and withdrawal get recorded in a form a machine can check (for example, consent receipt standards, or access policies that control decryption, such as Seal on Sui)? How do we present those choices so non-technical people truly understand them? And when someone withdraws, what happens to decisions their data already informed?

**B. Contribution.** What standards exist for recording where data came from (for example W3C PROV) and for people holding their own data (for example Solid)? How do we credit data that a group creates together?

**C. Decision.** How have other organizations kept a usable record linking evidence to decisions? What methods estimate how much one input influenced an outcome (contribution analysis, outcome harvesting, Shapley-value attribution), and which are honest at small scale?

**D. Value.** Which impact frameworks let communities define value themselves (participatory evaluation, community-based participatory research, Most Significant Change) while staying comparable year over year (theory of change, Results-Based Accountability, collective impact shared measurement, the Impact Management Project's five dimensions)? Which measures capture physical wellbeing and resilience (the Community Capitals Framework, sustainable livelihoods, community resilience indices, food and energy security measures, doughnut economics)?

**E. Return.** How have cooperatives and networks shared value by contribution: patronage dividends, open value accounting (Sensorica), contribution graphs (SourceCred), data cooperatives (MIDATA) and data dividends? How is non-monetary value returned? Where does paying for data undermine *free* consent, and how is that avoided? What legal and tax limits apply to a Montana nonprofit program under a fiscal sponsor?

**F. Engagement over time.** Which longitudinal and cohort methods suit community organizations (sign-up, attendance, return, contribution; retention measures)? How do we measure event effectiveness (RSVP-to-attendance, first-timer return rates, engagement after an event)? How does developmental evaluation fit work that is still changing?

**G. Protection as the floor.** Data minimization, aggregation, retention limits, and statistical privacy methods (such as differential privacy) remain required. How do they combine with a chain that is meant to be traceable back to each contributor?

**H. Money flows.** How can a community organization take payments (membership fees, event tickets, contributions) and send value back out without depending on one processor or on US dollars alone? What do the Interledger Protocol, Open Payments, Rafiki (open-source software for running Open Payments accounts) and Web Monetization make possible today, and what do blockchain wallets, stablecoins and on-chain treasuries add? What can community currencies, mutual credit and time banking offer for value that is not money? What are the legal limits (money transmission, identity checks, tax, and the rules of a fiscal sponsor), the fees at small amounts, and the usability and key-safety burden on people new to digital payments? How do these rails settle the shares from link 5?

**I. Build or adopt.** For each link, which open-source tools and open standards exist to build on, and where are the real gaps that CoBuild would have to build itself? This includes email delivery, the one service almost every organization still rents: do cooperative or shared-reputation sending models exist, and could community organizations run one together?

*The frameworks named above are starting points for the search, not conclusions. Lemma decides which hold up.*

## What we would like back

1. **A consent model** based on FPIC, with what a consent record must contain, for individuals and for organizations.
2. **A data model for the five-link chain** that the Hub can be designed around.
3. **A measurement framework** with a starter set of indicators for each Deep Dive (Affordable Housing, Rural Health, Food Systems, Biochar & Carbon, The New Energy Map), centred on physical wellbeing and resilience, plus the data each indicator needs.
4. **Value-sharing options**, with the trade-offs and legal limits of each.
5. **A money-flows map**: the open payment rails a global, member-run organization could use for fees coming in and shares going out, with their costs, legal limits and maturity, and which can work together.
6. **A build-or-adopt map**: existing open-source tools and standards for each link, and the gaps.
7. **Risks and guardrails**: where this could harm contributors or concentrate power, and how to prevent it.

Sources go into the Lemma corpus as nodes. Only ratified entries will be cited in anything CoBuild publishes.

## Addendum, 21 November 2026: learning from existing CRMs, and a CRM you talk to

*Added after this request was shared. Everything above stands.*

**Why:** CoBuild's team has named the standard it needs from a relationship and communications system (a CRM). Jackson's reference is HubSpot. CoBuild will not rent it; it will build its own Hub to that standard and add the ownership layer described above. **The aim is to build better versions of what already works, not to reinvent the wheel.** The full specification is in CoBuild's Hub design document.

**J. Reverse-engineering CRMs.**
- What are the core building blocks of a mature CRM and marketing system, using HubSpot as the reference: contact and company records, custom fields, lifecycle stages, forms, segments, automated workflows, marketing email, deal pipelines, tasks, booking, activity timelines, dashboards, import and export, and team permissions?
- Which open-source CRMs already implement them well and could be built on? Candidates to examine include CiviCRM (built for nonprofits), SuiteCRM, EspoCRM and Twenty, plus Listmonk and Mautic for email and automation.
- Where do current CRMs extract value from, or lock in, the people whose data they hold? For example: data held readable by the vendor, tracking scripts on websites, per-contact pricing, and exports that drop history.
- For each building block, what would the user-owned version look like under the consent model in area A?
- What do small, mission-driven organizations actually use day to day, and what do they pay for but rarely use?

**Deliverable 8: a CRM map.** For each building block: what HubSpot does, the best open-source implementation, the gap, and the user-owned design CoBuild should build.

**Measures to include in area F.** Jackson keeps CoBuild's learning tracker and has named what it must show:
- who signs up for what
- which engagement model people choose
- which services bench applicants offer
- member sign-ups after events
- event and open-house attendance
- workshop requests

The indicators should cover these.

**K. A CRM you talk to.** CoBuild wants to improve on today's CRMs, not just copy them. Today, organizations pay for a CRM subscription and then often pay an expert or another company to run it, because every tool takes time and specialist knowledge to learn. The Hub aims to be **conversational**: people say what they want done, or ask what could be done, and a small AI assistant does the legwork. That assistant should be **model-agnostic**, with a small open-weights model by default, so newer models can be swapped in as they appear.
- Which small open-weights models can reliably understand a request and carry it out in a system like this, and on what hardware (an organization's own computer, or a person's phone or laptop)?
- What open standards let the model be swapped without rebuilding anything (for example, open protocols for connecting models to tools, such as the Model Context Protocol)?
- How do we keep the assistant inside each person's consent settings, so it can never see or use more than they allowed?
- What guardrails stop costly mistakes: confirming before anything is sent, changed or deleted, plus logs and undo?
- What evidence is there that conversational tools reduce the cost and expertise small organizations need to run their systems, and where do they fail, especially for people new to technology?
- How do we measure whether it works for non-technical users?

**Deliverable 9: a conversational CRM brief.** Recommended default models and hardware, the open standards to build on, consent and safety guardrails, and how to test it with real users.
