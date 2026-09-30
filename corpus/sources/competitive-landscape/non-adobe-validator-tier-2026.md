---
node: non-adobe-validator-tier-2026
cluster: competitive-landscape
themes: [capture-provenance, anchor-vs-reach, mission-kin, decentralized-substrate, indelible-positioning]
status: analyzed
title: "The non-Adobe validator tier: Verifieddit and ProofMode, and the architectural peer hiding inside the second one"
author: Sanmarcsoft (Verifieddit); Proofmode Reality Systems, LLC, with Guardian Project, WITNESS and Okthanks (ProofMode)
url: https://verifieddit.com
source_type: org-site
date_published: 2026-09-10
date_captured: 2026-09-10
epistemic_status: "**two primary vendor sites read in full in a rendering browser, plus the UMBC study's validator results read from the paper itself.** Verifieddit's pricing, sample-media descriptions and footer attribution and ProofMode's product ecosystem, news items and sponsorship footer were read directly. **The validator comparison table and its three worked examples were then extracted from the study PDF** (`eprint.iacr.org/2026/804`) with `pdftotext -layout`, rather than inferred from the vendor sites, which do not evidence it. **Not read: either tool's source code or documentation trees. Neither tool was run against a test file.** Vendor capability statements here are their own and are unaudited; the disagreement results are the study's measurements, not ours."
relevance: "the two non-Adobe validators UMBC tested, and the measured evidence that conforming validators disagree with each other on the same file. Also the place where the closest architectural and structural peer to indelible.Imagery in the whole landscape walk turned up, which is ProofMode."
parents: [c2pa-technical-study-full-2026, c2pa-conformance-registry-2026]
children: [proofmode-baseline-media-cooperative, umbc-validator-disagreement-results]
cite_title: The non-Adobe C2PA validator tier, 2026
cite_type: webpage
cite_status: agent-verified
cite_provenance: composite
---

# The non-Adobe validator tier

## Summary

Item 90 asked for the two non-Adobe validators the UMBC team tested, on the grounds that **their disagreement is the evidence for the validator-consistency failure.** Both sites were read, and then **the study's own validator results were read from the paper**, which is where that evidence actually lives. **Four validators, four different answers on one valid image.**

**What the pass did surface is a finding item 90 was not looking for: ProofMode is the closest thing to indelible.Imagery anyone has built.**

## Key claims (with quotes)

### Verifieddit: a client-side validator that is unusually candid about untrusted signers

Built by **Sanmarcsoft**, a Content Authenticity Initiative member. **MIT licensed, open source**, with a Chrome extension and a paired enterprise issuing service at `trusteddit.com`.

> "Cryptographic proof of where any photo, video, or audio came from, **read in your browser**, in under a second, for free."

> "All media analysis happens **client-side in your browser**. Your files never touch our servers."

**⭐ Their own sample files are labelled with the case most tools hide.** Three of the samples are described as:

> "Should read Authentic: signed and intact, **but the signer is not in the trust list.**"

> "a signed PNG, intact, **from a signer we do not vouch for.**"

**That is Krawetz's central complaint surfaced deliberately in a vendor's own demo set**, and it is more honest than the ecosystem's norm. They also ship a sample for **"WebP signing path: the format most verifiers get wrong,"** which implies they know validators disagree.

**⚠ And then the marketing contradicts it.** The same site says C2PA credentials **"create an unforgeable chain of custody from capture to publication."** **"Unforgeable" is falsified by Buchanan's working forgeries and by the UMBC analysis.** The tool is careful; the copy above it is not.

Their stated market driver is compliance: **"AUG 2026, EU AI Act Article 50"**, plus stock-platform indemnification and audit trails.

### ⭐⭐ ProofMode: a capture app, a verifier, decentralized preservation, and a cooperative

> "Capture, notarize and verify media with **open, decentralized, and privacy-focused tools.**"

Four products: **Capture** (a free open-source camera app "with built-in provenance and authentication for chain of custody"), **Verify**, **Develop** (an SDK "including C2PA and AI detection"), and **Preserve**:

> "Processes and tools for **reliable, redundant, longterm storage of verifiable proof on decentralized web technologies**."

**"Proofmode Android is C2PA Conformant"**, having passed the C2PA Conformance Process on **8 May 2026**.

> "Proofmode is a collaborative effort between PRS Guardian Project, WITNESS, and Okthanks **since 2013**. We have been primarily sponsored by WITNESS and the **Filecoin Foundation for the Decentralized Web**."

**And a structural detail that is not incidental: "Baseline, A Media Cooperative."**

**⚠ One thing they claim that we do not.** Their interface reports **"AI Generated: YES/NO"** alongside **"Media Edited: YES/NO."** That is a detection claim about the content, sitting beside a provenance claim about the file. **Claim law forbids us the first of those.**


### ⭐⭐ The disagreement itself, read from the UMBC study rather than inferred

**Added the same session.** The vendor sites do not evidence validator disagreement; the study does, in a four-column table testing Adobe and Verifieddit (both on the conforming products list) against CAI and ProofMode (both not on it).

| Example | Adobe | Verifieddit | CAI | ProofMode |
|---|---|---|---|---|
| **1.** GenAI with swapped timestamp | Valid, AI | Valid, Untrusted, AI | Valid, AI | **Valid, Not AI** |
| **2.** ChatGPT-4o, no timestamp | Not Found | **Expired** | Not Found | **Valid, Not AI** |
| **3.** Nikon Z6 III camera forgery | Valid, Not AI | **Invalid, Untrusted** | Valid, Not AI | Valid, Not AI |

**Example 1: not one of the four detected that the timestamp had been swapped**, violating security goal SG3. ProofMode additionally reported an AI-generated image as **"Not AI"** while the other three called it AI.

**Example 2 is the sharpest: four validators, four different answers, on one valid image.** The study's own caption says validators **"produce inconsistent results on this valid image, violating SG4."** Only Verifieddit was right:

> "ProofMode states that the Cr is valid; CAI and Adobe fail to detect the Cr; and **Verifieddit states correctly that the signing certificates are expired.** ProofMode and Verifieddit fail to indicate that OpenAI is not on the conforming products list."
* ~~The actual item 90 question is still open.~~ **ANSWERED, from [[c2pa-technical-study-full-2026]] rather than from the vendor sites.** ⚠ **The misordered step is recorded rather than tidied away: the disagreement evidence was always in the study already sitting in our corpus, and it was chased through two vendor homepages first.** The vendor pass was not wasted, since it found ProofMode, but it was not the shortest route to what was asked. **Check the corpus before the web.**
> "This example highlights a **problematic future for aged Crs: users will be unable to verify them**."

**Example 3, the Nikon forgery: three of the four called a forgery signed with a revoked certificate valid.**

> "The CAI, Adobe, and ProofMode validators state the Cr for Horshack's forgery is **valid**. Verifieddit indicates that the Cr is invalid, **likely because Verifieddit does not reference entries on the ITL.** Because the specifications do not strictly require a full check for revocation, **none of the validators indicate that Nikon's C2PA certificate has been revoked.**"

**Verifieddit got the right answer for a reason unrelated to revocation.** It rejected the certificate because it restricts itself to the public conformance trust list, not because it detected the revocation. **Nobody detected the revocation.**

**And a governance detail worth keeping:** C2PA deprecated the Intermediate Trust List on 1 January 2026, stating **"No new entries will be added, and no updates will be made."** The study records that **CAI then issued three further updates, most recently in March.**

## Relevance to indelible

**1. 🚨 ProofMode is the closest architectural and structural peer found in the entire landscape walk, and that has to be said plainly.** A capture app with provenance at capture, a verifier, decentralized storage for long-term preservation, funded by the Filecoin Foundation for the Decentralized Web, **organized around a media cooperative**, and running since 2013. **Capture, decentralized storage, cooperative governance is our sentence, and they have been saying it for thirteen years.**

**This joins Attestiv, Birthmark, DataTrails and the perceptual-hash registry as another instance of our architecture, and it is the one closest to our values rather than merely our mechanism.** Escalation 18's no-novelty rule holds and is reinforced from a new direction.

**The difference worth identifying properly, and it needs work rather than assertion:** they notarize and preserve; we anchor a content hash on a public ledger so anyone re-derives the proof with no backend. **Whether that is a real distinction or a difference in emphasis cannot be settled from a homepage**, and no artifact may claim differentiation from them until somebody reads their preservation and notarization design. **This is the single most important follow-up in this node.**

**2. Verifieddit's honesty is usable and their overclaim is a warning.** The sample set that says *"the signer is not in the trust list"* is exactly the disclosure discipline we hold ourselves to, and a fair-minded artifact can say so. **Their "unforgeable chain of custody" line is the failure mode we are one careless sentence away from ourselves**, and it is worth keeping as a concrete example of how quickly a careful product acquires an indefensible tagline.

**3. Both are client-side, which weakens a differentiator we lean on.** Verifieddit verifies in the browser with nothing uploaded. **"Verification happens in your browser with no backend" does not distinguish us from this tier.** What may still distinguish us is what is being verified against, a public ledger rather than a certificate chain, and that is the line to sharpen.

**4. Compliance is the stated buyer in this tier.** EU AI Act Article 50 and licensing indemnification, not fraud. **That is consistent with the corpus finding that no regulation obliges anyone to prove a photograph authentic**, and it shows where the money currently is for everyone who is not selling into insurance.

## Open questions

* **The actual item 90 question is still open: what did UMBC find when these two validators disagreed?** That lives in the study's results, not on these sites. **[[c2pa-technical-study-full-2026]] is already in the corpus and is the place to look.** It should not have been chased through vendor homepages first, and this node records that as a misordered step.
* **What does ProofMode's Preserve actually do?** Filecoin sponsorship suggests Filecoin or IPFS. **Which substrate, what is anchored, and is anything on a ledger?** This decides whether they are an architectural peer or an architectural twin.
* **What is Baseline, the media cooperative?** A cooperative holding verified media is adjacent to Lemma's shape and may be worth S7's attention.
* **Does ProofMode's AI detection claim rest on a third-party model?** If so it inherits the detection tier's reliability problems inside an otherwise provenance-first product.

## Child links to follow

* **ProofMode's Preserve documentation and the Baseline cooperative**, the two highest-value follow-ups here.
* **The UMBC study's validator results section**, which answers item 90 as originally asked.
