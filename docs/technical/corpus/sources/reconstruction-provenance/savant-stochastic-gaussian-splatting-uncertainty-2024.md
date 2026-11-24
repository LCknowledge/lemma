---
node: savant-stochastic-gaussian-splatting-uncertainty-2024
cluster: reconstruction-provenance
themes: [reconstruction-provenance, metrology]
status: analyzed
title: "Savant, Valsesia and Magli, Modeling uncertainty for Gaussian Splatting (Stochastic Gaussian Splatting; arXiv 2403.18476, 2024): per-Gaussian distributions trained by variational inference, scored by how well uncertainty ranks error (AUSE), never by calibration"
author: "Savant, L., Valsesia, D., & Magli, E."
url: https://arxiv.org/abs/2403.18476
source_type: paper
date_published: 2024-03-27
date_captured: 2026-11-23
epistemic_status: "**Primary, the arXiv preprint version 1 (27 March 2024), fetched 23 November 2026 (sha256 prefix b2d27db0b23ecc6a), 7 pages.** **Read: the abstract, the introduction's opening, section III-C (learning with AUSE) and the conclusions; searched in full for 'calibrat' (no occurrences).** The variational formulation and the experiment tables were not read. **PRIMU's reference list gives a published version, Savant Aira, Valsesia and Magli, IEEE Transactions on Neural Networks and Learning Systems 36(6), 11657 to 11663 (2025)** ([[gottwald-primu-splat-uncertainty-coverage-2025]]); the published version was not read, and it may differ. Text extracted with pypdf; quotations machine-checked against the extracted text."
relevance: "Strand (e), thread 3 of Proposal I: whether the uncertainty that splatting methods attach to their output is a stated uncertainty in the metrological sense (calibrated), or a ranking of where error is likely."
parents: [gottwald-primu-splat-uncertainty-coverage-2025]
children: []
cite_authors: "Savant, L., Valsesia, D., & Magli, E."
cite_year: 2024
cite_title: "Modeling uncertainty for Gaussian splatting"
cite_container: "arXiv"
cite_identifier: "arXiv:2403.18476"
cite_url: "https://arxiv.org/abs/2403.18476"
cite_type: preprint
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Stochastic Gaussian Splatting: uncertainty as a ranking

## Summary

**Stochastic Gaussian Splatting gives each Gaussian's parameters a probability distribution instead of a single value**, learned by variational inference. Rendering many samples gives, for each pixel, a spread, which is used as the uncertainty map.

**Its measure of success is AUSE, the area under the sparsification error.** Pixels are removed in order of predicted uncertainty, and the score asks how closely that order matches the order of true error. **AUSE rewards ranking where error is likely; it does not test whether a stated uncertainty is the right size.** The word "calibration" does not appear in the preprint.

## Key claims (with quotes)

**1. What it claims to be.** *"We present Stochastic Gaussian Splatting (SGS): the first framework for uncertainty estimation using Gaussian Splatting (GS)."* Plain splatting *"still lacks the ability to provide information about the confidence associated with their outputs."*

**2. How uncertainty is judged: correlation with error.** *"To assess the accuracy of uncertainty estimation, a quantitative approach involves examining its correlation with the true error map using the Sparsification Curve [18]."* AUSE *"is defined as the difference between the AUSC of the method and the AUSC"* *"of the oracle, i.e., the curve obtained by sorting the predicted values according to the true error."* (Split at a page break.)

**3. The uncertainty map is a sample spread.** The method takes *"the standard deviation of the samples of each pixel as the uncertainty map."*

**4. The metric is trained on directly.** The training loss is augmented *"with direct optimization of the AUSE metric to control the tradeoff between reconstruction quality and accuracy of uncertainty estimation."*

## Relevance to indelible

- ⭐ **Splatting's "uncertainty" is judged by ranking, not by calibration.** AUSE asks whether high predicted uncertainty goes with high error (claim 2). **The GUM's uncertainty is a stated spread that should contain the true value at a stated rate** ([[jcgm-vim-gum-measurement-uncertainty]]). An uncertainty map can rank error perfectly and still be the wrong size by any factor. R1's reading: **in the two splatting uncertainty papers read, neither reports a calibrated uncertainty** ([[gottwald-primu-splat-uncertainty-coverage-2025]] predicts error by regression; this paper ranks it). The foundations' gap, a result without a stated uncertainty, holds for reconstruction too (`corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`, section 4).
- **Training on the metric bends it.** The method optimizes AUSE directly (claim 4), so its reported AUSE is not an independent check. R1's reading, in Goodhart's sense; compare the grader-integrity finding in [[openai-metr-hugging-face-incident-reports-2026]].
- **Uncertainty against the captured views is not uncertainty against the world.** Error here is measured against held-out photographs of the same scene. **A splat can match its photographs and be geometrically wrong** ([[gottwald-primu-splat-uncertainty-coverage-2025]], claim 1). Accuracy against the world needs independent checkpoints, which is thread 5.

## Open questions

- The published TNNLS version (2025): whether it adds calibration results; not read.
- Whether any splatting or reconstruction uncertainty method reports calibration (coverage of stated intervals) against independent ground truth; not found in this batch.
