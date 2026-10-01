---
node: jepa-lecun
cluster: ai-futures
themes: [paradigm-timeline, interpretability]
status: analyzed
title: "I-JEPA: Joint Embedding Predictive Architecture, LeCun group"
author: Assran et al. (Meta AI / LeCun group)
url: https://arxiv.org/abs/2301.08243
source_type: paper
date_published: 2023-01
date_captured: 2026-07-11
epistemic_status: peer-reviewed (ICCV 2023) architecture paper; empirical, narrow. Does NOT make the interpretability or philosophical claims LeCun makes in interviews.
relevance: the concrete instance of LeCun's "predict in representation space, not pixels" bet; disciplines the third-lever claim, abstract ≠ interpretable, the paper makes no legibility claim
parents: [lecun-world-models, ha-schmidhuber-world-models-2018]
children: []
cite_authors: Assran, M., Duval, Q., Misra, I., Bojanowski, P., Vincent, P., Rabbat, M., LeCun, Y., & Ballas, N.
cite_status: agent-verified
cite_year: 2023
cite_date: 2023, January
cite_title: Self-supervised learning from images with a joint-embedding predictive architecture
cite_identifier: arXiv:2301.08243
cite_type: preprint
cite_provenance: external
---

# I-JEPA (LeCun's Joint Embedding Predictive Architecture)

## Summary

A non-generative self-supervised method: "from a single context block, predict the representations of various target blocks in the same image", i.e. predict *what things mean* in abstract representation space rather than reconstructing pixels. The empirical instantiation of LeCun's argument that intelligence comes from predicting in latent space, not generating tokens/pixels.

## Key claims (with quotes)

- Core: "a non-generative approach for self-supervised learning from images"; predicts semantic target representations from context, pushed toward "semantic rather than low-level visual features."
- Strong downstream performance "from linear classification to object counting and depth prediction."
- **The honest gap:** "The paper does not directly address interpretability or legibility of learned representations." It also "does not articulate LeCun's meta-argument about reasoning or understanding versus LLMs", that lives in his talks/interviews ([[lecun-world-models]]), not this paper.

## Relevance to indelible

**This node's value is disciplinary: it keeps the third lever honest.** LeCun argues (in interviews) that world-model / JEPA architectures yield the understanding LLMs lack, and one hopes that abstract, semantic representations are also more *legible*. But the actual paper makes no such claim: predicting in "representation space" produces *abstract* features, and abstract is not the same as *interpretable*. A semantic embedding can be exactly as opaque to inspection as a pixel-generative one. So the strong version of the third lever, "world models solve the anchorless-alignment problem by being legible", is **not supported by the primary source**; it is a proponent's hope.

Combined with [[ha-schmidhuber-world-models-2018]], the calibrated corpus position is: world models offer *modularity* (Ha-Schmidhuber) and *abstraction* (JEPA) as structural reasons to hope for legibility, but neither paper demonstrates the interpretability payoff. **indelible's takeaway is unchanged and reinforced: architecture can lower the cost of an anchor, but you still need the verdict-ladder discipline to verify faithfulness; no architecture is self-certifying.** Betting on the invariant (verification is needed) rather than on a paradigm (world models will be legible) remains the honest position.

## Open questions

- Has anyone empirically shown JEPA-style latent representations are *more interpretable/faithful* than LLM internals, or is it assumed? (The decisive test for the third lever.)
- LeCun's position paper ("A Path Towards Autonomous Machine Intelligence") is the meta-argument; worth capturing separately if the paradigm question becomes load-bearing.

## Child links to follow

- LeCun, "A Path Towards Autonomous Machine Intelligence" (the position paper / meta-argument), queued if needed.
