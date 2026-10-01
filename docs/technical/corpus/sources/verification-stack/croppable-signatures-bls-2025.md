---
node: croppable-signatures-bls-2025
cluster: verification-stack
themes: [verifiable-computation, design-inputs, anchor-vs-reach, indelible-imagery]
status: analyzed
title: "Perazzo et al., JPEGs Just Got Snipped: Croppable Signatures Against Deepfake Images (arXiv 2512.01845): a homomorphic BLS signature that survives cropping and breaks on everything else, O(1) in size, with no trust in whoever crops"
author: "Pericle Perazzo, Massimiliano Mattei, Giuseppe Anastasi, Marco Avvenuti, Gianluca Dini, Giuseppe Lettieri, Carlo Vallati"
url: https://arxiv.org/pdf/2512.01845
source_type: academic
date_published: 2025-12-02
date_captured: 2026-09-16
epistemic_status: "**Read from the arXiv PDF, extracted locally with `pdftotext -enc UTF-8`, 353 lines.** **The abstract is quoted verbatim and verified present.** ⚠ **Read at abstract and term-survey depth. The BLS construction, the JPEG adaptation and the experimental sizing were NOT worked through, and 1G is not qualified to evaluate the cryptography.** ⚠ **Recent: December 2025, arXiv, no peer-reviewed venue version located.**"
relevance: "The C.I.C. asked for design inputs for the next sprint. With [[zk-image-transformation-proofs-2022-2024]] this completes a priced menu for the derivative problem ADR-008 leaves open, and this is the cheap end of it by several orders of magnitude for the single most common edit."
parents: [zk-image-transformation-proofs-2022-2024]
children: []
cite_authors: "Perazzo, P., Mattei, M., Anastasi, G., Avvenuti, M., Dini, G., Lettieri, G., & Vallati, C."
cite_year: 2025
cite_title: "JPEGs just got snipped: Croppable signatures against deepfake images"
cite_container: "arXiv"
cite_identifier: "arXiv:2512.01845"
cite_type: preprint
cite_status: ratified
cite_provenance: external
---

# Croppable signatures

> ⭐ **BUCKET: `indelible.Imagery` for the derivative problem in the claims path; Lemma open research for the mechanism.**

## 1. What it does, verbatim

> we propose a method that leverages BLS signatures... to implement **signatures that remain valid after image cropping, but are invalidated in all the other types of manipulation, including deepfake creation**. Our approach **does not require who crops the image to know the signature private key or to be trusted in general**, and it is **O(1) in terms of signature size**

**Adapted to the JPEG standard, with the size of a signed image tested experimentally.**

---

## 2. ⭐⭐⭐ Why it matters to the sprint: the derivative menu now has a cheap end

**This corpus now holds four answers to "what happens to our claim when the image is edited", and they differ by orders of magnitude in cost.**

| approach | what it establishes | cost |
|---|---|---|
| **Nothing** (today's ADR-008) | the wild copy routes back through the reach tier; the edit is not an object | free, and weak |
| **Recorded lineage** (Birthmark `parent_image_hash`) | an **assertion** that this derives from that | near free, and it is a claim rather than a proof |
| **Croppable BLS signature** | a **proof** that only cropping happened | ⭐ **O(1) signature, no proof generation, no trust in the cropper** |
| **ZK edit proofs** (ZK-IMG, VerITAS) | a **proof** that only declared transforms happened, hiding the original | **$0.13 to $0.54 and 3 to 13 minutes per proof at 30 MP**, verification under a second |

⭐⭐ **Cropping is the most common edit in a claims workflow, and it is the one a claimant has the most innocent reason to perform: removing a bystander, a licence plate, a neighbouring property.** **An O(1) construction that survives exactly that and breaks on everything else is a strikingly good fit for the narrow case, at a cost that rounds to nothing.**

⚠ **And the limits are equally sharp.** **It handles cropping. Not rotation, not resizing, not re-encoding, not the multi-frame merge that [[hasinoff-hdr-plus-burst-photography-2016]] shows a phone photograph actually is.** ⛔ **A scheme that breaks on "all the other types of manipulation" will also break on ordinary pipeline processing, and whether that is a feature or a fatal deployment problem depends entirely on where in the pipeline it is applied.**

---

## 3. What it assumes, and the notable thing is what it does not

⭐ **Unlike the ZK line, this paper does NOT rest on tamper-resistant attested cameras.** **Measured over the extracted text: "trusted camera" 0, "secure element" 0, "tamper" 0, "trusted hardware" 0, "attested" 1.** **C2PA appears 4 times.**

⚠ **It still needs a signer at origin, which is the same structural position, but it does not import the attestation assumption that [[zk-image-transformation-proofs-2022-2024]] states explicitly and that escalation 20 falsified.**

⭐⭐ **So the same substitution is available and is cleaner here: if the origin commitment is an anchored content hash rather than a camera signature, this becomes a proof that a published crop derives from bytes that existed at a time and have not otherwise changed.** ⛔ **1G is NOT proposing a design. Whether a homomorphic signature composes with a hash anchor is a cryptographic question for someone qualified, and the answer may well be no.**

## Connections

- **[[zk-image-transformation-proofs-2022-2024]]**, the expensive and general end of the same menu.
- **ADR-008's open derivative problem**, and the Birthmark Standard's recorded lineage.
- **[[hasinoff-hdr-plus-burst-photography-2016]]**, the pipeline that breaks any scheme applied before it.
- **Cluster candidate G, `verifiable-computation`, below the breakPoint.**
