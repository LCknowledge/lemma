---
node: krawetz-c2pa-court-of-law
cluster: adversarial-analysis
themes: [capture-provenance, anchor-vs-reach, threat-models, regulatory, indelible-positioning, insurance-economics]
status: analyzed
title: "C2PA in a Court of Law (Neal Krawetz, Hacker Factor, October 2025)"
author: "Neal Krawetz (Hacker Factor)"
url: https://hackerfactor.com/blog/index.php?/archives/1080-C2PA-in-a-Court-of-Law.html
source_type: article
date_published: 2025-10-20
date_captured: 2026-09-10
cite_authors: Krawetz, N.
cite_year: 2025
cite_date: 2025, October 20
cite_title: C2PA in a court of law
cite_container: The Hacker Factor Blog
cite_type: webpage
cite_status: agent-verified
epistemic_status: "primary, **read via a rendering browser; roughly the first 13,000 characters captured, covering the admissibility framework, the FotoForensics criteria, the three-photo Pixel 10 analysis and the start of the depth-map finding.** ⚠ **The tail is unread**, from the haystack depth-map example onward. **He states plainly and repeatedly that he is not an attorney**, and the legal framing should be read as a practitioner's working understanding rather than legal advice. The three test photographs were captured by a third party who gave permission; the analysis is checkable at the three analyzer links he provides."
relevance: "the admissibility question our beachhead actually turns on, with a ready-made criteria checklist we can score ourselves against honestly. It also contains a two-clock timestamp defect on the Pixel 10 that is a direct and specific warning about our own RF-6 design."
parents: [pixel-10-c2pa-titan-m2, krawetz-save-the-date-backdating]
children: []
---

# C2PA in a Court of Law: the admissibility bar, and a provenance layer that made evidence worse

## Summary

**Krawetz asks whether a C2PA-signed Pixel 10 photograph should be accepted as reliable evidence, and answers no.** Not because the cryptography fails, but because of **timestamp inconsistencies, metadata excluded from the signature, and unexplained per-image variation.**

**Two things here are more valuable to us than the verdict.** He lays out **an explicit criteria checklist** for what makes a forensic tool admissible, drawn from his own service passing that bar. **And he documents a two-clock timestamp defect that our own design is one decision away from reproducing.**

## Key claims (with quotes)

### Why risk-averse buyers move slowly, which is our sales cycle described by someone else

> "If you work in the **financial, medical, or insurance fields**, then you have **legal liability**. You're not going to adopt something that puts you or your company at risk. **If you can't trust that a tool's results will be consistent or trustworthy, then you're not going to use it.**"

He describes clients with multi-month release cycles, three successive test environments, and malware scanning before production.

### The admissibility framework

> "Forensics effectively means **'for use in a court of law'**... it needs to comply with the **Daubert or Frye** standards and the **Federal Rules of Evidence.**"

**Frye** rests on "**general acceptance**... within the relevant scientific community." **Daubert** "requires the judge to act as the final **gatekeeper**," evaluating "the principles and methodology (**not the conclusion generated**)," and because it weighs "**the error rate and methods used**," it "is often considered to be a stricter standard."

He names **FRE 401 and 403** (relevancy), **702** (expert testimony), and **901 and 902** (scientific acceptability).

> "In both cases, **judges often rely on precedence. If your tool is accepted in court one time, then it's more likely to be accepted the next time.**"

### ⭐⭐⭐ His four criteria, which is a checklist anyone can score against

> "**All analyzers are based on solid (logical) theory. The outputs are deterministic and repeatable.** Moreover, other people have been able to implement variations of my analyzers and can generate similar results. (This goes toward **reproducibility**.)"

> "**I explicitly avoid using any kind of deep learning AI.** (I don't use AI to detect AI, which is the current fad.) This goes toward **provability**. In fact, every outcome... is easily explainable **it's a white box system, not a black box. When the expert gets up on the stand, they can explain how the software reached any results.**"

> "FotoForensics has been **peer reviewed and referenced in academic publications.** The back-end analysis tools also passed a functional review by the **Department of Defense Cyber Crime Center (DC3).**"

> "FotoForensics has been **used in a court of law and deemed acceptable.** (Technically, the tool itself was never questioned. **The experts using the tool were found to be acceptable under FRE Rule 702.**)"

### Every Pixel 10 photograph declares itself a composite

> "Every picture created by the Pixel 10 has EXIF metadata saying that it is a composite image: **Composite Image Captured While Shooting.** (Technically, this is **EXIF tag 0xa460 with value 3.**)"

> "This tag means that **every picture was adjusted by the camera.** Moreover, it was **more than the usual auto-exposure and auto-focus** that other cameras provide. **We do not know if the alterations significantly altered the meaning of the picture.** Given that every picture from a Pixel 10 includes this label, it's expected but problematic."

### The signature does not cover the metadata

> "the Pixel 10's C2PA metadata (manifest) **explicitly excludes the EXIF and XMP metadata from the cryptographic signature. Those values can be easily changed without invalidating the cryptographic signature.**"

### ⭐⭐⭐ Two clocks on one device, and one runs backwards

> "the Pixel 10's Trusted Timestamp Authority (TSA) is **built into the camera!** They appear to maintain **two separate clocks** in the Pixel 10. **One clock is for the untrusted EXIF timestamps** (when the file was created), while **the other is for the trusted timestamp** (when the notary signed the file)."

Three photographs, taken in eleven seconds by a stranger in a shop:

| | EXIF vs trusted timestamp |
|---|---|
| 1 | notary **+1 second** after EXIF. Consistent. |
| 2 | **0 seconds.** Consistent, but the file randomly includes a video attachment. |
| 3 | **notary 1 second BEFORE the EXIF timestamp.** |

> "Since it's all on the same device, **the notary should be at or after the EXIF is generated; never before.** Moreover, since the trusted timestamp shows that the file was notarized before the EXIF data was generated, **we don't know what information was actually notarized.**"

**And it is not a rounding artifact at the margins:** "With other Google Pixel 10 images, I've seen the unaltered EXIF times and trusted timestamp **differ by almost 10 seconds.**"

### Unexplained metadata variation between consecutive frames

Three shots in succession, no settings changed, confirmed with the photographer. The first and third share field order and a gain map. **The second randomly carries a video attachment.**

> "**I don't know of any other cameras that arbitrarily change metadata for no reason.**"

### The examiner's heuristic, and it is unforgiving

> "trust the metadata until you seen an indication of alteration. **At the first sign of any inconsistency, stop trusting the metadata.** The same goes for the content... **The instant you notice something wrong, you need to call everything into question.**"

> "As an analyst with no information about the ground truth, **it's not just that I wouldn't trust the third picture; I wouldn't trust the entire set!**"

### ⭐⭐ The inversion, which is the sentence of the piece

> "**Without C2PA, I would have had no reason to distrust the EXIF timestamps. But with C2PA, I now have a strong reason to suspect that a timestamp was altered.**"

## Relevance to indelible

### 1. ⭐⭐⭐ A two-clock design is one decision away from being ours, and this is the actionable finding

**The Pixel 10 defect is not cryptographic. It is that two clocks on one device disagree, and a reader cannot tell which one lied.**

**Our own design currently has the same shape.** RF-6 records that **`record_capture` stores a timestamp and does not assert it against the transaction epoch.** So a capture can carry **a device-asserted time** alongside **a chain-assigned time**, and nothing reconciles them.

> **If those two ever disagree in a claim file, an examiner will do to us exactly what Krawetz did to the Pixel 10: distrust the record, then distrust the set.**

**Three consequences, and they are for EE and 1B rather than for me.**

**Which timestamp does an artifact of ours quote?** Only the chain-assigned one is defensible, because it is the one the signer does not control. **A device-asserted timestamp presented as authoritative is the Pixel's mistake.**

**Should the client write a device timestamp at all?** If it is stored, it will eventually be quoted, compared and found to differ. **The safest design either omits it or marks it unambiguously as an unverified device assertion.**

**And if we reconcile, the rule is directional.** The anchoring transaction must be **at or after** any device-asserted capture time, never before. **A record that says it was notarized before it was created tells a reader that nobody knows what was notarized.**

**This raises RF-6 from a research frontier to a live design constraint**, and it is a much sharper version of the open question already sitting with EE.

### 2. ⭐⭐ His four criteria are a rubric, and we should score ourselves honestly

| Criterion | Our anchor tier |
|---|---|
| **Deterministic and repeatable** | **Strong.** A hash is the definition of deterministic. Same bytes, same digest, every time, forever. |
| **Reproducible by independent implementers** | **Strong.** SHA-256 is a public standard and the ledger is public. Anyone can recompute and query without us. |
| **White box, explainable on the stand** | **Strong, and this is the one to lead with.** No model, no score, no threshold. **An expert can explain the entire method in two sentences to a jury.** |
| **No deep learning in the determination** | **Strong for the anchor tier.** Our reach tier uses perceptual matching, which is exactly why ADR-008 demotes it to discovery rather than proof. **That demotion is now an evidentiary argument, not just an engineering one.** |
| **Peer reviewed, academically referenced** | **⚠ We have none.** Same gap PASAWG exposed. |
| **Passed an independent functional review** | **⚠ None.** He cites DC3 for FotoForensics. |
| **Accepted in court, precedent established** | **⚠ None, and precedent compounds.** "If your tool is accepted in court one time, then it's more likely to be accepted the next time." |

**The honest reading: we score well on everything intrinsic to the method and nothing on everything conferred by institutions.** That is the expected position for a system that has not shipped, and **the four gaps are all addressable by doing things rather than by changing the architecture.**

**It also tells us what the first courtroom use is worth.** Precedent compounds, so the first accepted use is disproportionately valuable, and the first rejected one disproportionately expensive. **That belongs in any conversation about early carrier deployments.**

### 3. FRE 902(14) sits underneath all of this and we already hold it

**Our corpus already has FRE 902(14)**, which makes hash-verified records self-authenticating, and **12 V.S.A. § 1913**, which presumes ledger records authentic while explicitly declining to extend that to the truth of the contents.

**This node supplies what those were missing: the practitioner's view of what a judge actually weighs.** Daubert asks about **methodology and error rate**, not conclusions. **A hash comparison has no error rate in the Daubert sense: it matches or it does not.** That is an unusually strong position and it is worth stating precisely rather than loudly.

### 4. ⭐⭐ "Without C2PA I would have had no reason to distrust the EXIF timestamps"

**A provenance layer made the evidence worse.** It added a second, inconsistent signal, and the inconsistency contaminated everything around it.

**That is the failure mode we must design against, and it is a third distinct one.** We already carry **absence read as suspicion** (Magnet) and **presence read as proof** (his own earlier warning about investigators). **This is presence read as contradiction**, and it is the most damaging of the three because it destroys evidence that would otherwise have been fine.

**The design rule that falls out: never emit a second signal that can disagree with a first one unless the disagreement is itself meaningful and explained.**

### 5. The composite-image tag is a gift to the computational-photography cluster

**Every Pixel 10 photograph carries EXIF 0xa460 = 3, "Composite Image Captured While Shooting."** The device declares, in a standard field, that the image is computationally assembled.

**That is a machine-checkable admission**, and it strengthens the case for the `computational-photography` cluster the C.I.C. proposed. **It also cuts at us in the same way it cuts at everyone: our anchor covers the bytes the camera produced, and on a modern phone those bytes are already a composite.** Claim law's origin claim is about the device, not about optical fidelity, and this is why that distinction has to hold.

## Open questions

- **The tail is unread**, from the haystack depth-map example onward. **He was mid-finding: the depth map carries its own EXIF, and the main image's EXIF is on the C2PA exclusion list.** Worth finishing.
- **⚠ What does `record_capture` actually store for time, and is it reconciled against the transaction epoch?** Already open with EE; this node makes it urgent and directional.
- **Does any US court have precedent on hash-anchored ledger evidence specifically?** PC-1 asks the analogous question about PRNU under Daubert. **This is the version that matters to us.**
- **What would an independent functional review of our verification path cost, and who performs one?** He names DC3 for his own tools. **A concrete route to closing one of the three institutional gaps.**
- **Is the notary-before-EXIF inversion reproducible**, or was it one device? He reports up to ten seconds of divergence elsewhere, which suggests systemic rather than incidental.

## Child links to follow

- The unread tail of this post, including the depth-map EXIF finding
- Daubert and Frye primary materials, and FRE 702, 901, 902
- DoD Cyber Crime Center (DC3) functional review criteria
- [[pixel-10-c2pa-titan-m2]], whose offline TSA this examines in practice
- [[krawetz-save-the-date-backdating]], the other half of the timestamp argument
