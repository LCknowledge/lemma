---
node: convex-splatting-codebase-license-2025
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance]
status: analyzed
title: "Convex Splatting's code: an Apache-2.0 file at the repository root, but the training code and the rasterizer are Inria's 3D Gaussian Splatting files, still 'free for non-commercial, research and evaluation use under the terms of the LICENSE_GS.md file', and a submodule is Inria's simple-knn"
author: "Convex Splatting authors (convexsplatting on GitHub)"
url: https://github.com/convexsplatting/convex-splatting
source_type: org-site
date_published: 2025-04-08
date_captured: 2026-11-17
epistemic_status: "**Primary: the repositories' own license files and source headers.** Fetched through the GitHub API and raw file URLs on 17 November 2026: `convex-splatting` at commit `27f83f8` (8 April 2025): LICENSE.md (Apache-2.0; sha256 begins `483246737d4e18f4`), LICENSE_GS.md (`c2297cb5b2dd9969`; the Inria license text, identical to Inria's own through its section 5 and lacking section 6), .gitmodules, the README's acknowledgements, and the header of `train.py`; `diff-convex-rasterization` at `f53a511` (28 November 2024): LICENSE.md (same Apache-2.0 file) and the header of `cuda_rasterizer/rasterizer_impl.cu`. Only these files were read; **the other source files were not inspected one by one.** **Every quotation was machine-checked.** ⚠ A license reading, not legal advice. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61). This is the code `indelible.Infrastructure`'s prototype vendored (its proposal, 17 November 2026). The repository's GitHub license badge reads Apache-2.0, which is the trap: the files that do the work say otherwise."
parents: [inria-3d-gaussian-splatting-license-2023]
children: []
cite_authors: "Convex Splatting authors"
cite_year: 2025
cite_title: "convex-splatting [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/convexsplatting/convex-splatting"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# Convex Splatting: what its license actually covers

## Summary

**Convex Splatting replaces 3D Gaussian Splatting's soft ellipsoids with smooth convex shapes**, which hold sharp edges and flat surfaces better. Its code is published in two repositories, `convex-splatting` (training) and `diff-convex-rasterization` (the CUDA rasterizer). **GitHub labels both Apache-2.0.** Read for one question: does that label cover the code?

## Key claims (with quotes)

**1. Built on Inria's code, by its own account.** The README: *"This project is built upon [3DGS](https://github.com/graphdeco-inria/gaussian-splatting) and [CvxNet](https://github.com/tensorflow/graphics/tree/master/tensorflow_graphics/projects/cvxnet)."*

**2. Inria's terms stay on the original code.** The header of `train.py`: *"The original code is under the following copyright:"* followed by *"Copyright (C) 2023, Inria"* and *"This software is free for non-commercial, research and evaluation use"* *"under the terms of the LICENSE_GS.md file."* It then adds: *"The modifications of the code are under the following copyright:"*. **The rasterizer's `rasterizer_impl.cu` carries the same two-part header.**

**3. The Inria license ships beside the Apache one.** Both repositories hold a `LICENSE_GS.md` that is Inria's license, including *"THE USER CANNOT USE, EXPLOIT OR DISTRIBUTE THE *SOFTWARE* FOR COMMERCIAL PURPOSES WITHOUT PRIOR AND EXPLICIT CONSENT OF LICENSORS."*

**4. A submodule is Inria's own.** `.gitmodules` pulls `simple-knn` from `https://gitlab.inria.fr/bkerbl/simple-knn.git`, which is under Inria's license (`inria-3d-gaussian-splatting-license-2023`).

## Relevance to indelible

**The proposal's account is confirmed at source, with one sharpening.** The Apache-2.0 file covers the Convex Splatting authors' modifications; **the Inria-derived files inside it remain research-only**, and Inria's license says its terms *"will continue to apply to the *Work* itself"* whatever terms a derivative adds. **A product cannot ship this code without Inria's consent**, and stripping the Inria files would leave the authors' modifications without the code they modify. **The general lesson for thread 1: read the file headers and submodules, never the badge.**

## Open questions

- **Could the convex representation be reimplemented on a permissive base** (for example `gsplat-nerfstudio-license-2026` or `brush-gaussian-splatting-engine-license-2026`)? The method is published; whether it is patented was not searched. **For counsel, and for the engineering seats.**
- Which of the authors' modifications, if any, stand apart from Inria's files? Not inspected file by file.

## Child links to follow

- The Convex Splatting paper, for the method itself (not read for this node).

```refs
- key: convex-splatting-diff-convex-rasterization
  authors: "Convex Splatting authors"
  title: "diff-convex-rasterization [Computer software]"
  year: 2024
  url: https://github.com/convexsplatting/diff-convex-rasterization
  type: webpage
```
