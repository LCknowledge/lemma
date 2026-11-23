---
node: fader-hardie-shang-bgbb-2010
cluster: consent-and-contribution
themes: [formal-models, privacy]
status: analyzed
title: "Customer-Base Analysis in a Discrete-Time Noncontractual Setting"
author: "Peter S. Fader, Bruce G. S. Hardie, Jen Shang"
url: http://www.brucehardie.com/papers/020/
source_type: paper
date_published: 2010-11
date_captured: 2026-11-22
epistemic_status: "**Primary: the published article (Marketing Science 29(6), 1086–1108), read from the copy on Hardie's site, fetched 22 November 2026 (sha256 prefix d6daab100ce86f18).** Read: abstract, the opening nonprofit example, the model assumptions (section 2), the recency-and-frequency sufficiency result, and the discussion of probability of being alive by recency and frequency. **Not read: the derivations, the comparison with the Pareto/NBD (section 4), extensions (section 5) and the appendices.** Peer-reviewed. Quotations machine-checked against the extracted text."
relevance: "PC-64 area F (longitudinal and cohort methods for community organizations: attendance, return; how to tell a member who has left from one on a long break)."
parents: [fader-hardie-projecting-retention-2006]
children: []
cite_authors: "Fader, P. S., Hardie, B. G. S., & Shang, J."
cite_year: 2010
cite_title: "Customer-base analysis in a discrete-time noncontractual setting"
cite_container: "Marketing Science"
cite_volume: "29(6)"
cite_pages: "1086–1108"
cite_doi: "10.1287/mksc.1100.0580"
cite_url: "https://doi.org/10.1287/mksc.1100.0580"
cite_type: journal
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# BG/BB: modelling who is still engaged from attendance at events, using only recency and frequency

## Summary

**The BG/BB model is built for exactly CoBuild's attendance problem**: people take part at discrete opportunities (events, appeals) and never formally leave, so an organization cannot tell who has gone from who is on a long break. **It was demonstrated on a midwestern nonprofit's donors**, runs in a spreadsheet, and **needs only two numbers per person: how many times they took part and when they last did.** That makes it a data-minimizing model as well as a useful one.

## Key claims (with quotes)

**1. The setting.** Discrete-time tracking includes *"firms that frequently associate transactions with specific events (e.g., a charity that records whether supporters respond to a particular appeal)"*; in a noncontractual setting organizations *"have a difficult time differentiating between those customers who have ended their relationship with the firm versus those who are in the midst of a long hiatus between transactions."*

**2. The story.** *"A customer’s relationship with the firm has two phases: he is “alive” (A) for some period of time, then becomes permanently inactive (“dies”; D)."* *"While alive, the customer buys at any given transaction opportunity with probability p"*, and *"A “living” customer dies at the beginning of a transaction opportunity with probability"* θ.

**3. Easy to run.** *"The model is easy to implement in a standard spreadsheet environment and yields relatively simple closed-form expressions for the expected number of future transactions conditional on past observed behavior"*.

**4. Only recency and frequency are needed.** *"This realization that recency and frequency are sufficient summary statistics"* eases implementation, the authors note; for the nonprofit, *"we can compress the number of necessary binary strings from 64 down to 22 recency/frequency combinations"*.

**5. A long gap means less for occasional participants.** For a given last-participation date, those with fewer repeat transactions have a higher chance of still being alive, because *"the fact that no transaction occurred in 2001 can be attributed more to their low probability of making a purchase in any given year than to the possibility"* that they have left.

## Relevance to indelible

- **This is the right model for CoBuild's event attendance**, where [[fader-hardie-projecting-retention-2006]]'s sBG fits only membership renewals. **Each event is a transaction opportunity**; the model estimates, for each cohort of first-timers, how many are still engaged and how many events to expect from them.
- **Claim 4 is a data-minimization result.** For this purpose the Hub needs, per person, only the count of events attended and the last one attended, not the full attendance history. **Storing the summary instead of the log fits the cluster's protection floor** ([[edpb-guidelines-consent-gdpr-2020]] on purpose limitation; [[nist-sp-800-226-differential-privacy-2025]] for publishing aggregates). That is R1's inference.
- **Claim 5 guards against writing people off too early**: an occasional participant who has missed a while is more likely still engaged than a regular who suddenly stopped. **Outreach based on this treats members as people with rhythms, not as churn.**
- **The model says who is likely engaged, not why.** Developmental evaluation and outcome harvesting ([[gamble-developmental-evaluation-primer-2008]], [[wilson-grau-britt-outcome-harvesting-2013]]) answer the why.

## Open questions

- Fit on small cohorts (tens, not thousands) such as a single CoBuild event series, not tested.
- Section 5's extensions (covariates such as event type), unread.

## Child links to follow

- The authors' BG/BB spreadsheet note on brucehardie.com.
- Schmittlein, Morrison and Colombo (1987), the Pareto/NBD model.
