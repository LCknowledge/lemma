---
node: pi3-license-2026
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance, model-supply-chain]
status: analyzed
title: "π³ (Pi3) and Pi3X: BSD-licensed code holding a Naver file 'Licensed under CC BY-NC-SA 4.0 (non-commercial use only)', and weights the repository calls 'Strictly Non-Commercial' while the Pi3 model card says BSD 'For academic use' and 'For commercial use, please contact the authors'"
author: "Wang, Y., Zhou, J., Zhu, H., and colleagues (yyfz on GitHub; yyfz233 on Hugging Face)"
url: https://github.com/yyfz/Pi3
source_type: org-site
date_published: 2026-05-18
date_captured: 2026-11-17
epistemic_status: "**Primary: the repository's license, README and source headers; the Hugging Face model cards.** Shallow clone on 17 November 2026: `yyfz/Pi3` at `9fa3ddb` (18 May 2026), LICENSE (a BSD license with three clauses) sha256 begins `defe7492a99eb55e`. The tree was text-searched for 'non-commercial', 'CC BY-NC' and 'Inria': one source file and the README. Hugging Face API and card bodies, same day: `yyfz233/Pi3` tagged `bsd-2-clause` (card sha256 `fc89087800dd5b48`); `yyfz233/Pi3X` tagged `cc-by-nc-4.0` (`be1788c7a24dc4ca`). **Every quotation was machine-checked.** ⚠ A license reading, not legal advice; patents not searched. ⚠ No third-party snapshot (Steward, 4 October 2026)."
relevance: "Proposal I, thread 1 (PC-61): **a leading feed-forward model whose weights cannot be used commercially on any reading found**, and whose own two statements of the weights' license disagree."
parents: [naver-dust3r-line-licenses-2026]
children: []
cite_authors: "Wang, Y., Zhou, J., Zhu, H., Chang, W., Zhou, Y., Li, Z., Chen, J., Pang, J., Shen, C., & He, T."
cite_year: 2026
cite_title: "Pi3 [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/yyfz/Pi3"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# π³: permissive code, restricted weights, and two statements that disagree

## Summary

**π³ (2025) is a feed-forward reconstruction model that does not fix a reference view**: it predicts cameras and point maps that do not depend on which image comes first. Pi3X is a later version. Read for: code and weights licenses.

## Key claims (with quotes)

**1. The repository states a split.** README: *"This project adopts a dual-licensing strategy"*: code under *"[BSD 3-Clause](LICENSE)"*, commercial use **Permitted**; model weights under CC BY-NC 4.0, **Strictly Non-Commercial**. *"Due to the nature of the training datasets, the model weights are restricted to non-commercial research and educational purposes only. Redistribution of the weights must maintain this restriction."*

**2. The Pi3 model card says something different.** Metadata *"license: bsd-2-clause"*; body: *"For academic use, this project is licensed under the 2-clause BSD License."* *"For commercial use, please contact the authors."* The Pi3X card agrees with the repository: *"**Model Weights**: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (Strictly Non-Commercial)"*.

**3. A Naver file sits in the BSD code.** `pi3/models/layers/pos_embed.py` opens *"Copyright (C) 2022-present Naver Corporation. All rights reserved."* *"Licensed under CC BY-NC-SA 4.0 (non-commercial use only)."*

## Relevance to indelible

**Neither statement permits commercial use of the weights without the authors' agreement**: one says non-commercial outright, the other confines the BSD grant to academic use and sends commercial users to the authors. **The code is BSD apart from one Naver file**, so π³'s architecture could in principle be retrained on permissively licensed data; whether that is worthwhile is a design question, not this node's. **A third instance in batch 3 of a model's two published licenses disagreeing** (with DA3-LARGE-1.1, and MapAnything's dependency), which argues for reading both the repository and the card every time.

## Open questions

- Commercial terms from the authors: not sought.
- The training datasets that restrict the weights: the paper, unread.
- Patents: not searched. **For counsel.**

```refs
- key: pi3-card
  authors: "Wang, Y., Zhou, J., Zhu, H., Chang, W., Zhou, Y., Li, Z., Chen, J., Pang, J., Shen, C., & He, T."
  title: "Pi3 [Model card]"
  year: 2025
  url: https://huggingface.co/yyfz233/Pi3
  type: webpage
- key: pi3x-card
  authors: "Wang, Y., Zhou, J., Zhu, H., Chang, W., Zhou, Y., Li, Z., Chen, J., Pang, J., Shen, C., & He, T."
  title: "Pi3X [Model card]"
  year: 2026
  url: https://huggingface.co/yyfz233/Pi3X
  type: webpage
```
