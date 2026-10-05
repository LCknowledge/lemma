---
node: simon-exploring-authenticity-nerf-3dgs-2025
cluster: reconstruction-provenance
themes: [capture-provenance, reconstruction-provenance, evidentiary]
status: analyzed
title: "Simon (Starling Lab, 2025), Exploring Authenticity in NeRF and Gaussian Splatting: places reconstruction on a reliability spectrum from photogrammetry to generative video, warns that NeRF and 3DGS 'fill in the gaps' and may soon blur reality and synthesis invisibly, and proposes 'authenticity anchors' linking source photographs in the 3D scene to C2PA-authenticated originals"
author: "Basile Simon and Starling Lab staff (Starling Lab for Data Integrity)"
url: https://starlinglab.org/news-and-events/exploring-authenticity-in-nerf-and-gaussian-splatting/
source_type: article
date_published: 2025-06-16
date_captured: 2026-10-03
epistemic_status: "**Lab blog post, not peer-reviewed; the companion piece owed by [[simon-verifiable-reality-nerf-3dgs-2026]]. Read in full** from two copies fetched on 3 October 2026: the Starling Lab site and the identical post on the lab's Substack (dispatch.starlinglab.org, datePublished 2025-06-16), extracted locally (about 1,380 words each). **Every quotation below was machine-checked against the Starling Lab site copy.** **Cited live (Steward, 4 October 2026: a source whose cited URL is reachable and shows the substantiating text is kept).** Re-fetched 4 October 2026; all 11 quotations found in the live page. No third-party snapshot: the Wayback Machine is not a usable referent (Steward, 4 October 2026). ⚠ Claims about courts and industry practice are the lab's characterizations, not sourced studies."
relevance: "PC-52's companion piece. It states, from the lab furthest into 3D provenance, the reliability spectrum the corpus needs for reconstruction evidence, and names the 'authenticity anchor' approach and its limits plainly: linking source photographs is practical but does not show what the model filled in."
parents: [simon-verifiable-reality-nerf-3dgs-2026]
children: []
cite_authors: "Simon, B."
cite_year: 2025
cite_date: "2025, June 16"
cite_title: "Exploring authenticity in NeRF and Gaussian splatting"
cite_container: "Starling Lab"
cite_publisher: "Starling Lab for Data Integrity"
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
cite_archived: "unavailable: the Wayback Machine is not a usable referent (Steward, 4 October 2026); cited live, re-checked 4 October 2026"
---

# Exploring Authenticity in NeRF and Gaussian Splatting

## Summary

**3D reconstructions are entering high-stakes settings**: *"In practice, those same VR headsets are already being worn in court by judges in the United States"*. The post sets out three classes of reconstruction by reliability and argues that the middle class, neural radiance fields (NeRF) and 3D Gaussian splatting (3DGS), needs authenticity infrastructure soon.

## Key claims (with quotes)

**1. The reliability spectrum.** Photogrammetry: *"require hundreds or thousands of images but produce highly reliable – and to an extent, deterministic – results with minimal algorithmic interpolation."* and *"Courts, forensic experts, and industry (insurance, etc.) currently rely on these methods to a significant extent due to their verifiable nature and transparent methodology."* NeRF and 3DGS: *"While they don’t completely fabricate content, they do algorithmically “fill in the gaps” between captured data points, creating a middle ground between documented reality and generation."* Generative video sits at the far end.

**2. The trajectory.** *"There’s a significant risk that these tools—or their successors—will soon cross into a “danger zone” where viewers cannot reliably distinguish between documented reality and synthetic creation."* For now, failures show: *"In today’s models, it’s relatively clear at which point the model breaks down."* But *"Tomorrow’s technologies may not present such clear indicators."*

**3. Authenticity anchors, and their stated limit.** *"These anchors are cryptographic integrity markers linking elements within the 3D space (such as 2D photographs) back to securely authenticated source data (using industry technical standards like C2PA and a variety of cryptographic techniques)."* A figure caption describes the idea: *"Trust Anchors placing original photographs in the 3D environment so the viewer can “verify” the source material and thus place their trust in the model through transitivity."* And the lab's own qualification: *"Although they are a practical solution, their greatest value lies in supporting deeper investigations into user interactions with authenticity and the effectiveness of transparency mechanisms in XR environments."*

**4. Research agenda.** Including interpolation indicators: *"Researching methods to visually indicate when and where algorithmic interpolation has occurred in NeRF and 3DGS reconstructions, allowing users to understand the boundary between captured and generated content."*

## Relevance to indelible

⭐⭐ **"Trust through transitivity" is the gap stated in the lab's own words.** Anchors prove the source photographs; they do not prove what the model did between them. **That is exactly the pipeline gap [[simon-verifiable-reality-nerf-3dgs-2026]] names as unsolved, and the procedural answer forensic practice gives in [[church-forensic-photogrammetry-thesis-2019]]** (reproducibility, step-wise history, write-protected originals). The linkage across the three is ours.

⭐ **The spectrum aligns with the forensic evidence**: the lab places photogrammetry at the reliable end for its determinism and transparency, which is the property [[larsen-bennett-sfm-footwear-reliability-jfs-2020]] measures and Church argues admissibility depends on.

⛔ **What it is NOT evidence for.** Not a study; no measurements; claims about courts and insurers are characterizations.

**R-CON use (sources only, as the lab's position).** *Said:* NeRF and 3DGS fill gaps between captured data and may soon blur reality and synthesis without visible tells; photogrammetry is relied on for its determinism; authenticity anchors link in-scene photographs to C2PA-authenticated originals, establishing trust only by transitivity. *Left open:* proving what the model interpolated.

## Open questions

- ~~A third-party snapshot of this post~~ Not pursued: cited live under the Steward's ruling of 4 October 2026.
