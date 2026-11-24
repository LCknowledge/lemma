---
node: fang-gtlr-gs-lidar-regularized-splatting-2026
cluster: reconstruction-provenance
themes: [reconstruction-provenance, metrology, sensor-root-of-trust]
status: analyzed
title: "Fang, Ge and Xiao, GTLR-GS: Geometry-Texture Aware LiDAR-Regularized 3D Gaussian Splatting for Realistic Scene Reconstruction (arXiv 2603.23192, 2026): measured LiDAR depth as a soft constraint, weighted by an image-gradient proxy, with no per-Gaussian record of where geometry came from"
author: "Fang, Y., Ge, J., & Xiao, J. (Ningbo Institute of Materials Technology and Engineering, UCAS)"
url: https://arxiv.org/abs/2603.23192
source_type: paper
date_published: 2026-03-24
date_captured: 2026-11-23
epistemic_status: "**Primary, the arXiv preprint version 1 (24 March 2026), fetched 23 November 2026 (sha256 prefix 001d25e7263412bc), 9 pages.** **Read: the abstract, the introduction's opening, the problem formulation (III-A), the confidence-aware metric depth regularization (III, part c), and the conclusions.** The allocation and refinement methods and the results tables were not read. **Read for one question: whether the method records, per Gaussian, whether its geometry is measured or inferred.** It was chosen as a representative after a web search found no method that does so; that search's snippets are not cited as evidence. Text extracted with pypdf; quotations machine-checked against the extracted text."
relevance: "Strand (e), thread 3 of Proposal I: when measured geometry (LiDAR) enters a splat, whether the result says which parts rest on measurement, and how the measurement's own uncertainty is treated."
parents: [luo-dpgs-slam-provenance-labels-2026]
children: []
cite_authors: "Fang, Y., Ge, J., & Xiao, J."
cite_year: 2026
cite_title: "GTLR-GS: Geometry-texture aware LiDAR-regularized 3D Gaussian splatting for realistic scene reconstruction"
cite_container: "arXiv"
cite_identifier: "arXiv:2603.23192"
cite_url: "https://arxiv.org/abs/2603.23192"
cite_type: preprint
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# GTLR-GS: LiDAR depth as a weighted constraint

## Summary

**GTLR-GS uses a registered LiDAR point cloud to give a Gaussian splat true metric scale and steadier geometry.**
- LiDAR guides where Gaussians are placed and refined.
- During training, the splat's rendered depth is pulled toward the LiDAR depth, **weighted per pixel by a confidence computed from image gradients**: lower near edges and occlusions, higher on smooth areas.

**The authors state LiDAR's own limits**: noisy, sparse and misaligned near edges and thin structures, and different again on mobile scanners than on the survey-grade scanners in public benchmarks. **The finished splat does not record which Gaussians rest on LiDAR and which on images alone**, in the sections read.

## Key claims (with quotes)

**1. Why measured geometry.** SfM point clouds *"inherently suffer from scale ambiguity, incomplete geometry, and strong view dependency."* And measured input alone is not enough: *"even with metrically accurate inputs, the standard 3DGS optimization process may still degrade fine geometric structures during training."*

**2. Measurement has its own error.** *"Although LiDAR depth measurements provide metric-scale accuracy, they may exhibit noise, sparsity, and misalignment near depth discontinuities, thin structures, and occlusion boundaries."*

**3. The confidence is a proxy.** *"A per-pixel confidence weightw(p)is computed from image gradients, which serve as a proxy for depth reliability"*. (Quoted with the extraction's spacing.)

**4. Benchmarks are not the field.** *"Public datasets are often captured with high-precision terrestrial laser scanners, whereas practical applications typically rely on mobile LiDAR systems with different noise characteristics, point density distributions, and motion effects."*

## Relevance to indelible

- **Measured geometry goes in; its provenance does not come out.** LiDAR constrains the splat during training (a weighted loss), and nothing in the sections read writes into each Gaussian whether its position was held by LiDAR, by images, or by neither. **With DPGS-SLAM, HAD and ConFixGS, that makes four methods read in thread 3 that use a reliability signal during training and do not keep it in the result** ([[luo-dpgs-slam-provenance-labels-2026]], [[liu-had-hallucination-aware-diffusion-2026]], [[song-confixgs-reprojection-confidence-2026]]). R1's reading.
- ⭐ **The confidence weight is not a measurement uncertainty.** It comes from the image's edges (claim 3), not from the LiDAR's specification or calibration. **By the foundations' standard, the LiDAR depth's own uncertainty, from its calibration and its noise model, is what a measured value should carry** ([[jcgm-vim-gum-measurement-uncertainty]]; `corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`, section 4). R1's reading.
- **Claim 4 is the field-versus-benchmark gap for `indelible.Infrastructure`.** Drone and mobile LiDAR differ from the survey scanners results are reported on. **An accuracy figure from a benchmark does not transfer to field capture** without a field measurement of error. That joins thread 3 to thread 5 (measured error against independent checkpoints).
- **Claim 1's second half matters for provenance:** training can degrade measured geometry. **A splat initialized from LiDAR is not, after training, a LiDAR measurement.** R1's reading.

## Open questions

- The results tables: metric depth error against the LiDAR, on ScanNet++ and the authors' own data; not read.
- Whether any splatting method stores a per-Gaussian geometry source or a per-Gaussian depth uncertainty derived from the sensor; not found in this batch.
