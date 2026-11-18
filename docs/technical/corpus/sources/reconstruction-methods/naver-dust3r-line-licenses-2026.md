---
node: naver-dust3r-line-licenses-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance, model-supply-chain]
status: analyzed
title: "DUSt3R, MASt3R and MUSt3R (Naver) and their descendants CUT3R, MonST3R and StreamVGGT: all non-commercial; Naver's CroCo files, headed 'Licensed under CC BY-NC-SA 4.0 (non-commercial use only)', travel inside BSD, MIT and Apache repositories downstream"
author: "Naver Corporation (naver on GitHub); the CUT3R, MonST3R and StreamVGGT authors; castacks (UniCeption)"
url: https://github.com/naver/dust3r
source_type: org-site
date_published: 2026-09-16
date_captured: 2026-11-17
epistemic_status: "**Primary: the repositories' license files, READMEs and source headers.** Shallow clones on 17 November 2026: `naver/dust3r` at `4c24a6e` (1 July 2025), LICENSE sha256 begins `f06b394a6b4804e6`; `naver/mast3r` at `f5209af` (30 June 2025), `949b1a3b437ed0b3`; `naver/must3r` at `efc5b08` (16 September 2026), `0780fa4261ff2d41`; `CUT3R/CUT3R` at `8bc15dc` (27 August 2025), `53d192987577d0e4`; `Junyi42/monst3r` at `574cc77` (16 June 2025), `3d77d5259d256619`; `wzzheng/StreamVGGT` at `05682bc` (22 October 2025), `e0eb0aae5e2658b1`; `castacks/UniCeption` at `802ebc1` (22 March 2026), `aed88bcb1db22ed5`. The license files were read in full; the downstream trees were text-searched for 'non-commercial', 'CC BY-NC' and 'Inria'. **Weights hosted by Naver were not separately read**; the LICENSE files name no separate weights terms. **Every quotation was machine-checked.** ⚠ A license reading, not legal advice; patents not searched. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61): **the founding line of feed-forward reconstruction cannot ship commercially**, and its code reaches further than its own repositories."
parents: [inria-3d-gaussian-splatting-license-2023]
children: [mapanything-uniception-license-2026, pi3-license-2026, feed-forward-splatting-licenses-2026, meta-vggt-family-licenses-2026]
cite_authors: "Naver Corporation"
cite_year: 2025
cite_title: "DUSt3R [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/naver/dust3r"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# DUSt3R, MASt3R, MUSt3R and their line: non-commercial throughout

## Summary

**DUSt3R (2024) opened feed-forward reconstruction**: a network that takes a few uncalibrated photographs and returns 3D points and camera poses directly, with no separate structure-from-motion step. Naver followed it with MASt3R (adds matching) and MUSt3R (many views, streaming), all built on Naver's CroCo pretraining code. Academic successors (CUT3R, MonST3R for moving scenes, StreamVGGT) fork the line. Read for one question: may any of it ship commercially?

## Key claims (with quotes)

**1. Naver's three repositories are non-commercial.** DUSt3R: *"DUSt3R, Copyright (c) 2024-present Naver Corporation, is licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 license."* MASt3R carries the same sentence with its own name. MUSt3R moved to Naver's own license, whose scope clause reads: *"You may not use the Materials or derivatives thereof for any commercial purpose"* and *"You may not distribute the Materials or derivatives thereof under different terms and conditions as this License."*

**2. The descendants inherit the restriction.** *"CUT3R is licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 License."* *"MonST3R is licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 License."* *"StreamVGGT is licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 License."* MonST3R is the line's 4D (moving-scene) method.

**3. CroCo's files travel under their own headers.** Naver's CroCo source files carry *"Copyright (C) 2022-present Naver Corporation. All rights reserved."* and *"Licensed under CC BY-NC-SA 4.0 (non-commercial use only)."* **The same headers appear inside repositories badged permissively**: UniCeption, whose README says *"The code in this repository is licensed under a fully open-source [BSD 3-Clause License](LICENSE)."*, holds nine files under `uniception/models/libs/croco/` carrying the non-commercial header, one of them labelled *"Adopted from CroCoV2 (Naver Corporation, CC BY-NC-SA 4.0 (non-commercial use only))"*. The same pattern is recorded in `pi3-license-2026` and `feed-forward-splatting-licenses-2026`, and its consequence for MapAnything in `mapanything-uniception-license-2026`.

## Relevance to indelible

**None of the DUSt3R line, nor its 4D descendant MonST3R, may be shipped in a commercial product on these terms**, and the ShareAlike clause means a derivative must carry the same terms. **The wider finding repeats batch 1's on a new lineage: a permissive badge over a tree does not clear the files inside it.** Here the restricted files are small (position embeddings, attention blocks, a prediction head), which makes them easy to miss and, plausibly, replaceable; **whether replacing them is enough is counsel's question, not a license reading's.**

## Open questions

- Whether Naver offers commercial licenses for any of these, and on what terms: not searched.
- Whether CroCo's own code derives from earlier permissively licensed work (its headers cite timm and DPT among references): not traced; it would not change the header Naver placed on the files.
- Patents on the method: not searched. **For counsel.**

## Child links to follow

- `mapanything-uniception-license-2026`, `pi3-license-2026`, `feed-forward-splatting-licenses-2026`: where the CroCo files land.
- `meta-vggt-family-licenses-2026`: the successor line from Meta.

```refs
- key: naver-mast3r
  authors: "Naver Corporation"
  title: "MASt3R [Computer software]"
  year: 2025
  url: https://github.com/naver/mast3r
  type: webpage
- key: naver-must3r
  authors: "Naver Corporation"
  title: "MUSt3R [Computer software]"
  year: 2026
  url: https://github.com/naver/must3r
  type: webpage
- key: cut3r-code
  authors: "Wang, Q., Zhang, Y., Holynski, A., Efros, A. A., & Kanazawa, A."
  title: "CUT3R [Computer software]"
  year: 2025
  url: https://github.com/CUT3R/CUT3R
  type: webpage
- key: monst3r-code
  authors: "Zhang, J., Herrmann, C., Hur, J., Jampani, V., Darrell, T., Cole, F., Sun, D., & Yang, M.-H."
  title: "MonST3R [Computer software]"
  year: 2025
  url: https://github.com/Junyi42/monst3r
  type: webpage
- key: streamvggt-code
  authors: "Zhuo, D., Zheng, W., Guo, J., Wu, Y., Zhou, J., & Lu, J."
  title: "StreamVGGT [Computer software]"
  year: 2025
  url: https://github.com/wzzheng/StreamVGGT
  type: webpage
- key: uniception-code
  authors: "AirLab Stacks"
  title: "UniCeption [Computer software]"
  year: 2026
  url: https://github.com/castacks/UniCeption
  type: webpage
```
