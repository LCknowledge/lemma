---
node: multi-agent-observation-integrity
cluster: agent-integrity
themes: [ai-control, threat-models, capture-provenance, anchor-vs-reach, epistemic-infrastructure]
status: analyzed
title: "Observation integrity in multi-agent systems, the five adjacent literatures"
author: multiple (Becker/Wahle/Ruas/Gipp; Zhang/Zheng/Yang; LLM-attribution literature; multimodal prompt-injection literature; W3C DID/VC and 2026 agent-identity initiatives; Vosoughi/Roy/Aral)
url: https://arxiv.org/abs/2605.19192
source_type: paper
date_published: 2018–2026
date_captured: 2026-08-09
epistemic_status: FOLDED multi-source node. Becker et al. and Zhang et al. read via full-text extraction; the attribution, injection and identity clusters captured via search summaries only and **not read in primary form**. Several author lists and two quantitative figures are marked unverified below. Treat the two named papers as solid and the three clusters as directional until read.
relevance: establishes the competitive and complementary landscape for indelible's agent-layer thesis, and supplies the Novelty answer for the Cooperative AI / Schmidt Sciences proposal. Root of a new cluster.
parents: [redwood-ai-control, c2pa-content-credentials]
children: [eca-evidence-certificates, llm-attribution-landscape]
cite_title: Observation integrity in multi-agent systems
cite_type: preprint
cite_status: unverified
cite_provenance: composite
---

# Observation integrity in multi-agent systems

## Summary

Discovered 9 Aug 2026 while drafting the Cooperative AI / Schmidt Sciences multi-agent safety proposal. Five literatures sit adjacent to the claim that **agent networks cannot bind the credibility of a claim to the evidence for it**. None occupies it. The pattern across all five is the finding: each establishes trust about something *other than whether the world was as reported*.

This node exists because the proposal's Novelty section initially asserted that nobody worked on this. That was wrong, and a reviewer would have caught it.

## The five literatures

### 1. Misinformation in multi-agent systems

**Becker, J., Wahle, J.P., Ruas, T., Gipp, B., *Misinformation Propagation in Benign Multi-Agent Systems* (arXiv:2606.16710).**

Llama-3.3-70B-Instruct and GLM-4.7-Flash; 3 to 5 agents over 5 turns; WinoGrande, Complex Web Questions, Ethics benchmarks; 10,278 LLM-generated misinformation texts across nine intent categories.

- Single-agent accuracy falls **12.9% to 26.75%** under relevant misinformation.
- Multi-agent debate **partially mitigates**, reducing the drop to 2.2% to 10.3%.
- Self-correction rises from **8% to 20.5%** once three or more agents are uninformed.
- Effects vary substantially between model families.
- **Quote-worthy:** the paper "does not explore mechanisms for agents to verify information sources, trace provenance of claims, or establish evidence chains."

Their limitations read like a work plan: two open-weight models only, 3 to 5 agents only, machine-generated rather than retrieved misinformation, no coverage of tool use, memory, or explicit verification mechanisms.

**The mitigation finding is the important nuance.** Debate corrects misinformation when uninformed agents form a majority. Observation laundering defeats that mechanism specifically, because every agent downstream of a single unverified observation inherits it, so no uninformed majority exists. That is a testable prediction and it is sharper than a naive "propagation always worsens things."

Adjacent cluster, all working on **detection and rectification after misinformation is already inside the network**: arXiv:2506.00509 (goal-aware rectification), arXiv:2601.14667 (INFA-Guard, infection-aware safeguarding), arXiv:2605.28104 (sentence-level rectification). Same prevention-versus-detection split as the media layer.

### 2. Evidence certificates for agent actions, the closest architecture

**Zhang, G., Zheng, H., Yang, H., *Hallucination as Exploit: Evidence-Carrying Multimodal Agents* (arXiv:2605.19192).** Shenzhen University; HKUST.

Formalises "hallucination-to-action conversion" and proposes **ECA**, separating model interpretation from action authority. Typed certificates from constrained verifiers (DOM, OCR, accessibility tree) must authorise tool execution. Their line: *"Model language may propose tool use, but certified predicates must authorize it."*

- Six certificate types: `ui_element`, `ocr_text`, `object_exists`, `spatial_relation`, `document_field`, `source_trust`.
- Each certificate carries **type, value, region, source, verifier identity, confidence, timestamp, trust label**.
- Zero unsafe executions across 200 end-to-end and 120 browser tasks; 1,700-attack red team; 7,488-trace oracle replay.

**The load-bearing limitation, in their own framing:** ECA addresses provenance *within the agent pipeline*, distinguishing trusted user intent from untrusted content. Its trusted roots are "user instruction, browser/OS-origin metadata, and explicit allowlists." It **does not establish whether screenshots or documents accurately represent their purported sources.**

**Relevance is double.** Their trust root is the browser, which is position 1 on the sensor-roots spectrum ([[puf-sensor-securing-physical-measurements]]). They certify what a verifier sees on a screen, not whether the screen shows a true record of the world. And their certificate schema is a working design for a checkable reference inside an agent pipeline, which means a capture-provenance certificate type is an *extension* of an evaluated architecture rather than an invention.

### 3. LLM attribution and citation grounding

A substantial field linking generated claims to source documents. Generation-time and post-hoc approaches; AttributionBench aggregates seven datasets; fine-grained citation to evidence spans rather than whole documents (arXiv:2408.04568). *Cited but Not Verified* (arXiv:2605.06635) evaluates attribution in deep research agents specifically.

**Reported:** citation hallucination rates of **11% to 57%** across commercially deployed models, with citations linking to inaccessible URLs, referencing irrelevant content, or misrepresenting source claims. `[UNVERIFIED, from a search summary. Find the primary source before quoting.]`

**The distinction that matters.** Attribution assumes the source is what it claims to be, and a document can be re-read to check. A capture cannot be re-taken, and its authenticity is the open question rather than the premise.

### 4. Multimodal prompt injection, the attack surface on this channel

Image-based injection via steganography, metadata manipulation, or visually embedded text (arXiv:2603.03637; Cloud Security Alliance research note, March 2026). Agentic systems that autonomously retrieve and process images from untrusted sources are named as an elevated risk profile.

**Reported:** hallucination rates up to **98%** while maintaining high visual fidelity of manipulated images. `[UNVERIFIED]`

**Independently arrives at our conclusion:** this literature states that next-generation defence "should integrate semantic reasoning, **provenance tracking**, and agent-based cooperation." An unrelated field naming provenance as its missing component is stronger evidence of need than any assertion of ours.

### 5. Agent identity standards

W3C DIDs and Verifiable Credentials as the base layer. 2026 activity is fast: **MCP-I** donated to the Decentralized Identity Foundation in March 2026 and renamed **KYA-OS**; **TRAIL** (`did:trail`) draft DID method for AI agents; Indicio's ProvenAI issuing credentials to agents. Four commercial implementation models: tokenized identities (Mastercard Agent Pay), attestation headers (Visa Trusted Agent Protocol), verifiable credentials with signed mandates (Google AP2), and DIDs. ZKPs appearing for selective disclosure and unlinkability. Survey: arXiv:2604.23280.

**All of it authenticates the agent. None authenticates the observation.**

### 6. The human-network baseline

**Vosoughi, S., Roy, D., Aral, S., *The spread of true and false news online*, Science 359(6380), 2018.** ~126,000 rumour cascades, ~3 million people, 2006–2017. False news diffused "farther, faster, deeper, and more broadly" than truth; the top 1% of false cascades reached 1,000 to 100,000 people while truth rarely exceeded 1,000.

**Adopt their measurement vocabulary:** cascade **depth, breadth, speed, scale**. Using the established four dimensions signals porting a measured effect rather than inventing a metric.

## Relevance to indelible

**1. The gap is real and now bounded by five named neighbours.** Each establishes trust about something other than whether the world was as reported: damage measured without provenance, links to assumed-authentic documents, what a verifier sees on screen, who is speaking, or how falsehood travels among humans. Nobody asks whether the observation entering the network is an authentic record of physical conditions.

**2. The prevention-versus-detection split reappears intact.** The rectification cluster (INFA-Guard and siblings) operates on misinformation already inside the network. This is the same structural argument as [[gartner-deepfake-cio-2025]] and the media layer, now at the agent layer. Third independent appearance of the pattern.

**3. ECA gives the agent-layer thesis a concrete architecture to extend**, and simultaneously demonstrates that a sophisticated, well-evaluated agent-integrity system can have a browser as its trust root without noticing that is a position-1 choice.

**4. It sharpens the AI-control framing recorded in `DECISIONS.md` (2 Aug).** Control means constraining what can happen. ECA is exactly that at the action point, gating execution behind certified predicates. The gap it leaves is what a certificate about the physical world would have to be grounded in.

## Honest limits

1. Only Becker et al. and Zhang et al. were read via full-text extraction. The attribution, injection and identity clusters are search-summary captures and are directional only.
2. Two headline figures are unverified: the 11–57% citation hallucination range and the 98% multimodal hallucination rate. **Do not quote either publicly until traced to a primary source.**
3. Four arXiv entries carry unverified author lists.
4. The agent-identity standards landscape is moving fast enough that any snapshot decays within months.

## Open questions

- Does ECA's certificate model actually accommodate a capture-provenance type, or does its constrained-verifier assumption preclude one? **Decides whether WP4 of the Cooperative AI proposal is an extension or an invention.** Requires reading the full paper.
- Has anyone measured propagation with *physical-world observations* rather than text? Becker et al. suggest not, but the search was not exhaustive.
- Do the attribution and agent-identity communities know about each other? If not, that gap is itself a fieldbuilding observation.

## Child links to follow

- ECA in full, including whether the certificate schema is extensible → [[eca-evidence-certificates]] (queued, **highest priority**)
- The LLM attribution landscape, read properly rather than summarised → [[llm-attribution-landscape]] (queued)
