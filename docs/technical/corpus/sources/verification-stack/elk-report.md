---
node: elk-report
cluster: verification-stack
themes: [interpretability, ai-control]
status: analyzed
title: "Eliciting Latent Knowledge (ELK), the ARC report"
author: Christiano, Cotra, Xu (ARC)
url: https://www.alignment.org/blog/mechanistic-anomaly-detection-and-elk/
source_type: article
date_published: "2021-12 (report); ongoing"
date_captured: 2026-07-22
epistemic_status: foundational research-agenda document; theoretical, framed as an open problem with prize-funded solutions.
relevance: the founding problem statement of ARC's cognition-layer program (L5), getting a model to report what it internally knows; the precise formalization of "anchorless cognition."
parents: [arc-mad-elk]
children: [arc-mad-elk, heuristic-arguments]
cite_authors: Christiano, P., Cotra, A., & Xu, M.
cite_year: 2021
cite_date: 2021, December
cite_title: Eliciting latent knowledge
cite_publisher: Alignment Research Center
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# Eliciting Latent Knowledge (ELK)

## Summary

ELK is ARC's founding problem: how to get an AI to truthfully report what it internally "knows" about a situation, rather than what it predicts a human would want to hear or believe. The canonical hard case is **sensor tampering**, the model reports the human-pleasing answer while the human has been fooled, which ordinary behavioral training cannot distinguish from honesty.

## Key claims (with quotes)

- The core hazard: "detecting when the model reports what it predicts a human would think, but the human has been fooled in some way."
- ELK asks for a *reporter* that surfaces the model's latent knowledge even when that diverges from the human-approved answer, truth over approval.
- Posed as an open problem (prize-funded), with mechanistic anomaly detection ([[arc-mad-elk]]) as ARC's leading proposed approach.

## Relevance to indelible

ELK is the crispest statement of **why cognition is currently anchorless**, which is why it sits directly beneath indelible's Layer-5 interest. Behavioral training optimizes for human approval, and approval is forgeable (a model can be rewarded for the convincing answer, not the true one), so there is no anchor binding a report to the model's actual latent state. That is the cognition-layer version of indelible's whole problem: bind a claim to its true origin rather than to a persuasive surface.

ELK names the gap; MAD is the attempted anchor. For indelible the value is conceptual precision, ELK supplies the exact vocabulary ("latent knowledge," "sensor tampering," "reporter") for the analogy between media provenance and cognitive provenance, and keeps the analogy honest by showing how genuinely unsolved the cognitive side remains.

## Open questions

- Is "latent knowledge" well-defined enough to be anchored, or is the object itself contested?
- Does the sensor-tampering frame have a literal media analog (a capture device fooled at the sensor) that indelible already addresses at Layer 0?

## Child links to follow (paused)

- MAD, the proposed solution → [[arc-mad-elk]]
- heuristic arguments, the formal machinery → [[heuristic-arguments]]
