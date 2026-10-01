---
node: tml-interaction-models
cluster: ai-futures
themes: [capture-provenance, unforgeability-vs-surveillance, indelible-positioning]
status: analyzed
title: "Interaction Models: A Scalable Approach to Human-AI Collaboration, Thinking Machines Lab"
author: Thinking Machines Lab
url: https://thinkingmachines.ai/blog/interaction-models/
source_type: article
date_published: 2026-05-11
date_captured: 2026-07-23
epistemic_status: primary lab technical/product post describing architecture and intent. The absence of any verification/auditability discussion was checked for specifically, not assumed, but absence from one post is not evidence of absence from their roadmap.
relevance: the verification-shaped hole, an always-on multimodal architecture with no published account of provenance, auditability, or input authenticity; indelible's most direct contribution surface at TML.
parents: [tml-future-worth-building]
children: [synthid-deepmind, gartner-deepfake-cio-2025, c2pa-content-credentials]
cite_authors: Thinking Machines Lab
cite_status: agent-verified
cite_year: 2026
cite_date: 2026, May 11
cite_title: "Interaction models: A scalable approach to human-AI collaboration"
cite_publisher: Thinking Machines Lab
cite_type: webpage
cite_provenance: external
---

# Interaction Models, Thinking Machines Lab

## Summary

A technical/product post describing "models that handle interaction natively rather than through external scaffolding", systems that "continuously take in audio, video, and text, and think, respond, and act in real time." The core mechanism is **time-aligned micro-turns**: input and output are both treated as streams, processed in **200-millisecond chunks**, enabling near-real-time concurrency. Supporting components include encoder-free early fusion, streaming inference sessions holding persistent GPU memory, and trainer-sampler alignment.

## Key claims (with quotes)

- Definition: models "that handle interaction natively rather than through external scaffolding," able to "continuously take in audio, video, and text, and think, respond, and act in real time."
- Mechanism: "Both input and output tokens are treated as streams. **Working with 200ms chunks** of these streams enables near real-time concurrency."
- Rationale: "For interactivity to scale with intelligence, it must be part of the model itself", as against external components like voice-activity detection, which are "meaningfully less intelligent than the model itself."
- Human role: "good results benefit from a collaborative process where the human stays in the loop, clarifying and giving feedback along the way"; "people are most effective when they can collaborate with AI the same way we do with other people."
- **Verified absence:** the post contains **no discussion of verification, auditability, or transparency about what the system did**, no mechanism by which a human inspects or later proves the content of an interaction, and no treatment of whether the incoming audio/video stream is authentic.

## Relevance to indelible

**This is the most direct contribution surface indelible has at TML, because the architecture creates a problem class the post does not address.** Three specific gaps follow from always-on streaming multimodal interaction:

1. **Authenticity of the input stream.** A model that continuously ingests audio and video *and acts* has made its perceptual channel an attack surface. The familiar deepfake framing asks whether synthetic media fools a human; here the question is whether a synthetic stream fools an **agent that acts at machine speed**, without a human's hesitation. The available answers are reach-tier (model-based liveness/deepfake detection on the input) unless authenticity is anchored at capture.
2. **The record of what happened.** Humans "in the loop" implies moments of authorization and disagreement. A 200ms micro-turn stream is not naturally an auditable artifact, and *logging is not provenance*: a log is asserted by the operator, while provenance is verifiable by anyone without trusting the operator. Their own anti-concentration thesis ([[tml-future-worth-building]]) argues against an operator-asserted log being the trust root.
3. **Consent and ownership over continuous capture.** Always-on audio/video of people is a surveillance architecture by default, whatever the intent. Who holds that record, under what policy, set at creation, this is precisely the unforgeability-not-surveillance axiom.

**A constructive technical note:** the micro-turn structure may be an *advantage* rather than an obstacle. Fixed 200ms chunks are a natural commitment boundary, a stream that is already discretized can be incrementally hash-chained at low cost, which a free-form turn-based system cannot do as cleanly. If provenance is established inside the architecture, the chunking that makes interaction models fast may also be what makes them anchorable.

**The structural precedent is their own determinism result** ([[thinking-machines-determinism]]): nondeterminism looked like an ambient property to tolerate until it was shown to be a fixable design choice with major downstream consequences. Provenance in an interaction stream has the same shape, it reads as a compliance concern to bolt on later, but the place to establish it is at capture, in the architecture.

## Open questions

- Is the absence of verification discussion a scope choice for one post, or a genuine roadmap gap? (Do not assume the latter; ask.)
- Does the 200ms micro-turn boundary admit cheap incremental commitment (hash-chaining), and what would that cost at streaming latency?
- How do they intend an interaction model to establish that a live input stream originates from a real person and device rather than a synthesized feed?
- Does streaming session state / trainer-sampler alignment interact with the reproducibility boundary from the determinism work?

## Child links to follow

- SynthID, the reach-tier answer to input authenticity → [[synthid-deepmind]]
- The executive-impersonation threat data → [[gartner-deepfake-cio-2025]]
- C2PA, the capture-side standard this would need to interoperate with → [[c2pa-content-credentials]]
