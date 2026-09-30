---
node: ai-2040-verification-plan
cluster: ai-futures
themes: [verification-rnd, threat-models, attested-computation, hardware-tee]
status: analyzed
title: "AI 2040, Verification Plan (supplement)"
author: AI Futures Project
url: https://ai-2040.com/supplements/verification-plan
source_type: forecast
date_published: 2025/2026
date_captured: 2026-07-11
epistemic_status: technical policy proposal; authors state high confidence in "defense dominant" framing, lower confidence in implementation specifics.
relevance: THE most technically-adjacent node to indelible's primitives; the treaty-vs-creator threat-model distinction; the "young, tiny, tractable" field statement; a goldmine of technical child links
parents: [ai-2040-plan-a]
children: [rand-securing-model-weights, rand-offline-licensing, pearl-research-zkp, thinking-machines-determinism, miri-techgov-sidechannels, baker-2507-15916, scher-2506-15867, oxford-aigi-harack, iphone-secure-enclave, puf-wiki]
cite_authors: AI Futures Project
cite_status: agent-verified
cite_title: "AI 2040: Verification plan"
cite_container: AI 2040
cite_publisher: AI Futures Project
cite_type: report
cite_provenance: external
---

# AI 2040, Verification Plan

## Summary

How to verify an international AI agreement (training pauses, compute caps) *without trusting the adversary*. The core problem: "if a deal needed to happen tomorrow, we would not be ready to enforce it trustlessly in a low-cost way." The proposed architecture is **hardware- and network-centric, not TEE-centric**: passive optical network taps on datacenter frontends + partial recomputation (random sampling) to verify that declared datacenters do inference only, backed by physical security, supply-chain/chip tracking, and human inspection. Cryptographic approaches (ZKPs) get ~20% of R&D and are called "somewhat speculative."

## Key claims (with quotes)

- **The opportunity statement (load-bearing for J):** "the verification problem is inherently defense dominant, and AI verification is also an extremely young and so far tiny field, so it should be highly tractable to make significant progress in the next few years."
- Inference-only verification: "simple, passive network taps" using "completely passive and split optical signals to avoid active digital logic requiring trust"; organize workloads into "discrete and reproducible packets"; verify via "partial recomputation (random samples)."
- Hardware measures: "hardcoded weights" on chips, formal verification, tamper-detection enclosures, secure boot, "fixed set hardware designs" to prevent training use; PUFs and iPhone Secure Enclave cited as precedent.
- **Deliberately NOT standard TEE/remote attestation:** the doc "does not propose standard trusted execution environments (SGX, TDX, SNP) as load-bearing." It prefers "passive optical fiber as mutual verification (no active logic to trust)."
- ZKPs for AI workloads: efficiency barriers; "currently somewhat speculative" (cites Pearl Research).
- R&D split: ~80% inference-only (taps + recomputation), ~20% cryptographic/software/privacy-preserving.

## Relevance to indelible

**The crucial distinction this node forces: two "verifications" wear the same word.** indelible's verification is a *creator-authenticity* problem, help a **cooperating** producer prove their own record is genuine, where trusting the producer's device (hardware root of trust, TEE attestation) is *appropriate* because the producer *wants* to prove authenticity. AI 2040's verification is a *treaty-enforcement* problem, verify an **adversary who wants to cheat**, where you cannot trust the counterparty's hardware at all, which is exactly why they reject TEEs in favor of passive optical taps and recomputation. **This is not a contradiction; it is a threat-model boundary, and naming it sharpens indelible's scope.** indelible's primitives are strong precisely where the device owner's incentive aligns with proving truth, and weak (as they note) where the owner wants to hide. Do not overclaim indelible into the treaty setting; do claim the creator/consumer/enterprise settings where incentives align.

**Where the overlap is real:** hardcoded weights, secure boot, hardware-derived keys, PUFs, tamper-evident enclosures, and the ZKP-for-workloads frontier are all indelible-adjacent primitives. And the meta-point is a gift: a "defense-dominant, extremely young, tiny, highly tractable" field is the ideal place for a builder with hardware-root-of-trust and attestation fluency to contribute. This is the most concrete "where J could actually do funded work" signal in the tree, and it maps onto the AI Security fellowship framing.

## Open questions

- Is there a hybrid where indelible-style attestation handles the *cooperating* layers (consumer/enterprise/creator provenance) while tap-and-recompute handles the *adversarial treaty* layer? A layered verification stack across trust models.
- ZKP-for-inference (Pearl Research) is the cryptographic bridge between the two threat models; is it tractable enough to matter this decade?
- The determinism problem (Thinking Machines blog) gates recomputation-based verification; worth understanding as a hard dependency.

## Child links to follow (technical goldmine)

- RAND, "Securing AI Model Weights" (Nevo et al.) → [[rand-securing-model-weights]]
- RAND, offline licensing / hardcoded weights working paper → [[rand-offline-licensing]]
- Pearl Research (ZKPs for AI verification) → [[pearl-research-zkp]]
- Thinking Machines, "Defeating Nondeterminism in LLM Inference" → [[thinking-machines-determinism]]
- MIRI TechGov, "Suppressing Side-Channels in an Untrusted Data Center" → [[miri-techgov-sidechannels]]
- Baker et al. (arXiv 2507.15916); Scher et al. (arXiv 2506.15867); Harack et al. (Oxford AI Governance Institute) → [[baker-2507-15916]] [[scher-2506-15867]] [[oxford-aigi-harack]]
- iPhone Secure Enclave; PUFs (Wikipedia) → [[iphone-secure-enclave]] [[puf-wiki]]
