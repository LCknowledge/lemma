---
node: feed-forward-splatting-licenses-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance]
status: analyzed
title: "Feed-forward Gaussian splatting: AnySplat (MIT, renders with gsplat, but holds Naver CroCo files and an Inria-headed file), and MVSplat and DepthSplat (MIT, but render through a fork of Inria's rasterizer whose files are 'free for non-commercial, research and evaluation use')"
author: "Jiang, L., Mao, Y., and colleagues (AnySplat); Chen, Y. (MVSplat); Xu, H. (DepthSplat); dcharatan (the rasterizer fork)"
url: https://github.com/InternRobotics/AnySplat
source_type: org-site
date_published: 2026-04-01
date_captured: 2026-11-17
epistemic_status: "**Primary: the repositories' license files, dependency declarations and source headers.** Shallow clones on 17 November 2026: `InternRobotics/AnySplat` at `5f5e208` (22 December 2025), LICENSE (MIT) sha256 begins `47eea7b4b6404bdb`; `donydchen/mvsplat` at `01f9a28` (27 August 2025), MIT `b77d405e6481b8fe`; `cvg/depthsplat` at `2dad25a` (1 April 2026), MIT `03614e84680c6b41`; `dcharatan/diff-gaussian-rasterization-modified` at `1250c42` (26 April 2024), LICENSE.md (Inria's Gaussian-Splatting License) `cd5c95b3cfff3acc`. Trees text-searched for 'non-commercial', 'CC BY-NC' and 'Inria'; rasterizer imports traced. **Weights not read** (AnySplat's Hugging Face card returned no metadata to the API). **Every quotation was machine-checked.** ⚠ A license reading, not legal advice; patents not searched. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61): **feed-forward splatting (images in, Gaussians out, no per-scene optimization) has no clean candidate yet**; every repository read carries restricted files."
parents: [inria-derived-splatting-variants-licenses-2026, naver-dust3r-line-licenses-2026]
children: []
cite_authors: "Jiang, L., & Mao, Y."
cite_year: 2025
cite_title: "AnySplat [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/InternRobotics/AnySplat"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# Feed-forward splatting: MIT badges over Naver and Inria files

## Summary

**Feed-forward splatting networks produce a Gaussian splat scene from a few images in one pass**, without the per-scene training that batch 1's methods need. **AnySplat** starts, in its README's words, *"from a set of uncalibrated images"*; **MVSplat** and **DepthSplat** work from sparse multi-view images. All three are MIT at their roots. Read for: what the trees contain and what they render with.

## Key claims (with quotes)

**1. AnySplat renders with gsplat, but carries restricted files.** It imports *"from gsplat import rasterization, rasterization_2dgs"* (gsplat is Apache-2.0: `gsplat-nerfstudio-license-2026`). Its CroCo directory includes a CUDA kernel headed *"Licensed under CC BY-NC-SA 4.0 (non-commercial use only)."*, and `src/misc/colmap_utils.py` opens *"Copyright (C) 2023, Inria"* *"This software is free for non-commercial, research and evaluation use"*.

**2. MVSplat and DepthSplat render through a fork of Inria's rasterizer.** Both declare *"git+https://github.com/dcharatan/diff-gaussian-rasterization-modified"* and import *"from diff_gaussian_rasterization import ("*. The fork's LICENSE.md is Inria's: *"Gaussian-Splatting License"*, and its CUDA files open *"Copyright (C) 2023, Inria"* *"This software is free for non-commercial, research and evaluation use"*.

## Relevance to indelible

**None of the three ships as is.** **AnySplat is the nearest**: its renderer is already gsplat, and the restricted files are a position-embedding kernel and a COLMAP-reading utility, both small. **MVSplat and DepthSplat would need their renderer replaced** (gsplat is the obvious substitute, though whether it is a drop-in is engineering's question). AnySplat's weights were not read. **A permissive feed-forward splatting path is therefore open, not found**; the nearest alternative found in batch 3 is a permissive feed-forward geometry model (`depth-anything-3-license-2026`, `mapanything-uniception-license-2026`) followed by optimization in gsplat.

## Open questions

- AnySplat's weights license: its card returned no metadata; read the card and README directly.
- Patents: not searched. **For counsel.**

```refs
- key: mvsplat-code
  authors: "Chen, Y."
  title: "MVSplat [Computer software]"
  year: 2025
  url: https://github.com/donydchen/mvsplat
  type: webpage
- key: depthsplat-code
  authors: "Xu, H."
  title: "DepthSplat [Computer software]"
  year: 2026
  url: https://github.com/cvg/depthsplat
  type: webpage
- key: dgr-modified-fork
  authors: "dcharatan"
  title: "diff-gaussian-rasterization-modified [Computer software]"
  year: 2024
  url: https://github.com/dcharatan/diff-gaussian-rasterization-modified
  type: webpage
```
