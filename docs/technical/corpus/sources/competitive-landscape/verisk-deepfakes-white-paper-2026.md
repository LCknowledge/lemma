---
node: verisk-deepfakes-white-paper-2026
cluster: competitive-landscape
themes: [insurance-economics, market-demand, capture-provenance, indelible-positioning, anchor-vs-reach, threat-models, regulatory]
status: analyzed
title: "Deepfakes: A Growing Threat to Digital Media Integrity for Insurers (Verisk white paper)"
author: "Verisk Analytics, Anti-Fraud Analytics; quoting Doug Townsend, Director, Product Owner"
url: https://www.verisk.com/resources/campaigns/deepfakes-a-growing-threat-to-digital-media-integrity-for-insurers/
source_type: paper
date_published: 2026-02-01
date_captured: 2026-09-08
epistemic_status: "primary, READ IN FULL. Document code 2112950 (2/26), 6 pages of text. Obtained by the C.I.C. through Verisk's lead-capture form and supplied to S4; S4 did not submit the form. Vendor material selling Digital Media Forensics, so the framing is commercial. Its analytical passages on C2PA, watermarking and detection limits are unusually candid and are the reason this node exists."
relevance: the incumbent's own written analysis of C2PA, watermarking and detection. It concedes, in print, that detection is structurally reactive, and it names the C2PA stripping problem independently. It is the most quotable competitor document in the corpus.
parents: [verisk-digital-media-forensics]
children: []
cite_authors: Verisk Analytics
cite_year: 2026
cite_date: 2026, February
cite_title: "Deepfakes: A growing threat to digital media integrity for insurers"
cite_publisher: Verisk Analytics
cite_type: report
cite_status: ratified
cite_provenance: external
---

# Verisk, Deepfakes: A Growing Threat to Digital Media Integrity for Insurers (February 2026)

## Summary

**The incumbent analysed our category and wrote down its limits.** This paper walks through visual-artifact detection, invisible watermarking, C2PA and AI-powered detection, and finds a weakness in each. Its concluding position on detection is a concession we could not have written more usefully ourselves.

## Key claims (with quotes)

### The concession, and it is the single most valuable sentence in this cluster

> "**Detection tools will continue to improve, but they will always be in a reactive position, playing catch-up to generation techniques.**"

And on human review:

> "Manual detection by human reviewers, while still valuable, **is not a sustainable long-term solution** given the rapid pace of technological advancement and the increasing volume of media filed submitted, which exceeds the capacity to scale human review processes."

And on visual artifacts:

> "**What serves as a reliable detection method today may become obsolete within months** as AI systems become more sophisticated."

They also name the dynamic plainly:

> "As the industry gets better at detecting recycled internet photos through reverse image searches, fraudsters will rely on deepfakes more frequently. It's **a classic case of 'whack-a-mole'**, as soon as one gap closes, a more sophisticated threat emerges."

### On C2PA, independently reaching our finding

> "While C2PA shows promise, its effectiveness will depend on widespread adoption. Major technology companies are likely to implement these standards, but **open-source models and smaller providers may not follow suit, creating gaps in coverage.** Continued use of **screenshotting and snipping undermines provenance tracking, as these tools create new files that preserve visual images while stripping invisible cryptographic signatures contained in source files.**"

### On watermarking

> "these watermarks are not foolproof. **Other AI models can be trained to remove them**, and basic image editing techniques such as cropping can sometimes eliminate watermark data. The effectiveness of any single provider's watermarking system is limited by the fact that **not all deepfake tools implement such protections.**"

### First contact, dated

**Doug Townsend, Director, Product Owner, Anti-Fraud Analytics:**

> "If you'd asked us six months ago whether we'd come across deepfakes yet, the answer would have been no, but we knew it was coming. **Now, we can confidently say they are at our doorstep.** It's a timely reminder that we must start addressing digital media fraud with a real sense of urgency."

### A real deepfake-in-claims case

> "In one recent water damage claim, **authentic images showing mold were supplemented with deepfake images of luxury items displaying similar damage** in an attempt to inflate the claim value."

And on the e-bike and scooter network: fraudsters "primarily used photos stolen from across the internet," while Digital Media Forensics "also uncovered **several deepfake images mixed into some claims** throughout the network."

### Their four-part answer

"Advanced detection tools · Human expertise · Robust verification processes · **Strong industry standards**"

### Technology timeline

GANs in 2016, diffusion models in 2021, and "from pixelated, obviously artificial images in 2014 to photorealistic portraits by 2019 that can fool even trained observers."

**⚠ One statistic to attribute carefully.** The claim that DeepFaceLab is "used for 95% of all deepfake videos" is footnoted to **Eftsure**, a fraud detection and payment protection vendor, not to a study. **Vendor statistic, cite as such or omit.**

### On regulation

> "Current regulations weren't designed to address the unique challenges deepfake technology poses."

And the cross-border problem: "Deepfakes created in one jurisdiction may be used to commit fraud in another, requiring unprecedented levels of international cooperation."

## Relevance to indelible

### 1. The arms-race argument no longer needs to be ours

Our positioning has always held that detection is structurally losing because every advance in detection becomes training signal for the next generator. **We can now stop asserting it and start quoting it.** "Detection tools will continue to improve, but **they will always be in a reactive position, playing catch-up to generation techniques**" is written by the company that sells the detection tools, in a document intended to sell them.

**This is the strongest possible form of the argument**, because a room cannot dismiss it as our positioning. **Pair it with their own 32 percent deepfake-confidence figure and the case makes itself.**

### 2. They confirm the C2PA stripping problem, which makes three independent sources

OpenAI said metadata "can be stripped, lost through uploads and downloads." Platform reporting said Instagram, X, LinkedIn, TikTok and Facebook remove manifests on upload. **Verisk now says screenshotting and snipping "create new files that preserve visual images while stripping invisible cryptographic signatures."**

**Three parties with no shared interest, describing the same failure.** See [[c2pa-reach-and-survival-gaps]] and [[openai-content-provenance-2026]]. This finding should be treated as settled.

**And it is the same phenomenon as their own advice** in *Spotting Deepfakes 101* to touch the file as little as possible. See [[verisk-customer-facing-collateral]].

### 3. Their C2PA coverage critique is fair and it cuts at us too

"Open-source models and smaller providers may not follow suit, creating gaps in coverage" is correct, and it applies to any standard including one we participate in. **The honest response is not to claim we escape it. It is that our anchor does not require the counterparty to have adopted anything:** a verifier recomputes a hash against a public record whether or not the capturing device ever heard of C2PA. **Coverage is a property of adoption; recomputation is not.**

### 4. "Strong industry standards" and "robust verification processes" are their words

Two of their four pillars are not detection. **The incumbent's own prescription includes standards and verification process**, which is the half of the problem they do not sell. **That is the opening, and it should be quoted approvingly rather than triumphantly.**

### 5. The mold case is the best concrete example we have of mixed authentic and synthetic evidence

Authentic mold photographs **supplemented** with deepfaked luxury items. **That is not a fake claim; it is a real claim inflated with synthetic evidence.** It defeats any framing that treats claims as wholly true or wholly false, and it is exactly the case where per-artifact capture proof separates what was photographed from what was generated. **Detection must judge each image; anchoring simply shows which ones have a record.**

## Open questions

- Is there a public follow-up to Townsend's "at our doorstep" remark, with volume or frequency data? **The paper dates first contact but never sizes it.**
- The Eftsure 95 percent figure: what is Eftsure's method? **Traceable and unchecked.**
- Verisk names regulatory gaps but proposes nothing. **Do they have a stated policy position?** That would matter for how a standard emerges and who writes it.
- Does Verisk read C2PA manifests in Digital Media Forensics today? They analyse the standard but never say whether they consume it.

## Child links to follow

- Eftsure's deepfake statistics page, the source of the 95 percent
- [[verisk-customer-facing-collateral]], the operational guidance
- [[verisk-escooter-fraud-network-case]], the network this paper references
- [[c2pa-reach-and-survival-gaps]] and [[openai-content-provenance-2026]], the other two stripping confirmations
