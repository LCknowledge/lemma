---
node: slsa-for-models
cluster: verification-stack
themes: [model-supply-chain, applied-stack]
status: analyzed
title: "SLSA for Models, supply-chain levels & build provenance"
author: OpenSSF (SLSA project)
url: https://slsa.dev
source_type: org-site
date_published: "SLSA v1.0 2023; models extension ongoing"
date_captured: 2026-07-22
epistemic_status: established framework; the "for models" application is emerging and partly aspirational, verify hub adoption before citing.
relevance: the graded supply-chain-integrity framework applied to ML artifacts (L4), the ladder from "signed" to "non-falsifiable build provenance"; a maturity model indelible can borrow for its own claims.
parents: [openssf-model-signing-sigstore]
children: [openssf-model-signing-sigstore]
cite_authors: Open Source Security Foundation
cite_title: Supply-chain Levels for Software Artifacts (SLSA)
cite_publisher: Open Source Security Foundation
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# SLSA for Models, supply-chain levels & build provenance

## Summary

SLSA (Supply-chain Levels for Software Artifacts) is a graded framework for build-integrity: signed provenance attestations (in-toto format, typically Sigstore-signed) certifying how an artifact was built, at ascending assurance levels. "SLSA for models" applies this ladder to ML, provenance of the training/build process, not just a signature on the final weights.

## Key claims (with quotes)

- "Sigstore provides the signing infrastructure that SLSA and in-toto rely on, and SLSA provenance attestations … are typically signed using Sigstore's keyless signing."
- "Keyless signing with GitHub Actions OIDC satisfies SLSA Build Level 3 requirements for provenance."
- SLSA is a **levels** framework: higher levels demand progressively harder-to-forge build provenance.

## Relevance to indelible

The valuable transferable idea is the **levels ladder**. SLSA doesn't say "signed = safe"; it grades assurance from "provenance exists" up to "provenance is non-falsifiable because the build system itself is attested." That is exactly the discipline indelible's honesty floor wants: not a binary "verified," but a **stated assurance level** with an honest account of what each level does and does not guarantee.

indelible could define its own **provenance-assurance levels** (metadata-signed → hardware-attested capture → anchored + policy-governed), mirroring SLSA's structure, a rigorous, honest way to communicate capability without overclaiming. As applied to models, SLSA is also the *build-provenance* half that complements OMS's *artifact-signature* and model-substitution auditing's *inference-check*: the three together are the full Layer-4 picture.

## Open questions

- What would an explicit "indelible provenance-assurance levels" ladder look like, modeled on SLSA?
- Is "SLSA for models" actually deployed at any hub in 2026, or still a spec? (Verify before citing adoption.)

## Child links to follow (paused)

- OMS parent → [[openssf-model-signing-sigstore]]
