---
node: heuristic-arguments
cluster: verification-stack
themes: [interpretability, verification-rnd]
status: analyzed
title: "Heuristic arguments / formal explanations (ARC)"
author: Alignment Research Center
url: https://www.alignment.org/blog/a-birds-eye-view-of-arcs-research/
source_type: article
date_published: "2022–2025 (ongoing)"
date_captured: 2026-07-22
epistemic_status: active theoretical research; ARC seeks a mathematical formalization not yet complete; external critics note open obstacles.
relevance: the mathematical core ARC hopes will turn cognition-verification from human-judgment into an automatable anchor (L5); the node where indelible's "is a heuristic an anchor?" question is sharpest.
parents: [arc-mad-elk]
children: [arc-mad-elk]
cite_authors: Alignment Research Center
cite_title: Heuristic arguments and formal explanations
cite_publisher: Alignment Research Center
cite_type: webpage
cite_status: agent-verified
cite_provenance: composite
---

# Heuristic arguments / formal explanations (ARC)

## Summary

Heuristic arguments are ARC's attempt to define a mathematical, automatable notion of "explanation" for a neural network's behavior, like mechanistic interpretability, but formalized so explanations can be found and used by algorithms rather than read by humans. They are the machinery meant to power mechanistic anomaly detection: flag an output when it was produced by a mechanism the normal explanation doesn't cover.

## Key claims (with quotes)

- "A heuristic explanation is similar to the kind of explanation found in mechanistic interpretability, except that ARC is attempting to find a mathematical notion of an 'explanation', so that they can be found and used automatically."
- Purpose: enable "mechanism distinction" (normal vs. abnormal) at scale, without human-legible understanding of every mechanism.
- Methodology is worst-case ("builder-breaker"), not extrapolation from current systems.

## Relevance to indelible

This is the single node where **indelible's own framework gets tested hardest.** A heuristic argument is meant to be an *anchor* for cognition, a formal, checkable reason an output was produced by a legitimate mechanism. But "heuristic" is in the name: it is a defeasible argument, not a cryptographic certainty.

So the question indelible must sit with is whether the cognition layer admits any true anchor, or only progressively stronger reaches. If ARC succeeds, it would show that a rigorous **non-cryptographic** anchor is possible, expanding indelible's own notion of what "anchor" can mean beyond hashes and hardware. If it fails, it suggests cognition is structurally reach-only, with deep consequences for any claim to "verify" what a model is doing. Either outcome is directly informative to the verdict-ladder philosophy; this is the most philosophically load-bearing child node in the whole first layer.

## Open questions

- Can a defeasible heuristic argument ever be "anchor-grade," or is it definitionally reach? (The crux.)
- What is the current formalization status in 2026, progress or stuck? (External critics flagged obstacles.)

## Child links to follow (paused)

- MAD/ELK parent → [[arc-mad-elk]]
