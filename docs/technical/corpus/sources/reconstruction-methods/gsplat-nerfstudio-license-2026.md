---
node: gsplat-nerfstudio-license-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance]
status: analyzed
title: "gsplat and nerfstudio: an Apache-2.0 Gaussian splatting library, described by nerfstudio as 'an in-house re-implementation', with its own 3D and 2D rasterizers; its only Inria code path is an optional wrapper that warns 'Inria's CUDA backend has its own LICENSE'"
author: "The Nerfstudio Team (nerfstudio-project on GitHub)"
url: https://github.com/nerfstudio-project/gsplat
source_type: org-site
date_published: 2026-09-19
date_captured: 2026-11-17
epistemic_status: "**Primary: the repositories' license files, READMEs, documentation and source, searched in full.** Shallow clones on 17 November 2026: `nerfstudio-project/gsplat` at `512d366` (19 September 2026), LICENSE (Apache-2.0; sha256 begins `96a4f89293c0df19`); `nerfstudio-project/nerfstudio` at `50e0e3c` (28 July 2025), LICENSE (Apache-2.0; `5798f1ffee3dbc6a`). **Both trees were searched for 'inria', 'LICENSE_GS', 'non-commercial' and 'noncommercial'**: in gsplat every hit is a comparison, a format note, a bibliography entry or the optional wrappers quoted below; in nerfstudio, two documentation and exporter mentions. **No Inria license text or Inria copyright header was found in either tree.** That absence rests on this text search of these two commits, not on a line-by-line audit or a provenance check of how the code was written. **Every quotation was machine-checked.** ⚠ A license reading, not legal advice. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61): **the strongest candidate found so far for a lawful reconstruction base**, permissively licensed with an express patent grant from its contributors, and already offering the 2D surfel mode `indelible.` would want for meshes."
parents: [inria-3d-gaussian-splatting-license-2023]
children: [opensplat-license-2026]
cite_authors: "The Nerfstudio Team"
cite_year: 2026
cite_title: "gsplat [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/nerfstudio-project/gsplat"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# gsplat and nerfstudio: a permissive Gaussian splatting library

## Summary

**gsplat is a Python and CUDA library for training and rendering Gaussian splats**, from the team behind nerfstudio, a widely used framework for neural reconstruction. nerfstudio's Gaussian splatting method ("splatfacto") runs on it. Both are licensed Apache-2.0. Read for one question: is gsplat free of Inria's research-only code?

## Key claims (with quotes)

**1. Inspired by the paper, not built on the code.** gsplat's README: *"gsplat is an open-source library for CUDA accelerated rasterization of gaussians with python bindings. It is inspired by the SIGGRAPH paper"* that introduced 3DGS. nerfstudio's documentation: *"Nerfstudio uses [gsplat](https://github.com/nerfstudio-project/gsplat) as its gaussian rasterization backend, an in-house re-implementation which is designed to be more developer friendly."*

**2. Inria's backend is optional and fenced off.** gsplat offers a wrapper that calls Inria's rasterizer if a user installs it, with two warnings: *"This function exists for comparison purpose only."* and *"Inria's CUDA backend has its own LICENSE, so this function should be used with"* *"the respect to the original LICENSE at:"*. A second wrapper is described as *"Wrapper for 2DGS's rasterization backend which is based on Inria's backend."* **Neither is gsplat's default**; gsplat ships its own `rasterization_2dgs`, documented as *"Rasterize a set of 2D Gaussians (N) to a batch of image planes (C)."*

**3. Apache-2.0 includes a patent grant, limited to contributors' own patents.** Section 3: *"each Contributor hereby grants to You a perpetual,"* *"worldwide, non-exclusive, no-charge, royalty-free, irrevocable"* patent license, *"where such license applies only to those patent claims licensable"* *"by such Contributor that are necessarily infringed by their"* contributions.

## Relevance to indelible

**On this evidence gsplat can be shipped commercially under Apache-2.0's conditions** (keep the license and notices, mark changes), **provided the optional Inria wrappers and their dependencies are never installed or distributed with it.** It covers both 3D ellipsoids and 2D surfels. **The patent grant is narrower than it sounds**: it covers patents held by gsplat's contributors, not any patent Inria or anyone else may hold on the method. **So gsplat clears the copyright question that blocked Convex Splatting; it does not clear a patent question, which remains counsel's.**

## Open questions

- **Clean-room status.** The search found no Inria code; whether any gsplat kernel was adapted from Inria's code at some point in its history is not established by a text search of one commit. Its git history and early releases could be read.
- Patents on the method: not searched. **For counsel.**
- Whether gsplat can run on phones (it is CUDA-based); see `brush-gaussian-splatting-engine-license-2026`.

## Child links to follow

- `opensplat-license-2026`: a C++ port derived from splatfacto, relicensed AGPL.

```refs
- key: nerfstudio-framework
  authors: "The Nerfstudio Team"
  title: "nerfstudio [Computer software]"
  year: 2025
  url: https://github.com/nerfstudio-project/nerfstudio
  type: webpage
```
