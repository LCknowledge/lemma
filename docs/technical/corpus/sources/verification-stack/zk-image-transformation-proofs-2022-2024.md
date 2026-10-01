---
node: zk-image-transformation-proofs-2022-2024
cluster: verification-stack
themes: [verifiable-computation, anchor-vs-reach, computational-photography, reconstruction-provenance, claim-law, indelible-imagery]
status: analyzed
title: "ZK-IMG (Kang et al., 2022) and VerITAS (Datta, Chen and Boneh, Stanford, 2024): zero-knowledge proofs of image edits solve the derivative problem and inherit the origin problem whole, because the entire line ASSUMES tamper-resistant attested cameras"
author: "Daniel Kang, Tatsunori Hashimoto et al. (ZK-IMG); Trisha Datta, Binyi Chen, Dan Boneh, Stanford University (VerITAS)"
url: https://eprint.iacr.org/2024/1066.pdf
source_type: academic
date_published: "ZK-IMG 2022-11; VerITAS 2024"
date_captured: 2026-09-16
epistemic_status: "**Both papers read from their own PDFs and extracted locally with `pdftotext -enc UTF-8`: VerITAS 821 lines from the IACR ePrint, ZK-IMG 432 lines from arXiv.** **Every quotation verified present in the extracted text.** ⚠ **Read at abstract, introduction, threat-model and results depth. The proof-system constructions themselves were NOT worked through and 1G is not qualified to evaluate them.** ⚠ **ZK-IMG's full author list was not fully captured from the extraction; Daniel Kang (UIUC) and Tatsunori Hashimoto (Stanford) are confirmed, others are not recorded.** ✅ **PhotoProof WAS READ on 16 September, from the author-hosted PDF at Boston University, extracted locally, 1,364 lines. Its findings are in section 6 below.** ⛔ **NOT read: the croppable-signatures work (arXiv 2512.01845); and the wider verifiable-machine-learning survey (arXiv 2502.18535).**"
relevance: "Found on 16 September when the C.I.C. pushed back that Proposal F had been skimmed and asked what these directions actually offer that could impact design. This is the answer to a different question than F asked, and a more important one: it is the literature that closes the derivative problem ADR-008 leaves open, and it fails at precisely the point our architecture is strong."
parents: []
children: []
cite_authors: "Datta, T., Chen, B., & Boneh, D."
cite_year: 2024
cite_title: "VerITAS: Verifying image transformations at scale"
cite_container: "Cryptology ePrint Archive, Report 2024/1066"
cite_identifier: "eprint 2024/1066"
cite_type: academic
cite_status: agent-verified
cite_provenance: external
---

# Zero-knowledge proofs of image transformation

> ⭐ **BUCKET: `indelible.Imagery` for the derivative problem and the reach tier; `indelible.Infrastructure` because the same machinery is what Proposal C needs; Lemma open research, because this is architecture rather than product.**

## 1. What they do, and it is exactly the gap ADR-008 leaves open

**VerITAS, verbatim from its abstract:**

> the Coalition for Content Provenance and Authenticity (C2PA) developed a standard to verify image provenance that relies on digital signatures produced by cameras. **However, photos are usually edited before being published, and a signature on an original photo cannot be verified given only the published edited image.** In this work, we describe VerITAS, a system that uses zero-knowledge proofs (zk-SNARKs) **to prove that only certain edits have been applied to a signed photo.**

**ZK-IMG, verbatim:** *"a library for attesting to image transformations while hiding the pre-transformed image... To hide the input or output images, ZK-IMG will compute the hash of the images inside the ZK-SNARK."* **It also proposes *"methods of chaining image transformations securely and privately, which allows for arbitrarily many transformations."***

⭐⭐⭐ **That is the derivative problem, solved.** **This corpus records ADR-008 routing a wild copy back through the reach tier without recording the edit as an object, and records the Birthmark Standard's `parent_image_hash` as the nearest existing answer.** **A ZK edit proof is a categorically stronger answer: not a recorded assertion that an edit happened, but a proof that the published image is the result of declared transformations applied to a committed original.**

⭐⭐ **And it is privacy-preserving in the direction that matters for claims.** **The original need never be revealed. Only its hash and the output are.** **In an insurance context, where a claimant may have legitimate reason not to publish an unredacted original, that is a real property rather than a nicety.**

---

## 2. 🚨🚨🚨 And the assumption at the bottom of it is the one that is publicly broken

**ZK-IMG, verbatim, stating its own threat model:**

> ZK-IMG assumes the existence of tamper-resistant attested cameras. Namely, we assume these cameras produce attested images that are signed with a digital signature. **We further assume that the cameras cannot be tampered with**

🚨 **That is escalation 20, sitting as a foundational assumption under the whole ZK edit-proof line.**

**This corpus already holds that assumption falsified from four independent directions:** **Buchanan's working forgeries against C2PA Assurance Level 2 on fully patched devices; the C2PA Certificate Policy's controls all operating at enrollment and none at signing time; Katz 2007 and Goyal et al. 2010, where possession of a token IS authorization to invoke it by construction; and Saroiu and Wolman conceding in 2010 that "the attester will still sign."**

⭐⭐⭐ **So the field's most sophisticated answer to the derivative problem rests on the field's most thoroughly broken assumption about origin.** **The cryptography is excellent and the thing it is anchored to is not.**

---

## 3. ⭐⭐⭐ Where our architecture fits, stated carefully because it is the most useful idea here

**Both systems need one thing from the origin layer: a commitment to the original image's bytes that a verifier can check.** **ZK-IMG computes a Poseidon hash inside the SNARK; VerITAS proves knowledge of a valid signature over the original.**

**A publicly anchored content hash performs that commitment function, and it does so without an issuer.**

⭐⭐ **The substitution is the finding: replace "signature by an attested camera" with "content hash anchored in a public ledger", and the edit proof still works.** **What changes is what the composed claim MEANS, and it changes in both directions:**

*   ⛔ **Weaker: an anchor makes no claim about a device.** **"This came from a real camera" is gone, and it was never ours to give.**
*   ⭐ **Stronger: the composed claim no longer rests on an assumption that has been publicly falsified, and it has no issuer whose reputation a verifier must price.**

**The composed claim would read: these published bytes are the result of these declared transformations applied to bytes that existed at this time and have not changed since.** ⚠ **That is precisely our anchor-tier claim, extended over derivatives, and it is the first mechanism this corpus has found that could extend it that way.**

⛔ **1G IS NOT PROPOSING A DESIGN.** **Whether this composes cleanly, what the proof would commit to, and whether Poseidon-over-stored-bytes matches what we anchor are EE and 1B questions.** **This node establishes that the literature exists, that it is at practical scale, and that its weak point is our strong one.**

---

## 4. The economics, which are concrete and directly comparable to our own

**VerITAS, verbatim:** *"we are able to generate a proof of valid edits for a 90 MB image in just over thirteen minutes, costing about $0.54 on AWS per image"* with a weak signer such as a camera, and *"just over three minutes... only $0.13 on AWS per image"* with a more powerful signer. **In both cases *"proof verification time is less than a second."***

⭐ **Set against our own numbers: rung 1 of the margin ladder is $0.0416 per capture for Walrus storage and Sui gas.** **A ZK edit proof is therefore roughly THREE TO THIRTEEN TIMES our entire per-capture infrastructure cost.**

⚠ **But the comparison must not be drawn lazily, and this is where it would be easy to mislead ourselves.** **The proof is generated PER EDIT by whoever edits, not per capture by us.** **It is a cost on a different party at a different moment, and most captures are never edited.** ⭐ **Verification under a second is the number that matters for a carrier, and it is good.**

**Scale is solved to a useful point and not beyond it.** **VerITAS is *"the first to do so for realistically large images (30 megapixels)"*, which it notes is the size produced by Sony and Leica bodies, and is *"more than an order of magnitude larger than those tested in prior work."*** ⚠ **Prior work managed 128x128 and 1 MP. This is a fast-moving line and any number here dates quickly.**

---

## 6. ✅ PhotoProof, 2016, which completes a dated lineage running back to 1993

**Assa Naveh and Eran Tromer, Tel Aviv University, IEEE Symposium on Security and Privacy 2016.** **Read in full on 16 September after the C.I.C. asked why it had been skipped. There was no good reason.**

**What it does, verbatim:** *"Starting with a signed image, our scheme attaches, to each legitimately derived image, **a succinct proof of computational integrity attesting that the transformation was permissible**. Anyone can verify these proofs, and **generate updated proofs when applying further permissible transformations**. Moreover, the proofs are zero-knowledge so that, for example, **an authenticated cropped image reveals nothing about the cropped-out regions**."*

**It is built on Proof-Carrying Data, *"a cryptographic primitive for secure execution of distributed computations"*, and can be *"configured, according to application requirements, to allow any permissible set of (efficiently computable) transformations."***

⭐⭐ **Two properties matter to us that the 2022 and 2024 successors inherit.** **Proofs are COMPOSABLE: a further permissible transformation yields an updated proof, so a chain of edits stays verifiable.** **And they are zero-knowledge over the removed content, which in a claims context is the difference between redacting and destroying.**

**Its own stated limitation in 2016, verbatim:** *"proof verification takes mere milliseconds, but at present **the creation of proofs is too slow for many applications and common image sizes**."*

⭐⭐⭐ **THE LINEAGE IS NOW COMPLETE AND DATED, AND WE HOLD EVERY LINK:**

| year | work | what moved |
|---|---|---|
| **1993** | **[[friedman-trustworthy-digital-camera-1993]]** | **in-camera signing, detached signature, secret-free public verification** |
| **2016** | **PhotoProof** | **ZK proofs of permissible transformations, composable. Too slow to deploy** |
| **2022** | **ZK-IMG** | **HD images on commodity hardware, hides the input** |
| **2024** | **VerITAS** | **30 megapixels, minutes and cents, verification under a second** |

🚨 **AND PHOTOPROOF CITES FRIEDMAN.** **Its own text proposes that *"a secret signing key can be securely embedded inside the camera's Image Signal Processor (ISP)"*, crediting the idea to Friedman.** ⭐⭐ **The thirty-three-year-old paper this corpus found as the oldest architectural precedent is the acknowledged root of the modern ZK line. Two threads opened weeks apart turn out to be one thread.**

⛔ **And the origin assumption runs the whole length of it.** **Friedman's camera signs, PhotoProof's camera signs, ZK-IMG assumes cameras cannot be tampered with, VerITAS proves knowledge of a camera's signature.** **Thirty-three years of increasingly excellent cryptography, all anchored to the one assumption escalation 20 falsified.**

---

## 5. What this does not do

⛔ **It does not establish that the original image depicts anything.** **The analog hole is untouched: a ZK proof that an image is an unedited derivative of committed bytes says nothing about whether those bytes were a photograph of a screen.**
⛔ **It does not establish origin.** **That is the whole point of section 2.**
⚠ **It supports a defined transformation set.** **Cropping, resizing, greyscale and similar, which the Associated Press publishes as allowable edits.** ⛔ **The relationship between a defined edit set and the HDR+ pipeline in [[hasinoff-hdr-plus-burst-photography-2016]] is not addressed by either paper and is not obvious: an eight-frame merge onto an algorithmically chosen reference is not in anyone's allowable-edits list.**
⛔ **No artifact may claim we do any of this. We do not.**

## Connections

- **ADR-008's open derivative problem**, and the Birthmark Standard's `parent_image_hash`, both of which this supersedes conceptually.
- **Escalation 20**, which this literature assumes away and which we do not.
- **[[hasinoff-hdr-plus-burst-photography-2016]]**, whose pipeline is a transformation nobody's edit set covers.
- **Proposal C's threads 1 and 2**, which asked what is anchorable in a reconstruction. ⭐ **VerITAS's closing claim is the general form: the techniques *"apply broadly whenever there is a need to prove that an efficient transformation was applied correctly to a large amount of signed private data."* A reconstruction is such a transformation.**
- ⛔ **Unread: PhotoProof; croppable signatures (arXiv 2512.01845); the ZK verifiable-ML survey (arXiv 2502.18535).**
