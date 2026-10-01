---
node: friss-verisk-media-check-2025
cluster: competitive-landscape
themes: [insurance-economics, market-demand, indelible-positioning, anchor-vs-reach]
status: analyzed
title: "FRISS Media Check and Verisk Claims UK, and the pattern-versus-media boundary in insurance fraud tooling"
author: "FRISS / Verisk Claims UK; boundary corroborated against Shift Technology and Guidewire"
url: https://www.verisk.com/company/newsroom/friss-and-verisk-claims-uk-join-forces-to-combat-digital-media-fraud/
source_type: article
date_published: 2025-07-10
date_captured: 2026-09-07
cite_authors: FRISS
cite_year: 2025
cite_date: 2025, July 10
cite_title: FRISS and Verisk Claims UK join forces
cite_container: FRISS
cite_type: webpage
cite_status: agent-verified
epistemic_status: "primary press release, read in full via a rendering browser. Vendor announcement, so capability language is promotional. **A Shift Technology boundary claim taken from a competitor's comparison page was CARRIED HERE AND WAS WRONG; corrected 7 September 2026 against Shift's own case study.** The correction is left visible rather than erased. **Extended 9 September 2026 with FRISS's own Media Check product page**, read directly as tracker item 35, which is a different source from the partnership release above and is treated separately below. **⚠ A secondary claim that Media Check uses sensor-noise / PRNU analysis was checked against FRISS's own page and is NOT supported there; it is recorded as unconfirmed rather than repeated.**"
relevance: establishes that the insurance fraud tooling market splits cleanly into pattern-based and media-forensic, that Verisk's engine is the media-forensic layer on both sides of the Atlantic, and that the category's own core-systems vendor is now telling carriers to adopt provenance. The 9 September product-page reading adds that FRISS leads with duplicate detection, the same posture as Verisk, and publishes an accuracy figure with no denominator.
parents: [verisk-digital-media-forensics]
children: []
---

# FRISS Media Check, Verisk's engine in Europe, and where the category divides

## Summary

FRISS, a Utrecht-based P&C fraud vendor, embedded **the EU edition of Verisk's Digital Media Forensic service** into a new product suite called FRISS Media Check in July 2025. **The same engine now covers both the US and European markets.** Alongside it, two things become visible: the market divides by **what a tool reasons over** rather than by vendor, and the largest insurance core-systems vendor is recommending provenance rather than detection.

## Key claims (with quotes)

**The partnership, 10 July 2025, Utrecht:**

> "This collaboration introduces the EU edition of Verisk's powerful Digital Media Forensic service into FRISS Media Check, a newly launched solution suite designed to help insurers in the European market tackle the escalating threat of photo and document (digital media) fraud head-on."

**What it does, and note the tense throughout is post-submission:**

> "Verisk's Digital Media Forensics applies advanced AI-driven algorithms to unstructured image data, systematically analyzing each customer-submitted loss photo to identify anomalies and potential fraud with speed and precision."

**Pieter Nel, Chief Commercial Officer at FRISS:**

> "Digital fraud continues to evolve at an alarming pace, and the explosive rise of deep fakes over the past year has introduced an unprecedented threat to the insurance industry."

**Chris Sawford, Managing Director, Claims UK at Verisk:**

> "Together, we are empowering insurers to enhance fraud detection, mitigate risk exposure, and strengthen trust in digital evidence."

**Availability:** part of FRISS Claims Analytics, to European insurers immediately.

## The boundary: pattern-based is not media-forensic

**⚠ CORRECTED 7 September 2026. The competitor's claim was wrong as stated and this node carried it for a few hours.** A comparison page asserted Shift "was not designed to detect deepfakes and does not analyze media." **Shift's own case study contradicts that plainly.** It performs **content-based image analysis**: "image similarity scoring to detect that the same refrigerator photo appeared in multiple claim submissions," using "computer vision-based photo analysis with network link detection," which "compares image features to generate a similarity score that flags potential duplicates, **even if images have been cropped, resized, or slightly altered.**"

**The real boundary is narrower and more useful than the false one.** Shift analyzes media for **reuse**, not for **synthesis**. Similarity scoring finds the same refrigerator twice; it does not tell you whether a refrigerator was generated. **So the tier below is right about the layers and was wrong about which layer Shift sits in: it spans pattern and media-forensic, on the duplicate axis only.**

**One observation worth carrying.** Shift's similarity matching that survives cropping and resizing is **perceptual-hash-class matching**. Our own canon demotes pHash to **discovery-only**, never proof. **Shift uses it for exactly that, to surface candidates for a human investigator, which is the legitimate use.** An incumbent independently landing on our own doctrine's boundary is a useful sanity check on ADR-008.

**The market therefore has two distinct layers**, and conflating them is the mistake to avoid on a competition slide:

| Layer | What it reasons over | Named players |
|---|---|---|
| **Pattern / data** | Claim attributes, networks, histories | Shift Technology, Verisk ClaimSearch scoring, FRISS core |
| **Media forensic, reuse axis** | Is this image the *same* as one seen before? | **Shift** (similarity scoring), **Verisk** (cross-carrier duplication) |
| **Media forensic, synthesis axis** | Was this image *altered or generated*? | **Verisk Digital Media Forensics** (US and, via FRISS, EU) |
| **Provenance at capture** | Whether the artifact is what it claims to be, established before submission | Truepic, Numbers Protocol, device C2PA, **indelible.Imagery** |

## Guidewire, and why this node matters more than a partnership usually would

**Guidewire is the core claims system a very large share of P&C carriers run on.** In January 2026 its Global Industry Advisory Lead for Claims, Michael T. Anderson, published a four-pillar defense against AI-generated media fraud. **Pillar 1 names provenance directly:**

> "C2PA content credentials help adjusters validate where and how a photo, document, audio or video was captured"

**Pillar 4 is "shared provenance and authenticity ecosystems."**

He also states, and this figure needs care:

> "20-30% of insurance claims may now include altered images, fabricated documents, or synthetic medical reports"

## FRISS's own product page, read 9 September 2026 (tracker item 35)

**A separate source from the partnership release above, and it says less than the release implies.**

> Media Check is a "powerful **AI-driven media checker that spots tampered visuals**, right inside your current workflow," detecting "manipulated media such as images and documents."

**The six capabilities it lists, in the order it lists them:**

1. **Duplicate image detection**
2. Image metadata extraction
3. Image manipulation detection
4. PDF document integrity checking
5. AI deepfake detection
6. Format support: `.jpg .jpeg .png .gif .tiff .bmp .pdf`

**⚠ Duplicate detection is listed first, which is the same posture as Verisk.** Both the US network and its European distribution lead with *have we seen this before*, not with *is this real*. **That is the contributory-database blind spot appearing on a second vendor's page**, and it is the strongest corroboration yet that the industry's deployed answer is matching rather than authentication.

### Three things the page does not contain, and each matters

**No mention of sensor noise, camera fingerprinting or PRNU.** Secondary coverage of the Verisk partnership attributes PRNU-style analysis to Media Check. **FRISS's own page does not, and 1G will not assert it.** **If it were true it would be significant**, because it would put a technique with a measured, threshold-chosen error rate into a live insurance product; see [[evidentiary-standing-hash-and-ledger]] §PRNU. **Recorded as unconfirmed.**

**No mention of Verisk.** The partnership release is a Verisk newsroom item; FRISS's product page does not reference the relationship. **Not a contradiction, but worth knowing before describing the integration to anyone.**

**No limitations, no false-positive rate, no failure conditions.** For a detection product, that absence is the pattern this corpus keeps finding.

### The one figure, and it goes to quarantine

> "**18% Accuracy improvement**"

**No baseline, no denominator, no definition of accuracy, no measurement context.** **Improvement over what, measured how, on whose data, is unstated.**

**By our own sourcing rule this is unusable: a figure with no stated method is exactly what the quarantine list exists for.** It sits beside the Guidewire 20-to-30 percent figure already quarantined in this node, which came from the same market and failed for the same reason.

## Relevance to indelible

**The category's own infrastructure vendor is arguing our thesis, in an insurance context, to our buyer.** That is a stronger validation than any analyst forecast in the corpus. It also means **the room may already have heard "C2PA" from Guidewire before it hears it from us**, which changes the differentiation slide's job: not to introduce provenance, but to explain why our provenance survives an adversary and a vendor failure when a certificate-anchored one may not.

**The three-layer table is the competition slide.** The deck currently lists seven competitors flat, which puts a detection vendor and a capture-provenance vendor in the same column and invites the reading that we are one of many similar things. **Layering it shows we are the only entry in the bottom row that a claimant's own phone can reach**, and it lets us concede the top two rows generously, which buys credibility.

**Verisk's engine covering both continents is a real barrier and should be said out loud.** A European carrier evaluating us is likely already running the same forensic engine as a US carrier, through FRISS. **There is no geography where the incumbent is absent.**

## Open questions

- ~~The 20 to 30 percent figure has no visible source.~~ **TRACED 7 September to Shift Technology, Solomon Philip, 5 September 2025, which gives no methodology at all, and which says 25-30 where Guidewire says 20-30. STAYS QUARANTINED in both forms.**
- Does FRISS Media Check add anything of its own to Verisk's engine, or is it purely distribution?
- ~~Shift's actual media capability needs confirming from Shift.~~ **Done 7 September. Shift does content-based image analysis; the competitor's claim was wrong.**
- Has Guidewire built any C2PA ingestion into its claims product, or is the blog aspirational? **If Guidewire ships provenance ingest, our integration path shortens dramatically and so does Verisk's advantage.**

## Child links to follow

- Shift Technology's own product documentation, to confirm or kill the media boundary claim
- Guidewire's blog post and any product announcement following it
- FRISS Media Check product page at friss.com
- The source, if any, of the 20 to 30 percent claim
