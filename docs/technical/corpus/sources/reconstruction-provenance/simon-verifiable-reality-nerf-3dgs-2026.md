---
node: simon-verifiable-reality-nerf-3dgs-2026
cluster: reconstruction-provenance
themes: [capture-provenance, anchor-vs-reach, decentralized-substrate]
status: analyzed
title: "Simon et al., Verifiable Reality (Starling Lab, 2026): provenance for 3D reconstruction solved at the SOURCE-IMAGE level, and the authors name the unsolved part themselves. Documenting the PIPELINE between source and model in a verifiable manifest is open, and neither NeRF nor Gaussian Splatting has an advantage in it"
author: "Basile Simon and Mike Caronna (Starling Lab for Data Integrity, Stanford and USC); Maciej Żemojcin; Paweł Szarzyński; Artem Ivanenko"
url: https://www.starlinglab.org/wp-content/uploads/2026/02/Verifiable-Reality-Contrasting-Approaches-to-VR-1.pdf
source_type: academic
date_published: 2026-02-01
date_captured: 2026-09-21
epistemic_status: "**Obtained from Starling Lab's own site and extracted locally with `pdftotext -enc UTF-8 -layout`, seven pages, 2,287 words, read end to end.** **Every quotation below verified present in the extracted text.** ⚠ **It is a short technical report rather than a peer-reviewed paper: no venue, no DOI, no reference list of the kind a journal would require.** **Treat its engineering findings as a lab's own account of its own prototypes.** ⚠ **The date is taken from the publication path, `/2026/02/`, because the document carries no date on its face.** ⛔ **NOT read: the two screen recordings it references, the companion piece by Basile Simon on authenticity in NeRF and 3DGS, and the ISCN and AVALANCHE integrations it names.** **Captured as its own node on 21 September 2026 after being appended to [[starling-lab]] by mistake: it is a separate work by named authors and an org-site node cannot carry its citation.**"
relevance: "The nearest thing in this corpus to a worked precedent for `indelible.Infrastructure`. It is the spatial venture's problem statement and a partial solution, from the lab furthest into it, with the remaining gap stated by the authors rather than inferred by us."
parents: [starling-lab]
children: [simon-exploring-authenticity-nerf-3dgs-2025]
cite_authors: "Simon, B., Caronna, M., Żemojcin, M., Szarzyński, P., & Ivanenko, A."
cite_year: 2026
cite_title: "Verifiable reality: Contrasting approaches to photorealistic VR using NeRF streaming and Gaussian splatting technologies"
cite_publisher: "Starling Lab for Data Integrity"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# Verifiable Reality: provenance through a non-deterministic transform

> ⭐ **BUCKET: `indelible.Infrastructure` almost entirely.** ⛔ **Nothing here belongs in the Imagery narrative, and forcing it there would be the coverage-number mistake the 20 September audit warned against.**

## 1. The question is Infrastructure's question, in their words

> how can a user trust that what they are seeing is a faithful representation of a real place and time, and how can they inspect the history (or provenance) of the data?

**And the harm they are designing against:** generative-augmented reconstruction fills gaps algorithmically, and without a way to separate authenticated from interpolated content the models *"risk being dismissed in high-stakes environments like courtrooms, newsrooms."* ⭐ **That is the second failure mode, the real record dismissed as fake, arriving in three dimensions.**

## 2. ⭐⭐ The mechanism: anchor the inputs, not the output

> Provenance integrity verification was implemented using a multi-ledger approach. This registration of content hashes (or CIDs) creates immutable timestamps and proof-of-existence. We implemented references to AVALANCHE, NUMBERS, ISCN, FILECOIN (for decentralized, content-addressed storage), and emerging standards like C2PA providing a robust chain of verification (or "provenance chain"). This allowed users to **trace any point in the environment back to its original source imagery** and verify capture metadata including location, time, and equipment used.

⭐⭐⭐ **THE TRANSFERABLE IDEA, and it is the one this corpus should keep: when the transform is non-deterministic, do not try to anchor the output. Anchor the inputs and preserve the path from any point of the output back to them.**
**A byte-exact anchor cannot survive NeRF or Gaussian Splatting training, because the model is not a function of the bytes in any checkable way.** **Component-level lineage is the available answer.**
🚨 **This is the derivative problem of `NARRATIVE.md` §2.6 in a different medium, and it is also the archival-bond problem: a reconstruction is a records aggregation whose members must stay individually identifiable.** **The same condition applies as in §2.6b: the paths have to be retained or the lineage is gone.**

**Reported result, which is their claim and not ours:** *"The system successfully maintained connections between points in the 3D environment and their source photos, allowing users to verify content authenticity and inspect its provenance."* **The Gaussian Splatting build exposes this to the user as a photo gallery of source imagery.**

## 3. 🚨 THE UNSOLVED PART, NAMED BY THE AUTHORS, AND IT IS THE OPENING

> the underlying challenge for both is formally documenting the entire pipeline – from C2PA-stamped source images to the processing steps and the final CIDs of the 3D models – **in a standardized, verifiable manifest. Neither NeRF nor GS has an inherent advantage here.**

⭐⭐⭐ **Tracing a point to a source image is done. Proving WHAT HAPPENED BETWEEN THEM is not, and they say so.** **For `indelible.Infrastructure` that is unclaimed ground, declared unclaimed by the people furthest into it.**
⚠ **Before anyone treats it as an opportunity, the honest reading: a verifiable manifest over a training pipeline is a hard problem, plausibly harder than anything in the Imagery stack, and nothing in this corpus establishes that it is tractable.** ⛔ **It is a research direction, not a gap in a market.**

## 4. The engineering findings, recorded and not transferable

**Two builds compared: a NeRF system streamed from a CUDA render node via Unreal Engine pixelstreaming with low-poly proxy geometry for interaction, and a 3D Gaussian Splatting build in Unity deployable directly to an Oculus Quest 2.** **Gaussian Splatting achieved higher frame rates and, after 30,000 iterations, better detail in complex lighting; NeRF can reach higher fidelity given more compute and is fundamentally streaming-dependent.** **Teleportation navigation limited motion sickness.**
⚠ **Their stated limitation: complex lighting degrades both, with Gaussian Splatting the more robust.** **A specific field constraint is recorded too, that difficult lighting limited the number of usable photographs and made photogrammetric alignment harder.**
⛔ **None of this transfers to Imagery and it is recorded only so a future Infrastructure reader does not have to re-read the paper for it.**

## Connections

- **[[starling-lab]]**, the parent. **This paper was appended there in error on 21 September before being given its own node.**
- **`NARRATIVE.md` §2.6 and §2.6b**, the derivative and aggregation problems, of which this is the three-dimensional case.
- **[[gaussian-splatting-watermarking-position-2026]]** and **[[forensic-photogrammetry-admissibility]]**, the two nodes already in this cluster.
- **The companion piece by Basile Simon on authenticity in NeRF and 3DGS is now read: [[simon-exploring-authenticity-nerf-3dgs-2025]] (3 October 2026).** ⛔ Still unread and owed: the ISCN integration; the two screen recordings.
