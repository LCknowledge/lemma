---
node: liu-had-hallucination-aware-diffusion-2026
cluster: reconstruction-provenance
themes: [reconstruction-provenance, anchor-vs-reach, capture-provenance]
status: analyzed
title: "Liu, Sun, Ren, Broaddus, Huang and Guigues, HAD: Hallucination-Aware Diffusion Priors for 3D Reconstruction (arXiv 2605.16873, 2026): a learned per-pixel hallucination score that masks generated content inconsistent with the captured views"
author: "Liu, X., Sun, W., Ren, Z., Broaddus, C., Huang, S., & Guigues, L. (Amazon AWS; Clemson University)"
url: https://arxiv.org/abs/2605.16873
source_type: paper
date_published: 2026-05-16
date_captured: 2026-11-23
epistemic_status: "**Primary, the arXiv preprint version 1 (16 May 2026), fetched 23 November 2026 (sha256 prefix 78417e0026f7f138), 20 pages.** **Read: the abstract and Figure 1's caption, the introduction, section 4.2 (the diffusion prior and the hallucination score network), the conclusion with its limitations, and supplementary section 7 (hallucination in diffusion-based view synthesis).** The experiments, ablations and the score network's details (supplementary 8) were not read, so **no accuracy figure is taken from it**. The work was done at Amazon, per its own note. Text extracted with pypdf; quotations machine-checked against the extracted text."
relevance: "Strand (e), thread 3 of Proposal I (observed or filled?): the field's own statement that diffusion-assisted reconstruction puts content into 3D models that the captures do not support, and one way of detecting it, by a learned judge."
parents: [luo-dpgs-slam-provenance-labels-2026]
children: []
cite_authors: "Liu, X., Sun, W., Ren, Z., Broaddus, C., Huang, S., & Guigues, L."
cite_year: 2026
cite_title: "HAD: Hallucination-aware diffusion priors for 3D reconstruction"
cite_container: "arXiv"
cite_identifier: "arXiv:2605.16873"
cite_url: "https://arxiv.org/abs/2605.16873"
cite_type: preprint
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# HAD: hallucination in diffusion-assisted reconstruction

## Summary

**Sparse captures leave gaps, and a common fix is to render new viewpoints, clean them with a diffusion model, and train the 3D model on those generated images too.** HAD's authors state the cost plainly: **the diffusion model invents content the captures do not contain, and it ends up in the 3D model**, looking photorealistic.

**Their fix:**
- a learned network, built on a pretrained view-synthesis model, scores every pixel of each generated image for hallucination against the captured views;
- high-scoring pixels are masked out while training the splat.

**Its limits, as stated:** it is bounded by its pretrained encoder, and it was validated only on regions the captures saw, not on unseen ones.

## Key claims (with quotes)

**1. Diffusion priors invent content.** They *"inevitably introduce hallucinated content – artifacts inconsistent with the input views – into the final 3D model."* (Quoted with the source's dash.)

**2. Photoreal and unfaithful at once.** *"While these augmented views achieve photorealism, they often fail to maintain fidelity to the original input views."* The result is reconstruction *"where rendered views appear high-quality but exhibit low fidelity to the input views."*

**3. Why, by design.** *"The root cause is that the diffusion process, by design, does not strictly preserve the content of the conditional input views, resulting in multi-view inconsistency in the generated images."*

**4. Where it happens.** *"in regions with sparse observations or unseen viewpoints, 3DGS often produces floaters or severely distorted structures. When applied to such renderings, diffusion models tend to “correct” these artifacts by introducing semantically plausible but incorrect content, often borrowing from reference views"*. The authors *"consistently observe hallucinations across both paradigms"* they tested.

**5. Detection, not prevention.** *"Rather than preventing hallucination entirely, we retain the ability to filter out hallucinated content when incorporating the augmented images into 3D models."* A network predicts *"pixel-wise hallucination scores for augmented views, quantifying the inconsistency between augmented views and the original input multi-views."*

**6. The judge is a pretrained model.** The score network is based *"on the pre-trained LVSM [20], a state-of-the-art feedforward NVS model"*. *"Our method is bounded by the pretrained multi-view encoder."*

**7. Seen regions only.** *"we validate our method only on reconstruction of seen regions, and the extension of hallucination-aware modeling to improve generation in unseen regions represents an important direction for future research."*

## Relevance to indelible

- ⭐ **The field states thread 3's risk in its own words.** Diffusion-assisted reconstruction yields models that *"appear high-quality but exhibit low fidelity"* (claim 2), with *"semantically plausible but incorrect content"* (claim 4). **That is the R-CON deck's "every filled-in gap is somewhere to hide" (as quoted in Proposal I), stated by Amazon researchers about current methods.** For any evidentiary use, a photoreal splat is not evidence that the scene looked like that.
- **The detector is a reach.** A learned network judges another model's output against the captures (claim 6). **Its verdict cannot be recomputed by an independent checker without trusting the same pretrained model.** R1's reading, in the corpus's anchor-and-reach terms; compare ConFixGS's reprojection check against the captured pixels ([[song-confixgs-reprojection-confidence-2026]]).
- **The score is used and discarded.** It masks pixels during training. **Nothing read says the finished model records which of its parts were trained on masked or unmasked generated content**, so a later viewer cannot tell. The same gap as DPGS-SLAM's unsealed label ([[luo-dpgs-slam-provenance-labels-2026]]).
- **Unseen regions are out of scope** (claim 7). That is exactly where a reconstruction fills most, and where the honesty floor matters most.

## Open questions

- The experiments: how often hallucinations still pass the score; not read.
- The score network's training data and failure cases (supplementary 8 and 9); not read.
- Whether any diffusion-assisted method writes a per-Gaussian "generated" flag into the exported model.
