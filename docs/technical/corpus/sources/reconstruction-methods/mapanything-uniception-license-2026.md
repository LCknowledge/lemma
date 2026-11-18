---
node: mapanything-uniception-license-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance, model-supply-chain]
status: analyzed
title: "MapAnything (Meta): Apache-2.0 code and an Apache-2.0 'map-anything-apache' checkpoint, but its model imports UniCeption's DPT head, which imports a file headed 'Licensed under CC BY-NC-SA 4.0 (non-commercial use only)'"
author: "Meta Platforms (facebookresearch on GitHub); AirLab Stacks (castacks, UniCeption)"
url: https://github.com/facebookresearch/map-anything
source_type: org-site
date_published: 2026-08-07
date_captured: 2026-11-17
epistemic_status: "**Primary: the repositories' license files, READMEs, dependency declarations and source, and the Hugging Face model cards.** Shallow clones on 17 November 2026: `facebookresearch/map-anything` at `3d10cf7` (7 August 2026), LICENSE (Apache-2.0) sha256 begins `a172097153c8dec0`; `castacks/UniCeption` at `802ebc1` (22 March 2026), LICENSE (BSD-3-Clause) `aed88bcb1db22ed5`. MapAnything's `pyproject.toml` pins `uniception==0.1.7`; **the UniCeption read is of the repository's head, not of the 0.1.7 release**, so whether 0.1.7 carries the same files is unconfirmed. Import chain traced by text search of `mapanything/models/mapanything/` and `uniception/models/`. Hugging Face API, same day: `facebook/map-anything-apache` tagged `apache-2.0`; `facebook/map-anything` tagged `cc-by-nc-4.0`. **Every quotation was machine-checked.** ⚠ A license reading, not legal advice; patents not searched. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61): **the most capable feed-forward model with a permissively licensed code and weights pair**, and a fresh instance of restricted files inside a permissive tree, here one dependency away."
parents: [naver-dust3r-line-licenses-2026, meta-vggt-family-licenses-2026]
children: []
cite_authors: "Meta Platforms"
cite_year: 2026
cite_title: "MapAnything [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/facebookresearch/map-anything"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# MapAnything: Apache code and weights, and a non-commercial file one import away

## Summary

**MapAnything (Meta and Carnegie Mellon, 2025 to 2026) is a feed-forward model that returns metric 3D geometry and cameras from images**, optionally using whatever calibration, poses or depth are also available: its README describes *"a simple, end-to-end trained transformer model that directly regresses the factored metric 3D geometry of a scene given various types of inputs (images, calibration, poses, or depth)."* It is built on UniCeption, a library of model components whose license names AirLab Stacks as copyright holder. Read for: is there a commercially usable path through code and weights together?

## Key claims (with quotes)

**1. Code Apache-2.0; two checkpoints, split by training data.** *"This code is licensed under an open-source [Apache 2.0 license](LICENSE)."* *"We release **two variants** of the pre-trained MapAnything models on Hugging Face Hub, each with different licensing based on the underlying training datasets"*: `facebook/map-anything` (CC BY-NC 4.0) and `facebook/map-anything-apache` (Apache 2.0). *"**For Commercial Use**: Use `facebook/map-anything-apache` for commercial-friendly licensing"*. The Hugging Face cards carry the matching tags.

**2. The model imports a CroCo-derived head from UniCeption.** MapAnything's `model.py` imports *"from uniception.models.prediction_heads.dpt import DPTFeature, DPTRegressionProcessor"*. UniCeption's `dpt.py` says *"The DPT head implementation is based on DUSt3R and CroCoV2"* and imports *"from uniception.models.libs.croco.dpt_block import make_fusion_block, make_nonlinearity, make_scratch, pair"*. That file opens: *"Copyright (C) 2022-present Naver Corporation. All rights reserved."* *"Licensed under CC BY-NC-SA 4.0 (non-commercial use only)."* UniCeption's encoder package also imports *"from uniception.models.encoders.croco import CroCoEncoder, CroCoIntermediateFeatureReturner"* at load.

**3. UniCeption describes itself as fully open source.** *"The code in this repository is licensed under a fully open-source [BSD 3-Clause License](LICENSE)."* Nine files under its `libs/croco/` directory carry Naver's non-commercial header (`naver-dust3r-line-licenses-2026`).

**4. Comparison models are optional.** DUSt3R, MASt3R, MUSt3R, π³ and others are declared as optional extras *"# External models for benchmarking"*; they are not needed to run MapAnything itself.

## Relevance to indelible

**`map-anything-apache` is the strongest feed-forward candidate found: Apache weights from Apache code, metric output, and inputs that can include calibration and poses.** **But on the files as read, running it loads code Naver labels non-commercial**, through a BSD-labelled dependency. **The restricted code is a prediction head and position-embedding utilities, not the model's core**, which makes it plausible to replace; whether that is needed, and whether a replacement is enough, is **counsel's question**. **The general lesson extends batch 1's: read the dependencies' headers, not only the repository's.**

## Open questions

- Whether `uniception==0.1.7`, the pinned release, carries the same headers: check the release on PyPI.
- Whether Meta or AirLab regards the CroCo-derived files as relicensed: no statement found.
- MapAnything's own README says its training data determines the weights' licenses; which datasets went into the Apache checkpoint is in the paper, not read.
- Patents: not searched. **For counsel.**

```refs
- key: meta-map-anything-apache-card
  authors: "Meta Platforms"
  title: "map-anything-apache [Model card]"
  year: 2026
  url: https://huggingface.co/facebook/map-anything-apache
  type: webpage
- key: uniception-code-mapanything
  authors: "AirLab Stacks"
  title: "UniCeption [Computer software]"
  year: 2026
  url: https://github.com/castacks/UniCeption
  type: webpage
```
