---
node: song-confixgs-reprojection-confidence-2026
cluster: reconstruction-provenance
themes: [reconstruction-provenance, anchor-vs-reach, capture-provenance]
status: analyzed
title: "Song, Cai, Gross, Zhou, Zhou, Huang, Wysocki and Ma, ConFixGS: Learning to Fix Feedforward 3D Gaussian Splatting with Confidence-Aware Diffusion Priors in Driving Scenes (arXiv 2605.09688, 2026): a per-pixel confidence for generated content, computed by reprojecting it onto the captured images"
author: "Song, R., Cai, T., Gross, M., Zhou, X., Zhou, Z., Huang, Z., Wysocki, O., & Ma, J. (University of California, Los Angeles; University of Cambridge; Technical University of Munich)"
url: https://arxiv.org/abs/2605.09688
source_type: paper
date_published: 2026-05-10
date_captured: 2026-11-23
epistemic_status: "**Primary, the arXiv preprint version 1 (10 May 2026), fetched 23 November 2026 (sha256 prefix fc22d796a2d9ebb5), 28 pages.** **Read: the abstract, section 3.4 (confidence estimation by input-observation reprojection) in full, and the conclusion with its limitations.** The rest of the method, the experiments and the appendices were not read; the PSNR and FID figures are the abstract's. The third author's affiliation line was cut in the extraction and is not checked. Text extracted with pypdf; quotations machine-checked against the extracted text."
relevance: "Strand (e), thread 3 of Proposal I (observed or filled? how faithfully?): a confidence for generated content grounded in the captured pixels by geometry, without a learned judge, so in principle recomputable."
parents: [liu-had-hallucination-aware-diffusion-2026]
children: []
cite_authors: "Song, R., Cai, T., Gross, M., Zhou, X., Zhou, Z., Huang, Z., Wysocki, O., & Ma, J."
cite_year: 2026
cite_title: "ConFixGS: Learning to fix feedforward 3D Gaussian splatting with confidence-aware diffusion priors in driving scenes"
cite_container: "arXiv"
cite_identifier: "arXiv:2605.09688"
cite_url: "https://arxiv.org/abs/2605.09688"
cite_type: preprint
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# ConFixGS: checking generated pixels against the captures

## Summary

**ConFixGS repairs Gaussian splat reconstructions of driving scenes using diffusion-generated views, and decides how far to trust each generated pixel by checking it against the real camera images.**
- Each generated pixel is projected into 3D with the rough model's depth, then into each real ("support") view.
- The real views' colors at those points give a consensus color; the further the generated pixel is from it, the lower its confidence.
- Where no real view can see the point, confidence is a fixed low baseline. Where the rough model has no coverage, confidence is zero.

**The confidence is computed without a learned predictor**, by geometry and the captured pixels. It weights training; it is not stored in the result.

## Key claims (with quotes)

**1. The premise.** *"Novel view pseudo-targets may include diffusion hallucinations."* *"a reliable pseudo-target pixel should be photo-consistent with the ground truth support views"*.

**2. The evidence is the captured pixels.** *"The decision of whether a pseudo-target pixel is credible is grounded in the support-view RGB evidence; the initial reconstruction G0 enters this estimation only as a geometric scaffold"*. (Quoted with the extraction's spacing.)

**3. Three cases.** The baseline score is *"assigned to regions whose correspondences are valid in geometry but cannot be photometrically validated by any support image"*; where the scaffold has no opacity, *"the reprojection itself, and any photometric comparison built on it, is meaningless."*

**4. No learned judge.** It *"uses a training-free reprojection check to cross-validate diffusion-enhanced pseudo-targets against ground-truth support images, producing dense per-pixel confidence maps without auxiliary predictors."*

**5. Limits.** *"Our reprojection-based confidence also assumes cross-view consistency, leaving view-dependent effects and fast-moving objects as interesting directions for future extension."*

## Relevance to indelible

- ⭐ **This is the anchor-shaped version of HAD's question.** HAD asks a pretrained network whether generated content is hallucinated ([[liu-had-hallucination-aware-diffusion-2026]]). **ConFixGS checks each generated pixel against the captured pixels by reprojection** (claims 2 and 4). R1's reading: given the captures, the cameras and the scaffold, anyone can recompute that confidence. **If the captures are sealed, the check rests on sealed evidence plus geometry**, which is what a third party can verify.
- **Its three cases are a vocabulary for thread 3:**
  - supported by the captures, with a measured disagreement;
  - geometrically visible to no capture, so unverifiable (the low baseline);
  - outside the scaffold's coverage, where a check is *"meaningless"* (claim 3).

  R1's reading: **"observed", "unverifiable" and "meaningless to check" are three states a reconstruction could disclose per region.** That is a finding about the literature, not a candidate mechanism.
- **The scaffold's depth is itself a model's estimate.** Reprojection uses the rough model's rendered depth (claim 2), so a wrong scaffold misplaces the check. The same caution as DPGS-SLAM's predicted depth ([[luo-dpgs-slam-provenance-labels-2026]]): **geometry is inferred even where color is checked.**
- **Like HAD and DPGS-SLAM, the confidence steers training and is not kept in the output.** No source in this batch delivers a reconstruction that tells its viewer which parts were checked against captures.
- **Driving scenes** (Waymo, nuScenes, KITTI) are a sensor-rich setting close to the field and drone captures of `indelible.Infrastructure`; the method is not tested on drone imagery here.

## Open questions

- The experiments and ablations: how confidence relates to true error; not read.
- Whether the confidence map could be written into the Gaussians (per-primitive) and exported; not addressed in the sections read.
