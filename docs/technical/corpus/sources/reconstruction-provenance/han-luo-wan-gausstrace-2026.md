---
node: han-luo-wan-gausstrace-2026
cluster: reconstruction-provenance
themes: [reconstruction-provenance, anchor-vs-reach, capture-provenance]
status: analyzed
title: "Han, Luo and Wan, GaussTrace: Provenance Analysis of 3D Gaussian Splatting Models with Evidence-based LLM Reasoning (arXiv 2606.10612, 2026): inferring which splat model was edited from which, after the fact, from the models alone"
author: "Han, H., Luo, Z., & Wan, R. (Department of Computer Science, Hong Kong Baptist University)"
url: https://arxiv.org/abs/2606.10612
source_type: paper
date_published: 2026-06-09
date_captured: 2026-11-23
epistemic_status: "**Primary, the arXiv preprint version 1 (9 June 2026), fetched 23 November 2026 (sha256 prefix f76d9d4846aec538), 19 pages.** **Read: the abstract, the introduction, the threat model (4.1), the opening of the evidential basis (4.2), the experimental settings and headline results (5.1, the opening of 5.2), the conclusion and impact statement.** The statistics in full, the prompt design (4.3), the robustness and ablation results and the appendix were not read. **Not peer reviewed as far as the copy shows.** Its results are its authors' claims on a dataset of 44 models they built. Text extracted with pypdf; quotations machine-checked against the extracted text."
relevance: "Strand (e), thread 2 of Proposal I: the forensic alternative to an anchor. It infers a model's derivation from other models after the fact, by statistics and an LLM's reasoning, where thread 2 asks for a check that does not rest on judgment."
parents: [simon-verifiable-reality-nerf-3dgs-2026]
children: []
cite_authors: "Han, H., Luo, Z., & Wan, R."
cite_year: 2026
cite_title: "GaussTrace: Provenance analysis of 3D Gaussian splatting models with evidence-based LLM reasoning"
cite_container: "arXiv"
cite_identifier: "arXiv:2606.10612"
cite_url: "https://arxiv.org/abs/2606.10612"
cite_type: preprint
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# GaussTrace: inferring a splat model's lineage after the fact

## Summary

**GaussTrace asks a forensic question about 3D Gaussian Splatting models: given several models found online, which was edited from which?** It builds a directed provenance graph whose nodes are model versions and whose edges are edits.

**How it works:**
- it computes statistics over each model's Gaussians, grouped by position, opacity, scale, rotation and color;
- it simulates common edits (pruning, noise, geometric transforms, merges) to see what each would do to those statistics;
- it gives both to a large language model, which reasons step by step about the direction of each edge and explains it.

**On the authors' own dataset of 44 models, it recovers the edit graph far better than image-based baselines.** It needs no training and no access to edit histories. **It is inference, not proof**: an LLM's judgment over statistical evidence.

## Key claims (with quotes)

**1. The setting.** *"the widespread sharing and iterative modification of 3DGS models across digital platforms create pressing challenges for intellectual property protection and forensic traceability."*

**2. The method.** *"GaussTrace formulates provenance analysis as an evidence-based reasoning problem."* Statistical and simulated cues *"jointly enable a Large Language Model (LLM) to perform structured Chain-of-Thought (CoT) reasoning, yielding directional provenance inferences and explainable edge reasons."*

**3. Without records.** It delivers provenance graphs *"without requiring model training or access to editing histories."*

**4. Why image methods fail.** Rendering a splat to 2D *"discards critical 3D structural information that reflect editing intent."* (Quoted as written.)

**5. The threat model.** A malicious user *"obtains the shared model and modifies it without permission."* The owner later *"can collect suspect 3DGS models from public sources and analyze their internal parameters"*.

**6. The results, on its own dataset.** The dataset *"includes 44 3DGS models"*. Baselines show *"low EO scores, ranging from 0.205 to 0.470"*. *"In contrast, GaussTrace achieves VO = 1.000, EO = 0.890, and VEO = 0.948, significantly outperforming all baselines."* (EO, edge overlap, measures correctly recovered edges.)

**7. Rules alone are not enough, by its account.** A rule-based search on the same evidence *"achieves only EO = 0.319 and VEO = 0.566"*.

## Relevance to indelible

- ⭐ **This is a reach, not an anchor, and its authors build it because no anchor exists.** GaussTrace reconstructs lineage after the fact, by an LLM's judgment over statistics, because edit histories are not kept (claim 3). **On its own data it gets about 89% of edges right** (claim 6); **the rest are wrong, and a reader of any one edge cannot tell which.** R1's reading, in the corpus's anchor-and-reach terms.
- **It answers a different question from thread 2's.** GaussTrace asks which model was edited from which. Thread 2 asks whether a model was built from particular captures. **Neither is answered by the other**, and GaussTrace does not touch captures at all.
- **It shows the demand.** Researchers are building forensic tools for splat lineage because splats circulate and are edited without records. **That is Duranti's archival bond missing**: a record whose links to its origins were not kept has to be reconstructed by inference, at Casey's lower certainty (`corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`, sections 1 and 5).
- **A record kept at each step would make the inference unnecessary.** Seal the captures, record each training run and each edit with the hash of its input and output, and the graph GaussTrace infers would simply be read. R1's reading of what the paper's motive implies; it is the pattern Starling reached for and called unsolved between source images and the final model ([[simon-verifiable-reality-nerf-3dgs-2026]]).
- **Forensic inference stays useful where no record was kept**, which today is nearly everywhere. As evidence it would be judged by its known error rate (Duranti 2009; FRE 901(b)(9)), and its error rate is known only on 44 models its authors made.

## Open questions

- The statistics used, the prompt design, which LLM was used, and the robustness results; not read.
- How it fares against an adversary who edits to defeat its statistics; the threat model read does not include one.
- Whether a lineage tool exists that links a splat to its training captures, rather than to other splats; not found in this search.
