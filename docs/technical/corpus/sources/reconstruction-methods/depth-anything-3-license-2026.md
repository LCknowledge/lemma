---
node: depth-anything-3-license-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance, model-supply-chain]
status: analyzed
title: "Depth Anything 3 (ByteDance Seed): Apache-2.0 code with no non-commercial file found; Apache-2.0 BASE, SMALL, METRIC and MONO checkpoints beside CC BY-NC 4.0 GIANT ones; one checkpoint licensed differently in the repository and on its model card; and a main API that imports the GPL-3.0 library evo at load"
author: "ByteDance Seed (ByteDance-Seed on GitHub; depth-anything on Hugging Face)"
url: https://github.com/ByteDance-Seed/Depth-Anything-3
source_type: org-site
date_published: 2026-07-27
date_captured: 2026-11-17
epistemic_status: "**Primary: the repository's license, README, dependency declarations and source; the Hugging Face model cards; the evo and SALAD license files.** Shallow clones on 17 November 2026: `ByteDance-Seed/Depth-Anything-3` at `3d835ec` (27 July 2026), LICENSE (Apache-2.0) sha256 begins `78446e29c48900cd`; `MichaelGrupp/evo` at `5fdd726` (15 November 2026), LICENSE (GPL-3.0) `8ceb4b9ee5adedde`; `serizba/salad` at `6aede13` (27 October 2025), LICENSE (GPL-3.0). The Depth Anything 3 tree was text-searched for 'non-commercial', 'CC BY-NC' and 'Inria': hits only in the README's model table and one Inria issue link in a comment. **That absence rests on this search of one commit.** Hugging Face cards read the same day, metadata and body: DA3-BASE, DA3-SMALL, DA3METRIC-LARGE, DA3MONO-LARGE and DA3-LARGE-1.1 tagged `apache-2.0`; DA3NESTED-GIANT-LARGE-1.1 `cc-by-nc-4.0`; card sha256 prefixes DA3-LARGE-1.1 `2d323de54b5e27e7`, DA3-BASE `5388563071b4361b`. **Every quotation was machine-checked.** ⚠ A license reading, not legal advice; whether importing a GPL library binds the importer is a legal question, not read here. Patents not searched. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61): **the cleanest feed-forward code tree found in batch 3, with permissive weights for the smaller models**, and two defects a shipper must resolve first."
parents: [naver-dust3r-line-licenses-2026]
children: []
cite_authors: "ByteDance Seed"
cite_year: 2026
cite_title: "Depth Anything 3 [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/ByteDance-Seed/Depth-Anything-3"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# Depth Anything 3: a clean tree, split weights, and a GPL import

## Summary

**Depth Anything 3 (ByteDance Seed, November 2025) predicts depth and camera pose from any number of images**, and its larger models also output 3D Gaussians. A family of checkpoints, from 0.08 to 1.4 billion parameters, ships with it. Read for: code license, each checkpoint's license, and what the code pulls in.

## Key claims (with quotes)

**1. Code Apache-2.0, and no restricted file found in the tree.** The LICENSE is the Apache License 2.0. The only Inria reference is a comment pointing to a public issue thread (*"https://github.com/graphdeco-inria/gaussian-splatting/issues/176#issuecomment-2452412653"*); Gaussian rendering is an optional extra on gsplat: *"gs = [\"gsplat @ git+https://github.com/nerfstudio-project/gsplat.git"*.

**2. The checkpoints are split.** The README's model table lists DA3NESTED-GIANT-LARGE, DA3-GIANT and DA3-LARGE (both versions) as *"CC BY-NC 4.0"* and DA3-BASE, DA3-SMALL, DA3METRIC-LARGE and DA3MONO-LARGE as *"Apache 2.0"*. The model cards agree for every checkpoint read **except one**.

**3. DA3-LARGE-1.1 is non-commercial in the repository and Apache on its card.** The README's row: *"[DA3-LARGE-1.1](https://huggingface.co/depth-anything/DA3-LARGE-1.1)"* with *"CC BY-NC 4.0"* in its license column. The model card's own metadata says *"license: apache-2.0"* and its table *"| **License** | Apache 2.0 |"*.

**4. The main API imports a GPL-3.0 library at load.** `api.py`: *"from depth_anything_3.utils.pose_align import align_poses_umeyama"*. `pose_align.py`: *"from evo.core.trajectory import PosePath3D"*. evo is a required dependency (`"evo",` in `pyproject.toml`) and its LICENSE is the *"GNU GENERAL PUBLIC LICENSE"* *"Version 3, 29 June 2007"*. The streaming variant's loop-closure submodule, SALAD, is GPL-3.0 as well.

## Relevance to indelible

**DA3-BASE, DA3-SMALL, DA3METRIC-LARGE and DA3MONO-LARGE have Apache weights on both the repository and the card, over Apache code: on these files, a candidate.** The capable checkpoints (GIANT, NESTED) are non-commercial. **Two things must be settled before shipping, and both are counsel's:** (1) **which license governs DA3-LARGE-1.1** when the two places its publisher states it disagree; the conservative reading is to treat it as non-commercial until ByteDance clarifies; (2) **whether distributing a product that imports evo brings GPL-3.0 obligations.** The evo import serves one pose-alignment function; whether it can be removed is an engineering question for `indelible.Infrastructure`, not one this node answers.

## Open questions

- Which training data separates the Apache checkpoints from the non-commercial ones: the paper, unread.
- DA3-LARGE-1.1's governing license: ask the publisher.
- Patents: not searched. **For counsel.**

```refs
- key: da3-base-card
  authors: "ByteDance Seed"
  title: "DA3-BASE [Model card]"
  year: 2025
  url: https://huggingface.co/depth-anything/DA3-BASE
  type: webpage
- key: da3-large-1-1-card
  authors: "ByteDance Seed"
  title: "DA3-LARGE-1.1 [Model card]"
  year: 2025
  url: https://huggingface.co/depth-anything/DA3-LARGE-1.1
  type: webpage
- key: evo-trajectory-evaluation
  authors: "Grupp, M."
  title: "evo [Computer software]"
  year: 2026
  url: https://github.com/MichaelGrupp/evo
  type: webpage
```
