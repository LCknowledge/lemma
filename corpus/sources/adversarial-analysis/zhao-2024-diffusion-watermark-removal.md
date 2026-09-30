---
node: zhao-2024-diffusion-watermark-removal
cluster: adversarial-analysis
themes: [threat-models, capture-provenance, anchor-vs-reach, verification-rnd]
status: analyzed
title: "Invisible Image Watermarks Are Provably Removable Using Generative AI (Zhao et al., NeurIPS 2024)"
author: Xuandong Zhao, Kexun Zhang, Zihao Su, Saastha Vasan, Ilya Grishchenko, Christopher Kruegel, Giovanni Vigna, Yu-Xiang Wang, Lei Li
url: https://arxiv.org/abs/2306.01953
source_type: paper
date_published: 2024-12-01
date_captured: 2026-09-10
epistemic_status: "**peer-reviewed, published at NeurIPS 2024, read from the conference PDF.** The camera-ready was downloaded from `papers.nips.cc` and extracted locally with `pdftotext -layout`; **abstract, introduction, contributions, the theoretical claim and the headline empirical results read directly.** The arXiv listing (2306.01953, v1 June 2023, v3 October 2024) was read for versioning. **Not read line by line: the proof details in the appendix and the full experimental tables.** Code is public at `github.com/XuandongZhao/WatermarkAttacker`, which is checkable and was not run."
relevance: "the real, peer-reviewed empirical and theoretical basis for the watermarking failure mode that item 42 previously only asserted. It also draws the line that matters to us: the result is about pixel-level invisible watermarks specifically, and it does not generalize to every marking scheme."
parents: [editing-away-the-evidence-watermarking, c2pa-technical-study-full-2026]
children: [tree-ring-semantic-watermark, synthid-image-gowal-2025]
cite_authors: Zhao, X., Zhang, K., Su, Z., Vasan, S., Grishchenko, I., Kruegel, C., Vigna, G., Wang, Y.-X., & Li, L.
cite_year: 2024
cite_title: Invisible image watermarks are provably removable using generative AI
cite_container: Advances in Neural Information Processing Systems 37
cite_publisher: Neural Information Processing Systems Foundation
cite_identifier: arXiv:2306.01953
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Invisible Image Watermarks Are Provably Removable Using Generative AI

## Summary

The paper the watermark-removal literature actually rests on. A **regeneration attack**: add random noise to a watermarked image to destroy the mark, then reconstruct the image with a denoiser or a diffusion model. It carries both a proof and an evaluation, and it was peer-reviewed at NeurIPS 2024.

**It is the citable source for the claim that invisible watermarking fails under generative editing**, and it is also the source that says clearly where that claim stops.

## Key claims (with quotes)

### The theoretical result, and it is unusually strong

> "Surprisingly, we prove that the proposed attack guarantees the removal of certain invisible watermarks such that **no detection algorithm could work**. In other words, our attack is provably effective in removing any watermarks that perturb the image within a limited range of ℓ2-distance, **regardless of whether they have been proposed or have not yet been invented.**"

**That last clause is what makes this different from an attack paper.** The result is a bound on a whole class of schemes defined by how much they may perturb the image, not a demonstration against particular products. A new pixel-level invisible watermark constrained the same way inherits the same vulnerability.

### The empirical result

> "For the resilient watermark scheme RivaGAN, our regeneration attacks successfully remove **98% of the invisible watermarks** while maintaining a **PSNR above 30** compared to the original images."

Evaluated against four widely used invisible watermarks and five baseline attack methods, outperforming the baselines on both removal and image quality.

### ⭐ The limit the paper states itself, and it must travel with every citation

> "However, watermarks that keep the image **semantically similar** can be an alternative defense against our attacks."

> "One instance of such semantic watermarks is **Tree-Ring**, which has **shown resilience against our attacks**. While not a perfect solution, as the watermark becomes somewhat 'visible', semantic watermarking offers a potential path forward."

**The conclusion is not "watermarking is broken."** It is that *pixel-level invisible* watermarking is provably broken, and the authors' own recommendation is a shift of emphasis rather than abandonment:

> "Our finding underscores the need for a shift in research/industry emphasis from invisible watermarks to semantic-preserving watermarks."

## Relevance to indelible

**1. It closes an assertion in our own corpus.** Item 42 asserted the watermarking failure mode and [[editing-away-the-evidence-watermarking]] purported to evidence it with tables that its own caption admits are hypothetical. **This paper is the evidence, it is peer-reviewed, it has public code, and it is what any artifact of ours must cite instead.**

**2. It supports the detection-versus-authentication argument at its strongest point, and only there.** Our standing claim is that detection is structurally reactive while authentication of the real does not degrade. **This paper is the cleanest available demonstration for one specific marking approach**: a provable bound, not a benchmark that a better model will beat next year.

**3. ⚠ And it constrains what we may say, which is the more important half.** The proof covers watermarks perturbing the image inside a bounded ℓ2 distance. **It does not cover semantic watermarks, and Tree-Ring resisted these attacks.** So:

* **No artifact may say "watermarking does not work."** The defensible sentence is that **pixel-level invisible watermarking is provably removable by regeneration, and the paper's own authors point to semantic watermarking as the alternative.**
* Any claim about **SynthID** specifically needs SynthID's own documentation, not this paper. That is item 98 and it is not answered here.

**4. It is not an argument against C2PA's durable content credentials by itself.** Those combine watermarking with fingerprinting and a manifest database. **This paper weakens one leg of that tripod, and saying it collapses the whole thing would be an overreach we would be corrected on.**

## Open questions

* **How does the proof interact with a watermark applied at capture rather than at generation?** Our architecture does not watermark at all, so this is curiosity rather than exposure, but it bears on how we describe alternatives fairly.
* **Has Tree-Ring's resilience held since 2024?** The paper's escape route is two years old and semantic watermarking has been actively attacked since. **Citing Tree-Ring as a live defense without checking would repeat the mistake this node exists to correct.**
* Does SynthID fall inside or outside the paper's bounded-perturbation class? **That decides whether the proof reaches Google's deployed system**, which is the question anyone in a room will actually ask.

## Child links to follow

* **Tree-Ring watermarking**, cited here as the resilient counterexample and not in the corpus.
* **SynthID-Image**, item 98, which is where the proof's reach gets decided.
