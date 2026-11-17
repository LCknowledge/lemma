---
node: opensplat-license-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance]
status: analyzed
title: "OpenSplat: a C++ Gaussian splatting tool 'originally based on' nerfstudio's splatfacto and licensed AGPLv3, whose network clause requires a modified version offered to remote users to offer them its source"
author: "Toffanin, P. (pierotofy; name from the GitHub profile), now under the WebODM organization"
url: https://github.com/WebODM/OpenSplat
source_type: org-site
date_published: 2026-10-28
date_captured: 2026-11-17
epistemic_status: "**Primary: the repository's license and README.** Shallow clone on 17 November 2026 at `e33f9dd` (28 October 2026); LICENSE.txt (GNU AGPL v3; sha256 begins `5193f8f46f89d236`), README license section read in full; the AGPL's section 13 read in full. The repository was requested as `pierotofy/OpenSplat` and GitHub resolved it to `WebODM/OpenSplat`. The source was searched for Inria license text (one comment, 'Match Inria's version'; no license text). **Every quotation was machine-checked.** ⚠ A license reading, not legal advice. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61). Shippable commercially in the narrow sense that AGPL permits commercial use, **but only on terms that would open `indelible.`'s modifications to anyone using them over a network.**"
parents: [gsplat-nerfstudio-license-2026]
children: []
cite_authors: "Toffanin, P."
cite_year: 2026
cite_title: "OpenSplat [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/WebODM/OpenSplat"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# OpenSplat: AGPL Gaussian splatting

## Summary

**OpenSplat is a C++ tool that trains Gaussian splats from photogrammetry output**, maintained alongside the OpenDroneMap and WebODM projects. Read for one question: on what terms could it be shipped?

## Key claims (with quotes)

**1. Its lineage.** *"The methods used in OpenSplat are originally based on [splatfacto](https://docs.nerf.studio/nerfology/methods/splat.html), but have been modified substantially."*

**2. Its license.** *"The code in this repository, unless otherwise noted, is licensed under the [AGPLv3]"* and *"The code from [splatfacto](https://docs.nerf.studio/nerfology/methods/splat.html) is originally licensed under the Apache 2.0 license and is © 2023 The Nerfstudio Team."*

**3. The network clause.** AGPL section 13: *"if you modify the"* *"Program, your modified version must prominently offer all users"* *"interacting with it remotely through a computer network (if your version"* *"supports such interaction) an opportunity to receive the Corresponding"* *"Source of your version"*.

## Relevance to indelible

**AGPL is a copyleft license, not a research-only one**: commercial use is allowed. **The price is openness**: if `indelible.` modified OpenSplat and ran it as a service, users of that service would be entitled to the modified source. **That may suit a cooperative that intends to license openly, or may not, and it is the Steward's and counsel's call, not R1's.** Since OpenSplat derives from splatfacto, which runs on Apache-2.0 gsplat (`gsplat-nerfstudio-license-2026`), **the permissive route remains available upstream.**

## Open questions

- Would AGPL obligations reach other parts of a product that call OpenSplat as a separate program? That turns on how they are combined. **For counsel.**

## Child links to follow

- OpenDroneMap (`OpenDroneMap/ODM`, AGPL-3.0 per GitHub), in the photogrammetry batch.
