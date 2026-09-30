---
node: verisk-customer-facing-collateral
cluster: competitive-landscape
themes: [insurance-economics, market-demand, capture-provenance, indelible-positioning, anchor-vs-reach, threat-models]
status: analyzed
title: "What Verisk tells its own customers: four Digital Media Forensics documents, 2023 to 2026"
author: Verisk Analytics, Anti-Fraud Solutions Group
url: https://www.verisk.com/products/digital-media-forensics/
source_type: org-site
date_published: 2026-05-01
date_captured: 2026-09-08
epistemic_status: "primary, ALL FOUR READ IN FULL from the PDFs. Access route: these are presented as gated downloads, but four of the nine assets link to direct `/siteassets/` URLs that resolve without a form; no lead-capture form was submitted and no details were given. Documents and dates: *Fighting Digital Media Fraud with Cutting-Edge Forensics* (ca22003, 04/2023, 8pp) · *Detect preexisting damage and fraud in digital images* (z240087, 07/2024, 2pp) · *Detect the Undetectable* (z1872478, 04/2025, 6pp) · *Spotting Deepfakes 101* (2518850, 05/2026, 3pp). Vendor marketing throughout; statistics are Verisk's own and several are recycled from sources our corpus has already retired."
relevance: the incumbent's operational guidance to its own customers, across four years. It contains an explicit admission that no hard data on the problem exists, and a media-handling section that is the survival-gap argument written by the company that cannot act on it.
parents: [verisk-digital-media-forensics]
children: []
cite_authors: Verisk Analytics
cite_title: Digital media forensics
cite_publisher: Verisk Analytics
cite_type: webpage
cite_status: agent-verified
cite_provenance: composite
---

# What Verisk tells its own customers (2023 to 2026)

## Summary

Four customer-facing documents spanning three years. **Two passages matter more than everything else in this cluster combined:** Verisk stating in 2023 that there is **no hard data** on the scope of digital media fraud, and Verisk telling adjusters in 2026 that **forensic capability degrades with every system a file passes through.** The second is our argument, published by the incumbent, as operating advice.

## Key claims (with quotes)

### The admission about evidence, 2023

> "While there's **no hard data on the scope of digital media fraud in claims**, indicators show the issue is growing."

**The same document then uses the retired figure:** "One in 10 insurance claims contains some element of fraud," cited to the Insurance Information Institute. **Our corpus has already established that this is a 1980 adjuster-interview artifact the field itself has moved away from.** See [[caif-insurance-fraud-2022]].

### The media-handling guidance, 2026, and this is the find

From *Spotting Deepfakes 101*, addressed to frontline claims professionals:

> "**Keep media in its original state.** Editing files, even something as small as changing a file name or clicking 'Save' on a PDF, can have a major impact on the ability to provide accurate forensics."

> "**Don't allow storage or virus screening systems to remove metadata or compress files.** These actions may save storage space, but they also limit forensic abilities."

> "When integrating a forensic tool and automating media submission, **place the integration as early in your media pipeline as possible. The fewer systems and processes a media file passes through, the less likely it is to be compressed or altered.**"

> "**Don't combine multiple images into a PDF before sending for forensics.** Doing so removes the metadata and reduces the image quality."

### What the frontline is actually told to do, 2026

*Spotting Deepfakes 101* is, in substance, **a visual inspection checklist**: count fingers and limbs, check whether shadows align, look for "gibberish" on license plates and road signs, watch for damage that "skips part of a car, such as the wheel well and tire," check whether "clarity is inconsistent with foreground." It also concedes the premise: **"the days of detecting these issues with the naked eye are quickly fading."**

Its stated remedy is three-part: "automated detection systems, human knowledge and expertise, **and strong evidence controls.**"

### The three forensic tiers, in their own taxonomy (2023)

**Binary forensics:** pixel-level duplicate matching against a database or the internet. Constraints named: specialised image processing, computing power, and **false positives** "so investigators aren't buried with false leads."

**Non-binary forensics:** metadata analysis. Their worked example is a fence-damage claim filed for September 2018 in West Palm Beach whose photo metadata showed July 2015 in Lake Placid, "three years and 100 miles apart."

**Advanced forensics:** noise-pattern analysis.

> "When cameras capture images, they compress them into a format, such as JPEG, creating noise patterns. Each camera has slight nuances in the noise patterns. At Verisk, we're developing technology that identifies **if an image has more than one noise pattern**, which is a sign of manipulation."

### Capability timeline, datable

The July 2024 flyer lists **"Deepfake detection check (Coming soon)."** By the April 2025 document, detection of "deceptive images created using GenAI" is described as a current ability. **Their deepfake capability shipped somewhere between mid-2024 and early 2025.**

### Demand signal, IFM 2025 conference survey

> "42% of respondents cited image and document manipulation as their top concern. 39% highlighted deepfakes and AI-related fraud."

Together **81%** of "the industry's most pressing emerging fraud challenges." **⚠ No sample size, no method, conference-attendee self-selection. Attribute or omit.**

### Other figures and quotes

Photo estimates for auto claims **doubled** early in the pandemic; **933%** increase in Verisk's ClaimXperience virtual estimating tool; **8 in 10** insurers say the pandemic accelerated digital adoption. The appraiser case restated: **"170 duplicate photos over two years, affecting more than $1 million in claims."**

**Emily Law, Director of Analytics, Verisk Anti-Fraud Analytics:**

> "An industrywide database has enabled our customers to detect fraud at scale... Our insights provide **concrete, defensible evidence**, reinforcing the value of a powerful network effect that only this kind of database can deliver."

### The moat, quantified, and an inverse relationship worth having

*The Democratization of Fraud* (13pp, retrieved by the C.I.C.) is largely an unpacking of the 2026 study, but it adds two things.

**The moat has a number:** "the only cross-carrier image database of its kind, **more than 600 million images** contributed by ClaimSearch participants."

**And confidence falls as exposure rises:**

> "**33% of insurers handling 500K-999K claims a year are very confident.** The more media you take in, the less confident you are that you're catching it."

Against 43 percent across all insurers. **The carriers with the most to lose are the least confident**, and those are exactly the National-tier accounts our pricing ladder reaches for.

Their own diagnosis of why detection underperforms is also worth keeping: **"The problems on the previous page are workflow problems, not awareness problems."** And: "A tool that lives in a separate system, requires a separate login, and produces low-value alerts won't get used."

Also new: **79 percent of millennials and 78 percent of Gen Z** have used AI editing tools, and **57 percent of insurers do not feel very confident detecting manipulation at scale.**

### A buyer archetype we are not currently addressing: the self-insured marketplace

*Robust claims solution helps Outdoorsy* (ca22109, 06/2022, 4pp, C.I.C. supplied) is a case study about a different product, Claim Essentials, and a different kind of buyer.

**Outdoorsy is a peer-to-peer RV rental marketplace that self-insures**, founded 2015, "more than 40,000 RVs listed in over 4,800 cities and 11 countries," which grew "4,000 percent in the first few months of the pandemic." It sees claims on "approximately only 1 percent of trips."

**Its stated problem is double-dipping:** "an individual files a claim with their personal policy and then files the same claim with Outdoorsy, hoping to get paid twice."

**The results, and these are useful ROI benchmarks for how this buyer evaluates:** roughly **$100,000 in fraudulent claims stopped in the first four months**, subrogation rate up **10 percent**, cycle time down **one day**, ROI positive within months and projected at **10 to 15x in the first year.**

**Why this matters to us.** Our pricing ladder is built entirely on carriers, anchored to filed loss adjustment expense. **A self-insured marketplace has no filed LAE and is not in the NAIC denominator at all**, yet it has the same evidence problem, a younger and more digital claimant base, and a faster procurement cycle than a carrier. **It is an adjacent buyer segment our sizing does not see.** Not a change to the beachhead, and worth recording before it is forgotten.

Also from this document: ClaimSearch held **"more than 1.6 billion loss history records"** in 2022 against 1.9 billion claims and 600 million images in 2026, which gives the moat a growth rate.

## Relevance to indelible

### 1. The 2026 media-handling guidance is our argument, published by the incumbent

**Read those four bullets again as a description of the problem rather than as advice.** Verisk is telling carriers that its forensic capability is destroyed by ordinary file handling: a rename, a "Save," a virus scanner, a storage compressor, a PDF bundle. Its recommended mitigation is **"place the integration as early in your media pipeline as possible."**

**That is a vendor asking to get as close to capture as it can, because it knows the evidence decays behind it.** They cannot get to capture, because they only ever see a submitted file. **We start there.**

This is the strongest form of the survival-gap argument in the corpus, stronger than the platform-stripping reporting, because it is **first-party, operational, and current.** It also generalises: everything in [[c2pa-reach-and-survival-gaps]] about manifests being stripped is the same phenomenon, and Verisk has independently documented it for metadata and noise patterns.

**The line for a room:** *the incumbent's own guidance is to touch the file as little as possible, because every system it passes through destroys evidence. We make the proof at the moment of capture, so nothing downstream can erode it.*

### 2. "No hard data on the scope" is a licence to be precise, not to inflate

**Verisk, who sells the remedy, says the scope is unmeasured.** That retires any temptation to quote a share-of-claims figure and it vindicates the quarantine on the Shift-origin 20-30 percent number. **Our honest framing stands: we size from loss adjustment expense, which is filed with regulators, not from a fraud estimate nobody can support.**

It also means **anyone in a room quoting a percentage of fraudulent claims is quoting something the category leader says does not exist.** That is a good thing to know and a bad thing to do ourselves.

### 3. Their advanced technique is in the same family as ours and theirs is post hoc

Noise-pattern analysis is the PRNU family: the same physics as [[cmos-image-sensor-puf]], [[amped-authenticate-forensics-tier]] camera ballistics, and the Birthmark Standard's sensor entropy. **The difference is direction.** Verisk looks for **more than one noise pattern in a received file** and infers splicing. Birthmark and the PUF literature use the same signal **at capture** to bind identity.

**Everyone in this landscape has arrived at sensor noise. Only the capture-side uses of it produce proof rather than inference.**

### 4. Two things we should stop saying, or say differently

**Their false-positive constraint is real and we should credit it.** "So investigators aren't buried with false leads" is the same problem the Verisk study measured at 35 percent. **We should not present false positives as a failure of care; it is intrinsic to inference.** That framing is more persuasive and more true.

**And the metadata example is genuinely good.** Three years and 100 miles apart is a real catch that we would not make. **Metadata forensics catches lazy fraud efficiently. It fails against a competent adversary and against ordinary file handling.** Both halves belong in any honest comparison.

## Open questions

- Five of the nine assets remain form-gated: the **Deepfakes: A Growing Threat** white paper, **Identity Fraud**, **The Democratization of Fraud** flyer, **Catching a Fake Photo is Just the Start** case study, and the **Detect the Undetectable** on-demand webinar. **Their landing pages have not yet been inspected for direct asset links.**
- What is the false-positive rate of any of these checks? Named as a design constraint, never quantified.
- **Has the noise-pattern technique shipped**, and under what name? It was "developing" in 2023 and never reappears by that description.
- The IFM 2025 survey has no published method. Is there a fuller writeup?

## Child links to follow

- The five remaining gated assets, via their campaign landing pages
- [[verisk-digital-media-forensics]] and [[verisk-state-of-insurance-fraud-2026]]
- [[cmos-image-sensor-puf]], the sensor-noise research family
- [[c2pa-reach-and-survival-gaps]], the same decay phenomenon for manifests
