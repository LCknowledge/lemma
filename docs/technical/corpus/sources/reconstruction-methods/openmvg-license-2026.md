---
node: openmvg-license-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance]
status: analyzed
title: "OpenMVG, an open multiple-view geometry library for structure from motion: MPL-2.0, which lets a larger work be distributed 'under terms of Your choice' while the MPL files stay under the MPL; its SIFT code sits in a folder named nonFree, under MPL headers"
author: "Moulon, P., and the OpenMVG contributors"
url: https://github.com/openMVG/openMVG
source_type: org-site
date_published: 2026-11-06
date_captured: 2026-11-17
epistemic_status: "**Primary: the repository's license, README, bundled third-party folders and SIFT headers.** Shallow clone on 17 November 2026 at `e0162ae` (6 November 2026, branch `develop`): LICENSE (MPL-2.0; sha256 begins `fab3dd6bdab226f1`), README badge, `src/third_party/` listing, `src/nonFree/` and the header of `src/nonFree/sift/SIFT_describer.hpp`. **The tree was searched for 'non-commercial', 'noncommercial', 'research purposes only', 'non-profit purposes' and 'educational, research'**: the only hit is Eigen's bundled `COPYING.GPL`, part of Eigen's own multi-license distribution. Third-party licenses in `src/third_party/` were not each read. **Every quotation was machine-checked.** ⚠ A license reading, not legal advice. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61). A permissive-enough structure-from-motion base, and the code AliceVision's pipeline grew from."
parents: []
children: [alicevision-meshroom-license-2026]
cite_authors: "Moulon, P., & OpenMVG contributors"
cite_year: 2026
cite_title: "openMVG [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/openMVG/openMVG"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# OpenMVG: an MPL-2.0 structure-from-motion library

## Summary

**OpenMVG recovers camera positions and a sparse 3D point cloud from overlapping photos**, like COLMAP's first half. It is licensed under the Mozilla Public License 2.0. Read for one question: on what terms could it ship?

## Key claims (with quotes)

**1. MPL-2.0, file by file.** The license's grant: *"Each Contributor hereby grants You a world-wide, royalty-free,"* *"non-exclusive license:"*. On distribution in a larger product: *"You may create and distribute a Larger Work under terms of Your choice,"* *"provided that You also comply with the requirements of this License for"* *"the Covered Software."* And for binaries: *"If You distribute Covered Software in Executable Form then:"* *"(a) such Covered Software must also be made available in Source Code"*.

**2. SIFT is fenced into a "nonFree" folder.** `src/nonFree/sift/` holds the SIFT describer, its include guard naming it *"OPENMVG_PATENTED_SIFT_SIFT_DESCRIBER_HPP"*, while its header carries the MPL: *"This Source Code Form is subject to the terms of the Mozilla Public"* *"License, v. 2.0."*

## Relevance to indelible

**MPL-2.0 is a weak, file-level copyleft**: `indelible.` could ship OpenMVG inside a product under its own terms, provided the OpenMVG files themselves, and changes to them, stay available as source under the MPL. **That is lighter than AGPL and heavier than BSD or Apache.** The "nonFree" naming reflects the SIFT patent, which AliceVision's notice says expired in the United States in 2020 (`alicevision-meshroom-license-2026`); other jurisdictions were not checked.

## Open questions

- The bundled third-party licenses, one by one. Not read.
- The MPL grant expressly excludes patent rights from 2.1(a); its separate patent grant was not read for this node. **For counsel.**

## Child links to follow

- `alicevision-meshroom-license-2026`.
