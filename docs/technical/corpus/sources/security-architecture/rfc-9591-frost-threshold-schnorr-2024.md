---
node: rfc-9591-frost-threshold-schnorr-2024
cluster: security-architecture
themes: [key-custody, post-quantum]
status: analyzed
title: "RFC 9591, the FROST threshold Schnorr signing protocol (IRTF CFRG, June 2024): threshold signatures compatible with Ed25519, with key generation, robustness and post-quantum security out of scope"
author: "Connolly, D.; Komlo, C.; Goldberg, I.; Wood, C. A."
url: https://www.rfc-editor.org/rfc/rfc9591.txt
source_type: standard
date_published: 2024-06
date_captured: 2026-11-28
epistemic_status: "**Primary: RFC 9591 from the RFC Editor (sha256 prefix fd8366795c833348).** **Read in full: the abstract, status, section 1 (introduction) and section 7 (security considerations, 7.1 to 7.7).** Not read: the protocol and ciphersuite sections (2 to 6) and the appendices, including Appendix C (trusted-dealer key generation). Authors and affiliations from the RFC's header. Quotations machine-checked against the extracted text."
relevance: "PC-65 question 2: how threshold signatures work, their known failure modes, and whether they have a post-quantum version."
parents: []
children: []
cite_authors: "Connolly, D., Komlo, C., Goldberg, I., & Wood, C. A."
cite_year: 2024
cite_date: "2024, June"
cite_title: "The Flexible Round-Optimized Schnorr Threshold (FROST) protocol for two-round Schnorr signatures"
cite_publisher: "Internet Research Task Force"
cite_identifier: "RFC 9591"
cite_url: "https://www.rfc-editor.org/rfc/rfc9591.txt"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# FROST: a threshold of signers produces one ordinary-looking signature, and it is not post-quantum

## Summary

**FROST lets a threshold of key-share holders produce a single Schnorr signature**, verifiable as an ordinary Ed25519 or Ed448 signature under two of its ciphersuites. **It is an informational IRTF document, "not a standard".** Its security assumes key shares were generated securely and that fewer than the threshold of signers are corrupted; **key generation itself is out of scope**, as are robustness against misbehaving signers, downgrade prevention and metadata protection. **It states plainly that it does not aim at post-quantum security.** Its sharpest known failure is nonce misuse: **reusing or deriving nonces deterministically allows complete key recovery.**

## Key claims (with quotes)

**1. What it does.** *"FROST signatures can be issued after a threshold number of entities cooperate to compute a signature, allowing for improved distribution of trust and redundancy with respect to a secret key."*

**2. Its standing.** *"It is not an IETF product and is not a standard."*

**3. Compatible with EdDSA verifiers, not with EdDSA's determinism.** Signatures from two ciphersuites *"can be verified with a verifier that is compliant with [RFC8032]. However, unlike EdDSA, the signatures produced by FROST are not deterministic, since deriving nonces deterministically allows for a complete key-recovery attack in multi-party, discrete logarithm-based signatures."*

**4. Key generation out of scope.** *"Key generation for FROST signing is out of scope for this document."* Security requires that *"The signer key shares are generated and distributed securely, e.g., via a trusted dealer that performs key generation (see Appendix C.2) or through a distributed key generation protocol."*

**5. The threshold assumption.** *"The security of threshold schemes in general assumes that an adversary can corrupt strictly fewer than a threshold number of signer participants."*

**6. Not post-quantum, not robust.** *"FROST does not aim to achieve the following goals: * Post-quantum security. FROST, like plain Schnorr signatures, requires the hardness of the Discrete Logarithm Problem. * Robustness."*

**7. Nonce reuse.** The randomness *"MUST be sampled uniformly at random"*; the requirement *"is necessary to avoid replay attacks initiated by other participants that allow for a complete key-recovery attack."*

**8. Signers must check what they sign.** *"it is RECOMMENDED that applications take additional precautions and validate inputs so that participants do not operate as signing oracles for arbitrary messages."*

## Relevance to indelible

- **For an organization's keys, FROST hides the policy and the signers**, the opposite of a visible multisig ([[sui-key-schemes-multisig-zklogin-passkeys-2026]]): useful for privacy, harder for accountability.
- **Its failure modes are implementation failures** (key generation, nonces, side channels, signing oracles; claims 4, 7, 8), so a small organization adopting it depends on a well-audited library.
- **It is quantum-vulnerable by its own statement** (claim 6), like the EdDSA it emulates; NIST's threshold call is where post-quantum threshold signing is being gathered ([[post-quantum-sign-in-and-threshold-status-2026]]).

## Open questions

- Which audited FROST libraries exist, and with which key-generation protocol.
