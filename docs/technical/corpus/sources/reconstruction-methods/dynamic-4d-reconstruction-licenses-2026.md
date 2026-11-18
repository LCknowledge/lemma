---
node: dynamic-4d-reconstruction-licenses-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance]
status: analyzed
title: "Dynamic (4D) reconstruction: Shape of Motion (MIT, renders with gsplat) is the one 4D method found whose own tree is clean, though its preprocessing calls UniDepth ('Creatives Common BY-NC 4.0'); MegaSaM (Apache) vendors UniDepth; 4D-Rotor (Apache), SpacetimeGaussians, Deformable 3D Gaussians, Dynamic 3D Gaussians and MoSca (MIT) all render through Inria's research-only rasterizer"
author: "Wang, Q., Ye, V., and colleagues (Shape of Motion); Li, Z., and colleagues (MegaSaM); Duan, Y., and colleagues (4D-Rotor); OPPO (SpacetimeGaussians); Yang, Z. (Deformable 3D Gaussians); Luiten, J. (Dynamic 3D Gaussians); Lei, J. (MoSca); Piccinelli, L. (UniDepth)"
url: https://github.com/vye16/shape-of-motion
source_type: org-site
date_published: 2026-03-26
date_captured: 2026-11-17
epistemic_status: "**Primary: the repositories' license files, READMEs, submodule declarations and source.** Shallow clones on 17 November 2026 (commit, date, LICENSE sha256 prefix): `vye16/shape-of-motion` `579753e` 2 August 2025 `0a6416c0eaa07c33` (submodules not cloned; their licenses read at their own repositories where named below); `mega-sam/mega-sam` `a27b4e6` 5 January 2026 `cfc7749b96f63bd3` (its `base` submodule not read); `weify627/4D-Rotor-Gaussians` `1ea2ff9` 22 October 2024 `c71d239df91726fc`; `oppo-us-research/SpacetimeGaussians` `427abfc` 30 March 2025 `b03ec478e187d871`; `ingra14m/Deformable-3D-Gaussians` `ac42372` 25 June 2024 `157b958c81e225c7`; `JonathonLuiten/Dynamic3DGaussians` `7dbbd4d` 22 December 2023 `660d6f6f97d85a68`; `JiahuiLei/MoSca` `02404d2` 26 March 2026 `3b764073ab96eb8a`; `lpiccinelli-eth/UniDepth` `8d8cfe4` 18 May 2025 `db2e35513dbadcdc`; `google-deepmind/tapnet` `ceedd60` 2 November 2026. Trees text-searched for 'non-commercial', 'CC BY-NC' and 'Inria'; rasterizer imports traced. **Shape of Motion's clean result rests on that search of one commit's top-level tree, not on a line-by-line audit.** Depth Anything (version 1) and DROID-SLAM, which Shape of Motion's preprocessing also calls, were not read. **Every quotation was machine-checked** (21; the one taken from `.gitmodules`, which the checker's file walk skipped as a dotfile, was confirmed by a direct search of that file). ⚠ A license reading, not legal advice; patents not searched. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61): **the Steward asked for a permissive 4D (time-varying) implementation; one candidate was found, with its preprocessing still to clear.**"
parents: [inria-derived-splatting-variants-licenses-2026, gsplat-nerfstudio-license-2026]
children: []
cite_authors: "Ye, V."
cite_year: 2025
cite_title: "Shape of Motion [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/vye16/shape-of-motion"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# Dynamic (4D) reconstruction: one clean renderer, and Inria's rasterizer everywhere else

## Summary

**4D reconstruction recovers a scene that moves over time**, so that a record can show not only where things were but how they changed. Batch 1 found 4D Gaussians (hustvl) not shippable (`inria-derived-splatting-variants-licenses-2026`); the DUSt3R line's MonST3R and Meta's 4DGT are non-commercial (`naver-dust3r-line-licenses-2026`, `meta-vggt-family-licenses-2026`). **This node reads the remaining current 4D methods**: Shape of Motion and MegaSaM (from monocular video), and the per-scene dynamic splatting family.

## Key claims (with quotes)

**1. Shape of Motion: MIT, rendered with gsplat, no restricted file found in its own tree.** LICENSE: *"MIT License"* *"Copyright (c) 2024 Vickie Ye"*. It imports *"from gsplat.rendering import rasterization"* and *"from gsplat.rendering import rasterization_2dgs"*. **Its preprocessing calls other projects**: *"1. Metric depth: [Unidepth]"*, *"2. Monocular depth: [Depth Anything]"*, *"4. Camera estimation: [DROID-SLAM]"*, *"5. 2D Tracks: [TAPIR]"*. UniDepth's README: *"This software is released under Creatives Common BY-NC 4.0 license."* TAPIR's repository (tapnet): *"All other software in this repository is licensed under the Apache License, Version 2.0"*.

**2. MegaSaM: Apache, with UniDepth vendored inside.** README: *"All software is licensed under the Apache License, Version 2.0 (Apache 2.0)"*. Its `UniDepth/` directory holds files headed *"Licensed under the CC-BY NC 4.0 license"*.

**3. The per-scene dynamic splatting family renders through Inria's rasterizer.**
- **4D-Rotor** (Apache-2.0 at its root): its models import *"from diff_gaussian_rasterization import GaussianRasterizationSettings, GaussianRasterizer"*, with the gsplat path commented out (*"#from gsplat.rasterize import rasterize_gaussians"*); the vendored rasterizer's LICENSE.md is the *"Gaussian-Splatting License"*.
- **SpacetimeGaussians** (MIT): a `thirdparty/gaussian_splatting` tree whose files carry *"This software is free for non-commercial, research and evaluation use"*.
- **Deformable 3D Gaussians** (MIT): submodules from *"https://gitlab.inria.fr/bkerbl/simple-knn.git"* and a rasterizer fork, and source files headed *"Copyright (C) 2023, Inria"*.
- **Dynamic 3D Gaussians** (MIT except one file) says so itself: *"This requires express permission (licensing agreements) from Inria for use in any commercial application"*.
- **MoSca** (MIT): rasterizers described as *"a modified version to support depth & alpha rendering (both forward and backward) from the [original repository](https://github.com/graphdeco-inria/diff-gaussian-rasterization)"*, and an open task: *"Replace the old render backends with the new GSplat."*

## Relevance to indelible

**Shape of Motion is the one permissive 4D candidate found**: MIT, rendering on gsplat (Apache-2.0), with 2D surfels available. **It is not yet shippable as a pipeline**, because its default metric depth comes from UniDepth (non-commercial) and its Depth Anything and DROID-SLAM dependencies are unread. **Batch 3 itself found substitutes that might fill the depth role on permissive terms** (`depth-anything-3-license-2026`'s Apache metric checkpoint), but **whether they substitute is an engineering question for `indelible.Infrastructure`, not a license reading.** **Every other dynamic splatting method read inherits Inria's research-only license through its rasterizer**, as batch 1 found for static methods. For the design scope (authenticity, reliability and accuracy built in): **monocular 4D methods lean on learned depth and tracking priors**, which bears on thread 3 (observed or filled); this node records licenses only.

## Open questions

- Depth Anything (version 1) and DROID-SLAM licenses, code and weights, as Shape of Motion calls them: not read.
- MegaSaM's `base` submodule: not read.
- MoSca's planned move to gsplat: not done at the commit read.
- Patents: not searched. **For counsel.**

```refs
- key: megasam-code
  authors: "Li, Z., Tucker, R., Cole, F., Wang, Q., Jin, L., Ye, V., Kanazawa, A., Holynski, A., & Snavely, N."
  title: "MegaSaM [Computer software]"
  year: 2026
  url: https://github.com/mega-sam/mega-sam
  type: webpage
- key: 4d-rotor-gaussians-code
  authors: "Duan, Y., Wei, F., Dai, Q., He, Y., Chen, W., & Chen, B."
  title: "4D-Rotor Gaussian Splatting [Computer software]"
  year: 2024
  url: https://github.com/weify627/4D-Rotor-Gaussians
  type: webpage
- key: spacetime-gaussians-code
  authors: "OPPO"
  title: "SpacetimeGaussians [Computer software]"
  year: 2025
  url: https://github.com/oppo-us-research/SpacetimeGaussians
  type: webpage
- key: deformable-3d-gaussians-code
  authors: "Yang, Z."
  title: "Deformable 3D Gaussians [Computer software]"
  year: 2024
  url: https://github.com/ingra14m/Deformable-3D-Gaussians
  type: webpage
- key: dynamic-3d-gaussians-code
  authors: "Luiten, J."
  title: "Dynamic 3D Gaussians [Computer software]"
  year: 2023
  url: https://github.com/JonathonLuiten/Dynamic3DGaussians
  type: webpage
- key: mosca-code
  authors: "Lei, J."
  title: "MoSca [Computer software]"
  year: 2026
  url: https://github.com/JiahuiLei/MoSca
  type: webpage
- key: unidepth-code
  authors: "Piccinelli, L."
  title: "UniDepth [Computer software]"
  year: 2025
  url: https://github.com/lpiccinelli-eth/UniDepth
  type: webpage
- key: tapnet-code
  authors: "Google DeepMind"
  title: "TAPNet [Computer software]"
  year: 2026
  url: https://github.com/google-deepmind/tapnet
  type: webpage
```
