---
node: arc-mad-elk
cluster: verification-stack
themes: [interpretability, ai-control, applied-stack]
status: analyzed
title: "ARC, Mechanistic Anomaly Detection, ELK, and heuristic arguments"
author: Alignment Research Center (Paul Christiano et al.)
url: https://www.alignment.org/blog/mechanistic-anomaly-detection-and-elk/
source_type: article
date_published: "2022-12 (updated through 2025-12)"
date_captured: 2026-07-22
epistemic_status: primary research-agenda writeup; theoretical / pre-empirical; ARC explicitly adopts worst-case (not extrapolation) framing; known standing obstacles documented by external critics (LessWrong).
relevance: the strongest candidate ANCHOR at the cognition layer (L5), "provenance of a model's reasoning process"; the closest AI-native analogue of indelible's whole thesis, and the node that most tests indelible's own anchor-vs-reach framework.
parents: [applied-verification-stack, ai-2027-ai-goals-forecast]
children: [elk-report, heuristic-arguments, redwood-ai-control, anthropic-interpretability]
cite_authors: Alignment Research Center
cite_year: 2022
cite_title: Mechanistic anomaly detection and ELK
cite_publisher: Alignment Research Center
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# ARC, Mechanistic Anomaly Detection, ELK, and heuristic arguments

## Summary

The Alignment Research Center's flagship agenda: detect when a model's output was produced by an **abnormal internal mechanism**, *without* requiring a human-legible understanding of the model. The tools are **Eliciting Latent Knowledge (ELK)**, get a model to report what it internally knows rather than what it predicts a human wants to hear, and **Mechanistic Anomaly Detection (MAD)** built on a formal, automatable notion of **heuristic arguments/explanations**. In indelible's vocabulary, this is the attempt to build a genuine **anchor for cognition**: a verdict on *how* an output was generated, not merely *whether it looks right*.

## Key claims (with quotes)

- **The ELK hazard MAD targets:** "A central challenge for ELK is 'sensor tampering': detecting when the model reports what it predicts a human would think, but the human has been fooled in some way."
- **The MAD move:** "Our hope is to detect this by noticing that the model's report has been produced by an 'abnormal mechanism'"; of the ways heuristic explanations could distinguish mechanisms, "the one we currently consider the most promising is mechanistic anomaly detection (MAD)."
- **Why not interpretability-as-usual:** "A heuristic explanation is similar to the kind of explanation found in mechanistic interpretability, except that ARC is attempting to find a mathematical notion of an 'explanation', so that they can be found and used automatically." (The point is to remove the human from the loop, detection at scale, not per-mechanism human audit.)
- **Methodology, worst-case, not extrapolation:** "if the scalability of an algorithm depends on unknown empirical contingencies … then we try to make worst-case assumptions instead of attempting to extrapolate from today's systems" (the "builder-breaker" game).

## Relevance to indelible

**This is the closest AI-native analogue of indelible's entire thesis, and the reason Layer 5 belongs on the map at all.** indelible proves a *record* was produced by a legitimate mechanism, a real device capturing a real scene, unaltered. ARC wants to prove a *report* was produced by a legitimate mechanism, the model's genuine world-model, not a human-fooling shortcut. **Same primitive, provenance of the generating process, applied to cognition instead of media.**

It also names, in its own terms, the exact gap the corpus flagged as the doom driver: alignment is *anchorless* because behavior is forgeable ([[ai-2027-ai-goals-forecast]]: "behavioral equivalence is achievable between specification-following and misalignment-while-performing"). MAD is the bid to make cognition non-forgeable by anchoring on mechanism rather than behavior. That is the verdict-ladder discipline applied to model internals, never let the reach tier (behavioral testing) carry the catastrophic verdict.

**The honest, and genuinely interesting, tension:** unlike indelible's cryptographic anchors (a hash over exact bytes is unforgeable), ARC's anchor is a *heuristic argument*. Is a heuristic explanation an anchor, or a very strong reach? ARC is pre-empirical and the "mathematical notion of explanation" is not yet in hand (external critics document standing obstacles). If the cognition layer turns out to be structurally reach-only, no true anchor available, only better-and-better heuristics, that is a profound result *for indelible's own framework*, not just for ARC. This node is where the map interrogates the map-maker.

## Open questions

- **Is a heuristic argument an anchor or a reach?** If the latter, cognition may admit no true anchor, and the verdict-ladder's "fail closed to the anchor tier" has no floor to stand on at L5. This is the deepest open question the whole synthesis raises.
- Does MAD's "abnormal mechanism" formalism share any literal mathematics with byte-level provenance/anomaly detection, or is the correspondence purely conceptual?
- What does ARC's refusal to extrapolate from current systems teach about how conservatively indelible should set its *own* honesty floor on security claims?

## Child links to follow

- The original ELK report (the founding problem statement) → [[elk-report]]
- Heuristic arguments / formal explanations (the mathematical core) → [[heuristic-arguments]]
- Redwood AI Control, the deployment-facing cognition-layer sibling → [[redwood-ai-control]]
- Anthropic interpretability, the "candidate untrusted anchor" of [[ai-2027-ai-goals-forecast]] → [[anthropic-interpretability]]
