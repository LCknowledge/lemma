---
node: rand-overpromising-digital-provenance-2025
cluster: adversarial-analysis
themes: [capture-provenance, threat-models, epistemic-infrastructure, regulatory, insurance-economics]
status: analyzed
title: "RAND, Overpromising on Digital Provenance and Security (June 2025), and the author's note that softened it three weeks later"
author: Alicia Revitsky Locker, Chad Heitzenrater, Todd C. Helmus (RAND Corporation)
url: https://www.rand.org/pubs/commentary/2025/06/overpromising-on-digital-provenance-and-security.html
source_type: article
date_published: 2025-06-04
date_captured: 2026-09-10
epistemic_status: "**primary, read in full in a rendering browser** after the host returned HTTP 403 to WebFetch and to a direct fetch. No user agent was spoofed. **The complete commentary was read, including the 27 June 2025 author's note appended after the original publication**, which materially qualifies the piece and is easy to miss. ⚠ **Genre caveat, stated because it matters to how much weight this carries: this is a RAND commentary, not a peer-reviewed technical analysis, and none of the three authors is a cryptographer** (a behavioral neuroscientist, a senior information scientist and a senior behavioral scientist). It is an institutional policy argument and should be cited as one, not as a security result."
relevance: "cited by the UMBC technical study as establishing that C2PA's early ambitions were overstated. It contains one dated technical fact worth more than the commentary around it, one finding that lands squarely on our own architecture, and one sentence that names insurance as needing its own security requirements."
parents: [c2pa-technical-study-full-2026]
children: []
cite_authors: Locker, A. R., Heitzenrater, C., & Helmus, T. C.
cite_year: 2025
cite_date: 2025, June 4
cite_title: Overpromising on digital provenance and security
cite_publisher: RAND Corporation
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# RAND, Overpromising on Digital Provenance and Security

## Summary

A June 2025 RAND commentary arguing that C2PA is being presented as a solution to misinformation when it cannot be one, principally because it was designed for a closed ecosystem and has been deployed into an open one. **The UMBC technical study cites it as the source establishing that C2PA's ambitions were overstated**, which is why item 85 chased it.

**It is a policy commentary rather than a security analysis, and three things in it are worth more than that genre usually delivers.**

## Key claims (with quotes)

### ⭐ The dated fact, which is the most useful thing here

> "C2PA's threat model **has not been updated since its 1.0 version, released January 2022**, despite the specification itself changing. C2PA's model **does not examine threats in systems designated as open or closed**, and it is unclear if the model or security guarantees provided are equally applicable to both. Finally, the model **fails to consider current security threats**, including scenarios relevant to emerging uses such as GAI."

**A specific, checkable, dated claim.** It also frames everything else the corpus holds: UMBC's seven findings, Buchanan's forgeries and the enrollment-time gap in [[c2pa-certificate-policy-v0.1]] all sit against a threat model that was already three years stale when this was written.

### The closed-to-open argument

> "success of the C2PA ecosystem relies on **end-to-end compliance of all image creation elements**, from point of capture to posting, which was realistic when C2PA was originally conceived as a 'closed ecosystem' for journalist or content creators."

> "content could **unwittingly exit the C2PA ecosystem during content processing**, resulting in **perfectly valid content with invalid or missing C2PA data**."

### 🚨 The finding that lands on us, not on them

> "Upon receiving content lacking C2PA credentials, a media consumer now wonders: **was the content never marked, or was the mark lost during a mishap with a noncompliant tool?** Such questioning creates a perfect setting for bad actors to undermine confidence in the system: **if obviously real content lacks valid marks, what trust should I have in the system?**"

**This is the absence problem, and it is not specific to C2PA.** It is the same finding Magnet Forensics produced from the examiner's side, that the real job is explaining why a file has no manifest, which was routed to 1D. **RAND states it as a systemic risk that an adversary can exploit deliberately.**

**Most images in a claims pipeline will have no anchor record of ours either.**

### ⭐⭐ RAND names insurance as needing its own security requirements

> "C2PA may consider **breaking apart into user/publishers in a closed system separate from an open system, with separate security requirements.** A single standard is likely not realistic, considering the diverse set of users, e.g., government, military, **insurance**, consumer applications, and their digital content goals."

**An outside institution arguing that one universal provenance standard cannot serve insurance and consumer photo sharing at once.** That is the structural case for a vertical-specific system, made by somebody with no interest in ours.

### They also called for exactly the literature that has since appeared

> "C2PA needs **a body of academic literature** examining the plausibility and potential issues... before it can be a viable option for digital content authentication."

[[c2pa-technical-study-full-2026]] is that literature, arriving about ten months later, and it cites this piece. **The gap RAND named was real and has since been partly filled, unfavourably for C2PA.**

### ⚠ The author's note, and it must travel with every citation

Appended 27 June 2025, three weeks after publication:

> "**Note, June 27, 2025:** In light of a follow-on discussion with C2PA, the authors want to recognize that **many of the issues outlined above are inherent to digital provenance technologies.** C2PA is an evolving standard and is **actively working in many of the identified areas.**"

**RAND softened after talking to C2PA, and the softening is aimed at us as much as at them.** "Inherent to digital provenance technologies" includes ours.

## Relevance to indelible

**1. Cite the threat-model date, not the commentary's conclusion.** "C2PA's threat model has not been updated since January 2022" is specific, dated and checkable. **"RAND says C2PA overpromises" is a headline that the author's note partly retracts**, and quoting it without the note would be the selective reading we forbid ourselves.

**2. ⚠ It constrains us more than it helps us, and that is the honest reading.** The absence problem is ours too. **No artifact may present absence of an anchor record as evidence of inauthenticity**, and RAND explains precisely why: it hands an adversary a way to attack the system's credibility using genuine content. **This belongs in the "Not yet, and we say so" band**, and it strengthens the case that the band is the most credible part of the page.

**3. The insurance sentence is genuinely usable, carefully.** It supports the argument that a single open standard cannot carry insurance-grade evidence, which is the ground indelible.Imagery stands on. **It does not say anchoring is the answer, and no artifact may imply RAND endorses our approach.**

**4. Weigh it correctly.** This is a commentary by policy researchers, not a cryptographic result, and it should never be placed alongside the UMBC and NSA analysis as though it were equivalent. **Where they overlap, cite UMBC. Where RAND is unique, which is the threat-model date and the ecosystem argument, cite RAND.**

## Open questions

* **Has C2PA's threat model been updated since?** RAND's claim was accurate as of June 2025 and the specification has since reached 2.4. **If it is still unrevised, the fact is stronger and older; if it has been revised, our citation must be corrected.** This is the single highest-value check on this node and it is cheap.
* **What was the "follow-on discussion with C2PA"?** The note implies engagement that changed the authors' framing, and its substance is not public.
* **Did RAND publish anything longer on this?** The commentary reads as a summary of work that may exist in fuller form.

## Child links to follow

* **The C2PA threat model document itself**, to date its most recent revision. **This is the direct unblocker for the open question above and is the most useful next step from this node.**
* **RAND, *The Case for and Against AI Watermarking* (January 2024)**, linked as related content and relevant to items 97 and 98.
