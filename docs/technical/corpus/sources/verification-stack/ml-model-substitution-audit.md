---
node: ml-model-substitution-audit
cluster: verification-stack
themes: [model-supply-chain, verifiable-inference]
status: analyzed
title: "Auditing Model Substitution in LLM APIs (Are You Getting What You Pay For?)"
author: Cai, Shi, Zhao, Song (UC Berkeley)
url: https://arxiv.org/abs/2504.04715
source_type: paper
date_published: 2025-04
date_captured: 2026-07-22
epistemic_status: peer-reviewed/preprint with code; the negative result (software-only methods fail) is a strong, specific finding.
relevance: the "enacted" half of the FATE bridge (L4), verifying the SERVED model is the CLAIMED model; and a clean independent argument that lands on TEEs (indelible's own primitive) as the fix.
parents: [openssf-model-signing-sigstore]
children: [nvidia-confidential-computing]
cite_authors: Cai, W., Shi, T., Zhao, X., & Song, D.
cite_year: 2025
cite_date: 2025, April
cite_title: Are you getting what you pay for? Auditing model substitution in LLM APIs
cite_identifier: arXiv:2504.04715
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Auditing Model Substitution in LLM APIs

## Summary

This UC Berkeley paper formalizes **model substitution**, providers covertly serving cheaper/quantized/smaller models than advertised, and tests detection methods. The key finding is negative: software-only methods are unreliable (statistical output tests are query-intensive and miss subtle swaps; log-prob methods are defeated by inference nondeterminism). It argues the verification gap is best closed with TEEs, which give "provable cryptographic guarantees of model integrity with only modest performance overhead."

## Key claims (with quotes)

- Problem: users "pay for specific LLM models but providers may covertly substitute cheaper alternatives (e.g., quantized versions, smaller models)."
- Negative result: "software-only methods are fundamentally unreliable: statistical tests on text outputs are query-intensive and fail against subtle substitutions, while methods using log probabilities are defeated by inherent inference nondeterminism in production environments."
- Positive: "the verification gap can be more effectively closed with hardware-level security and proposes the use of Trusted Execution Environments (TEEs)"; TEEs give "provable cryptographic guarantees of model integrity with only modest performance overhead." (Code: sunblaze-ucb/llm-api-audit.)

## Relevance to indelible

This is the **empirical spine of the FATE "stated-vs-enacted" move applied to models**, and it lands, independently, exactly where indelible lives. The paper's arc is the verdict-ladder in miniature: behavioral/statistical tests (reach) provably fail against a determined substituter, so the authors drop to a hardware anchor (TEE attestation), the same Layer-1 primitive indelible builds on.

Two gifts for indelible: (1) a citable, rigorous demonstration that reach-tier verification is insufficient and the anchor is necessary, the core thesis, proven by others in a high-stakes commercial setting; (2) it relies on the determinism problem ([[thinking-machines-determinism]]) as the reason log-prob methods fail, tying the whole L3–L4 story together. One of the strongest external corroborations of indelible's design logic in the corpus.

## Open questions

- Does the paper's TEE proposal actually bind the attestation to the *specific served weights* (the substitution-proof property), or just to an unmodified environment?
- Is "is the served model the signed (OMS) model?" checkable by combining this audit with OMS provenance, closing the full FATE loop?

## Child links to follow (paused)

- NVIDIA CC / TEEs, the fix it lands on → [[nvidia-confidential-computing]]
