---
node: meta-vggt-family-licenses-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance, model-supply-chain]
status: analyzed
title: "VGGT, VGGT-Omega, Fast3R and 4DGT (Meta): VGGT's code was relicensed for commercial use 'excluding military applications', but only a gated 'VGGT-1B-Commercial' checkpoint may be used commercially, and its acceptable use policy bars 'Operation of critical infrastructure, transportation technologies, or heavy machinery'; the other three are non-commercial"
author: "Meta Platforms (facebookresearch on GitHub; facebook on Hugging Face)"
url: https://github.com/facebookresearch/vggt
source_type: org-site
date_published: 2026-05-18
date_captured: 2026-11-17
epistemic_status: "**Primary: the repositories' license files and READMEs, and the Hugging Face model cards' license metadata and text.** Shallow clones on 17 November 2026: `facebookresearch/vggt` at `a288dd0` (18 May 2026), LICENSE.txt (VGGT License v1, last updated 29 July 2025) sha256 begins `b94e46746792d1ad`, read in full with its Acceptable Use Policy; `facebookresearch/vggt-omega` at `48b23c8` (22 September 2026), `27696e51930daf5d`; `facebookresearch/fast3r` at `33104d4` (7 May 2025), `b70beddcf1479d41`; `facebookresearch/4DGT` at `7844e00` (18 September 2025), `bc8f60ee50544b2d`. Hugging Face API read the same day: `facebook/VGGT-1B` license tag `cc-by-nc-4.0`, not gated; `facebook/VGGT-1B-Commercial` license tag `other`, **gated (manual); its model card could not be read without an approved account, so the commercial checkpoint's own terms beyond the repository LICENSE are unread.** The VGGT tree was text-searched for 'non-commercial', 'CC BY-NC' and 'Inria': hits only in the README. **Every quotation was machine-checked.** ⚠ A license reading, not legal advice; patents not searched. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61): **VGGT is the one Meta feed-forward model with a commercial path, and its use policy reaches directly into `indelible.Infrastructure`'s field: critical infrastructure and drones.**"
parents: [naver-dust3r-line-licenses-2026]
children: [mapanything-uniception-license-2026]
cite_authors: "Meta Platforms"
cite_year: 2026
cite_title: "VGGT [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/facebookresearch/vggt"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# VGGT and Meta's feed-forward line: one commercial path, with a use policy

## Summary

**VGGT (Visual Geometry Grounded Transformer, 2025) is Meta's feed-forward reconstruction model**: from one to hundreds of images it predicts cameras, depth and 3D points in one pass. **VGGT-Omega** is its successor, **Fast3R** a many-view model, and **4DGT** a 4D (moving-scene) Gaussian model trained on video. Read for: which of them may ship, and on what conditions.

## Key claims (with quotes)

**1. VGGT's code was relicensed; the original weights were not.** README, 29 July 2025: *"We've updated the license for VGGT to permit"* commercial use *"(excluding military applications)"*, *"All code in this repository is now under a commercial-use-friendly license. However, only the newly released checkpoint"* VGGT-1B-Commercial *"is licensed for commercial usage — the original checkpoint remains non-commercial."* *"Access to the checkpoint requires completing an application form"*. The original `facebook/VGGT-1B` card is tagged `cc-by-nc-4.0`.

**2. The license is a grant from Meta with a use policy attached and a unilateral right to change it.** The grant: *"a non-exclusive, worldwide, non-transferable and royalty-free limited license under Meta’s intellectual property or other rights owned by Meta embodied in the Research Materials"*. Use must *"adhere to the Acceptable Use Policy, which is hereby incorporated by reference into this Agreement."* Among its prohibited uses: *"Military, warfare, nuclear industries or applications, espionage"* and *"Operation of critical infrastructure, transportation technologies, or heavy machinery"*. On amendment: *"Meta may modify this Agreement from time to time"* and *"Your continued use of the Research Materials after any modification to this Agreement constitutes your agreement to such modification."* A litigation clause terminates the license for anyone who sues Meta alleging the materials infringe their rights.

**3. VGGT-Omega and Fast3R are non-commercial.** Both carry the FAIR Noncommercial Research License, which defines *"“Noncommercial Research Uses” means noncommercial research use cases related to research, development, education, processing, or analysis and in each case, is not primarily intended for commercial advantage or monetary compensation to you or others."* Fast3R's README: *"The code and models are licensed under the [FAIR NC Research License](LICENSE)."*

**4. 4DGT is non-commercial.** Its LICENSE is *"Attribution-NonCommercial 4.0 International"*.

## Relevance to indelible

**VGGT-1B-Commercial is a candidate, with three conditions a reader must weigh, none of them settled here.** (1) **Its use policy bars operating critical infrastructure and transportation technologies.** Whether reconstructing a bridge, a utility corridor or a burn scar for a record is "operation" of critical infrastructure is a question of reading the policy against a use, and **it is counsel's**; it sits squarely in `indelible.Infrastructure`'s field. (2) **Meta may change the terms, and continued use accepts the change**, which is a supply risk a permissive license does not carry. (3) **The commercial checkpoint's own card is gated and unread.** **The successor (VGGT-Omega) and Meta's 4D model (4DGT) are not available for commercial use at all.**

## Open questions

- The VGGT-1B-Commercial card and any terms shown at its application form: unread (gated). **An unblocker is an approved Hugging Face account; this is the Steward's call, since applying discloses the applicant.**
- How Meta reads "operation of critical infrastructure": not stated in the policy.
- Patents: not searched. **For counsel.**

## Child links to follow

- `mapanything-uniception-license-2026`: Meta's other feed-forward release, Apache-licensed.

```refs
- key: meta-vggt-1b-commercial-card
  authors: "Meta Platforms"
  title: "VGGT-1B-Commercial [Model card]"
  year: 2025
  url: https://huggingface.co/facebook/VGGT-1B-Commercial
  type: webpage
- key: meta-vggt-omega
  authors: "Meta Platforms"
  title: "VGGT-Omega [Computer software]"
  year: 2026
  url: https://github.com/facebookresearch/vggt-omega
  type: webpage
- key: meta-fast3r
  authors: "Meta Platforms"
  title: "Fast3R [Computer software]"
  year: 2025
  url: https://github.com/facebookresearch/fast3r
  type: webpage
- key: meta-4dgt
  authors: "Meta Platforms"
  title: "4DGT [Computer software]"
  year: 2025
  url: https://github.com/facebookresearch/4DGT
  type: webpage
```
