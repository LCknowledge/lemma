---
node: splat-forward-render-determinism-code-2026
cluster: reconstruction-provenance
themes: [reconstruction-provenance, verifiable-computation]
status: analyzed
title: "Is a rendered splat view reproducible? Read from the reference 3D Gaussian Splatting rasterizer's forward pass (diff-gaussian-rasterization, commit 59f5f77e3d): a radix sort on tile-and-depth keys and per-pixel sequential blending, with no atomic operations"
author: "GRAPHDECO, Inria (diff-gaussian-rasterization)"
url: https://github.com/graphdeco-inria/diff-gaussian-rasterization
source_type: code
date_published: 2023-08-27
date_captured: 2026-11-24
epistemic_status: "**Primary: source files at the repository's HEAD 59f5f77e3d (committed 27 August 2023), fetched 24 November 2026**: `cuda_rasterizer/rasterizer_impl.cu` (sha256 prefix d9a02d3ea00939c5; the key construction and the sort read), `cuda_rasterizer/forward.cu` (83c182561b9f75e9; the blending loop read and searched for atomic operations, none found), `setup.py` (3bc4065d0ba274ac; compile flags read). **Nothing was compiled or run; whether renders repeat bit for bit was not tested.** Whether CUB's radix sort is stable, and how GPUs differ in `exp`, were not read from NVIDIA's documentation. Quotations machine-checked against the fetched files."
relevance: "Strand (e), thread 4 of Proposal I (what makes a rendered view checkable): whether re-rendering a model from a recorded viewpoint can reproduce the same pixels, which decides whether a rendered view can be checked by recomputation."
parents: [reconstruction-code-determinism-colmap-3dgs-2026]
children: []
cite_authors: "GRAPHDECO, Inria"
cite_year: 2023
cite_title: "diff-gaussian-rasterization (source code, commit 59f5f77e3d)"
cite_container: "GitHub"
cite_url: "https://github.com/graphdeco-inria/diff-gaussian-rasterization"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Rendering a splat: the forward pass, read from the code

## Summary

**The reference rasterizer renders a view in three steps, none of which uses atomic operations:**
- each Gaussian is duplicated once per screen tile it touches, with a key made of the tile ID and the Gaussian's depth;
- all keys are sorted with a GPU radix sort, so each tile's Gaussians are in depth order;
- each pixel's thread blends its tile's Gaussians front to back, sequentially, stopping when the pixel is nearly opaque.

**R1's reading: the forward pass has no source of run-to-run reordering of the kind found in the backward pass**, so re-rendering the same model from the same recorded viewpoint, with the same code on the same kind of GPU, would be expected to give the same pixels. **Untested.** Across GPU types, floating-point functions such as `exp` may differ, and Srivastava et al.'s finding on cross-GPU divergence applies ([[srivastava-optimistic-verifiable-training-2024]]).

## Key claims (with quotes)

**1. The key.** *"// key/value pair. The key is |  tile ID  |      depth      |,"* and they *"// are first sorted by tile and then by depth."* (Quoted line by line from comments.) The depth's bits are written into the key: *"key |= *((uint32_t*)&depths[idx]);"*.

**2. The sort.** *"// Sort complete list of (duplicated) Gaussian indices by keys"*, followed by *"cub::DeviceRadixSort::SortPairs("*.

**3. The blend.** Each pixel computes *"float alpha = min(0.99f, con_o.w * exp(power));"* and *"float test_T = T * (1 - alpha);"*, and writes *"out_color[ch * H * W + pix_id] = C[ch] + T * bg_color[ch];"*.

**4. No atomic operations in the forward kernel.** R1's search of `forward.cu` found no `atomic` call; the backward kernel holds seven ([[reconstruction-code-determinism-colmap-3dgs-2026]]).

## Relevance to indelible

- ⭐ **A rendered view could be checkable by re-rendering, unlike a trained model by retraining.** The forward pass is sort-then-blend with no atomic accumulation (claims 2 to 4). R1's reading: **if a view's record names the model (by hash), the camera pose and intrinsics, the renderer's code and the GPU type, anyone can re-render it and compare**, as Proposal I's thread 4 asked (model, viewpoint, renderer, seed). That is a reading of the code, not a test, and it is a finding about the software, not a candidate mechanism.
- **The renderer's version is part of the record.** A different rasterizer (gsplat, Taming, VkSplat) blends with its own culling and thresholds; the cap of alpha at 0.99 is one such choice (claim 3). **The same model can render differently in different renderers**, so a checkable view must name the renderer, not only the model. That is Duranti's point that software is part of a record's form (`corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`, section 2).
- **Equal-depth ties and cross-GPU arithmetic are the open edges.** Ties are ordered by the sort's behavior, and `exp` may differ by GPU. **Whether a match must be exact or within a tolerance is again the choice found in thread 2.**
- **A re-render checks the render, not the world.** It proves the picture came from that model and viewpoint; whether the model is faithful is threads 2, 3 and 5.

## Open questions

- Run it: render the same model and pose twice on one GPU, and on two GPU types, and compare bytes. Needs a GPU and the Steward's direction.
- Whether CUB's `DeviceRadixSort::SortPairs` is documented as stable, which settles equal-key order.
- gsplat's and other renderers' forward passes; not read.
