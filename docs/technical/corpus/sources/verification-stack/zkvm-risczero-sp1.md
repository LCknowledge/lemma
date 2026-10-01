---
node: zkvm-risczero-sp1
cluster: verification-stack
themes: [verifiable-inference, applied-stack]
status: analyzed
title: "zkVMs, Risc Zero & Succinct SP1 (general-purpose ZK proving)"
author: Risc Zero / Succinct Labs
url: https://dl.acm.org/doi/10.1145/3627703.3650088
source_type: org-site
date_published: "2023–2026 (ongoing)"
date_captured: 2026-07-22
epistemic_status: established projects + academic use; the general-purpose zkVM approach is well-documented; LLM-scale cost remains prohibitive.
relevance: the general-purpose proving substrate under zkML, prove arbitrary program execution (incl. ML inference) in zero knowledge (L3); the anchor path, still cost-bound.
parents: [zkml-ezkl-risczero]
children: [zkml-ezkl-risczero]
cite_title: "zkVMs: Risc Zero and Succinct SP1"
cite_type: webpage
cite_status: agent-verified
cite_provenance: composite
---

# zkVMs, Risc Zero & Succinct SP1

## Summary

zkVMs (zero-knowledge virtual machines) like Risc Zero and Succinct's SP1 let you prove that an arbitrary program executed correctly, producing a succinct proof checkable in milliseconds without re-running. The zkML "zkVM route" treats ML inference as just another program run inside the zkVM. General and clean, but proving overhead scales with computation, keeping LLM-scale inference impractical.

## Key claims (with quotes)

- zkML "ZKVM-based approaches treat ML inference as a standard program executed within a ZKVM such as Succinct's SP1, RISC Zero, or Cairo VM."
- Trade: generality (any program) at the cost of prover overhead; small models/circuits are feasible, frontier LLMs are not (see the [[zkml-ezkl-risczero]] scaling wall).

## Relevance to indelible

zkVMs are the general-purpose anchor machinery: if you can express a computation as a program, a zkVM can (in principle) produce a cryptographic proof it ran correctly. For indelible the near-term relevance is **not** LLM inference (too expensive) but **small, high-value circuits**, e.g., proving a specific capture/transform or redaction pipeline ran as specified, exactly the kind of bounded computation where a zkVM proof is affordable today.

That reframes zk from "someday, for models" to "possibly now, for media-pipeline steps," which is the more tractable slice for indelible's own stack. Worth a concrete feasibility probe rather than a general dismissal of zk as too slow.

## Open questions

- Is a zk proof over indelible's capture/redaction transform affordable today on Risc Zero / SP1? (The tractable-slice question.)
- zkVM proof-generation cost curve 2024→2026, how fast is the ceiling descending?

## Child links to follow (paused)

- zkML parent, scaling limits, EZKL → [[zkml-ezkl-risczero]]
