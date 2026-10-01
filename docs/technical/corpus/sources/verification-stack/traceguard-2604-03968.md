---
node: traceguard-2604-03968
cluster: verification-stack
themes: [ai-control, anchor-vs-reach]
status: analyzed
title: "TraceGuard, structured multi-dimensional monitoring (collusion-resistant)"
author: "(arXiv 2604.03968)"
url: https://arxiv.org/abs/2604.03968
source_type: paper
date_published: 2026
date_captured: 2026-07-22
epistemic_status: preprint with open-source implementation; single-setting evaluation (BashArena).
relevance: a concrete instance of "structure constrains collusion" (L5), decomposing a holistic trust judgment into scored dimensions so a colluding monitor can't wave it through; a design pattern indelible can borrow.
parents: [redwood-ai-control]
children: [controlarena]
cite_year: 2026
cite_title: "TraceGuard: Structured multi-dimensional monitoring"
cite_identifier: arXiv:2604.03968
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# TraceGuard, structured multi-dimensional monitoring

## Summary

TraceGuard is an open-source control protocol (extending ControlArena) that resists monitor collusion by **structuring the monitoring judgment**: it scores agent actions across five dimensions (goal alignment, constraint adherence, reasoning coherence, safety awareness, action-trace consistency) via independent parallel LLM calls, augmented by seven heuristic detectors and an intent analyzer. Evaluated on BashArena with clear attack-vs-honest separation.

## Key claims (with quotes)

- "TraceGuard is a structured multi-dimensional monitoring protocol that evaluates agent actions across five dimensions … scored in parallel by independent LLM calls, augmented by a pipeline of seven heuristic detectors and an LLM-based intent analyzer."
- Thesis: "structured evaluation might constrain collusion by forcing the monitor to attend to specific criteria rather than producing holistic judgments."
- "evaluated on BashArena (637 bash tasks, 4 attack categories) … achieving clear attack-honest separation."

## Relevance to indelible

TraceGuard is a small, concrete demonstration of a principle indelible can use directly: **structure narrows the space for a dishonest verdict.** A holistic "looks fine" judgment is easy to collude on or fake; decomposing it into specific, independently-scored, partly-mechanical criteria makes the reach signal harder to forge, pushing a reach closer to an anchor by construction.

That is a design move, not just a monitoring trick: wherever indelible must rely on a judgment that can't be a cryptographic anchor, decomposing it into structured, independently-verifiable sub-checks (some mechanical/heuristic, some model-based) is a way to **harden the reach tier**. TraceGuard also pairs with the collusion problem indelible flagged (untrusted-monitor collusion ≈ who-verifies-the-verifier): it shows a partial, non-cryptographic mitigation, useful to contrast against indelible's cryptographic answer.

## Open questions

- Does structured scoring hold against a monitor that models the structure and games each dimension, or only against naive collusion?
- Is "decompose the judgment into independently-checkable parts" formalizable as a general reach-hardening principle for indelible?

## Child links to follow (paused)

- ControlArena, the framework it extends → [[controlarena]]
