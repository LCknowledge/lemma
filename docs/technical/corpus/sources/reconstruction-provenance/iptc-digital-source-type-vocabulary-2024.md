---
node: iptc-digital-source-type-vocabulary-2024
cluster: reconstruction-provenance
themes: [capture-provenance, standards-bodies, reconstruction-provenance]
status: analyzed
title: "IPTC NewsCodes, Digital Source Type vocabulary (release of 23 October 2024): the terms provenance standards use to say how an image came to be, and the absence of one for a view rendered from a 3D reconstruction of real captures"
author: "International Press Telecommunications Council (IPTC)"
url: https://cv.iptc.org/newscodes/digitalsourcetype/
source_type: standard
date_published: 2024-10-23
date_captured: 2026-11-24
epistemic_status: "**Primary: the controlled vocabulary in IPTC's own JSON form, fetched 24 November 2026 (sha256 prefix e9178aa2ab537f45), dateReleased 2024-10-23, licensed CC BY 4.0. All 20 concepts read** (labels, definitions, notes, created and modified dates). **That C2PA uses this vocabulary for its digital source type field is the corpus's existing reading** (see `krawetz-vida-dns-attestation` and `integrity-clash-desynchronized-provenance-2026`), not re-checked in the C2PA specification here. Quotations machine-checked against a text dump of the JSON."
relevance: "Strand (e), thread 4 of Proposal I (what makes a rendered view checkable): whether a standard label exists for an image rendered from a reconstruction of real captures, so that a rendered view can at least declare what it is."
parents: [sensor-and-capture-standards-uncertainty-2026]
children: []
cite_authors: "International Press Telecommunications Council"
cite_year: 2024
cite_title: "Digital source type (IPTC NewsCodes controlled vocabulary)"
cite_container: "IPTC"
cite_url: "https://cv.iptc.org/newscodes/digitalsourcetype/"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# IPTC Digital Source Type: no term for a rendered reconstruction

## Summary

**IPTC's Digital Source Type vocabulary is the list of terms used to say how a piece of media came to be**: captured from life, digitized from film, edited by people, made by generative AI, composited, and so on. It has 20 terms.

**None fits a novel view rendered from a 3D reconstruction of real captures.**
- *Digital capture* is one capture from life; a novel view was never captured.
- *Multi-frame computational capture* merges frames into a single frame by signal processing, giving HDR as its example; it does not describe a new viewpoint.
- *Composite of captured elements* is a mix of elements that are all captures of real life; a splat render is not a mix of captured elements.
- *Data-driven media* is a representation of data *"via human programming or creativity"*.
- *Created by software* was retired in 2022.
- If a diffusion model helped fill the reconstruction, *Composite including generative AI elements* applies.

## Key claims (with quotes)

**1. Capture.** *digitalCapture*: *"The media was captured from a real-life source using a digital camera or digital recording device"*.

**2. Computational capture.** *computationalCapture*: *"The media is the result of capturing multiple frames from a real-life source using a digital camera or digital recording device, then automatically merging them into a single frame using digital signal processing techniques and/or non-generative AI. Includes High Dynamic Range (HDR) processing common in smartphone camera apps."*

**3. Composites.** *compositeCapture*: *"Mix or composite of several elements that are all captures of real life"*. *compositeSynthetic*: *"Mix or composite of several elements, at least one of which is Generative AI"*.

**4. Data-driven and software.** *dataDrivenMedia*: *"Digital media representation of data via human programming or creativity"*. *softwareImage* (*"The digital image was created by computer software"*): *"Retired in June 2022. Use more specific terms instead."*

**5. Generative AI.** *trainedAlgorithmicMedia*: *"Digital media created algorithmically using an Artificial Intelligence model trained on captured content"*.

## Relevance to indelible

- ⭐ **A view rendered from a reconstruction has no honest label in the vocabulary provenance standards use.** R1's reading of the 20 terms. The nearest, *computationalCapture*, merges frames into one frame of what was captured. **A novel view shows the scene from where no camera stood.** Labeling it as capture overclaims; labeling it as software image uses a retired term.
- **The ambiguity cuts both ways for claim law.** A Gaussian splat is fitted by gradient descent to captured images and is, in a loose sense, *"an Artificial Intelligence model trained on captured content"* (claim 5). **Under that reading a splat render is "Created using Generative AI"**, which misdescribes a reconstruction that adds nothing beyond its captures. R1's reading; whether a splat is "trained algorithmic media" in IPTC's sense is a question for IPTC and C2PA, not settled by the definitions.
- **For thread 4 this is the first requirement: a rendered view must say that it is rendered**, from which model, from which viewpoint. Thread 3 adds which parts were observed. **No vocabulary read can say either.**
- **A term proposal to IPTC would be a standards contribution, not a mechanism.** Whether to make one is the Steward's call, and it touches Blocker 9 only if it describes a mechanism.

## Open questions

- Whether C2PA's current specification uses this vocabulary as is, or extends it, for 3D or rendered content; not checked here.
- Whether IPTC has a proposal in progress for 3D or rendered media; not searched.
