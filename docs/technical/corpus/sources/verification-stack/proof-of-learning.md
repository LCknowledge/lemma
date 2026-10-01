---
node: proof-of-learning
cluster: verification-stack
themes: [model-supply-chain, verifiable-inference]
status: analyzed
title: "Proof-of-Learning, verifying training compute (and its attacks)"
author: Jia et al. (2021) and follow-ups
url: https://arxiv.org/pdf/2108.09454
source_type: paper
date_published: "2021 (original); attacks 2021–2025"
date_captured: 2026-07-22
epistemic_status: peer-reviewed original + multiple published spoofing attacks; the primitive is real but its security is contested.
relevance: the training-time provenance anchor (L4), prove a model was actually trained as claimed; contested, and a cautionary tale about anchors that turn out forgeable.
parents: [zkml-ezkl-risczero]
children: [zkml-ezkl-risczero]
cite_authors: Jia, H., Yaghini, M., Choquette-Choo, C. A., Dullerud, N., Thudi, A., Chandrasekaran, V., & Papernot, N.
cite_year: 2021
cite_title: "Proof-of-learning: Definitions and practice"
cite_identifier: arXiv:2108.09454
cite_type: preprint
cite_status: agent-verified
cite_provenance: composite
---

# Proof-of-Learning, verifying training compute (and its attacks)

## Summary

Proof-of-Learning (PoL; Jia et al., 2021) verifies that a party actually expended the compute to train a model, by exploiting the "secret information" SGD accumulates through its stochasticity to construct a checkable proof of the training trajectory. Uses: ownership disputes, defense against corrupted distributed training. But follow-up work has repeatedly demonstrated **spoofing attacks**, cheap false proofs, leaving PoL's security contested.

## Key claims (with quotes)

- Jia et al. showed SGD "accumulates secret information due to its stochasticity," usable to construct "a proof-of-learning which demonstrates that a party has expended the compute required to obtain a set of model parameters correctly."
- Contested: "proof-of-learning's vulnerability to adversarial attacks, that is, false proofs that are cheap for an adversarial prover to generate." "Spoofing attacks involve adversaries attempting to mimic a model's computational trajectory."
- Mitigations proposed (e.g., feature-based watermarking) but no settled secure PoL as of 2026.

## Relevance to indelible

PoL is the training-time analog of indelible's provenance claim, and its history is a **direct lesson for indelible's honesty floor**. PoL *looked* like an anchor (a proof of how a model came to be) and turned out, under adversarial pressure, to be forgeable, a would-be anchor that was actually a reach. That is precisely the failure mode the verdict-ladder is built to avoid: never let a signal carry an anchor-grade verdict until it survives adversarial spoofing.

So PoL is best held as a **cautionary node**, the mechanism indelible would want (provenance of training) exists in aspiration but is not yet trustworthy, and any indelible claim touching training-provenance must inherit that caveat rather than assume the primitive is solid. It also frames the composability question with zkML: proof-of-training vs. proof-of-inference as two provenance anchors, one contested, one expensive.

## Open questions

- Is there any 2026 PoL variant that survives the known spoofing attacks? (Decides whether training-provenance is anchor-capable at all yet.)
- Does hardware attestation of the training *run* (vs. trajectory proofs) sidestep spoofing, and is that the honest path to training provenance?

## Child links to follow (paused)

- zkML, the proof-of-inference counterpart → [[zkml-ezkl-risczero]]
