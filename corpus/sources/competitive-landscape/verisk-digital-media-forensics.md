---
node: verisk-digital-media-forensics
cluster: competitive-landscape
themes: [insurance-economics, market-demand, capture-provenance, indelible-positioning, anchor-vs-reach]
status: analyzed
title: "Verisk Digital Media Forensics, powered by ClaimSearch"
author: Verisk Analytics
url: https://www.verisk.com/products/digital-media-forensics/
source_type: org-site
date_published: "ongoing product page"
date_captured: 2026-09-07
cite_authors: Verisk Analytics
cite_year: n.d.
cite_title: Digital Media Forensics
cite_container: Verisk Analytics
cite_type: webpage
cite_status: ratified
cite_archived: "https://web.archive.org/web/20260904030956/https://www.verisk.com/products/digital-media-forensics/"
cite_archived_date: 2026-09-04
epistemic_status: primary vendor material, read in full via a rendering browser because verisk.com is script-rendered and returns only a page title to a plain fetcher. Capability and base-rate claims are the vendor's own and unaudited. The structural description of what the product does is reliable; the numbers are marketing.
relevance: this is THE direct competitor in the insurance beachhead. Not Truepic, not Reality Defender. It is already inside the workflow our buyer uses, owned by the company that also runs the industry claims database.
parents: [verisk-state-of-insurance-fraud-2026]
children: [friss-verisk-media-check-2025]
---

# Verisk Digital Media Forensics

## Summary

**The competitor that actually sits between us and the buyer.** Verisk sells automated image and document fraud detection built directly into ClaimSearch, the claims database most US carriers already contribute to and query. It is not a startup selling a novel capability into an empty slot. It is an incumbent extending a utility the buyer is already paying for, into the exact workflow step we are targeting.

## Key claims (with quotes)

**Positioning, verbatim:**

> "Automated detection of digital media fraud in insurance claims, with intelligence powered by ClaimSearch®."

> "Digital Media Forensics helps insurance teams identify digital media fraud in claims by analyzing images and documents for manipulation, duplication, and reuse."

**The problem statement, which is also the admission that this is manual work today:**

> "Adjusters and special investigation unit (SIU) teams rely on manual review to identify signs of duplication, modification, and other suspicious activity. But with millions of images and documents flowing through claims systems, it's nearly impossible to detect subtle changes or connect patterns across claims."

**Base rates, vendor-stated and unaudited:**

> "One in every 100 images contains suspicious metadata."
> "Five in every 1,000 images are found duplicated in various claims."
> "One in every 5,000 images are stolen from the internet."

**The moat, stated plainly:**

> "Our cross-carrier network gets smarter with every image, over 1 million added daily, helping insurers spot fraud patterns no single carrier could see alone."

> "Media fraud detection that works inside ClaimSearch, so your team gets powerful results without changing how they work."

And ClaimSearch itself: **"data from more than 1.9 billion claims."**

**The five named capabilities:**

| Capability | What it does |
|---|---|
| Cross-carrier image duplication | Finds images already submitted to ClaimSearch on a prior claim |
| Internet duplication | Flags images sourced from the internet |
| Metadata analysis | "validate capture date, time, and location against claim details" |
| PDF authenticity | Detects alterations in PDF documents |
| Pixel manipulation | "Analyzes image-level alterations to confirm whether a photo is authentic or has been edited" |

**A companion flyer repeats the survey figure:** "99% of insurers have seen manipulated claim documentation."

## Relevance to indelible

**We have been benchmarking against the wrong competitor.** The deck names Truepic and the detection vendors. **Neither is inside the buyer's workflow. Verisk is.** Digital Media Forensics runs inside ClaimSearch, which the adjuster already opens on every claim, sold by the company whose data the carrier already licenses. **That is a procurement position we cannot match and should not pretend to.** Concede it early, the way the deck already concedes Truepic.

**Every one of the five capabilities is downstream of capture, and four of the five reason about artifacts the forger controls.** Metadata analysis validates "capture date, time, and location" from metadata, and metadata is trivially editable. Pixel manipulation is a classifier over the received file. Duplication checks are lookups, and they are genuinely good, but they only catch **reuse**, not fabrication. **A convincingly generated novel image is duplicate of nothing, has clean metadata because it was authored, and is exactly the case the category is weakest on.** That is the same 32 percent deepfake confidence figure from Verisk's own survey.

**The structural sentence for the differentiation slide.** Verisk asks *does this received image show signs of having been altered.* We answer *this image is the one that came off a real device at this moment, and here is the proof anyone can recheck.* **Those are different questions, and only one of them gets harder as generators improve.** Our cost of answering does not scale with the difficulty of the question; theirs does.

**Their base rates are our best supporting evidence, not a threat.** One in 100 images with suspicious metadata, five in 1,000 duplicated. Those are the things detection catches, published by the vendor with the industry's largest corpus. Set them against **66 percent of insurers believing fraud goes undetected often or very often** from the same company's survey, and the gap between what is caught and what is believed to be there is the whole argument.

**The complementarity is real and we should say it.** Duplication and cross-carrier pattern matching are things we do not do and would not replace. A carrier that anchors captures at first notice of loss **and** runs ClaimSearch duplication is strictly better off than one doing either alone. **Positioning against Verisk head-on loses. Positioning upstream of it is honest and winnable.**

## Open questions

- **The base rates have no method attached.** One in 100 images with "suspicious metadata" over what corpus, judged how, with what false-positive rate? Do not repeat these figures as fact; attribute them to Verisk as vendor claims if used at all.
- What does Digital Media Forensics cost, and is it bundled into ClaimSearch or priced separately? **This directly informs whether our Professional tier reads as additive or as a substitute** in a procurement conversation.
- Does Verisk have a capture-side roadmap? If ClaimSearch ever ingests a signed capture at first notice of loss, the distinction we are selling narrows sharply. **This is the single largest competitive risk in the corpus and it is unanswered.**
- Six gated white papers and a case study sit behind forms on that page. They are the most detailed public statement of the incumbent's own view of the gap. **None has been read.**

## Child links to follow

- [[friss-verisk-media-check-2025]], the European distribution of this same engine
- The gated Verisk white papers, especially "Deepfakes: A Growing Threat to Digital Media Integrity for Insurers"
- ClaimSearch itself, the utility the moat rests on
- Whether any carrier has publicly disclosed Digital Media Forensics results
