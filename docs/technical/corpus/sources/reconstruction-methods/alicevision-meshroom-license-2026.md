---
node: alicevision-meshroom-license-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance]
status: analyzed
title: "AliceVision and Meshroom, a full open photogrammetry pipeline and its interface: MPL-2.0, grown from OpenMVG and from CMPMVS, which 'was CTU proprietary solution before being part of AliceVision'; CUDA is 'required for the depth map computation'; SIFT's U.S. patent ran to 2020-03-28"
author: "The AliceVision contributors"
url: https://github.com/alicevision/AliceVision
source_type: org-site
date_published: 2026-11-17
date_captured: 2026-11-17
epistemic_status: "**Primary: the repositories' license and third-party notice files.** Shallow clones on 17 November 2026: `alicevision/AliceVision` at `020af52` (17 November 2026, branch `develop`): COPYING.md read in full (sha256 begins `6cd1b96fe9e1d20b`), LICENSE-MPL2.md (`fab3dd6bdab226f1`, identical to OpenMVG's); `alicevision/Meshroom` at `d787a6b` (13 November 2026): COPYING.md read in full (`0e6d418f2593876f`). Both trees searched for non-commercial and research-only terms: one hit, a list of Creative Commons choices in a Sketchfab upload plugin, which is not a license on the code. **The third-party notices were read; the third parties' own license files were not.** **Every quotation was machine-checked.** ⚠ A license reading, not legal advice. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61). The most complete MPL-licensed path from photos to a textured mesh, with an interface; its depth maps need NVIDIA's CUDA."
parents: [openmvg-license-2026]
children: []
cite_authors: "AliceVision contributors"
cite_year: 2026
cite_title: "AliceVision [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/alicevision/AliceVision"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# AliceVision and Meshroom: an MPL-2.0 photogrammetry pipeline

## Summary

**AliceVision is a photogrammetry framework, from camera poses through dense depth to a textured mesh; Meshroom is its node-based interface.** Read for one question: on what terms could the pipeline ship?

## Key claims (with quotes)

**1. MPL-2.0, and its origins.** *"AliceVision is licensed under the [MPL2 license](LICENSE-MPL2.md)."* Its dense stage began elsewhere: *"[CMPMVS](http://people.ciirc.cvut.cz/~pajdla/) has been the first step to build the AliceVision MVS pipeline and was CTU proprietary solution before being part of AliceVision."* Its structure-from-motion stage: *"[openMVG](https://github.com/openMVG/openMVG) has been the first step to build the AliceVision SfM pipeline and was released under [MPLv2](LICENSE-MPL2.md)."*

**2. A hardware dependency.** *"__CUDA__ (required for the depth map computation)"*, under NVIDIA's own license.

**3. The SIFT patent, stated.** For both PopSift and VLFeat: *"SIFT was patented in the United States from 1999-03-08 to 2020-03-28."*

**4. Meshroom.** *"Meshroom is licensed under the [MPL2 license](LICENSE-MPL2.md)."* Its interface library: *"Distributed under the [LGPL V3 license](https://opensource.org/licenses/LGPL-3.0)."* (Qt/PySide6).

## Relevance to indelible

**Shippable on MPL terms** (see `openmvg-license-2026`): the pipeline's own files stay open source; a product around them need not. **Two cautions.** CMPMVS was proprietary before it joined, and the notice says only that it *became* part of AliceVision; how its code was relicensed is not stated in what was read. **Depth maps require CUDA**, which ties the dense stage to NVIDIA hardware and rules it out of on-device capture on most phones.

## Open questions

- How CMPMVS's code came under the MPL. Not stated in the notice.
- Each third party's own license (Alembic, CCTag, Ceres, cxsparse and others). Not read.
- Patents beyond SIFT. **For counsel.**

## Child links to follow

- PopSift (`alicevision/popsift`), the GPU SIFT used in place of SiftGPU.

```refs
- key: alicevision-meshroom
  authors: "AliceVision contributors"
  title: "Meshroom [Computer software]"
  year: 2026
  url: https://github.com/alicevision/Meshroom
  type: webpage
```
