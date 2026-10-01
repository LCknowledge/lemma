---
node: anthropic-interpretability
cluster: verification-stack
themes: [interpretability, applied-stack]
status: analyzed
title: "Anthropic interpretability, circuits, features, attribution graphs"
author: Anthropic (Transformer Circuits)
url: https://transformer-circuits.pub/2025/july-update/index.html
source_type: article
date_published: "2023–2026 (ongoing; circuit tracing Mar 2025)"
date_captured: 2026-07-22
epistemic_status: leading empirical interpretability program; real, published methods; faithfulness/coverage remain open and self-acknowledged.
relevance: the "candidate untrusted anchor" for cognition (L5), the empirical bet that a model's internals can be read; the mechanism whose faithfulness would decide whether interpretability can BE an anchor.
parents: [arc-mad-elk, redwood-ai-control]
children: [arc-mad-elk]
cite_authors: Anthropic
cite_title: Transformer circuits thread
cite_publisher: Anthropic
cite_type: webpage
cite_status: agent-verified
cite_provenance: composite
---

# Anthropic interpretability, circuits, features, attribution graphs

## Summary

Anthropic's interpretability program decomposes models into human-readable **features** (via sparse autoencoders / cross-layer transcoders) and traces how they combine into **circuits**. Its March 2025 circuit-tracing work builds an interpretable "replacement model" and constructs **attribution graphs**, per-prompt computational graphs whose nodes are active features and edges are their linear dependencies, moving from isolated features toward mechanism.

## Key claims (with quotes)

- Circuit tracing "replaces a model's MLPs with cross-layer transcoders (CLTs), a new type of sparse autoencoder," yielding a "replacement model" whose "building blocks are sparse, human-readable features rather than polysemantic neurons."
- "attribution graphs: computational graphs for individual prompts where nodes represent active features and edges represent the linear dependencies between them."
- Supporting infrastructure: sparse feature circuits (ICLR 2025), SAEBench (ICML 2025).

## Relevance to indelible

In the corpus's terms ([[ai-2027-ai-goals-forecast]]), interpretability is the **candidate untrusted anchor** for cognition, the one method that reads a model's internals rather than its behavior, and therefore the only current bid to escape anchorless alignment. Anthropic is its most advanced empirical instance.

The decisive property, for indelible's framework, is **faithfulness**: an attribution graph is only an anchor if it provably reflects the computation actually performed, not a plausible post-hoc story. Until faithfulness is established (Anthropic itself treats this as open), interpretability is a very strong reach presenting as an anchor, exactly the situation the verdict-ladder warns against. This node pairs with ARC's heuristic-arguments as the two routes to a cognition anchor: ARC's is formal-and-automatable-but-unbuilt; Anthropic's is empirical-and-shipping-but-not-yet-faithful-enough. Watching which (if either) crosses into anchor-grade is the highest-signal thing indelible can track at Layer 5. (It is also the technical home of the S-3 harness in the researcher-development plan.)

## Open questions

- What would count as proof that an attribution graph is faithful (an anchor) vs. merely predictive (a reach)?
- Does feature-level interpretability compose into whole-model guarantees, or only local explanations?

## Child links to follow (paused)

- ARC MAD/ELK, the formal-methods sibling route → [[arc-mad-elk]]
