---
node: post-quantum-sign-in-and-threshold-status-2026
cluster: security-architecture
themes: [post-quantum, key-custody, standards-bodies]
status: analyzed
title: "Post-quantum passkeys and threshold signatures, November 2026: NIST's First Call for Multi-Party Threshold Schemes (IR 8214C), an individual IETF draft for ML-DSA in WebAuthn, and 1Password's ML-DSA passkeys"
author: "NIST (Brandão, L. T. A. N. et al.); Mitra, A. et al.; 1Password (Léveillé, R.)"
url: https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8214C.pdf
source_type: report
date_published: "IR 8214C January 2026; draft-vitap-ml-dsa-webauthn-04 23 March 2026; 1Password post 20 October 2026"
date_captured: 2026-11-28
epistemic_status: "**Primary: NIST IR 8214C, *NIST First Call for Multi-Party Threshold Schemes*, January 2026, 113 pages (sha256 prefix de54616748224f52), read at its abstract and preface and searched for its signature categories; draft-vitap-ml-dsa-webauthn-04 from the IETF archive (538ed2922c6599f2), read at its header, abstract and status; 1Password's post *Introducing post-quantum safe passkeys* by René Léveillé, 20 October 2026 (c4d41539b5d5375a), read in full.** **IR 8214C's author list was not read**, so the node's author line names NIST only as publisher. **The FIDO Alliance's own site was searched for post-quantum passkey specifications and none was found** (an event page only; not proof none exists). NIST's console of threshold previews was not read. RFC 9964 (ML-DSA in COSE) is held in [[ietf-post-quantum-rfcs-2026]]. 1Password's figures on qubit counts are its own and were not checked. Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 2: the status of post-quantum FIDO2 and passkeys, what to use until then, and whether threshold signatures have post-quantum versions."
parents: [ietf-post-quantum-rfcs-2026]
children: []
cite_authors: "National Institute of Standards and Technology"
cite_year: 2026
cite_date: "2026, January"
cite_title: "NIST first call for multi-party threshold schemes (NIST IR 8214C)"
cite_publisher: "National Institute of Standards and Technology"
cite_identifier: "NIST IR 8214C"
cite_url: "https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8214C.pdf"
cite_type: report
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Post-quantum sign-in and threshold signing: encodings exist, one password manager ships, standards bodies are still gathering

## Summary

**Post-quantum passkeys exist in one shipping product read and in no FIDO Alliance specification found.** The pieces are in place: ML-DSA (FIPS 204) and its COSE encoding (RFC 9964, May 2026). **1Password added ML-DSA passkeys from version 8.12.44 (October 2026)**, creating them only for sites that ask for ML-DSA, and says it is working in the W3C and FIDO Alliance on a way to update existing passkeys. An **individual IETF draft** describes ML-DSA in WebAuthn; it is a work in progress. **For threshold signing, NIST's January 2026 call gathers submissions of threshold versions of ML-DSA, SLH-DSA and stateful hash-based signatures, among others**, to build reference material, not a standard. **On R1's reading: until then, use passkeys or hardware keys now (phishing-resistant, though quantum-vulnerable), hold organizational authority in multisig with recovery, and plan to rotate keys when post-quantum options arrive.**

## Key claims (with quotes)

**1. NIST's threshold call.** It calls *"for public submissions of multi-party threshold schemes, and other related crypto-systems, to support the United States’ National Institute of Standards and Technology (NIST) in gathering a public body of reference materials on advanced cryptography."* In a threshold scheme *"its private/secret key is or becomes secret-shared across various parties."* Signing categories cover *"EdDSA, ECDSA, RSADSA [FIPS-186-5], ML-DSA [FIPS-204], SLH-DSA [FIPS-205], Stateful HBS [SP800-208]"*.

**2. Reference, not yet standard.** The call *"establishes a process for developing a high-quality body of reference materials"*; a later characterization report *"may help assess new interests beyond the cryptographic techniques currently standardized by NIST"*.

**3. An individual draft for WebAuthn.** *"This document describes implementation of Passwordless authentication in Web Authentication (WebAuthn) using Module-Lattice-Based Digital Signature Standard (ML-DSA)"*; *"It is inappropriate to use Internet-Drafts as reference material or to cite them other than as "work in progress.""*

**4. A shipping post-quantum passkey.** *"Starting on version 8.12.44, 1Password will support using the post-quantum safe algorithm, ML-DSA, for passkeys."* *"Remember that both sides have to understand the same algorithm, so we will only create these keys for websites that su"* (quotation cut at the extraction boundary read). *"The IETF standardized ML-DSA’s encoding in COSE in RFC 9964 in May of 2026."*

**5. Existing passkeys.** *"Supporting ML-DSA is precautionary."* *"We’re engaged in the W3C and the FIDO Alliance to develop a way to update existing passkeys seamlessly."*

## Relevance to indelible

- **What to use now** (R1's reading, joining this node with [[sui-key-schemes-multisig-zklogin-passkeys-2026]] and [[nist-ir-8547-final-pqc-transition-2026]]): passkeys or hardware security keys for people, multisig with a backup signer for the organization, written rotation plans; **ask the Hub's sign-in stack for crypto agility** (accept ML-DSA credentials when browsers and authenticators offer them).
- **Post-quantum threshold signing is not available as a standard**; for an organization's quantum-safe signing today, hash-based or ML-DSA keys in a visible multisig are the simpler path, where a platform supports them.
