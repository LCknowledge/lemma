---
node: pearl-research-pouw
cluster: ai-futures
themes: [verifiable-inference, decentralized-substrate]
status: analyzed
title: "Pearl Research, Proof of Useful Work (AI compute as blockchain consensus)"
author: Pearl Research Labs (paper by Rafael Pass)
url: https://pearlresearch.ai/
source_type: org-site
date_published: 2025/2026
date_captured: 2026-07-11
epistemic_status: early-stage startup; products "Soon"; whitepaper + a Rafael Pass paper. Crypto-economic, not peer-reviewed verification result.
relevance: referenced by AI-2040 as ZKP-adjacent but is actually Proof-of-Useful-Work (compute-as-consensus); tangential to indelible; the real ZK-proof-of-inference vein is covered by the verification-stack cluster
parents: [ai-2040-verification-plan]
children: []
cite_authors: Pearl Research Labs
cite_status: agent-verified
cite_title: "Pearl Research: Proof of useful work"
cite_publisher: Pearl Research Labs
cite_type: webpage
cite_provenance: external
---

# Pearl Research, Proof of Useful Work

## Summary

A startup making GPU matrix-multiplication serve double duty: run AI inference/training *and* secure a blockchain via "Proof of Useful Work" (PoUW), mining a token (PRL) as a byproduct. Core claim: "the same matrix multiplication that powers AI can, at the same moment, secure a monetary network." Products (inference platform, mining pool) listed as "Soon."

## Key claims (with quotes)

- "Redefining the unit economics of AI" by consolidating crypto's wasted energy into "economically productive AI computation."
- Not primarily zero-knowledge proofs (despite the AI-2040 reference), the mechanism is a **PoUW consensus** leveraging matmul's mathematical structure.
- Research-stage; whitepaper + a compute-pricing paper by Rafael Pass.

## Relevance to indelible

**Honest correction:** [[ai-2040-verification-plan]] cited Pearl in the ZKP/cryptographic-verification context, but Pearl is doing **crypto-economic consensus (PoUW)**, not zero-knowledge proof-of-inference. So it is tangential to indelible's thread: it is a way to make AI compute *pay for itself by securing a chain*, not a way to *prove a given model produced a given output unaltered*. The genuine "verifiable inference / proof-of-inference" vein indelible cares about is already covered in the other agent's `verification-stack` cluster ([[zkml-ezkl-risczero]], [[verillm]]), which is where that thread lives.

Kept as a node for completeness and to correct the map's misnamed placeholder (`pearl-research-zkp` → this). Low priority for indelible; note it and move on. If anything, PoUW is a reminder that "verifiable compute" and "useful-work consensus" are different problems that share a matmul substrate, do not conflate them.

## Open questions

- None load-bearing for indelible. (Cross-reference: the real proof-of-inference work is [[zkml-ezkl-risczero]] / [[verillm]] in the verification-stack cluster.)

## Child links to follow

- (De-prioritized. See verification-stack L3 verif-infer for the actual proof-of-inference vein.)
