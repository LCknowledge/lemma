---
node: colmap-license-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance]
status: analyzed
title: "COLMAP, the standard open structure-from-motion and multi-view stereo pipeline: new BSD for COLMAP itself, but 'Building COLMAP with these dependencies may affect the resulting COLMAP license', and its default build compiles an AGPL line-segment library and SiftGPU, licensed only for 'educational, research and non-profit purposes'"
author: "ETH Zurich, UNC Chapel Hill, and the COLMAP contributors"
url: https://github.com/colmap/colmap
source_type: org-site
date_published: 2026-11-10
date_captured: 2026-11-17
epistemic_status: "**Primary: the repository's license, license documentation, bundled third-party licenses and build files.** Shallow clone on 17 November 2026 at `137f216` (10 November 2026): LICENSE (sha256 begins `b427b1780b9c1d59`), `doc/license.rst`, the LICENSE file of each folder in `src/thirdparty/` (LSD, AGPL-3.0, `57c8ff33c9c0cfc3`; SiftGPU, UNC's own terms, `1de69f9b6c76d8c5`; PoissonRecon, MIT; Symforce-Caspar, Apache-2.0; VLFeat, BSD), the top-level `CMakeLists.txt`, `src/thirdparty/CMakeLists.txt` and `cmake/FindDependencies.cmake` (read for when LSD and SiftGPU are compiled). **External dependencies fetched or found at build time** (CGAL, faiss, ONNX, PoseLib, Boost, Ceres and others) **were not read.** **Every quotation was machine-checked.** ⚠ A license reading, not legal advice. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61). COLMAP computes the camera poses most Gaussian splatting and NeRF pipelines start from, including gsplat's examples, so its license sits upstream of every reconstruction path."
parents: []
children: []
cite_authors: "Schönberger, J. L., & COLMAP contributors"
cite_year: 2026
cite_title: "COLMAP [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/colmap/colmap"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# COLMAP: what its BSD license covers, and what its default build adds

## Summary

**COLMAP recovers where each photo was taken from (structure from motion) and builds dense geometry from many photos (multi-view stereo).** It is the usual first step before Gaussian splatting or NeRF training. Read for one question: is a default COLMAP build shippable?

## Key claims (with quotes)

**1. BSD for COLMAP itself, with a stated caveat.** *"The COLMAP library is licensed under the new BSD license. Note that this text refers only to the license for COLMAP itself, independent of its dependencies, which are separately licensed. Building COLMAP with these dependencies may affect the resulting COLMAP license."*

**2. An AGPL library, on by default.** `CMakeLists.txt`: *"option(LSD_ENABLED "Whether to enable the LSD library" ON)"*. The bundled LSD folder's license is the *"GNU AFFERO GENERAL PUBLIC LICENSE"*, and the image module links it: *"target_link_libraries(colmap_image PRIVATE colmap_lsd)"*.

**3. SiftGPU, compiled whenever a GPU path is on, which is the default.** `src/thirdparty/CMakeLists.txt` adds SiftGPU *"if(GPU_ENABLED)"*, and GPU support is set on when *"if(OPENGL_ENABLED OR CUDA_ENABLED OR HIP_ENABLED)"*; OpenGL and CUDA default to ON. SiftGPU's license grants use *"for educational, research and non-profit purposes, without"* *"fee, and without a written agreement"* (split where a comment marker begins the next line).

## Relevance to indelible

**COLMAP's own code is shippable under BSD; a default build of it is not, as shipped, by these terms**: it carries AGPL code and a research and non-profit grant from UNC. **A commercial build would turn LSD off and avoid SiftGPU** (the CPU feature path uses VLFeat, BSD), and then check every external dependency, which this node did not read. **Whether a cooperative counts as "non-profit" under SiftGPU's grant is a question for counsel, not an inference to make here.** The SIFT patent itself expired in the United States in 2020, per AliceVision's notice (`alicevision-meshroom-license-2026`).

## Open questions

- The licenses of COLMAP's external dependencies, CGAL above all (enabled by default). Not read.
- Whether pose recovery could run on the capturing device, which bears on thread 2. Not in scope here.

## Child links to follow

- The CGAL license; GLOMAP (COLMAP's global mapper), if `indelible.` would use it.
