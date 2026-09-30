---
node: redwood-ai-futurism-readinglist
cluster: ai-futures
themes: [ai-control, attested-computation, coordination-theory]
status: analyzed
title: "Redwood Research, AI Futurism Reading List (curation hub)"
author: Redwood Research (Astra fellowship reading group)
url: https://blog.redwoodresearch.org/p/ai-futurism-reading-list
source_type: reading-list
date_published: 2025/2026
date_captured: 2026-07-11
epistemic_status: curated index of ~200 primary sources across the AI-safety field; a map, not an argument. Captured as a hub; individual items followed selectively.
relevance: AI Control is the subfield closest to indelible's "verify an untrusted system's actions"; restates anchorless-verification; Schelling/coordination cluster grounds the "verifiable trust as coordination tech" thesis
parents: [ai-2027-scenario, ai-2027-security-forecast, redwood-ai-control]
children: [redwood-control-cluster, catching-ais-red-handed, behavioral-red-teaming-limits, forethought-design-sketches, schelling-coordination, shlegeris-rogue-deployments]
cite_authors: Redwood Research
cite_status: agent-verified
cite_title: AI futurism reading list
cite_publisher: Redwood Research
cite_type: webpage
cite_provenance: external
---

# Redwood Research, AI Futurism Reading List

## Summary

A four-week curated reading course (plus extensive extended readings) from Redwood Research, the leading **AI Control** org (Buck Shlegeris, Ryan Greenblatt). Structure: Week 1 timelines/takeoff, Week 2 misalignment threat modeling, Week 3 **Control**, Week 4 governance/strategy; extended sections on trading-with-AIs, power-concentration/coups, moral patienthood, biorisk, model specs, and better-futures. It is effectively a field map of the AI-safety primary-source ecosystem, and it interconnects every org we have visited (AI Futures, Forethought, Anthropic, Epoch, RAND, MIRI, GovAI).

## Key claims (with quotes)

- **AI Control thesis:** ensure "powerful AIs are controlled" even if misaligned, a safety layer that holds "despite" alignment failure, not instead of it. Control assumes the model may be adversarial and asks whether we can still catch it or prevent harm.
- The anchorless-verification point, restated as a Redwood thesis: "Behavioral red-teaming is unlikely to produce clear, strong evidence that models aren't scheming."
- "Current AIs seem pretty misaligned to me" (Redwood); "Catching AIs Red-Handed" (a control-detection program).
- Control measures include the trust-minimization problem directly: "How to prevent collusion when using untrusted models to monitor each other."
- Extended "Trading with AIs" cluster reaches for **Schelling** ("Strategy of Conflict," "Arms and Influence"), i.e. credible-commitment and coordination-under-conflict theory.

## Relevance to indelible

**AI Control is the subfield where indelible's primitive is most at home.** Control's whole premise, verify or constrain the actions of a system you cannot trust, is indelible's premise (verify a record without trusting its source) aimed at AI behavior instead of media. And control's current tools are heavily **reach-tier**: untrusted AIs monitoring other untrusted AIs, behavioral red-teaming, resampling. Redwood itself concedes behavioral evidence "is unlikely to produce clear, strong evidence that models aren't scheming." That is the anchorless problem again. **indelible's contribution to control is the anchor: cryptographic, tamper-evident attestation of what an AI actually did (attested computation, unforgeable action logs) is a control measure that does not depend on another possibly-colluding AI monitor.** "Catching AIs red-handed" is far stronger if the hand is caught by an unforgeable log than by a fallible watcher. This is the AI-Control-flavored version of the model-to-ledger bridge from the Security Forecast, and it is a concrete, contribution-shaped idea.

**The Schelling cluster grounds the civilizational thesis.** The field independently reaches for Schelling's coordination-and-credible-commitment theory to reason about cooperating with agents you cannot fully trust. That is the exact intellectual root of the "verifiable trust as coordination technology" argument in `guidingResearchQuestions.md`: cooperation is rate-limited by the cost of verifying claims and credibly committing. indelible and the AI-safety coordination literature share a theoretical spine (Schelling), one applied to media/records, one to AI agents and states.

**Positioning signal for J.** Control (Redwood, Constellation's Astra fellowship) is a concrete, values-aligned entry point adjacent to the AI Security fellowship framing, and "unforgeable action logs / attested computation as a control measure" is a plausible contribution vector that plays to indelible's actual strengths.

## Open questions

- Is anyone in the control field already building cryptographic/attested action logs (vs AI-monitor-based control)? If not, that gap is indelible's opening; if so, who, and how does indelible's hardware-root work relate?
- The "collusion between untrusted monitors" problem seems structurally solved by an unforgeable anchor. Is that naive, or a real contribution? (Crux to test.)

## Child links to follow (selective, highest-value)

- Redwood control cluster: "An overview of control measures," "Catching AIs Red-Handed," "How to prevent collusion when using untrusted models to monitor each other" → [[redwood-control-cluster]] [[catching-ais-red-handed]]
- "Behavioral red-teaming is unlikely to produce clear evidence..." → [[behavioral-red-teaming-limits]]
- Buck Shlegeris, "AI Catastrophes and Rogue Deployments" (also cited in the Security Forecast) → [[shlegeris-rogue-deployments]]
- Forethought "Design Sketches" (Provenance Tracing, Confidential Monitoring & Verification) → [[forethought-design-sketches]]
- Schelling, "Strategy of Conflict" / "Arms and Influence" (coordination theory) → [[schelling-coordination]]
