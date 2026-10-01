---
node: integrity-clash-desynchronized-provenance-2026
cluster: adversarial-analysis
themes: [anchor-vs-reach, capture-provenance, threat-models, verification-rnd]
status: analyzed
title: "Authenticated Contradictions from Desynchronized Provenance and Watermarking (Nemecek, He, Cheng and Ayday, arXiv 2603.02378): a valid C2PA manifest saying human and a watermark saying AI, both passing, produced by omitting one optional field"
author: "Alexander Nemecek and Erman Ayday (Case Western Reserve University); Hengzhi He and Guang Cheng (UCLA)"
url: https://arxiv.org/abs/2603.02378
source_type: paper
date_published: 2026-04-18
date_captured: 2026-09-12
epistemic_status: "**primary, preprint (v2, 18 April 2026), read from the arXiv PDF** (7,284 words, `pdftotext -layout`, no user-agent header). **Read directly: the abstract, the introduction and its statement of the architectural independence of the two layers, the conflict-matrix definition, the metadata-washing construction including the verbatim manifest comparison in Figure 2, the audit protocol and its two extracted signals, and the results and robustness design.** ⚠ **NOT read line by line: the full experimental tables, the perturbation details and the related-work survey.** ⚠ **A preprint; journal status not checked.** **Read for PC-10.**"
relevance: "PC-10 asked about the failure mode where the manifest and the watermark disagree. This paper formalizes it, builds it with no cryptographic compromise, and shows the C2PA specification permits the omission that makes it work."
parents: [c2pa-soft-binding-recovery-guidance, collomosse-three-pillars-provenance-2024]
children: [nemecek-watermarking-without-standards-2025, microsoft-media-integrity-futures-2026]
cite_authors: Nemecek, A., He, H., Cheng, G., & Ayday, E.
cite_year: 2026
cite_title: "Authenticated contradictions from desynchronized provenance and watermarking"
cite_container: arXiv
cite_identifier: "arXiv:2603.02378"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# The Integrity Clash

## Summary

**C2PA manifests and invisible watermarks are sold as complementary, defense-in-depth layers.** **They are architecturally independent:**

> *"neither conditions on the output of the other"*

**So an asset can carry a cryptographically valid manifest asserting human authorship while its pixels carry a watermark saying the image is AI-generated, with both signals passing their own checks in isolation.** **The authors name this the Integrity Clash.**

## Key claims (with quotes)

### 1. 🚨 The attack needs no cryptography broken, only a field left out

**The honest manifest for an AI-generated image declares:**

> *`"action": "c2pa.created"`, `"digitalSourceType": "...trainedAlgorithmicMedia"`, `"softwareAgent": "StableDiffusionXL/1.0"`*

**The washed manifest declares instead:**

> *`"action": "c2pa.edited"`, `"softwareAgent": "PhotoEditor/2.0"`, `// digitalSourceType: ABSENT`*

**The authors' own summary of what that costs an attacker:**

> *"The workflow requires no cryptographic compromise, only the semantic omission of the AI origin assertion, which the C2PA specification does not mandate."*

⭐⭐⭐ **The signature is valid. The signer may be legitimate. The manifest is simply silent about origin, and silence is conformant.**

### 2. The independence is structural, not an implementation bug

> *"C2PA manifest validation is a cryptographic signature check over metadata, while watermark detection is a signal-decoding operation over pixel data. Neither procedure conditions on the output of the other."*

⚠ **Two verification layers over the same asset that never compare notes.** **The paper's point is that the "defense-in-depth" framing obscures this rather than addressing it.**

### 3. Their fix, and it is cheap

**A cross-layer audit extracting two signals per image:** whether a cryptographically valid manifest is present and whether its assertions include `trainedAlgorithmicMedia` as `digitalSourceType`, and whether **watermark bit accuracy exceeds a detection threshold of 0.75**. **Images are then classified into the four conflict-matrix states.**

**Reported: 100 percent classification accuracy across 3,500 test images, four conflict states, three perturbation conditions** including a simulated social-media sharing cycle. ⚠ **Their own numbers, not replicated, and the threshold of 0.75 is a tuned parameter whose false-positive behaviour on unmarked images is not something this reading established.**

## Relevance to indelible

⭐⭐⭐ **This is the second finding in two items showing the same drafting pattern in the incumbent standard, and together they are stronger than either alone.**

*   **[[c2pa-soft-binding-recovery-guidance]]:** telling a user that a credential was RECOVERED by near-match is a *should*, not a *shall*.
*   **Here:** declaring that content is AI-generated is an optional assertion, so omitting it is conformant.

🚨 **In both cases the careful behaviour is advisory and the permissive behaviour passes validation.** **The corpus already records a third instance: revocation checking is optional by design, and a certificate that cannot be checked "shall" be treated as not revoked.** ⭐⭐ **Three independent places where C2PA's normative language makes the safe path optional. That is a characterisation of the standard's drafting philosophy, supportable from its own text, and it is more useful to us than any single vulnerability.**

⭐⭐ **And it sharpens what our anchor does and does not do, in both directions.**

**In our favour:** **an anchor makes no assertion about authorship, tooling or AI origin at all.** **There is no optional field to omit, because the only thing recorded is a hash of the bytes and the time it was anchored.** **A record cannot be silent about a property it never claimed.**

⚠ **Against us, and this is the honest half:** **that is exactly why we cannot answer the question this paper is about.** **Nothing in our architecture distinguishes a human photograph from an AI image that was anchored.** **A generated file can be anchored like any other, which claim law already states, and this paper is a reminder that the market's demand is frequently "is this AI" rather than "has this changed."** ⛔ **No artifact may imply we detect AI-generated content or resolve an authorship dispute.**

⭐ **One usable framing, stated carefully.** **The failure here is a disagreement between two assertions about the same file.** **Our anchor is not an assertion; it is a record, and the check is an equality test rather than a claim to be reconciled with another claim.** **That is a real structural difference and it is also narrower than it sounds, because an equality test over bytes answers a much smaller question.**

## Open questions

1. ⭐⭐ **Does the Integrity Clash have an insurance analogue?** **Substitute "AI-generated" for "edited after the loss date" and the shape is identical: a valid manifest that is silent about the property a carrier cares about.** **Worth putting to 1D and the Executive Engineer as a threat-model input rather than as a finding.**
2. ⚠ **What is the audit protocol's false-positive rate on genuinely unmarked images?** **The 0.75 bit-accuracy threshold is doing the work and the corpus already holds Adobe TrustMark at a 10 to 20 percent false-positive rate against images predating its own existence.** 🚨 **A cross-layer audit built on a watermark detector inherits that detector's false positives, and in a claims context a false positive is a mechanism for wrongly doubting a genuine claim.**
3. **Has C2PA responded?** **The paper proposes a protocol; whether the standard has moved is unestablished.**
4. ⭐ **What is reference [37], Nemecek, Jiang and Ayday, *Watermarking Without Standards Is Not AI Governance*, arXiv 2505.23814?** **Same group, and the title is a policy argument the corpus has nothing equivalent to.**

## Child links to follow

- **nemecek-watermarking-without-standards-2025.** Reference [37], the same group's governance argument. **Forward reference: spawned but unwritten.**
- **microsoft-media-integrity-futures-2026.** Reference [51], Young, Jenks, Malvar, Horvitz et al., *Media Integrity and Authentication: Status, Directions, and Futures*. ✅ **Already held by this corpus from the checkpoint walk; noted here because this paper independently cites it, which confirms it is the standard reference in this area.**
