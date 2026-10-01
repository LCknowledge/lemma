---
node: openssf-model-signing-sigstore
cluster: verification-stack
themes: [model-supply-chain, applied-stack]
status: analyzed
title: "OpenSSF Model Signing (OMS) + Sigstore, model supply-chain provenance"
author: "OpenSSF AI/ML Working Group (case study: Google)"
url: https://openssf.org/blog/2025/07/23/case-study-google-secures-machine-learning-models-with-sigstore/
source_type: article
date_published: 2025-07-23
date_captured: unknown
epistemic_status: primary org blog + spec (ossf/model-signing-spec) + third-party (HiddenLayer, Red Hat); the standard and its major-hub adoption are well-established.
relevance: Layer 4, indelible's own provenance-by-signature thesis shipped as an industry standard for models; the concrete bridge for J's FATE "stated-vs-enacted" move.
parents: [applied-verification-stack, ai-2040-verification-plan]
children: [sigstore-transparency-log, slsa-for-models, ml-model-substitution-audit, c2pa-content-credentials]
cite_authors: Open Source Security Foundation
cite_year: 2025
cite_date: 2025, July 23
cite_title: "Case study: Google secures machine learning models with Sigstore"
cite_publisher: Open Source Security Foundation
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# OpenSSF Model Signing (OMS) + Sigstore, model supply-chain provenance

## Summary

OMS is the emerging **industry standard for cryptographic model provenance at Layer 4**: sign a model at training time, verify it at every use, so a downloaded model is provably the exact artifact the named author produced, untampered. It rides **Sigstore** (keyless, identity-based signing via OIDC) and logs every signing event to a public **transparency log** with proof-of-inclusion. Adopted by NVIDIA NGC and Google Kaggle.

## Key claims (with quotes)

- **Thesis:** "The simplest solution to securing models is: sign the model when you train it and verify it every time you use it."
- **What it proves:** "Each model is cryptographically signed and tied to the author's identity, no more guessing whether a model came from 'Meta' or a spoofed account"; "Users know that what they download hasn't been tampered with or misattributed."
- **Sigstore mechanics:** "Each model is signed using the uploader's identity on the model hub, via OpenID Connect (OIDC)"; "All signing events are logged in the sigstore transparency log, providing a complete audit trail."
- **Design:** OMS is "PKI-agnostic", bare keys, PKI certificate chains, or keyless Sigstore; a detached signature file distributed in the model folder, following the Sigstore Bundle Format; optional embedded metadata may include "model version, training data sources, and hardware used."
- **Adoption:** integrated into "NVIDIA's NGC and Google's Kaggle."

## Relevance to indelible

OMS is **indelible's own thesis, provenance by signature, verification not reputation, shipped as an industry standard for the *model* rather than the *media record*.** It is the closest thing on the map to "C2PA for models," and it matters in two registers:

- **As confirmation:** the world's largest model hubs adopting sign-at-creation / verify-at-use is market validation that the provenance primitive is real and standardizable, not a niche crypto idea. That is directly usable evidence for indelible's premise.
- **As the FATE bridge:** J's "stated-vs-enacted" move (holding a system to what it claims) applied to a model becomes, concretely, *"is the served model the signed model?"* OMS supplies the **signed-provenance** half; model-substitution auditing ([[ml-model-substitution-audit]]) supplies the **is-the-claim-enacted** half. Together they are the supply-chain instance of indelible's core discipline, and the cleanest place to show the FATE manuscript and indelible are one move at two layers.

**Honest boundary:** OMS attests the *artifact's* origin and integrity (like C2PA, trust rooted in the *signer's identity* via OIDC/CA), **not** that the model's *behavior* matches its claims, and not what happens at inference time behind an API. It is an anchor for "which bytes," a reach at best for "which behavior." indelible's differentiator versus OMS is the same as versus C2PA: producer-directed governance and the capture→cognition span, not the signing mechanism itself.

## Open questions

- Sigstore's transparency log and OIDC identity root carry their own trust assumptions (the CA / OIDC provider). How does that concentration compare against indelible's anti-concentration invariant (GV1)?
- Can OMS-style model signing and indelible-style media provenance share one transparency-log / anchoring substrate, or are they destined to be parallel silos?
- Is the "optional embedded metadata (training data sources, hardware used)" ever *verified*, or merely *asserted* by the signer? That gap is exactly where FATE lives.

## Child links to follow (paused, not yet captured)

- Sigstore / Rekor transparency log → [[sigstore-transparency-log]]
- SLSA-for-models supply-chain levels → [[slsa-for-models]]
- Model-substitution auditing, the enacted-half of the FATE bridge → [[ml-model-substitution-audit]]
- C2PA, the media-side analog of the same primitive → [[c2pa-content-credentials]]
