---
node: openmvs-opendronemap-license-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance]
status: analyzed
title: "OpenMVS and OpenDroneMap, the open dense-reconstruction library and the drone mapping toolkit built on it: both AGPL-3.0; OpenMVS also ships SiftGPU, whose grant covers 'educational, research and non-profit purposes', behind a build option that defaults ON"
author: "The OpenMVS authors (cdcseacave); the OpenDroneMap contributors"
url: https://github.com/cdcseacave/openMVS
source_type: org-site
date_published: 2026-11-06
date_captured: 2026-11-17
epistemic_status: "**Primary: the repositories' license, copyright notice and build files.** Shallow clones on 17 November 2026: `cdcseacave/openMVS` at `14ad257` (6 November 2026, `develop`): LICENSE (AGPL-3.0; sha256 begins `0f072d4a0ef59e7f`), COPYRIGHT.md (`75010bef6a60eb69`), `CMakeLists.txt`, `vcpkg.json`, the header of `ports/siftgpu/source/src/SiftGPU.h`; `OpenDroneMap/ODM` at `9078435` (11 November 2026): LICENSE (AGPL-3.0; `20b067f86de375aa`) and the SuperBuild component list and OpenMVS and OpenSfM build files. **Whether ODM's build of its OpenMVS fork enables SiftGPU was not established.** **Every quotation was machine-checked.** ⚠ A license reading, not legal advice. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61). The open drone-mapping stack, directly relevant to thread 6 (a signer on a drone): usable commercially only on AGPL terms."
parents: [colmap-license-2026]
children: []
cite_authors: "OpenMVS authors"
cite_year: 2026
cite_title: "openMVS [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/cdcseacave/openMVS"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# OpenMVS and OpenDroneMap: the AGPL stack

## Summary

**OpenMVS turns camera poses into dense point clouds, meshes and textures. OpenDroneMap (ODM) is a toolkit that turns drone photos into maps, point clouds and 3D models**, and builds on forks of OpenMVS and OpenSfM. Read for one question: on what terms could either ship?

## Key claims (with quotes)

**1. OpenMVS is AGPL.** COPYRIGHT.md: *"Licensed under the [AGPL](http://opensource.org/licenses/AGPL-3.0) license."* Its included third parties are permissive or MPL (Boost, MPL2, BSD and others), with Eigen *"Compiled with EIGEN_MPL2_ONLY to ensure MPL2 compatible code."*

**2. SiftGPU, on by default.** *"OPTION(OpenMVS_USE_SIFTGPU "Enable SIFTGPU library" ON)"*. The bundled SiftGPU header grants use *"for educational, research and non-profit purposes, without"* fee. SiftGPU is not listed in COPYRIGHT.md's third parties.

**3. ODM is AGPL.** Its LICENSE is the *"GNU AFFERO GENERAL PUBLIC LICENSE"*, and its SuperBuild fetches an OpenMVS fork from *"https://github.com/OpenDroneMap/openMVS"* and an OpenSfM fork from *"https://github.com/OpenDroneMap/OpenSfM/"*.

## Relevance to indelible

**Both may be used commercially, but only on AGPL terms**: a modified version offered to users over a network must offer them its source (see `opensplat-license-2026`, which quotes section 13). **A default OpenMVS build adds SiftGPU's research and non-profit grant on top**, the same component found in COLMAP (`colmap-license-2026`). **ODM is the closest existing open pipeline to the drone path in thread 6**, so its license is a design constraint there, not a footnote.

## Open questions

- Whether ODM's OpenMVS build compiles SiftGPU. Not established.
- OpenSfM's license. **Not read.**
- Whether AGPL obligations would reach the signer or the record layer if they ran as separate programs beside ODM. **For counsel.**

## Child links to follow

- OpenSfM, WebODM, and PyPopsift (all in ODM's build).

```refs
- key: opendronemap-odm
  authors: "OpenDroneMap contributors"
  title: "ODM [Computer software]"
  year: 2026
  url: https://github.com/OpenDroneMap/ODM
  type: webpage
```
