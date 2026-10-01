---
node: zkllm-zkopml
cluster: verification-stack
themes: [verifiable-inference, applied-stack]
status: analyzed
title: "zkLLM & zk-OPML, LLM-scale zero-knowledge and optimistic hybrids"
author: "Sun et al. (zkLLM); zk-OPML authors"
url: https://arxiv.org/pdf/2404.16109
source_type: paper
date_published: "2024 (zkLLM); 2026 (zk-OPML)"
date_captured: 2026-07-22
epistemic_status: peer-reviewed/preprint; results real but overheads still described as prohibitive for real-time use.
relevance: the frontier of pushing the zk anchor to LLM scale (L3), and the optimistic-zk hybrid that trades pure-anchor for feasibility.
parents: [zkml-ezkl-risczero]
children: [zkml-ezkl-risczero]
cite_authors: Sun, H., Li, J., & Zhang, H.
cite_year: 2024
cite_title: "zkLLM: Zero knowledge proofs for large language models"
cite_identifier: arXiv:2404.16109
cite_type: preprint
cite_status: agent-verified
cite_provenance: composite
---

# zkLLM & zk-OPML, LLM-scale zero-knowledge and optimistic hybrids

## Summary

zkLLM (Sun et al., 2024) extends zero-knowledge proofs toward LLM scale, ~10× larger models than prior systems with ~50× speedup, but remains "thousands of times slower than plain inference." zk-OPML (2026) sidesteps the wall with a hybrid: optimistic verification (assume-correct, challenge-if-disputed) backstopped by zk proofs, scaling to larger models while avoiding end-to-end zk cost.

## Key claims (with quotes)

- "zkLLM extends zero-knowledge verifiability to LLMs with 10x larger sizes compared to previous systems, achieving an approximate 50x speedup."
- "zkLLM is reported to be 'thousands of times slower than plain inference,'" prohibitive for sub-second agents.
- zk-OPML "proposes a hybrid framework integrating optimistic verification with zero-knowledge proofs, which … scales more effectively to larger models while avoiding excessive costs of end-to-end ZKML."

## Relevance to indelible

These map the descent of the Layer-3 ceiling and the pragmatic detour around it. zkLLM shows the pure anchor is still orders of magnitude too slow at LLM scale; zk-OPML shows the field's actual move, degrade gracefully from anchor to optimistic-reach-with-zk-backstop to regain feasibility.

That optimistic pattern (trust by default, prove only on challenge) is itself a **verdict-ladder structure worth studying**: the anchor exists but is invoked only under dispute. For indelible the lesson is architectural, a viable verifiable-compute design in 2026 is likely **tiered** (cheap reach in the common case, expensive anchor on challenge), not pure-anchor everywhere. That is a design principle indelible can borrow directly, including for media-provenance dispute resolution.

## Open questions

- Is the optimistic "challenge-and-prove" model applicable to media provenance disputes, not just inference?
- zk-OPML's dispute-resolution assumptions (who challenges, what stake), do they hold outside a crypto-incentive setting?

## Child links to follow (paused)

- zkML parent → [[zkml-ezkl-risczero]]
