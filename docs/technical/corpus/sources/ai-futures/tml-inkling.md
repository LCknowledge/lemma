---
node: tml-inkling
cluster: ai-futures
themes: [model-supply-chain, capture-provenance, indelible-positioning]
status: analyzed
title: "Inkling, Thinking Machines Lab's open-weights multimodal model"
author: Thinking Machines Lab
url: https://thinkingmachines.ai/model-card/inkling/
source_type: article
date_published: 2026-07-15
date_captured: 2026-07-23
epistemic_status: primary model card + announcement; capability and safety claims are lab-stated and not independently benchmarked here. The absence of provenance/watermarking/auditability content was checked for specifically across the model card, announcement, Tinker docs, and privacy notice, verified absent on those surfaces only; talks, X, and GitHub were not swept.
relevance: the enacted form of TML's distribution thesis, and therefore a partial answer to the stated-vs-enacted test; also opens a live Layer-4 supply-chain question (are the open weights signed?) and makes the multimodal input-authenticity surface concrete rather than hypothetical.
parents: [tml-future-worth-building, tml-interaction-models]
children: [openssf-model-signing-sigstore, ml-model-substitution-audit, synthid-deepmind]
cite_authors: Thinking Machines Lab
cite_status: agent-verified
cite_year: 2026
cite_date: 2026, July 15
cite_title: Inkling
cite_publisher: Thinking Machines Lab
cite_type: webpage
cite_provenance: external
---

# Inkling, Thinking Machines Lab's open-weights multimodal model

## Summary

Released July 15–16, 2026: a Mixture-of-Experts transformer, **975B total parameters / 41B active**, 1M-token context, pretrained on **45 trillion tokens of text, images, audio and video**, published **open-weights under Apache 2.0** on Hugging Face. It "reasons natively over text, images, and audio", encoding audio as dMel spectrograms and images as 40×40 patches through a four-layer hMLP, and is the model beneath the Tinker fine-tuning platform.

## Key claims (with quotes)

- **Architecture / scale:** "a Mixture-of-Experts transformer with 975B total parameters, 41B active," "a context window of up to 1M tokens," "pretrained on 45 trillion tokens of text, images, audio and video."
- **Native multimodal input:** it can "transcribe speech, follow spoken instructions, answer questions about recordings, and reason over longer-form audio."
- **Openness:** released "with open weights to support research, fine-tuning and integration into third-party products by downstream developers"; Apache-2.0; weights on Hugging Face.
- **Safety evaluation:** covered "everyday human-AI interaction and dangerous-capability testing," including "sycophancy, harmful manipulation, and psychological-harm patterns," plus CBRN, cyber, and loss-of-control. Reported as showing "the strongest built-in safeguards of any open-weights model compared on FORTRESS." Notably, evals checked "whether safety behavior held consistently across text, audio, and image inputs."
- **Deployer guidance:** conduct "their own evaluation of Inkling's performance, safety, and fairness"; implement "additional safeguards – such as content filtering, rate limiting, and monitoring"; and "avoid deploying Inkling in domains such as medical, legal, or safety-critical decision-making without additional fine-tuning."
- **Training-data provenance (generic):** "Training data for the model was drawn from publicly available sources, acquired from third-parties, or synthetically generated or augmented."
- **Verified absences** (checked across model card, announcement, Tinker docs, privacy notice): no watermarking, SynthID, C2PA, content credentials, output attribution, AI-content detection, auditability, tamper-evidence, or input-authenticity verification.

## Relevance to indelible

**First, credit where due: this is structural enactment, not just stated value.** The open question left by [[tml-future-worth-building]] was whether the anti-concentration thesis showed up anywhere structurally or remained an essay. A 975B open-weights release under Apache 2.0 is a real answer, it distributes capability rather than gating it, which is the thesis performed rather than asserted. Our stated-vs-enacted discipline requires acknowledging that as readily as it requires flagging gaps.

**Second, distribution moves the risk to Layer 4.** Open release multiplies the number of places a substitution can occur: every mirror, fork, and redistribution is a point where the weights a user loads may not be the weights the lab produced. This is exactly the problem OpenSSF Model Signing addresses ([[openssf-model-signing-sigstore]]), sign at creation, verify at use, log to a transparency log, already adopted by NVIDIA NGC and Google Kaggle. **Whether the Inkling release is cryptographically signed is an open, checkable question and should be treated as a question, not an accusation.** It matters *more* for a distribution-thesis lab than for a closed provider, because the thesis itself widens the attack surface it depends on.

**Third, the safety framing is behavior, not authenticity, a precise and fair distinction.** The evals asked whether safety behavior held consistently across text, audio, and image inputs. That is the right question about *what the model does with an input*. It is a different question from *whether the input is what it claims to be*. A model can refuse a harmful request flawlessly while acting on a fabricated voice. Since Inkling can "answer questions about recordings" and follow spoken instructions, the input-authenticity surface is live and shipped, which converts the argument in [[tml-interaction-models]] from a forecast into a present condition.

## Open questions

- **Are the Inkling weights signed** (OMS/Sigstore, or Hugging Face model-signing)? Verify before asserting either way.
- Does the lab treat output provenance (watermarking/content credentials) as out of scope for open weights on principle, a defensible position, since a downstream fine-tuner can strip anything, or simply as unaddressed?
- Training data is described only in generic categories. Does any lineage record exist that would survive a provenance audit ([[ml-model-substitution-audit]] logic applied to training rather than serving)?
- Does an Apache-2.0 open-weights release make output watermarking structurally impossible, and if so, does that strengthen the case that the anchor must sit at *capture* rather than at *generation*?

## Child links to follow

- OpenSSF Model Signing, the supply-chain answer to distributed weights → [[openssf-model-signing-sigstore]]
- Model-substitution auditing, the served-vs-claimed problem, one layer over → [[ml-model-substitution-audit]]
- SynthID, the generation-side marking Inkling does not carry → [[synthid-deepmind]]
