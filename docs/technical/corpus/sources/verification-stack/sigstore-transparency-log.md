---
node: sigstore-transparency-log
cluster: verification-stack
themes: [model-supply-chain, applied-stack]
status: analyzed
title: "Sigstore (Fulcio / Rekor / Cosign), keyless signing + transparency log"
author: Sigstore / OpenSSF
url: https://github.com/sigstore/rekor
source_type: org-site
date_published: "2021–2026 (ongoing)"
date_captured: 2026-07-22
epistemic_status: well-established, widely deployed OSS supply-chain infrastructure.
relevance: the signing + transparency-log substrate under OMS model signing (L4); a working production instance of "trust the recorded event, not the long-lived key", a design indelible should study closely.
parents: [openssf-model-signing-sigstore]
children: [openssf-model-signing-sigstore, slsa-for-models]
cite_authors: Sigstore
cite_title: Rekor transparency log
cite_publisher: Open Source Security Foundation
cite_type: webpage
cite_status: ratified
cite_archived: "https://web.archive.org/web/20260809133857/https://github.com/sigstore/rekor"
cite_archived_date: 2026-08-09
cite_provenance: external
---

# Sigstore (Fulcio / Rekor / Cosign)

## Summary

Sigstore is the keyless-signing stack under OMS: **Fulcio** (a CA issuing short-lived certificates from an OIDC identity), **Rekor** (an append-only, publicly auditable transparency log of signing events), and **Cosign** (signing/verification tooling). It replaces long-lived private keys with short-lived identity-bound certs plus a tamper-evident public log.

## Key claims (with quotes)

- Three services: "Cosign … Fulcio (a certificate authority that issues short-lived certificates based on OIDC identity), and Rekor (a transparency log that records all signing events in a tamper-evident ledger)."
- Rekor: "an immutable, tamper-resistant ledger … you can verify that a signature was made at a specific time by a specific identity, and that the transparency log record hasn't been tampered with."
- The trust shift: "The transparency log replaces long-lived keys as the source of trust, instead of trusting that a key has not been compromised over months or years, verifiers trust that the signing event was recorded in Rekor at a specific time, with a valid certificate, for a verified identity."

## Relevance to indelible

Sigstore is a **production existence proof of a design pattern indelible cares deeply about**: move trust from a secret you must protect forever to a public, tamper-evident record of an event. Rekor's append-only transparency log is conceptually adjacent to indelible's own permanence/anchoring goal, an immutable public ledger of "this happened, signed by this identity, at this time."

The honest contrast is the trust root: Sigstore's identity anchor is OIDC + a CA (Fulcio), i.e., trust in an identity provider, precisely the institutional-trust dependency indelible aims to minimize. So Sigstore is both a **model to learn from** (transparency-log design, keyless UX) and a **boundary to differentiate against** (its root is an OIDC provider, not the producer). Whether indelible's anchoring could interoperate with, or replace, a Rekor-style log is a concrete, worthwhile design question.

## Open questions

- Could indelible emit records to a Rekor-style transparency log while substituting a producer-rooted (not OIDC) identity anchor?
- Rekor's own trust/availability assumptions (log operator, monitors) vs. indelible's decentralized anchoring, same weakness class?

## Child links to follow (paused)

- OMS parent → [[openssf-model-signing-sigstore]]
- SLSA, what Sigstore signs for → [[slsa-for-models]]
