---
node: zkml-ezkl-risczero
cluster: verification-stack
themes: [verifiable-inference, applied-stack]
status: analyzed
title: "zkML, zero-knowledge proofs of inference (EZKL, Risc Zero, zkLLM)"
author: "EZKL / Risc Zero / academic (Sun et al., ZKML ECCS)"
url: https://dl.acm.org/doi/10.1145/3627703.3650088
source_type: paper
date_published: "2024–2026 (EZKL 1.0; zkLLM 2024; zk-OPML 2026)"
date_captured: 2026-07-22
epistemic_status: peer-reviewed papers + tool docs; the capability ceiling and the scaling wall are both well-established and consistently reported across independent sources.
relevance: the strongest, purest ANCHOR at Layer 3, the reference against which every cheaper verifiable-compute method is a pragmatic reach-ward compromise. Also indelible's honest near-term ceiling, not its near-term tool.
parents: [applied-verification-stack, ai-2040-verification-plan]
children: [zkvm-risczero-sp1, zkllm-zkopml, verillm, proof-of-learning]
cite_title: "zkML: Zero-knowledge proofs of inference"
cite_type: webpage
cite_status: agent-verified
cite_provenance: composite
---

# zkML, zero-knowledge proofs of inference

## Summary

zkML produces a cryptographic proof, checkable in milliseconds, that a specific model produced a specific output on a specific input, **with no need to trust the hardware, the operator, or to re-run the computation.** It is the strongest, purest anchor available at Layer 3. The catch is cost: proving scales super-linearly in model size, and at LLM scale it remains thousands of times slower than plain inference. Tooling: **EZKL** (ONNX → zk-SNARK circuits), **zkVM** approaches (Risc Zero, Succinct SP1, Cairo), and LLM-specific work (zkLLM, zk-OPML).

## Key claims (with quotes)

- **Approach:** "EZKL is a library and command-line tool for doing inference for deep learning models in a zk-snark that automatically converts models into ZKP-compatible circuits and generates proofs of correct model execution."
- **zkVM route:** "treat ML inference as a standard program executed within a ZKVM such as Succinct's SP1, RISC Zero, or Cairo VM."
- **Progress:** "EZKL reached a 1.0 release supporting ONNX models up to roughly 50 million parameters and can prove MNIST-sized image classification inference in under a second."
- **The scaling wall:** "for a model with N parameters, proving time scales super-linearly with a circuit expansion factor often of 10³ to 10⁴"; "zkLLM is reported to be 'thousands of times slower than plain inference,'" prohibitive for sub-second agents.
- **Hybrid escape:** zk-OPML, "integrating optimistic verification with zero-knowledge proofs … scales more effectively to larger models while avoiding excessive costs of end-to-end ZKML."

## Relevance to indelible

zkML is the **theoretical ceiling of the verdict-ladder at the compute layer**: the one Layer-3 technique that is an anchor in the strongest sense, trust rooted in mathematics, requiring no faith in the operator or hardware and no re-execution. That makes it the *reference standard* against which every cheaper method (TEE attestation, sampling consensus, optimistic verification) is revealed as a pragmatic **reach-ward compromise**, trading trust-strength for feasibility.

This matters to indelible two ways:

1. **It clarifies the honest hierarchy.** Whenever anyone claims "verifiable inference," the sharp question is: *zk-anchor, or something cheaper standing in for it?* Today, at frontier scale, the answer is almost always the latter, because zk is latency-prohibitive. That single distinction lets indelible read the whole Layer-3 field (Atoma, VeriLLM, TEE approaches) honestly, as reaches toward an anchor they cannot yet afford.
2. **It maps where the ceiling is descending.** EZKL at ~50M params and the optimistic-zk hybrids (zk-OPML) are the path by which a *true* cryptographic anchor might eventually reach model scales that matter. indelible should track zkML as the **north-star anchor** for compute while being candid that its own near-term verifiable-compute story rests on TEE attestation (Layer 1, [[nvidia-confidential-computing]]), not on zk.

The honest line: indelible does not get to claim zk-grade compute verification today. It gets to name zk as the ceiling, use TEE attestation as the deployable floor, and be explicit about the gap between them.

## Open questions

- Where is the crossover at which optimistic-zk hybrids become cheaper than TEE + consensus for a given assurance level? That boundary decides indelible's compute-layer architecture.
- Is proof-of-*inference* (zkML) or proof-of-*training* ([[proof-of-learning]]) the more relevant anchor for indelible's provenance claims, and are the two composable?
- Do zk proofs over *capture/transform* pipelines (not model inference) offer a nearer-term media-provenance win than zk over LLMs? (Small circuits, high value, possibly the tractable slice.)

## Child links to follow (paused, not yet captured)

- Risc Zero / SP1 zkVMs → [[zkvm-risczero-sp1]]
- zkLLM / zk-OPML, LLM-scale zk and the optimistic hybrid → [[zkllm-zkopml]]
- VeriLLM, cheaper-than-zk publicly-verifiable inference → [[verillm]]
- proof-of-learning, the training-time analog → [[proof-of-learning]]
