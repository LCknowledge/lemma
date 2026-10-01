---
node: controlarena
cluster: verification-stack
themes: [ai-control, applied-stack]
status: analyzed
title: "ControlArena, AI-control evaluation framework (UK AISI + Redwood)"
author: UK AI Security Institute + Redwood Research
url: https://github.com/UKGovernmentBEIS/control-arena
source_type: org-site
date_published: "2024–2026 (ongoing, open source)"
date_captured: 2026-07-22
epistemic_status: open-source, actively developed eval framework; primary repo + docs.
relevance: the open, runnable substrate for control experiments (L5), the most likely place indelible's researcher-development plan yields a SHIPPABLE anchor-vs-reach artifact.
parents: [redwood-ai-control]
children: [redwood-ai-control, traceguard-2604-03968]
cite_authors: UK AI Security Institute, & Redwood Research
cite_title: ControlArena
cite_publisher: UK AI Security Institute
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# ControlArena, AI-control evaluation framework

## Summary

ControlArena is an open-source library (built on Inspect AI, by the UK AI Security Institute with Redwood Research) for running AI-control experiments: a collection of settings, model organisms, and protocols for testing whether control measures hold against a model that is actively trying to subvert them. Settings include BashArena/BashBench and LinuxArena.

## Key claims (with quotes)

- "ControlArena is a library for running AI Control experiments built on top of Inspect AI, created by the UK AI Security Institute and Redwood Research."
- "Control protocols are plans designed to prevent unsafe actions by AI systems, even if those AIs were misaligned and intended to subvert the safeguards."
- Concrete settings (e.g., BashArena, "637 bash tasks, 4 attack categories") support reproducible attack-vs-monitor evaluation.

## Relevance to indelible

Of the entire first layer, this is the node with the clearest path to a **shippable artifact**. ControlArena is open, runnable, and structured exactly around the anchor-vs-reach question at the cognition layer: can a control protocol bound a subversive model's damage?

The researcher-development plan keeps circling "one linkable empirical artifact that outweighs a CV line." A small experiment implemented as a ControlArena protocol, e.g., testing whether an **attested/anchored action log** changes the collusion dynamics versus a reach-only trusted-model monitor, would be on-thesis, credible to both Redwood/AISI and AI-lab reviewers, and genuinely indelible's contribution rather than a restatement. This is where the map turns from reading into building; priority candidate for the S-3 harness's public instantiation.

## Open questions

- Minimal experiment: does adding a cryptographic anchor (attested logs) to a control protocol measurably reduce the achievable subversion rate vs. a trusted-model monitor alone?
- Effort to first result on ControlArena, a weekend or a quarter?

## Child links to follow (paused)

- Redwood AI Control, parent agenda → [[redwood-ai-control]]
- TraceGuard, a monitor protocol built on it → [[traceguard-2604-03968]]
