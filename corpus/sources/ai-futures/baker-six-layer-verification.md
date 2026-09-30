---
node: baker-six-layer-verification
cluster: ai-futures
themes: [verification-rnd, hardware-tee, threat-models]
status: analyzed
title: "Verifying International Agreements on AI: Six Layers of Verification, Baker, Kulp, Marks, Brundage, Heim"
author: Mauricio Baker, Gabriel Kulp, Oliver Marks, Miles Brundage, Lennart Heim
url: https://arxiv.org/abs/2507.15916
source_type: paper
date_published: 2025
date_captured: 2026-07-11
epistemic_status: authoritative synthesis of AI treaty-verification mechanisms by major names (Brundage, Heim). Framework, mostly pre-deployment tech.
relevance: the canonical map of AI-treaty verification; sharpens the treaty-vs-creator threat-model boundary; the six-layer structure resonates with (but differs from) the applied-verification-stack's six layers
parents: [ai-2040-verification-plan]
children: [scher-verification, oxford-aigi-harack]
cite_authors: Baker, M., Kulp, G., Marks, O., Brundage, M., & Heim, L.
cite_status: agent-verified
cite_year: 2025
cite_title: "Verifying international agreements on AI: Six layers of verification"
cite_identifier: arXiv:2507.15916
cite_type: preprint
cite_provenance: external
---

# Verifying International Agreements on AI, Six Layers

## Summary

A comprehensive framework for verifying state compliance with international AI rules (large-scale training/deployment on thousands of high-end chips). Six largely-independent, redundant mechanisms: (1) built-in security features in AI chips, (2-3) separate monitoring devices attached to chips, (4-6) personnel mechanisms (whistleblower programs, inspections). Combines hardware monitoring with human oversight.

## Key claims (with quotes)

- Goal: "powerful AI models are widely deployed only after their risks to international security have been evaluated and deemed manageable."
- Redundancy by design: six "largely independent" layers so no single mechanism is load-bearing.
- Honest limits: "these approaches require guardrails to protect against abuse and power concentration, and many of these technologies have yet to be built or stress-tested."

## Relevance to indelible

This is the **authoritative map of the treaty-enforcement branch** of AI verification, and its value to indelible is primarily boundary-clarifying. Every mechanism here (chip features, tamper-monitoring devices, whistleblowers, inspections) is aimed at **verifying an adversary state you cannot trust**, the opposite pole from indelible's creator-authenticity model (a cooperating producer proving their own record). So it reinforces [[ai-2040-verification-plan]]'s "two verifications wear the same word" finding with the field's canonical reference: **indelible's primitives do not port into this setting, and should not be claimed there.** Its worth to us is (a) mapping the adjacent field precisely so we position honestly, and (b) the "guardrails against abuse and power concentration" caveat, which is indelible's own anti-surveillance value appearing in the treaty literature.

One resonance worth noting: Baker's *six layers of verification* and the applied-verification-stack's *six layers* (capture → hardware → substrate → compute → supply-chain → cognition, [[applied-verification-stack]]) are different decompositions, but the recurrence of "verification is layered" across independent authors is a signal the layered-stack framing is natural, not imposed.

## Open questions

- Do any of Baker's chip-level "built-in security features" overlap with indelible's hardware-root-of-trust work, or is the treaty setting's no-trust requirement fully disjoint from indelible's trust-the-owner model?
- Brundage/Heim are influential; is there a citation path where indelible's creator-side verification is acknowledged as the complementary (non-treaty) half?

## Child links to follow

- Scher et al. (arXiv 2506.15867) verification work → [[scher-verification]]
- Oxford AI Governance Institute (Harack et al.) → [[oxford-aigi-harack]]
