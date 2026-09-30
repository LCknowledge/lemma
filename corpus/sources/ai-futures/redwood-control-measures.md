---
node: redwood-control-measures
cluster: ai-futures
themes: [ai-control, attested-computation, unforgeability-vs-surveillance]
status: analyzed
title: "An Overview of Control Measures, Redwood Research"
author: Redwood Research
url: https://blog.redwoodresearch.org/p/an-overview-of-control-measures
source_type: article
date_published: 2025/2026
date_captured: 2026-07-11
epistemic_status: research overview by the leading AI-control org; explicitly exploratory on the cryptographic parts ("exploratory rather than proven").
relevance: THE validation-and-gap for indelible's attested-log idea, Redwood itself gestures at signed/timestamped logs + third-party incident verification, and concedes it is underbuilt
parents: [redwood-ai-futurism-readinglist, redwood-ai-control]
children: [prevent-collusion-untrusted-monitors, coup-probes, control-evaluations-safety-cases]
cite_authors: Redwood Research
cite_status: agent-verified
cite_title: An overview of control measures
cite_publisher: Redwood Research
cite_type: webpage
cite_provenance: external
---

# An Overview of Control Measures (Redwood)

## Summary

Redwood's catalog of AI-control measures: monitoring (trusted and untrusted), auditing hierarchies, resampling/defer/block scaffolding, permission management, and logging with reproducibility. Control aims to "prevent AIs from being able to cause existential problems, even if the AIs attempt to subvert our countermeasures."

## Key claims (with quotes)

- Core infrastructure includes "logging of inputs and outputs with full reproducibility information" and "artifact and job tracking systems creating causal graphs of outputs."
- **The crypto gesture (the load-bearing quote for us):** among control measures they list "mechanisms for verifying incidents to third parties" (companies face skepticism about caught AI escape attempts), and propose: **"Publish signed and encrypted versions of your logs and other outputs periodically (you could also verify publication times using a blockchain or similar)."** They immediately flag it as **"exploratory rather than proven"**, and note the piece "doesn't extensively develop cryptographic attestation methods."
- Untrusted-monitor collusion is handled by reach-tier means: "untrusted monitoring (with collusion busting and potentially ensembling)," diversifying monitors across capability levels, red-teaming the review process.

## Relevance to indelible

**This is the cleanest validation-and-gap in the entire corpus for the attested-log thesis.** The leading control org independently arrives at indelible's exact primitive, signed, timestamped (blockchain-anchored), third-party-verifiable logs of what an AI did, and then admits it is underdeveloped and unproven on the cryptographic side. So the contribution is confirmed real *and* the gap is confirmed open:

1. **"Verifying incidents to third parties" is a trust-minimization problem.** A lab that catches its AI attempting escape must prove the incident to skeptical outsiders *without asking them to trust the lab*. That is indelible's authenticity-anchor primitive (prove a record is genuine and unaltered without trusting its holder) applied to control incidents. indelible's hardware-rooted, tamper-evident anchoring is the rigorous version of what Redwood sketches as "signed logs + a blockchain."
2. **The collusion problem is structurally an anchor problem.** Their defenses (collusion-busting, ensembling monitors) are all probabilistic reach-tier mitigations that still rest on *some* monitor being honest. An unforgeable log of the AI's actual actions does not depend on any monitor's honesty at all, it moves the guarantee from "hopefully the watchers don't collude" to "the record cannot be forged." That is the verdict-ladder applied to control: put the guarantee on the anchor, not the watcher.

**Honest calibration:** Redwood's framing is exploratory, which cuts both ways, it validates the direction *and* signals the field has not decided this is the priority. And "signed logs + blockchain" is a first sketch; the hard parts (what exactly is signed, by what hardware root, how the AI's action is bound to the log entry unforgeably, how it composes with reproducibility) are unspecified. Those hard parts are precisely where indelible's built expertise (hardware attestation, content-binding, immutable anchoring) is the contribution, not a restatement.

## Open questions

- Is "attested, content-bound, hardware-rooted AI action logging" a real research contribution the control field would fund, or does the reproducibility-based approach (recompute to verify) dominate it? (Crux, same as the RF-1 tension: byte-exact vs robust.)
- Who in control (Redwood, UK AISI, Anthropic) is closest to building the rigorous version, and is that a collaboration target?

## Child links to follow

- "How to prevent collusion when using untrusted models to monitor AI systems" → [[prevent-collusion-untrusted-monitors]]
- "Coup probes: catching catastrophes with probes trained off model activations" → [[coup-probes]]
- "Notes on control evaluations for safety cases" → [[control-evaluations-safety-cases]]
