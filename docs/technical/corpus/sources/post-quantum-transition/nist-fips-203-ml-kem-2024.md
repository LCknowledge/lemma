---
node: nist-fips-203-ml-kem-2024
cluster: post-quantum-transition
themes: [post-quantum, standards-bodies, privacy, key-custody]
status: analyzed
title: "NIST FIPS 203, Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM), 13 August 2024: the primary post-quantum way to agree a shared secret key, effective on publication, ML-KEM-768 recommended as default, Kyber's patents licensed for any implementer of the standard"
author: "National Institute of Standards and Technology"
url: https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf
source_type: standard
date_published: 2024-08-13
date_captured: 2026-11-25
epistemic_status: "**Primary, NIST's own PDF (doi 10.6028/NIST.FIPS.203), fetched 25 November 2026 (sha256 prefix fe1f12f32a7e44ec), 56 pages.** **Read in full: the abstract, the announcement (clauses 1 to 17), section 1 (purpose, scope, context), section 3 (KEMs, the ML-KEM scheme, implementation requirements), section 8 (parameter sets, Tables 2 and 3) and Appendix C (differences from CRYSTALS-Kyber and from the draft).** **Not read as findings:** section 2 (terms and notation) and sections 4 to 7 (the algorithms), Appendices A and B. Text extracted with pypdf; quotations machine-checked."
relevance: "Proposal G, the confidentiality half: ML-KEM protects records that are encrypted (consent-bound or private data), not the integrity of a seal. Held so the cluster does not confuse the two."
parents: [post-quantum-transition-anchor-durability]
children: []
cite_authors: "National Institute of Standards and Technology"
cite_year: 2024
cite_title: "Module-lattice-based key-encapsulation mechanism standard"
cite_container: "Federal Information Processing Standards Publication (FIPS) NIST FIPS 203"
cite_publisher: "U.S. Department of Commerce"
cite_url: "https://doi.org/10.6028/NIST.FIPS.203"
cite_identifier: "NIST FIPS 203"
cite_doi: "10.6028/NIST.FIPS.203"
cite_type: standard
cite_status: agent-verified
cite_provenance: external
---

# FIPS 203: ML-KEM, post-quantum key establishment

## Summary

**FIPS 203 specifies ML-KEM, a lattice-based key-encapsulation mechanism derived from CRYSTALS-Kyber.** Two parties use it to agree a shared secret key over a public channel, and then encrypt with symmetric cryptography. It was published and took effect on 13 August 2024.
- **It is for confidentiality, not for signing.** It does not make a record verifiable; it keeps an encrypted record secret.
- **Three parameter sets**: ML-KEM-512, 768 and 1024 (security categories 1, 3 and 5); **ML-KEM-768 is NIST's recommended default.**
- **The shared secret is always 256 bits.**
- **Kyber's patents are licensed** so that any implementer of ML-KEM as published may practice them.
- **The schemes it replaces** (SP 800-56A and 56B, the discrete-log and factoring key agreements) **are named as vulnerable to quantum computers.**

## Key claims (with quotes)

**1. What it is.** *"A key-encapsulation mechanism (KEM) is a set of algorithms that, under certain conditions, can be used by two parties to establish a shared secret key over a public channel."* And: *"The security of ML-KEM is related to the computational difficulty of the Module Learning with Errors problem."*

**2. What it replaces, and why.** *"The key establishment schemes specified in SP 800-56A and SP 800-56B are vulnerable to attacks that use sufficiently-capable quantum computers. ML-KEM is an approved alternative that is presently believed to be secure, even against adversaries in possession of a large-scale fault-tolerant quantum computer"*.

**3. Intended horizon.** *"These algorithms are intended to protect sensitive U.S. Government information well into the foreseeable future, including after the advent of cryptographically-relevant quantum computers."*

**4. Scope.** *"They do not apply to national security systems as defined in 44 U.S.C. 3552."* And: *"The adoption and use of this standard are available to private and commercial organizations."*

**5. Patents.** *"NIST has entered into two patent license agreements to facilitate the adoption of NIST’s announced selection of the PQC key-encapsulation mechanism CRYSTALS-KYBER."* The parties share a desire that *"the licensed patents be freely available to be practiced by any implementer of the ML-KEM algorithm as published by NIST"*. And: *"Implementation of the algorithm specified in the standard may be covered by U.S. and foreign patents of which NIST is not aware."*

**6. Conditions and review.** *"In applications, the security guarantees of a KEM only hold under certain conditions (see SP 800-227 [1])."* And: *"As with its other cryptographic algorithm standards, NIST will formally reevaluate this standard every five years."*

**7. The default.** *"NIST recommends using ML-KEM-768 as the default parameter set, as it provides a large security margin at a reasonable performance cost."* And: *"When initially establishing cryptographic protections for data, the strongest possible parameter set should be used."* Table 3: encapsulation keys of 800, 1,184 and 1,568 bytes; ciphertexts of 768, 1,088 and 1,568 bytes; a 32-byte shared secret.

**8. Combining with a classical scheme.** *"However, a combined KEM that includes ML-KEM as a component might not meet IND-CCA2 security."* Guidance on combined KEMs is left to SP 800-227.

**9. Changes from the draft.** *"Based on comments submitted on the draft ML-KEM, domain separation was added to K-PKE.KeyGen to prevent the misuse of keys generated to target one security level from being used for a different security level when saving a key as a seed."*

## Relevance to indelible

- **Keep the halves apart.** ML-KEM protects what is *secret*; ML-DSA and SLH-DSA protect what is *signed* ([[nist-fips-204-ml-dsa-2024]], [[nist-fips-205-slh-dsa-2024]]). **A sealed public record is a signature question; an encrypted consent-bound record is a KEM question.** R1's reading.
- **The encrypted-record half has a deadline the signed half does not.** An adversary who records ciphertext today can read it once a quantum computer exists, whereas a forged signature has to be made after one exists. R1's reading from the standard's framing (claims 2 and 3); the "harvest now" argument is not stated in these words in FIPS 203, and IR 8547 final is where to look for it (batch 2).
- **This bears on Seal and on PC-64's consent records.** Sui's Seal encrypts data under an access policy ([[seal-sui-access-policy-encryption-2026]]); whether its key agreement is post-quantum is open there.
- **The patent clause** (claim 5) is relevant to the CRC's patent-commons thinking: a standards body licensing a selected algorithm's patents for free practice by implementers. Its terms (the license summary) were not read.

## Open questions

- SP 800-227 (recommendations for KEMs, including combined or hybrid KEMs): batch 3.
- The NIST patent license summary and excerpts, at the URL in clause 10, not read.
- Whether Seal's key agreement uses ML-KEM.
