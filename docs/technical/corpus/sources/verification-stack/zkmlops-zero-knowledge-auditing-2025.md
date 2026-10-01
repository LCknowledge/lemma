---
node: zkmlops-zero-knowledge-auditing-2025
cluster: verification-stack
themes: [verifiable-inference, attested-computation, interpretability, regulatory, applied-stack]
status: analyzed
title: "ZKMLOps: zero-knowledge software auditing for AI-enabled systems, and its comparison of what each verification approach asks you to trust"
author: "Filippo Scaramuzza, Renato Cordeiro Ferreira, Giovanni Quattrocchi, Damian Andrew Tamburri, Willem-Jan van den Heuvel"
url: https://arxiv.org/abs/2510.26576
source_type: paper
date_published: 2025-10-30
date_captured: 2026-09-11
epistemic_status: "**primary preprint, arXiv v2, PDF downloaded and extracted locally with `pdftotext -layout`.** **Read directly: abstract, introduction and its regulatory framing, the related-work positioning, the backend-abstraction design, and the comparison table of verifiable-inference approaches with their trust assumptions.** **Not read line by line: the full evaluation tables and the threats-to-validity section.** ⚠ **Not peer reviewed.** **Checked programmatically for sensor, camera, image, provenance and capture content: the only hits are ResNet-50 on ImageNet as a benchmark model and an unrelated use of 'checklist'. There is nothing about image sensors or capture provenance in it.**"
relevance: "supplied by the C.I.C. inside the sensor-roots link batch, and it is not a sensor paper. Its real value is to `verification-stack`: it tabulates the major verifiable-computation approaches against what each one requires the verifier to trust, and it independently classifies TEE-based verification as resting on a hardware trust assumption."
parents: [zkml-ezkl-risczero, verillm]
children: [arc-verifiable-auditing, eu-ai-act-art50]
cite_authors: Scaramuzza, F., Cordeiro Ferreira, R., Quattrocchi, G., Tamburri, D. A., & van den Heuvel, W.-J.
cite_year: 2025
cite_date: 2025, October 30
cite_title: "Show me you comply... without showing me anything: Zero-knowledge software auditing for AI-enabled systems"
cite_identifier: arXiv:2510.26576
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# ZKMLOps

> **Cluster note.** Filed in `verification-stack` rather than `sensor-roots`, where the walk that found it was running. **The sensor-roots batch is what surfaced it; that is not the same as it being a sensor-roots artifact**, and the same reasoning filed [[rfc-3161-timestamp-protocol]] here. It is applied verifiable computation and belongs beside the zkML nodes.

## Summary

A framework putting zero-knowledge proofs into machine-learning operations, so an AI system can be audited for regulatory compliance **without exposing the model or the data**. The motivating pressure is explicit: the **EU AI Act** and Canada's Directive require verifiable accountability, while the assets being audited are confidential.

**Its value to us is not the framework. It is the table.**

## Key claims (with quotes)

### The conflict it names

> "A conflict arises: **high auditability and verifiability are required by law, but such transparency conflicts with the need to protect the assets being audited** (e.g., confidential data and proprietary models)."

A ZKP is defined in the usual way: *"a ZKP allows a prover to convince a verifier that a statement is true without revealing any information about the statement itself."*

### ⭐ The comparison that matters: every approach classified by what it asks you to trust

The paper tabulates verifiable-inference approaches against their trust assumption. Reproducing the structure:

| Approach | What the verifier must trust |
|---|---|
| **TEE / SGX** (Slalom, Occlumency, SGX-2) | **"trust HW + microcode"** |
| **MPC** (2PC, Piranha 3PC, DELPHI) | **"non-collusion"** among parties, semi-honest |
| **ZK auditing** (Arc) | **"crypto-only commitments"** |
| **Sampling plus SMPC** (Priveri) | SMPC plus sentinels |

**Evaluation covers two architecturally distinct backends**, ezkl/Halo2 and snarkjs/Groth16, on tabular models and larger ones, with the claim that orchestration overhead is *"bounded and stable"* and becomes *"negligible as circuit complexity"* grows.

## Relevance to indelible

**1. ⭐ It independently classifies TEE-based verification as a hardware trust assumption, which corroborates escalation 20 from an adjacent field.** The verifiable-inference literature puts **"trust HW + microcode"** in the assumptions column for every TEE approach, alongside **"crypto-only commitments"** for the zero-knowledge one. **Nobody in that table is arguing about C2PA or capture provenance; they are ranking computation-verification techniques, and they reach the same ordering we did.** That is useful precisely because it is disinterested.

**2. It is a reminder that our anchor tier sits in the cheapest row of that table.** A hash equality check against a public ledger requires no trusted hardware, no non-collusion assumption, and no proving system. **It also proves far less than any row in the table.** **The honest framing is that our claim is narrow and its trust assumption is correspondingly small**, which is the trade we already make explicitly.

**3. The regulatory framing is a caution, not an opportunity.** The EU AI Act compels **disclosure of AI-generated output**. Claim law already records that three jurisdictions compel marking AI output and **none obliges anyone to prove a photograph authentic**. **This paper is about auditing models, not authenticating captures, and no artifact may cite it as regulatory tailwind for us.**

**4. ⚠ And it is not a sensor paper.** Recorded plainly because it arrived in a sensor-roots batch. **Checked programmatically rather than by impression.**

## Open questions

1. **Is there any published work applying zero-knowledge proofs to the capture path rather than the inference path?** A ZK proof that a hash was computed over bytes produced by a specific process would be adjacent to our problem. **Unknown and worth one search.**
2. **What are the actual proving costs at image scale?** The evaluation uses tabular models and ResNet-50. **Per-capture proving on a phone is a different budget entirely**, and signature and proof sizes matter for anything anchored per capture.
3. Does Arc, the crypto-only auditing construction cited here, have anything reusable for us?

## Child links to follow

- **Lycklama et al., Arc**, the crypto-only verifiable auditing system this paper positions against.
- **ZKAudit**, a Halo2-based construction it says could plug into the framework.
