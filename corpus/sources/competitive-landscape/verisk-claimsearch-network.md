---
node: verisk-claimsearch-network
cluster: competitive-landscape
themes: [market-demand, insurance-economics, indelible-positioning, anchor-vs-reach, applied-stack, trust-in-function-not-org, threat-models]
status: analyzed
title: "Verisk ClaimSearch: the contributory claims network Digital Media Forensics runs inside"
author: "Verisk Analytics"
url: https://www.verisk.com/insurance/products/claimsearch/
source_type: org-site
date_published: 2026-09-09
date_captured: 2026-09-09
epistemic_status: "**vendor primary, read in a rendering browser and then re-fetched as raw HTML and parsed**, because the headline statistics are JS-animated counters that never fired and render as zeros. **Figures below come from the page's own prose, FAQ answers and timeline entries, not from the counters.** ⚠ **The timeline milestones did not extract with their years attached**, so they are recorded as undated milestones rather than guessed; the timeline is grouped by decade to the 2020s. **Not read: the linked FAQ answer bodies beyond what the raw HTML exposed, the identity-fraud white paper, and the several linked articles.** These are Verisk's own marketing claims about scale and carry no independent audit."
relevance: this is the moat the incumbent's position actually rests on, and reading it reframes the competitive question. Digital Media Forensics is not primarily a manipulation-detection technology; it is a contributory database whose power is participation. That means the incumbent's strength and its blind spot are the same property, and the blind spot is exactly where we sit.
parents: [verisk-digital-media-forensics]
children: []
cite_authors: Verisk Analytics
cite_title: ClaimSearch
cite_publisher: Verisk Analytics
cite_type: webpage
cite_status: ratified
cite_provenance: external
---

# ClaimSearch, and what the moat actually is

## Summary

**Verisk's advantage in an insurance room is not an algorithm. It is a network almost every US carrier already contributes to**, and Digital Media Forensics is a service running on top of it.

**That reframes the competitive question.** A contributory database answers *"have I seen this image before?"* extremely well. **It cannot answer *"is this a genuine capture?"* about an image it has never seen**, and a novel synthetic image is by construction one it has never seen.

## Key claims (with quotes)

### What it is, in their words

> "The **largest and most trusted P&C insurance claims intelligence network, powered by the industry.**"

> "Billions of records. Thousands of experts. **One trusted network.**"

> "a single platform that **connects insurers, law enforcement, regulators**, and more."

### The scale, and the participation figure is the important one

> "It captures **over 95% of carrier claims data** and transforms it into powerful claim intelligence."

> "Why is **95% carrier participation** so important? **Because near-total contribution means total confidence in the data.** With 95% of carriers sharing claims, professionals get a much clearer view, spotting potential fraud faster."

> "ClaimSearch's **1.8B claim database** helps P&C insurers detect fraud faster through shared intelligence from **2,800+ contributors**."

**Lineage:** ISO was established in 1971 and "For more than 50 years, we've helped shape the claims landscape."

### Three figures added 9 September from Verisk's March 2024 ecosystem-partnership release

**Read in full via a rendering browser.** Surfaced while sweeping tracker item 65 and worth capturing here rather than as its own node, since it only deepens this one.

> "ClaimSearch® platform, which includes the world's largest property and casualty (P&C) claims database containing **over 1.7 billion claims** from throughout the U.S."

> The platform "**connects more than 200,000 professionals** from carriers, regulatory agencies, law enforcement and claim service providers."

> ClaimSearch combats "the estimated **$309 billion annual toll** insurance fraud imposes on American businesses and consumers."

**The 200,000-professionals figure is the one to keep**, because it prices the moat in people rather than in records. **Contributors are institutions; this is the count of individuals with the tool already open.** It belongs alongside the 2,800 contributors in Relevance 1.

**⚠ Two cautions.** The 1.7 billion is a **March 2024** waypoint and sits below the 1.8 and 1.9 billion figures recorded elsewhere here, which is consistent and is another reason none of these should be quoted as a current audited total. **And the $309 billion is Verisk repeating an industry estimate**, almost certainly the Coalition Against Insurance Fraud's 2022 figure, which we hold as [[caif-insurance-fraud-2022]] with its methodology already noted as contested. **Cite the primary, never Verisk's restatement of it.**

**One relationship fact:** the same release announced **FRISS and Globlue Technologies integrating into ClaimSearch**, Globlue bringing "ARKHOS Analytics' enhanced identity resolution." **So the FRISS relationship dates to at least March 2024 and began as a ClaimSearch integration**, which predates the media-check partnership already recorded, and the identity direction in Relevance 4 was visible two years before the products that now express it.

### ⚠ Digital Media Forensics began as a contributory photo database, and still is one

From the timeline, in order:

> "ClaimSearch database reaches **1 billion claims**"

> "**Loss photo contributory database launches, marking the inception of Digital Media Forensics**"

> "Introduction of AI and machine learning to ClaimSearch"

> "**Digital Media Forensics loss photo database reaches 500 million**"

> "ClaimSearch database surpasses **1.8 billion claims**"

**The origin is the architecture.** DMF is described on this page as exposing "anomalies in customer-submitted photos and documents," and the worked example the page promotes is explicitly a matching story:

> "**How one photo exposed a nationwide fraud ring.** See how Verisk detects reused and misused images through **metadata analysis and duplication checks** across the industry's largest image database."

### The product surface is broadening, and toward identity

Listed as adjacent products: Claim Scoring, Digital Media Forensics, Claims Coverage Identifier, Provider Scoring, Research Hub, **Network Analysis**, Claims Video Capture, **Digital Commerce Detector**, **Digital Asset Finder**, Life Solutions.

**Two identity-focused items are prominent:** a team piece, "Building a Stronger First Line of Defense Against **Identity Fraud**... preventing identity fraud starts long before a claim is filed, from verifying policyholders," and a white paper, "**Identity Fraud: How Digital Deception is Reshaping Insurance Risk**."

**And a new AI layer:** "**AI built for investigations:** Synthesize insights, reduce manual review, and prioritize next steps directly within ClaimSearch," branded ClaimSearch Assistant.

## Relevance to indelible

### 1. The moat is a network effect and we should stop treating it as a technology problem

**95 percent of carrier claims data, 2,800 contributors, 1.8 billion claims, 500 million loss photos.** No amount of better cryptography touches any of that.

**Claim law already says to concede Verisk early and generously.** This node is the reason why, and it makes the concession specific: **we are not competing with ClaimSearch and cannot.** Saying so plainly in an insurance room is credibility, because every person in that room already knows it.

### 2. ⚠ The blind spot is structural, and it is precisely our position

**A contributory database detects reuse.** Its worked example is a photo matched across the industry corpus. Our own earlier reading of their case study found the same thing: **caught by duplicate matching, not manipulation analysis.**

**Which means the failure mode is a novel image.** A first-time, never-submitted, AI-generated photograph has no duplicate to match against. **The database's confidence comes from having seen the image before, and a generated image is new by construction.**

**This is not a criticism of Verisk. It is the definition of what a contributory database does**, and their own materials elsewhere concede the wider point: *detection tools "will always be in a reactive position, playing catch-up to generation techniques."*

**The framing that follows, and it needs no attack:** *their network answers whether this image has appeared before. Nothing in it can answer whether an image it has never seen is a real capture. That question has to be settled before the file exists.*

### 3. It sharpens the "place the integration as early as possible" quote we already hold

Verisk's own operational guidance to adjusters is to *"place the integration as early in your media pipeline as possible. The fewer systems and processes a media file passes through, the less likely it is to be compressed or altered."*

**Read against this page, that guidance is a network operator acknowledging the limit of its own position.** They want to be nearer capture and **their architecture starts at first notice of loss**, which is the moment the file arrives, not the moment it was made.

### 4. The identity vein is confirmed as their direction, which matters for our own roadmap

**Two of the prominent items on this page are identity fraud**, one of them explicitly about "verifying policyholders" *before* a claim is filed.

**`SPRINT_STATUS.md` item 17 records the C.I.C.'s ruling that identity is a separate roadmap vein and that no artifact may imply anchoring addresses identity fraud.** This page is evidence the incumbent is moving into exactly that space, from the other end.

**It supports the decoupling framing already recorded**: a carrier currently infers *who filed* and *whether the evidence is real* from the same unverified submission. **Anchoring settles the second independently so identity work can be aimed at the first.** Verisk is building the first. That is complementarity, not collision, and it should be said that way.

### 5. A caution about these numbers

**Every figure here is Verisk's own marketing claim with no independent audit**, and the corpus already quarantines their Digital Media Forensics base rates for having "no stated method, corpus or false-positive rate."

**The participation and scale figures are more credible than the base rates**, because a contributory network's size is checkable by its members and their customers would notice an inflated claim. **But attribute them: "Verisk reports," not "there are."**

**And note the timeline framing.** 500 million photos and 1.8 billion claims appear as **milestones passed**, not current totals. Our corpus elsewhere records 600 million images and 1.9 billion claims. **Those are consistent with these being older waypoints, and nobody should present either pair as a current audited figure.**

## Open questions

- **What are the current figures**, as opposed to the timeline milestones? The animated counters would say, and they never fire.
- **What years attach to the timeline milestones?** They did not extract. **The date the loss-photo database launched would tell us how long DMF has actually existed**, which bears on how mature the capability is.
- **Does DMF do any manipulation analysis at all**, beyond metadata and duplication? Their capability sheet listed "Deepfake detection check (Coming soon)" as of 7/24. **Whether that shipped is unresolved and is item 6's remaining thread.**
- **Who can query versus who must contribute?** The FAQ has "Who can access ClaimSearch, and for what purposes?" and the answer body did not extract.
- **What is ClaimSearch Assistant, and does it touch media?** New, AI, and unexamined.
- **The identity-fraud white paper is unread** and is the clearest statement of their direction on item 17's vein.
- **Digital Commerce Detector and Digital Asset Finder** are both new and unexamined.

## Child links to follow

- [[verisk-digital-media-forensics]], the service that runs on this network
- [[verisk-state-of-insurance-fraud-2026]] and the Verisk collateral nodes
- Verisk, *Identity Fraud: How Digital Deception is Reshaping Insurance Risk*, unread
- [[verisk-identity-fraud-2025]] and [[verisk-escooter-fraud-network-case]], the identity-vein cases
