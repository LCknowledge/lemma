---
node: editing-away-the-evidence-watermarking
cluster: adversarial-analysis
themes: [capture-provenance, threat-models, verification-rnd, model-supply-chain, indelible-positioning, anchor-vs-reach]
status: analyzed
title: "Editing Away the Evidence: Diffusion-Based Image Manipulation and the Failure Modes of Robust Watermarking"
author: "Qian Qi, Jiangyun Tang, Jim Lee, Emily Davis, Finn Carter (Xidian University)"
url: https://arxiv.org/abs/2603.12949
source_type: paper
date_published: 2026-03-13
date_captured: 2026-09-09
epistemic_status: "**READ IN FULL, 23 pages, text extracted locally with `pdftotext -layout`. ⚠ CITE NOTHING FROM THIS PAPER, NUMERIC OR BIBLIOGRAPHIC.** arXiv preprint, eess.IV, v1, not peer reviewed. **Its entire experimental section is fabricated.** Every one of its twelve tables is captioned 'Illustrative', and Table 4 states outright: *'Values are hypothetical but reflect trends consistent with diffusion-based watermark vulnerability studies.'* The word 'illustrative' appears 14 times; the phrases 'we ran', 'we measured', 'we trained', 'we implemented' and 'we conducted' appear zero times. **No experiment was performed.** The abstract nonetheless says 'We further evaluate representative watermarking systems... The results indicate that...', which an abstract-only reader would take as measurement. **⚠ EXTENDED 10 SEPTEMBER 2026: its bibliography is compromised too.** Two of the three studies Table 4 cites as its justification were resolved from this paper's own reference list and checked against the arXiv API: they are **near-identical earlier versions of this same paper, carrying two of its own authors.** **This node exists primarily to record both, so nobody cites the numbers and nobody walks the citation trail."
relevance: a caution rather than a source. The underlying phenomenon it describes is real and is documented by the papers it cites, but this paper measures none of it. Its one durable contribution is an elementary and correct statement of why watermarking is structurally fragile under generative editing, which sharpens where our anchor sits relative to the watermarking tier.
parents: []
children: [zhao-2024-diffusion-watermark-removal]
cite_authors: Qi, Q., Tang, J., Lee, J., Davis, E., & Carter, F.
cite_year: 2026
cite_date: 2026, March 13
cite_title: "Editing away the evidence: Diffusion-based image manipulation and the failure modes of robust watermarking"
cite_identifier: arXiv:2603.12949
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Editing Away the Evidence (Qi et al., March 2026)

## Summary

**A survey plus an elementary theorem plus twelve tables of invented numbers.** The paper argues that diffusion-based image editing removes robust invisible watermarks incidentally, without any adversary trying to, because a denoiser treats a watermark as an unnatural residual and reconstructs it away.

**The argument is plausible and the phenomenon is real.** It is also not demonstrated here, and the paper's framing obscures that.

## ⚠ The finding that matters most about this source

**The empirical evaluation does not exist.**

The paper presents Tables 4 through 12 as results: bit accuracy by transformation family, by edit type, by editor, by resolution, spectral retention ratios, ECC decoding, fidelity metrics. Named schemes (StegaStamp, TrustMark, VINE), named editors (InstructPix2Pix, UltraEdit, DragDiffusion, DragFlow, TF-ICON, SHINE), named datasets (COCO, ImageNet, DIV2K), and precise-looking figures to one decimal place.

**Table 4's own caption:**

> "Illustrative watermark bit accuracy (%) after post-processing and diffusion-based editing... **Values are hypothetical but reflect trends consistent with diffusion-based watermark vulnerability studies** (Zhao et al., 2024b; Lu et al., 2025c; Ni et al., 2025)."

**Against that, the abstract:**

> "We further evaluate representative watermarking systems under a range of diffusion-based editing scenarios and strengths. **The results indicate that** even routine semantic edits can significantly reduce watermark recoverability."

**A reader who stops at the abstract, or who skims the tables without reading captions, comes away holding numbers that were never measured.** Section 1.2 compounds it by describing "Our experimental protocol."

**There is also visible sloppiness in the tables themselves.** In Table 5 the instruction column is misaligned against its rows: "Background replace" is paired with the instruction *"remove the logo"*, and "Small retouch" with *"change background to a beach"*.

**This is precisely the failure the corpus protocol's full-text rule exists to catch.** Had this been captured from its abstract, we would now be holding five fabricated percentages as evidence.

## Key claims (with quotes)

### The mechanism, which is the paper's real contribution

> "A watermark is, by design, a low-amplitude structured perturbation superimposed on image content. In diffusion editing, the image is explicitly perturbed by large Gaussian noise and then repeatedly denoised by a high-capacity generative prior. **Intuitively, the denoiser treats the watermark as an 'unnatural' residual and removes it, even when the user does not intend to remove any watermark.**"

> "This editing regime creates a new, and arguably inevitable, failure mode for watermark robustness."

### The theorem, and it is honest about being simple

Lemma 6.1 derives watermark signal-to-noise ratio under forward noising as `SNR_t = α²ᾱ_t / (1 - ᾱ_t)`. The authors then state the point plainly:

> "Lemma 6.1 is intentionally simple but highlights a key mismatch: **watermark strength α is constrained by imperceptibility, while editing strength t can be large.** Even before the reverse denoising step, a substantial noising start time reduces watermark SNR below the decoding threshold for many schemes."

**That mismatch is the durable idea in the paper**, and it does not depend on any of the fabricated tables. It is an asymmetry argument: the defender's signal amplitude is bounded by a perceptual constraint, the attacker's noise amplitude is not.

### It correctly distinguishes two watermarking families

**Post-hoc watermarking** (StegaStamp, TrustMark, VINE) embeds into an existing image. **Generator-integrated watermarking** (Stable Signature, SynthID-Image) fine-tunes the model so all outputs carry a signature. The latter is stronger but:

> "they typically apply only to content generated within specific model families and may require access to (or cooperation from) the generator for detection."

## Relevance to indelible

### 1. It sharpens where our anchor sits, and the honest version is not flattering to anyone

**Watermarking and hashing fail under editing in opposite ways, and neither is "better."**

A watermark is *supposed* to survive ordinary transformation, and this paper's argument is that generative editing defeats that design goal silently. **Our content hash is not supposed to survive anything.** Change one pixel and the check fails, by design.

**So the correct framing is not "watermarks are fragile and we are robust."** It is:

| | Watermark | Our anchor |
|---|---|---|
| Survives re-encoding, resize, crop | Intended to | **No** |
| Survives generative editing | **Intended to, and reportedly does not** | No, and does not claim to |
| Tells you *this exact file* is unchanged | No | **Yes** |
| Tells you a *derivative* traces to an original | Intended to | **Only via the reach tier, capped below VERIFIED** |

**We answer a narrower question exactly. Watermarking answers a broader question approximately.** Anyone claiming we replace watermarking is overclaiming, and this table is the honest way to explain the difference in a room.

### 2. It is a caution about the whole "robust binding" research direction, including ours

**RF-1 is "provable longitudinal verification that survives re-encoding."** That is the same problem watermarking is trying to solve, and this paper's asymmetry argument applies to any perceptual or soft-binding approach we might reach for: **the signal we could embed or derive is bounded by imperceptibility or by perceptual stability, while a generative editor's perturbation is not.**

**This does not kill RF-1. It names the wall RF-1 has to get around**, and it should be written into that frontier's honest-limit section rather than discovered later. Routed as a note for the next RESEARCH_FRONTIERS pass.

**It also bears on tracker item 55**, the Birthmark Standard's claim that its pixel hash survives lossy compression. The same asymmetry is why that claim looked doubtful.

### 3. It is a small, real datapoint on the state of the literature we are drawing from

**A 23-page arXiv preprint with a fabricated results section is now in the same corpus as an NSA-coauthored formal analysis.** The distance between them is the reason `epistemic_status` is a required field and why "full text or nothing" is binding.

**Nothing follows from this about the field as a whole**, and it would be lazy to conclude the watermarking literature is unreliable. The papers this one cites for its "trends" are the real evidence and remain unread by us.

### 🚨 The citations it leans on are the same paper three times, and two names are constant

**Added 10 September 2026, working item 97.** This node previously recorded that the tables were hypothetical and that **"the papers this one cites for its 'trends' are the real evidence and remain unread by us."** Two of those three were then chased. **They are not independent corroboration, and this is the sharper finding.**

Table 4's caption attributes its "trends" to `Zhao et al., 2024b; Lu et al., 2025c; Ni et al., 2025`. Resolved from this paper's own bibliography and verified against the arXiv API:

| Paper | arXiv | Posted | Authors |
|---|---|---|---|
| Ni et al., *Diffusion-Based Image Editing for Breaking Robust Watermarks* | 2510.05978 | 7 Oct 2025 | Yunyi Ni; **Finn Carter**; Ze Niu; **Emily Davis**; Bo Zhang |
| Guo et al., *Vanishing Watermarks: Diffusion-Based Image Editing Undermines Robust Invisible Watermarking* | 2602.20680 | 24 Feb 2026 | Fan Guo; Jiyu Kang; Qi Ming; **Emily Davis**; **Finn Carter** |
| **This paper**, Qi et al. | 2603.12949 | 13 Mar 2026 | Qian Qi; Jiangyun Tang; Jim Lee; **Emily Davis**; **Finn Carter** |

**Emily Davis and Finn Carter are authors on all three.** The three abstracts are near-identical: the same diffusion regeneration attack, the same "guided diffusion attack," the same mutual-information-vanishes theoretical claim, the same three named schemes (StegaStamp, TrustMark, VINE), the same "near-zero watermark recovery rates."

**So the paper's evidentiary base is two earlier versions of itself, carrying two of its own authors.** Its fabricated tables cite, as their justification, papers written by the people who fabricated them.

**What follows, and what does not.** ⚠ **No artifact may cite any of these three, and none of them counts as corroboration for the other two.** What does **not** follow is any conclusion about the watermarking field: [[zhao-2024-diffusion-watermark-removal]] is peer-reviewed at NeurIPS 2024, carries a proof and public code, and reaches the same qualitative conclusion honestly. **The phenomenon is real. This cluster is not evidence of it.**

**The generalizable lesson, and it is why this is recorded rather than quietly dropped.** The instinct on finding fabricated tables was to go and read the sources they cited, which is correct. **The step that mattered was checking who wrote those sources.** A fabricated result and a fabricated citation trail are produced by the same process, and following the trail without checking authorship walks straight back into it. **Check the bibliography of a source you already distrust before you spend time reading it.**


## Open questions

- ~~**The actual empirical work is in the papers this one leans on**, and none is in the corpus.~~ **ANSWERED 10 September and the answer was not the expected one.** Of the three, **only [[zhao-2024-diffusion-watermark-removal]] is real corroboration**, and it is now captured: peer-reviewed at NeurIPS 2024, with a proof and public code. **Ni et al. (2025) and Guo et al. (2026) are two earlier near-identical versions of this same paper, sharing two of its authors.** See the citation-cluster section above. **They are not citable and not corroborative.**
- **SynthID-Image (Gowal et al., 2025)** is described here as documenting threat models and key management for watermarking at internet scale. Google's deployed system, and not in the corpus.
- **Stable Signature (Fernandez et al., 2023)**, the generator-integrated approach, likewise.
- Does any peer-reviewed version of this paper exist, and did the tables survive review?
- **Is the asymmetry argument original to this paper?** It is elementary enough that it is probably folklore, and finding its earliest clear statement would be worth more than this paper is.

## Child links to follow

- [[zhao-2024-diffusion-watermark-removal]], the primary empirical work on regeneration attacks
- ~~Ni et al. (2025) and Guo et al. (2026), the other cited removal studies~~ **DO NOT FOLLOW. Resolved 10 September as the same paper under rotating first authors**, arXiv 2510.05978 and 2602.20680, both carrying Emily Davis and Finn Carter. Recorded above so the trail is not walked again.
- SynthID-Image (Gowal et al., 2025) and Stable Signature (Fernandez et al., 2023)
- [[c2pa-technical-study-full-2026]], which lists watermarking among the layered approaches
