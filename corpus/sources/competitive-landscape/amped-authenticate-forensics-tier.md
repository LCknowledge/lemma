---
node: amped-authenticate-forensics-tier
cluster: competitive-landscape
themes: [capture-provenance, threat-models, indelible-positioning, anchor-vs-reach]
status: analyzed
title: "Amped Authenticate and the forensic-examiner tier"
author: Amped Software
url: https://ampedsoftware.com/authenticate
source_type: org-site
date_published: "ongoing product page"
date_captured: 2026-09-07
cite_authors: Amped Software
cite_year: n.d.
cite_title: Amped Authenticate
cite_container: Amped Software
cite_type: webpage
cite_status: agent-verified
epistemic_status: "primary vendor material, read in full. Amped is an established forensic tool vendor whose output is used in court, so its technical descriptions are more conservative than typical marketing. Efficacy claims are still the vendor's own. **Extended 10 September 2026:** the Authenticate product page was re-read in full in a rendering browser, and **the vendor's own blog was searched for `C2PA` (no results found) and `Content Credentials` (one unrelated event post).** The C2PA finding below is an absence across three public surfaces; **the user manual and release notes were not obtained and would be definitive.**"
relevance: this is the tier the evidence ends up in when a claim becomes a dispute, and it is the tier whose limits define what our proof is worth. It is also the closest thing to a neutral referee in the landscape, and it is not a competitor so much as the standard we would be measured against.
parents: [verisk-digital-media-forensics]
children: []
---

# Amped Authenticate, and the forensic-examiner tier

## Summary

Amped Software sells forensic image and video authentication to "digital forensic experts and intelligence agencies worldwide." Its output is designed for courtroom use. **This is where a disputed claim photograph goes when the money is large enough**, and understanding what this tier can and cannot establish tells us exactly what our proof is worth to opposing counsel.

## Key claims (with quotes)

**Camera ballistics, and this is the most important technique in the landscape for us:**

> "Every camera leaves a distinctive noise in the produced images."

Users build a Camera Reference Pattern from known images of a device and test whether an evidence image came from that specific camera. It works "even when the image has been mildly compressed, rotated by multiples of 90 degrees, downscaled, or cropped."

**File format analysis** compares JPEG quantization tables against "more than 14k tables from thousands of camera models" and can identify social-media origin.

**Tampering detection** is local analysis over "JPEG compression, artifacts left by interpolation algorithms, local noise consistency analysis, and suspicious similarity of cloned regions."

**Deepfake detection, and this deserves detail because it is the clearest worked example of the arms race in the whole corpus.**

The **Face GAN filter** is two-stage. It first localizes faces in the image, then runs each face through a deep neural network that classifies it as GAN-generated or not, returning a confidence between 0 and 1. A GAN is an adversarial pair: a **generator** synthesizing faces and a **discriminator** trained to tell synthetic from real, trained against each other.

**The output is deliberately hedged, and the hedging is the honest part.** Above 0.8 the label is **Real** (green) or **Fake** (red). Below 0.8 Amped refuses to commit and writes **"Uncertain Not GAN"** or **"Uncertain GAN"**. The underlying algorithm was published in the *Journal of Imaging* in 2022.

**Amped states its own limits plainly, and these are the sentences to quote rather than paraphrase:**

> "less explainable than the other algorithms"

> "a single piece of evidence from the Face GAN Detection filter wouldn't be sufficient to confidently testify in court that the face is not real"

**And here is the part that matters most.** The Face GAN filter shipped in **November 2022**. In **May 2024** Amped had to ship a **separate Diffusion Model filter**, because a detector trained on GAN artifacts does not catch diffusion-generated images. **A new generator family required a new detector, roughly eighteen months later, from a serious forensic vendor.**

**The evidentiary standard it holds itself to:**

> "Accurate Repeatable Reproducible"

with filters "based on tens of scientific papers and studies" and experimental validation.

**Stated limits:** video analysis performs "less effectively" with "digital stabilization", and the GAN filter needs a visible face.

**C2PA is not mentioned anywhere in the product description.**

## Relevance to indelible

**This tier is the honest benchmark and we should measure ourselves against it rather than against marketing.** Amped is what a serious adversary's expert brings. Three things follow.

**One, PRNU camera ballistics is genuinely strong and genuinely narrow.** It can tie an image to a *specific physical device*, which is more than we claim, but **it requires prior access to that device to build the reference pattern.** In a claims dispute the carrier rarely has the claimant's phone. **Our proof needs no access to the device after the fact**, because the binding was made at capture and published. That is a real and defensible distinction, and it is the kind a court understands.

**Two, everything in this tier is probabilistic and post hoc, including the parts that are excellent.** A confidence score between 0 and 1 on a face is evidence, not proof, and it is contestable by an opposing expert with a different tool. **A hash that either matches or does not is not a matter of expert opinion.** This is the sharpest formulation available of our claim, and it belongs in the differentiation slide: *we move the question from what an expert believes about the file to what anyone can recompute from it.*

**Three, and this is the discipline.** Amped answers questions we do not: was this region cloned, which camera model produced it, has it been through Facebook. **We answer one question and answer it absolutely.** Overclaiming into their territory is how we would lose credibility with the exact audience that decides disputes. **We do not detect manipulation. We make manipulation detectable by making the original checkable.**

**The absence of C2PA from a serious forensic vendor's toolset is worth noting and not overreading.** It may mean the standard has not reached the examiner's bench, or simply that the page is not exhaustive. **Do not use this absence as a claim without checking.**

## Open questions

- ~~Does Amped read C2PA manifests today? The page does not say.~~ **ANSWERED 10 September 2026, and the answer is a well-evidenced negative across every public surface.** **A site search of the entire Amped blog for "C2PA" returns "No results found."** A search for "Content Credentials" returns exactly one hit, an unrelated 2024 event announcement. And the Authenticate product page, re-read in full to confirm it had rendered rather than trusting a single extraction, describes 40+ tools, integrity verification, processing analysis, deepfake detection, PRNU ballistics and OSINT, and **contains the strings C2PA, Content Credential, manifest and provenance nowhere at all.**

  **Scope stated so the finding is not overread: this is absence from three public surfaces, not proof of absence from the product.** The definitive source is the user manual or release notes, **which were not obtained.** **But three independent silences from a vendor that documents bibliographic references for every single filter it ships is strong evidence**, and it is the answer to the contradiction item 14 raised.

  ⭐ **What it means, taken with item 57: the forensic-examiner bench does not read provenance standards, it reconstructs history from the artifact.** Amped attributes by sensor and file structure; Medex fingerprints the container's writer. **Neither consults a signature.** For us this cuts both ways: **the examiner tier is not a channel for a provenance claim today, and it is also not a competitor to one.**
- Would a forensic examiner accept a public hash anchor as evidence, and under what foundation? **This is a question for L0 and outside counsel, not for S4**, and it is the one that determines whether our proof is worth what we say it is worth in a dispute.
- What is the false-positive rate of the Face GAN filter, and has any of it been tested under Daubert?
- Medex Forensics, Cellebrite and Magnet were searched for and not captured. **The forensics tier is one node deep and should be at least three.**

## Child links to follow

- Amped's C2PA position, if any
- Medex Forensics, Cellebrite, Magnet Forensics: the rest of this tier, uncaptured
- Daubert and Frye treatment of PRNU and of hash-based authentication
