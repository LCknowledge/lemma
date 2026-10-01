---
node: c2pa-content-credentials
cluster: verification-stack
themes: [capture-provenance, applied-stack, mission-kin]
status: analyzed
title: "C2PA / Content Credentials (ISO/IEC 22144)"
author: Coalition for Content Provenance and Authenticity (C2PA)
url: https://c2paviewer.com/articles/openai-google-c2pa-synthid-2026
source_type: article
date_published: "2025 (C2PA 2.1 / ISO 22144); 2026 OpenAI+Google adoption"
date_captured: 2026-07-22
epistemic_status: well-established standard + reputable trade coverage; the standard and major-platform adoption are corroborated across independent sources.
relevance: the incumbent Layer-0 media-provenance standard indelible defines itself against, anchor-ish manifest (trust in the signer) + reach watermark; indelible's critique lives exactly here.
parents: [applied-verification-stack, starling-lab, openssf-model-signing-sigstore]
children: [synthid-deepmind, truepic-numbers, eu-ai-act-art50]
cite_authors: Coalition for Content Provenance and Authenticity
cite_title: C2PA content credentials
cite_publisher: Coalition for Content Provenance and Authenticity
cite_identifier: ISO/IEC 22144
cite_type: standard
cite_status: ratified
cite_provenance: external
---

# C2PA / Content Credentials (ISO/IEC 22144)

## Summary

C2PA is the dominant open standard for media provenance: a Content Credentials manifest, a signed JSON-LD bundle bound to an image/video/audio file recording the producing device/model, every edit, and a cryptographic chain of signatures. Ratified as ISO/IEC 22144 (C2PA 2.1, 2025) and, as of May 2026, backed by an OpenAI + Google alignment pairing C2PA manifests with DeepMind's SynthID watermark, with verification rolling into Google Search/Chrome/Gemini. By 2026 it is "the de facto provenance language of the internet."

## Key claims (with quotes)

- "C2PA 2.1 was ratified in 2025 and is now an ISO standard (ISO/IEC 22144)"; the manifest is "a signed JSON-LD bundle bound to an image, video, or audio file that records the device or model that produced it, every edit applied, and the cryptographic chain of signatures linking those steps."
- "On May 19, 2026 OpenAI announced it is becoming C2PA-conformant and adding the SynthID invisible watermark to images"; OpenAI "joined the C2PA standard steering committee."
- Google: "SynthID verification for image, video, and audio is live in Gemini and is expanding to Search and Chrome"; "rolling out C2PA Content Credentials verification across Gemini, Search, and Chrome surfaces."
- The dual-layer honesty: manifests "can be stripped or lost when files are re-saved or passed through untrusted channels"; SynthID "embeds a signal into pixels so it can survive many common transformations … though watermark robustness is not absolute."

## Relevance to indelible

C2PA is the incumbent indelible defines itself against, so getting the trust-model read exactly right matters. In verdict-ladder terms it is an anchor-reach hybrid: the manifest is anchor-ish (PKI, chain of signatures) but the anchor is rooted in the **signer/institution's** identity, not the producer's, and it stops at metadata that can be stripped; the SynthID watermark is pure reach (survives transforms, but "robustness is not absolute").

indelible's differentiation is precise and must stay precise: (1) trust rooted in the record's **producer**, not the signing institution, C2PA attests "Adobe/OpenAI signed this," indelible attests "this creator's device captured this"; (2) provenance bound so it can't be silently stripped; (3) producer-directed governance of the record and its value. The market fact matters too: with OpenAI + Google behind it, C2PA is now the provenance lingua franca, so indelible should **interoperate** with C2PA (speak the manifest) while differentiating on the trust root, not try to replace the vocabulary.

## Open questions

- Can indelible emit/consume C2PA manifests while substituting a producer-rooted trust anchor, "C2PA-compatible, differently anchored"?
- Where exactly does "trust in the signer" fail for the frontline/creator use cases indelible targets, in a way a demo can show?
- Does ISO 22144 conformance become a procurement gate indelible must clear regardless of its differentiation?

## Child links to follow (paused)

- SynthID, the paired watermark / reach tier → [[synthid-deepmind]]
- Truepic / Numbers, controlled-capture comparands → [[truepic-numbers]]
- EU AI Act Art. 50, the regulatory forcing function → [[eu-ai-act-art50]]
