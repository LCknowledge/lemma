---
node: verillm
cluster: verification-stack
themes: [verifiable-inference, applied-stack]
status: analyzed
title: "VeriLLM, publicly verifiable decentralized inference"
author: Wang, Qu, Xia, Zhao, Tong, Ai, Yang
url: https://arxiv.org/abs/2509.24257
source_type: paper
date_published: 2025-09-29
date_captured: 2026-07-22
epistemic_status: preprint (arXiv 2509.24257); protocol with claimed efficiency guarantees, not yet independently reproduced.
relevance: the cheaper-than-zk verifiable-inference path (L3), rerun-based verification at ~1% cost; the pragmatic reach-ward middle between TEE attestation and full zk anchor.
parents: [atoma-deterministic, zkml-ezkl-risczero]
children: [thinking-machines-determinism, zkml-ezkl-risczero]
cite_authors: Wang, Q., Qu, X., Xia, Y., Zhao, R., Tong, S., Ai, W., & Yang, Y.
cite_year: 2025
cite_date: 2025, September 29
cite_title: "VeriLLM: Publicly verifiable decentralized inference"
cite_identifier: arXiv:2509.24257
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# VeriLLM, publicly verifiable decentralized inference

## Summary

VeriLLM is a protocol for publicly verifiable decentralized LLM inference in a permissionless (untrusted-node) setting. Instead of expensive cryptographic proofs, it uses lightweight empirical re-running plus minimal on-chain checks, letting verifiers validate a result at ~1% of the inference cost by exploiting the prefill/decode structural split, and multiplexes inference and verification roles across the same GPU workers.

## Key claims (with quotes)

- Problem: "in a permissionless environment without trusted nodes, ensuring the correctness of model outputs remains a core challenge."
- Approach: "combines lightweight empirical rerunning with minimal on-chain checks to preclude free-riding, allowing verifiers to validate results at approximately 1% of the underlying inference cost by exploiting the structural separation between prefill and autoregressive decoding."
- "an isomorphic inference--verification architecture that multiplexes both inference and verification roles across the same GPU workers."

## Relevance to indelible

VeriLLM is the concrete midpoint of the Layer-3 spectrum indelible must be able to place honestly: cheaper than zkML (1% vs. thousands-of-times overhead), but its soundness rests on **re-running**, which inherits the determinism dependency ([[thinking-machines-determinism]]) and a threshold/incentive assumption rather than a cryptographic guarantee.

In verdict-ladder terms it is a **strong reach, not an anchor**: it makes cheating economically irrational, not mathematically impossible. That distinction is exactly what indelible's framework exists to make legible when a decentralized-inference project claims to be "verifiable." Useful as a reference point for where the assurance/cost tradeoff actually sits in 2026, and as a reminder that "verifiable" in the wild usually means "incentive-secure," not "cryptographically sound."

## Open questions

- Does the 1%-cost rerun assume batch-invariant determinism? If so, its guarantee is only as strong as that (unshipped) property.
- Incentive-security vs. cryptographic security: which adversary does VeriLLM defeat, and which does it not?

## Child links to follow (paused)

- Determinism, its hidden dependency → [[thinking-machines-determinism]]
- zkML, the anchor it approximates cheaply → [[zkml-ezkl-risczero]]
