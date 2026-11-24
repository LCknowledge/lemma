---
node: mallick-taming-3dgs-2024
cluster: reconstruction-provenance
themes: [reconstruction-provenance, verifiable-computation]
status: analyzed
title: "Mallick, Goel, Kerbl et al., Taming 3DGS: High-Quality Radiance Fields with Limited Resources (arXiv 2406.15643, 2024): a per-splat backward pass for speed, and a 'deterministic training schedule' that fixes the number of Gaussians, not the result"
author: "Mallick, S. S., Goel, R., Kerbl, B., Vicente Carrasco, F., Steinberger, M., & De La Torre, F. (Carnegie Mellon University; IIIT Hyderabad; Graz University of Technology)"
url: https://arxiv.org/abs/2406.15643
source_type: paper
date_published: 2024-06-21
date_captured: 2026-11-23
epistemic_status: "**Primary, the arXiv preprint version 1 (21 June 2024), fetched 23 November 2026 (sha256 prefix ebb0fc193915f845), 13 pages.** **Read: the abstract, the introduction, section 4 and 4.1 (runtime analysis; backpropagation with per-splat parallelization), Figure 3's caption, and the ablation passage on the per-splat backward.** The densification method (section 3), the other optimizations and the full results were not read; the code was not read. Whether a peer-reviewed version exists was not checked. **Read for one question: whether its backward pass removes the atomic accumulation that makes splat training irreproducible.** A search result attributed to another paper the claim that this approach avoids atomic operations completely; that paper was not read, and this one does not say so in the passages read. Quotations machine-checked against the extracted text."
relevance: "Strand (e), thread 2: whether a published splatting trainer already makes training reproducible, which would decide whether 'built from these captures' could be checked by exact re-run."
parents: [reconstruction-code-determinism-colmap-3dgs-2026]
children: []
cite_authors: "Mallick, S. S., Goel, R., Kerbl, B., Vicente Carrasco, F., Steinberger, M., & De La Torre, F."
cite_year: 2024
cite_title: "Taming 3DGS: High-quality radiance fields with limited resources"
cite_container: "arXiv"
cite_identifier: "arXiv:2406.15643"
cite_url: "https://arxiv.org/abs/2406.15643"
cite_type: preprint
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Taming 3DGS: a faster backward pass, and what "deterministic" means there

## Summary

**Taming 3DGS makes Gaussian Splatting train within a fixed budget and four to five times faster.** One of its changes is the backward pass.
- The original assigns threads to pixels, and each adds its share of a splat's gradient **atomically**, so threads collide on the same memory.
- Taming assigns threads to splats within each tile and passes pixel states between threads instead.

**The paper presents this as a speed fix.** In the passages read it does not say that atomics are removed everywhere, or that results become bit-identical between runs. **Its "deterministic training schedule" means a fixed number of Gaussians**, a resource guarantee, not a reproducibility one.

## Key claims (with quotes)

**1. The original backward is atomic.** Each thread *"evaluates a per-pixel gradient portion, and atomically adds it to the corresponding splat’s accumulated gradient. While correct, this leads to multiple threads contending for access to the same locations and thus serialized atomic operations"*.

**2. Taming's change.** *"We propose a solution where each tile uses a parallelization scheme over the 2D splats instead of pixels."* In Figure 3: *"we parallelize on the projected 2D splats, such that each thread (and pixel) contributes to one Gaussian at a time."*

**3. Why: speed.** *"Atomic gradient additions create frequent collisions, slowing down the backward."* Overall: *"We achieve a significant speedup of 4–5× on average"*.

**4. "Deterministic" here is about size.** *"Given a user-defined model size, we ensure a deterministic training schedule that can yield the exact number of desired Gaussians."*

## Relevance to indelible

- **No published splatting trainer read so far claims bit-identical training.** The nearest, Taming 3DGS, restructures the backward pass for speed (claims 2 and 3). **It works per tile, and a splat spans many tiles**, so its gradients must still be combined across tiles. **The code combines them with atomic adds** (Open questions, answered from the code).
- **Watch the word "deterministic" in this literature.** Here it means a fixed number of primitives (claim 4), not a repeatable result. **A source saying a splat pipeline is "deterministic" must be read for which sense it means** before the corpus cites it for thread 2.
- **It shows the atomic accumulation is a design choice, not a law.** Splat gradients can be computed with a different parallel structure without losing quality (its ablation). R1's reading: that leaves room for a reduction in a fixed order, which [[srivastava-optimistic-verifiable-training-2024]] suggests would make exact re-runs possible. **Whether anyone has built one for splats is still not found.**

## Open questions

- **Answered from the code, 23 November 2026.** In the authors' repository (`humansensinglab/taming-3dgs`, HEAD fd0f7d9edf; `submodules/diff-gaussian-rasterization/cuda_rasterizer/backward.cu`, sha256 prefix 240a15e93759da8e), the per-splat kernel `PerGaussianRenderCUDA` accumulates each splat's gradients in registers and then, under the comment *"// finally add the gradients using atomics"*, adds them to global memory with `atomicAdd`. The file holds 14 `atomicAdd` calls, including the original per-pixel kernel's. **Cross-tile accumulation is atomic, so Taming's backward is not order-fixed either.** Nothing was run.
- **The search claim was checked and does not hold.** The paper it pointed to is Chen, Ibrahim and Liu, *VkSplat: High-Performance 3DGS Training in Vulkan Compute* (Eurographics 2026 short paper, DOI 10.2312/egs.20261024; fetched 23 November 2026 from diglib.eg.org, sha256 prefix a9dcadfa8edd4c19; section 4.2 read). It says its first backward implementation, inspired by Taming 3DGS, *"parallelizes threads over Gaussians instead of pixels to reduce atomic contention"*. **It claims reduced contention, not the removal of atomics or reproducible results**; its word "completely" refers to a memory footprint. The search summary's attribution was wrong, which is why the walk reads the primary.
- Any splatting implementation with a documented deterministic or fixed-order reduction.
