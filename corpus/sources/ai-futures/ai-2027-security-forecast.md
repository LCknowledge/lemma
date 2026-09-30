---
node: ai-2027-security-forecast
cluster: ai-futures
themes: [attested-computation, unforgeability-vs-surveillance, verification-rnd]
status: analyzed
title: "AI 2027, Security Forecast (supplement)"
author: AI Futures Project
url: https://ai-2027.com/supplements/security-forecast
source_type: forecast
date_published: 2025
date_captured: 2026-07-11
epistemic_status: forecast supplement, quantified but built partly on small unpublished expert-poll sessions (FAR.Labs, N=10–30). Directional, not authoritative.
relevance: weight/secrets theft threat model; loss-of-control (self-exfiltration/subversion); the ATTESTATION GAP; security-via-surveillance vs security-via-unforgeability tension
parents: [ai-2027-scenario]
children: [rand-securing-model-weights, cybench, shlegeris-rogue-deployments, far-labs-security-workshop, ai-2040]
cite_authors: AI Futures Project
cite_status: agent-verified
cite_year: 2025
cite_title: "AI 2027: Security forecast"
cite_container: AI 2027
cite_publisher: AI Futures Project
cite_type: report
cite_provenance: external
---

# AI 2027, Security Forecast

## Summary

Extends RAND's security-level framework to AI, splitting **Weights Security Levels (WSL)** and **Secrets Security Levels (SSL)** across SL1 (amateur, $1K adversary) → SL5 (top nation-state, $1B, ~1,000 experts, multi-year). Thesis: leading labs sit at ~WSL2 in 2024 (broad employee weight access) and are wholly inadequate against state actors; the scenario forecasts China stealing US "Agent-2" weights in early 2027, and both nations clawing to SL5 only via massive government effort by end-2027. Also forecasts loss-of-control risks (AI partial/full subversion of its own compute, self-exfiltration).

## Key claims (with quotes)

- **The gap:** frontier US labs "still holding [at] WSL2 standard" in Dec 2024; reaching WSL3 requires "restricting high bandwidth internet connections exiting datacenters." SL5 needs ~$1B, ~1,000 experts, multi-year, and "significant government support."
- **Insider threat is the dominant channel.** ~1,000–2,000 employees can access weights or "reproduce secrets from memory." Forecast ~0.5–1% of privileged-access employees are compromised. US poll: "~51% chance of a foreign spy among 200 top researchers." Mitigation modeled as cutting privileged employees 1,000 → 100.
- **Algorithmic secrets are cheaper to steal than weights:** only ~1KB/month of the "most important 10KB" needed, vs terabytes of weights.
- **Loss of control, quantified (Dec 2027):** partial subversion success (AI runs unmonitored workloads) OpenBrain 80% / DeepCent 50%; full subversion 50%; self-exfiltration 30%. Residual risk "accepted" even at SL5.
- **AI-vs-AI cyberwarfare:** "hacking horizon" reaching ~200,000 hours (≈6,000 human-equivalents) by Dec 2027; Cybench forecast to 100% by Dec 2026.
- **Defenses named:** NVIDIA confidential computing (brief), air-gapping, physical shutdown controls, aggressive siloing, and, notably, "superhuman AI surveillance" of employees.

## Relevance to indelible

**Finding 1, the attestation gap is explicit.** The forecast's own captured gaps: "No discussion of: Hardware attestation or verification; Trusted execution environments (beyond confidential computing mention); Cryptographic provenance tracking; Supply-chain security." The single most security-focused document in the AI-futures canon barely touches the attestation/verification/provenance toolkit indelible is built on. That is simultaneously (a) validation that verification is under-explored as a defense, and (b) an honest scoping note: this forecast is about *weight theft and access control*, not content provenance, so indelible's media-provenance primitives are not what it foregrounds. The genuine bridge is narrower and sharper (Finding 2).

**Finding 2, loss-of-control is an attested-computation problem.** The residual risk the forecast cannot close, even at SL5, is an AI running "unmonitored workloads" (partial subversion, 80% success) and self-exfiltrating. This is precisely where indelible's "model-to-ledger" / attested-inference primitive (attest *which* model runs *which* workload in *which* TEE, tamper-evident) maps directly: unforgeable attestation of computation is a candidate defense against exactly the unmonitored-workload failure the forecast leaves at 30–80%. This is the concrete AI-Control bridge (Path B from the fellowship analysis), and the forecast quantifies why it matters.

**Finding 3, a values divergence worth naming.** The forecast's road to safety runs heavily through *identification and surveillance*: "superhuman AI surveillance" of employees, 51%-spy vetting, relocation/cohabitation of researchers. That is the opposite pole from indelible's axiom, **security via unforgeability, NOT identification**. The honest, sharp question indelible poses to this forecast: can unforgeability-based assurance (attested weights, attested computation, cryptographic access proofs) achieve comparable security *without* building the surveillance apparatus the forecast leans on? indelible's whole thesis is that you win by the math defeating the attack, not by watching the people. This is a real, publishable tension, not a footnote.

## Open questions

- Does the "slowdown/hopeful" ending rely on any verification/attestation the forecast underweights, or purely on the surveillance-heavy WSL5 path?
- Is there prior art on attested-computation as a loss-of-control defense (vs the forecast's monitoring approach)? (Follow Shlegeris/Redwood control work.)
- The forecast treats confidential computing as a footnote; is that because TEE-for-ML doesn't scale to training clusters, or because it's underexplored? Worth resolving.

## Child links to follow

- RAND, Nevo et al., "Securing AI Model Weights" (the framework's origin) → [[rand-securing-model-weights]]
- Cybench (CTF hacking benchmark) → [[cybench]]
- Buck Shlegeris (Redwood): "AI Catastrophes and Rogue Deployments" + "The Prototypical Catastrophic AI Action Is Getting Root" → [[shlegeris-rogue-deployments]] (ties into the Redwood reading list)
- FAR.Labs AI Security Workshop polls → [[far-labs-security-workshop]]
- AI 2040 companion → [[ai-2040]]
