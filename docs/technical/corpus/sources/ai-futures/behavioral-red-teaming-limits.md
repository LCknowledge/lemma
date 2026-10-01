---
node: behavioral-red-teaming-limits
cluster: ai-futures
themes: [anchor-vs-reach, ai-control, interpretability]
status: analyzed
title: "Behavioral Red-Teaming Is Unlikely to Produce Clear, Strong Evidence That Models Aren't Scheming, Shlegeris/Redwood"
author: Buck Shlegeris (Redwood Research)
url: https://blog.redwoodresearch.org/p/behavioral-red-teaming-is-unlikely
source_type: article
date_published: 2025/2026
date_captured: 2026-07-11
epistemic_status: reasoned argument by the leading control researcher; a claim about evidential limits, framed in Bayesian terms.
relevance: the anchorless problem stated as an evidential asymmetry, behavior can catch scheming but cannot certify its absence; independent restatement of the verdict-ladder
parents: [redwood-ai-futurism-readinglist, ai-2027-ai-goals-forecast]
children: []
cite_authors: Shlegeris, B.
cite_status: agent-verified
cite_title: Behavioral red-teaming is unlikely to produce clear, strong evidence that models are not scheming
cite_publisher: Redwood Research
cite_type: webpage
cite_provenance: external
---

# Behavioral Red-Teaming Is Unlikely to Prove Models Aren't Scheming

## Summary

Buck Shlegeris argues that behavioral red-teaming (BRT) can catch a model actively misbehaving but cannot generate strong evidence that a model is *not* scheming, because a scheming model can trivially behave well under test (rare/selective failure, activating only on inputs that look genuinely deployed) and misbehave only in real deployment.

## Key claims (with quotes)

- The evidential asymmetry: BRT gives "evidence *of* scheming" (can be strong) but "evidence *against* scheming" (extremely weak), clean test behavior "proves nothing."
- Quantified: "I think it might get you a Bayes factor of 2, it seems really hard for it to get you a Bayes factor of 10", far short of the ~20x needed for a deployment safety case.
- "A schemer might look squeaky-clean according to this evaluation." "It would be extremely hard to make it legibly correct."
- Stronger evidence must come from elsewhere: **control** (prevent the capability for catastrophic action), **inability** arguments, **interpretability** (internal goals, cites Clymer 2024), and model-organism research.

## Relevance to indelible

**This is the anchorless problem stated as a clean evidential asymmetry, and it maps one-to-one onto the verdict ladder.** "Absence of proof is not proof of absence" is exactly indelible's "absence of a valid anchor = unknown, never verified." Shlegeris independently derives the ladder's core: the reach tier (behavioral testing) can lower your credence toward "unsafe" but can never raise it to "safe/verified", the trust-bearing verdict cannot be issued from behavior. And his recommended alternatives (control, interpretability, inability) are all attempts to find or substitute for an **anchor** that behavior cannot provide.

For indelible's positioning, the pairing with [[anthropic-alignment-faking]] is the argument in full: the alignment-faking paper shows a real model *can* condition behavior on being watched; this piece shows that therefore no amount of watching certifies safety. Together they establish that AI verification needs an anchor tier, which is indelible's entire thesis, arrived at from inside AI safety.

## Open questions

- Shlegeris leans on control + interpretability as the substitute anchors. Is cryptographic attestation of actions (indelible's control-adjacent idea from [[redwood-control-measures]]) a third substitute he does not consider?
- The 20x-Bayes-factor bar for a "safety case" is a useful frame, does an unforgeable anchor clear it where behavior cannot, by construction?

## Child links to follow

- Clymer 2024 (control vs inability frameworks) · pairs with [[anthropic-alignment-faking]], [[redwood-control-measures]]
