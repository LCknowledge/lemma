---
node: thinking-machines-determinism
cluster: ai-futures
themes: [verifiable-inference, applied-stack]
status: analyzed
title: "Thinking Machines, Defeating Nondeterminism in LLM Inference"
author: Horace He et al., Thinking Machines Lab
url: https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/
source_type: article
date_published: 2025-09
date_captured: 2026-07-22
epistemic_status: primary lab writeup + open-source code (batch_invariant_ops); the technical diagnosis (batch-invariance) is corroborated and reproducible.
relevance: the enabling substrate for ALL of Layer 3, you cannot cheaply verify or reproduce an inference that isn't reproducible; where indelible's anchor-vs-reach frame meets frontier ML-systems work.
parents: [atoma-deterministic, ai-2040-verification-plan]
children: [zkml-ezkl-risczero, atoma-deterministic]
cite_authors: He, H.
cite_status: agent-verified
cite_year: 2025
cite_date: 2025, September
cite_title: Defeating nondeterminism in LLM inference
cite_publisher: Thinking Machines Lab
cite_type: webpage
cite_provenance: external
---

# Thinking Machines, Defeating Nondeterminism in LLM Inference

## Summary

He et al. (Thinking Machines Lab, Sep 2025) show that LLM inference nondeterminism is not an inherent property of GPU concurrency but a fixable engineering artifact: the root cause is lack of **batch invariance** in core kernels (matmul, RMSNorm, attention), whose numerics change with batch size, which itself varies with server load. They ship batch-invariant kernel implementations and a vLLM demo producing bitwise-identical outputs under load.

## Key claims (with quotes)

- "The root cause is not generic GPU concurrency but the lack of batch invariance in core kernels, numerics change when batch size or sequence slicing changes, so two identical prompts can follow different numerical paths to logits and diverge during greedy decoding."
- "Despite determinism within individual kernels, LLM inference is system-level nondeterministic because output depends on batch size."
- Solution: "a library to swap in batch invariant implementations for RMSNorm, matmul, and attention, and a vLLM demo that makes responses identical under load" (open source: thinking-machines-lab/batch_invariant_ops, demoed on Qwen3-8B).

## Relevance to indelible

This is the hard dependency under the entire compute-verification layer, and the paper flagged as the genuine intellectual correlation to indelible's work. The logic is exact: **you cannot cheaply prove or reproduce an inference that isn't reproducible.** Every recomputation- or consensus-based verification (Atoma's sampling consensus, VeriLLM's rerun-1%, AI-2040's partial recomputation) silently assumes determinism; batch-invariance failure breaks that assumption in production.

So determinism is the **precondition for the anchor tier at Layer 3**, it is what turns "re-run it and compare" from a similarity heuristic (reach) into a bitwise anchor. For indelible this is where anchor-vs-reach meets frontier ML systems, and the honest correlation to name in AI-lab outreach: not "I can write these kernels," but "I understand determinism *as the verification substrate*." It also grounds the honesty line that today most "verifiable inference" rests on a determinism that is not yet guaranteed in the wild.

## Open questions

- Is batch-invariance adopted in any production server by 2026, or still a lab demo? (Decides whether recomputation-verification is real or aspirational today.)
- Performance cost of batch-invariant kernels, does determinism trade away enough throughput to matter?
- Does the same reproducibility discipline extend to capture/transform pipelines (indelible's own media path), not just LLM inference?

## Child links to follow (paused)

- zkML, the alternative that avoids recomputation entirely → [[zkml-ezkl-risczero]]
- Atoma, consumer of determinism for its consensus → [[atoma-deterministic]]
