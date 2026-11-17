---
node: brush-gaussian-splatting-engine-license-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance]
status: analyzed
title: "Brush: an Apache-2.0 Gaussian splatting reconstruction engine in Rust on WebGPU, which says it runs on 'macOS/windows/linux', 'AMD/Nvidia/Intel' cards, 'Android', and in a 'browser', with no Inria license text in its source"
author: "Brussee, A. (ArthurBrussee on GitHub)"
url: https://github.com/ArthurBrussee/brush
source_type: org-site
date_published: 2026-10-03
date_captured: 2026-11-17
epistemic_status: "**Primary: the repository's license, README and source, searched in full.** Shallow clone on 17 November 2026 at `1388f74` (3 October 2026); LICENSE (Apache-2.0; sha256 begins `cfc7749b96f63bd3`). **The tree was searched for 'inria', 'LICENSE_GS', 'non-commercial' and 'noncommercial'**: three hits, the README's link to the 3DGS paper and two comments about Inria's data layout; no Inria license text or copyright header. That absence rests on this text search of one commit. **The platform claims are the README's own and were not tested.** **Every quotation was machine-checked.** ⚠ A license reading, not legal advice. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61). A permissive engine that, by its own account, trains and renders on Android and in a browser without CUDA: the only candidate so far that could put reconstruction on the same device that signs the capture."
parents: [inria-3d-gaussian-splatting-license-2023]
children: []
cite_authors: "Brussee, A."
cite_year: 2026
cite_title: "brush [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/ArthurBrussee/brush"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# Brush: a cross-platform Gaussian splatting engine

## Summary

**Brush is a 3D reconstruction engine that trains and renders Gaussian splats**, written in Rust on WebGPU and the Burn machine-learning framework rather than on CUDA. It is licensed Apache-2.0. Read for two questions: is it free of Inria's code, and where can it run?

## Key claims (with quotes)

**1. What it is and where it runs, in its own words.** *"Brush is a 3D reconstruction engine using [Gaussian splatting](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/). It works on a wide range of systems: **macOS/windows/linux**, **AMD/Nvidia/Intel** cards, **Android**, and in a **browser**."* *(Bold as published.)* And: *"Brush on the other hand produces simple dependency free binaries, runs on nearly all devices, without any setup."*

**2. A limit it states itself.** *"WebGPU is still an upcoming standard, and as such, only Chrome 134+ on Windows and macOS is currently supported."* (for the browser build).

**3. No Inria code found.** The only Inria references in the source are the link above and data-layout comments, such as *"Permute to inria format"* in the exporter.

## Relevance to indelible

**A second permissive base, and a different one from gsplat**: it does not depend on NVIDIA hardware, and it claims Android. **If that holds, reconstruction could run on the capturing phone**, which would shorten the chain between a signed capture and the model built from it, a question thread 2 asks. **That is a design possibility to test, not a finding**: the platform claims were not tried. The Apache-2.0 patent grant has the same limit as gsplat's (`gsplat-nerfstudio-license-2026`).

## Open questions

- Does Android training work on a mid-range phone, at what scene size and time? **For the engineering seats to test.**
- Is Brush's training deterministic on one device, which thread 2 would need? Not read.
- Clean-room status beyond the text search; patents on the method. **The latter for counsel.**

## Child links to follow

- The Burn framework's license (not read).
