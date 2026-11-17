---
node: inria-derived-splatting-variants-licenses-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance]
status: analyzed
title: "Two widely used Gaussian splatting variants inherit Inria's research-only license: 2D Gaussian Splatting (surfels, for meshes) carries Inria's license outright, and 4D Gaussians (dynamic scenes) has an Apache-2.0 root file over training code headed 'free for non-commercial, research and evaluation use' and Inria-licensed submodules"
author: "Huang et al. (2D Gaussian Splatting); Wu et al., HUST Vision Lab (4D Gaussians)"
url: https://github.com/hbb1/2d-gaussian-splatting
source_type: org-site
date_published: 2026-08-25
date_captured: 2026-11-17
epistemic_status: "**Primary: the repositories' license files, submodule lists, READMEs and source headers.** Fetched on 17 November 2026: (1) `hbb1/2d-gaussian-splatting` at commit `f3e3b9f` (25 August 2026): LICENSE.md (sha256 begins `cd5c95b3cfff3acc`, byte-identical to Inria's `diff-gaussian-rasterization` license), .gitmodules, README acknowledgements; its rasterizer `hbb1/diff-surfel-rasterization` at `e0ed020`: LICENSE.md (`cd5c95b3cfff3acc`, identical). (2) `hustvl/4DGaussians`, shallow clone at `843d5ac` (27 October 2024): LICENSE.md (Apache-2.0, `c71d239df91726fc`), .gitmodules, README, and the header of `train.py`; its rasterizer submodule `ingra14m/depth-diff-gaussian-rasterization`: LICENSE.md (`cd5c95b3cfff3acc`, identical to Inria's). **Every quotation was machine-checked.** ⚠ A license reading, not legal advice. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61). These are the two variants `indelible.` would most plausibly reach for: meshes for measurement (2DGS) and change over time (4D), the '3D/4D' of the Solve drafts. Both are research-only as published."
parents: [inria-3d-gaussian-splatting-license-2023]
children: []
cite_authors: "Huang, B., Yu, Z., Chen, A., Geiger, A., & Gao, S."
cite_year: 2026
cite_title: "2d-gaussian-splatting [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/hbb1/2d-gaussian-splatting"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# Inria-derived variants: 2D Gaussian Splatting and 4D Gaussians

## Summary

**2D Gaussian Splatting (2DGS) uses flat discs instead of ellipsoids**, so a scene can be turned into a clean surface mesh, which matters for measurement. **4D Gaussians extends splatting to scenes that change over time.** Both are popular research code. Read for one question: may either be shipped?

## Key claims (with quotes)

**1. 2DGS is under Inria's license outright.** Its LICENSE.md and its rasterizer's are byte-identical to Inria's `diff-gaussian-rasterization` license. The README: *"This project is built upon [3DGS](https://github.com/graphdeco-inria/gaussian-splatting)."* `.gitmodules` pulls Inria's `simple-knn`.

**2. 4D Gaussians: Apache at the root, Inria in the files.** The root LICENSE.md is Apache-2.0, but `train.py` opens: *"Copyright (C) 2023, Inria"* and *"This software is free for non-commercial, research and evaluation use"*. Its submodules are Inria's `simple-knn`, Inria's `SIBR_viewers`, and `ingra14m/depth-diff-gaussian-rasterization`, whose license is Inria's, unchanged. The README sends users to Inria's code to install: *"Please follow the [3D-GS](https://github.com/graphdeco-inria/gaussian-splatting) to install the relative packages."*

## Relevance to indelible

**Neither can ship as published.** 2DGS states it plainly; 4D Gaussians repeats Convex Splatting's pattern (`convex-splatting-codebase-license-2025`): a permissive badge over research-only files. **The capabilities matter more than the code**: meshes for measurement and change over time are both things a monitoring baseline needs. **The open route is the same as for 3DGS**: a permissive implementation that shares none of Inria's code (`gsplat-nerfstudio-license-2026` implements a 2DGS mode of its own), or a license from Inria.

## Open questions

- Whether a permissive implementation of 4D (time-varying) splatting exists. **To walk in the next batch.**
- Patents on either method: not searched. **For counsel.**

## Child links to follow

- The 2DGS and 4D Gaussians papers, for the methods (not read for this node).

```refs
- key: hustvl-4dgaussians
  authors: "Wu, G., Yi, T., Fang, J., Xie, L., Zhang, X., Wei, W., Liu, W., Tian, Q., & Wang, X."
  title: "4DGaussians [Computer software]"
  year: 2024
  url: https://github.com/hustvl/4DGaussians
  type: webpage
- key: hbb1-diff-surfel-rasterization
  authors: "Huang, B."
  title: "diff-surfel-rasterization [Computer software]"
  year: 2024
  url: https://github.com/hbb1/diff-surfel-rasterization
  type: webpage
```
