---
node: ietf-post-quantum-rfcs-2026
cluster: post-quantum-transition
themes: [post-quantum, standards-bodies, capture-provenance]
status: analyzed
title: "The IETF's post-quantum RFCs as of November 2026, from the RFC Editor's index, with four read closely: ML-DSA in COSE and JOSE (RFC 9964); Post-Quantum Cryptography for Engineers (RFC 9958: signatures on legal documents must hold for decades); Hybrid Signature Spectrums (RFC 9955); composite ML-DSA in X.509 (RFC 10073)"
author: "Internet Engineering Task Force (various authors)"
url: https://www.rfc-editor.org/rfc-index.xml
source_type: standard
date_published: 2026-11
date_captured: 2026-11-25
epistemic_status: "**Primary.** (1) **The RFC Editor's own index** (rfc-index.xml, fetched 25 November 2026, sha256 prefix fe0e4d1b2dc479f6), searched by title for post-quantum terms; **every RFC number, title, month and status below is copied from it.** A title search can miss an RFC whose title names none of the terms. (2) **Four RFCs fetched as text from rfc-editor.org and read in part:** RFC 9964 (sha256 prefix 8c42035b948301b1): abstract, sections 1, 5, 7 and the COSE registration of ML-DSA-44; RFC 9958 (0e8ffd05dabf5131): abstract and section 7 (timeline) and 13.2 (hybrid authentication); RFC 9955 (c11981c22f80d11d): the passages found by searching 'long-lived' and 'long-term'; RFC 10073 (f3c1a1e2499eec60): header and abstract. **RFC 9881 and RFC 9909 were fetched and not read.** Quotations machine-checked against the four texts combined."
relevance: "Proposal G: whether the formats a sealed record uses (COSE, X.509, CMS) can carry post-quantum signatures today, and what the IETF says about signatures that must hold for decades."
parents: [nist-fips-204-ml-dsa-2024]
children: []
cite_authors: "Prorock, M., & Steele, O."
cite_year: 2026
cite_title: "ML-DSA for JSON Object Signing and Encryption (JOSE) and CBOR Object Signing and Encryption (COSE)"
cite_container: "Request for Comments 9964"
cite_publisher: "Internet Engineering Task Force"
cite_url: "https://www.rfc-editor.org/rfc/rfc9964"
cite_identifier: "RFC 9964"
cite_doi: "10.17487/RFC9964"
cite_type: standard
cite_status: agent-verified
cite_provenance: external
---

# The IETF's post-quantum RFCs

## Summary

**The formats are in place.** By November 2026 the IETF has published standards-track RFCs for carrying ML-DSA, SLH-DSA, ML-KEM and the hash-based schemes in the structures signed records use: X.509 certificates, CMS signed data, and COSE/JOSE.
- **COSE (RFC 9964, May 2026)** registers ML-DSA-44, -65 and -87. **R1 understands C2PA signs its manifests with COSE, but no node read at source in this walk says so**; if it does, the format layer for a post-quantum C2PA signature exists. Not checked.
- **Composite ML-DSA (RFC 10073 and RFC 10082, November 2026)** pairs ML-DSA with RSA, ECDSA, Ed25519 or Ed448 in one signature.
- **RFC 9958** says some signatures must be relied on for decades, legal documents among them, and applies Mosca's model to signatures as well as to encryption.

## The register (from the RFC Editor's index; titles shortened)

| RFC | Date | Status | Subject |
|---|---|---|---|
| 8391 | May 2018 | Informational | XMSS |
| 8554 | Apr 2019 | Informational | LMS |
| 9708 | Jan 2025 | Proposed Standard | HSS/LMS in CMS |
| 9794 | Jun 2025 | Informational | Terminology for PQ/traditional hybrids |
| 9802 | Jun 2025 | Proposed Standard | HSS and XMSS in X.509 |
| 9814 | Jul 2025 | Proposed Standard | SLH-DSA in CMS |
| 9858 | Oct 2025 | Informational | More HSS/LMS parameter sets |
| 9881 | Oct 2025 | Proposed Standard | ML-DSA in X.509 |
| 9882 | Oct 2025 | Proposed Standard | ML-DSA in CMS |
| 9909 | Dec 2025 | Proposed Standard | SLH-DSA in X.509 |
| 9935 | Mar 2026 | Proposed Standard | ML-KEM in X.509 |
| 9936 | Mar 2026 | Proposed Standard | ML-KEM in CMS |
| 9954 | Jul 2026 | Informational | Hybrid key exchange in TLS 1.3 |
| 9955 | Jul 2026 | Informational | Hybrid signature spectrums |
| 9958 | Jun 2026 | Informational | PQC for engineers |
| 9964 | May 2026 | Proposed Standard | ML-DSA in JOSE and COSE |
| 9980 | Jun 2026 | Proposed Standard | PQC in OpenPGP |
| 10024 | Aug 2026 | Proposed Standard | PQ/T hybrid key agreement for TLS 1.3 |
| 10033 | Sep 2026 | Informational | Hash-based signatures: state and backup management |
| 10042 | Aug 2026 | Informational | PQ/T hybrid key exchange with ML-KEM in SSH |
| 10073 | Nov 2026 | Proposed Standard | Composite ML-DSA in X.509 |
| 10082 | Nov 2026 | Proposed Standard | Composite ML-DSA in CMS |

Also in the index: RFC 8708 and 8778 (HSS/LMS in CMS and COSE, 2020), RFC 8784 and 9867 (pre-shared keys in IKEv2), RFC 9941 (an NTRU Prime hybrid for SSH).

## Key claims (with quotes)

**1. ML-DSA in COSE.** RFC 9964 *"specifies JSON Object Signing and Encryption (JOSE) and CBOR Object Signing and Encryption (COSE) serializations for the Module-Lattice-Based Digital Signature Standard (ML-DSA)"*. COSE algorithm ML-DSA-44 is registered with value -48. It repeats FIPS 204's sizes (2,420 to 4,627-byte signatures) and warns: *"ML-DSA may not be suitable for use cases requiring small keys or signatures."*

**2. No pre-hash in COSE.** *"This document does not specify algorithms for use with HashML-DSA as described in Section 5.4 of [FIPS-204]."*

**3. The private key is the seed.** *"Note that priv size is always 32 bytes and that KeyGen_internal is called to produce the expanded private keys"*. And: *"The seed and the private key expanded from the seed require the same level of protection."*

**4. Signatures that must last.** RFC 9958: *"some authentication use cases do require long lifetimes, such as signing firmware or software that will be active for decades, signing legal documents, or signing certificates that will be embedded into hardware devices such as smart cards."* Mosca's model covers signatures too: it assumes *"that signatures will still be relied upon for "x" years after their creation."*

**5. Signature migration is the harder half.** *"In contrast, migrating to post-quantum or PQ/T digital signatures involves broader ecosystem changes, including updates to certificates, certification authorities (CAs), Certificate Management Protocols, HSMs, and trust anchors."*

**6. Hybrid authentication.** *"This property ensures authentication using a PQ/T hybrid scheme as long as at least one component algorithm remains secure."* With separate certificates, *"it may be possible for attackers to take them apart or put them together in unexpected ways, including enabling cross-protocol attacks."*

**7. Past authenticity.** RFC 9955: *"There are also applications where future checks on past authenticity play a role, such as long-lived digital signatures on legal documents."*

**8. Composite ML-DSA.** RFC 10073 *"defines a PQ/T hybrid scheme with concrete instantiations that combine the US NIST Module-Lattice-Based Digital Signature Algorithm (ML-DSA) with traditional algorithms RSASSA-PKCS1-v1_5, RSASSA-PSS, ECDSA, Ed25519, and Ed448."*

## Relevance to indelible

- ⭐ **A post-quantum seal in a COSE envelope is now possible at the format level** (claim 1). Whether C2PA signs with COSE, and has adopted ML-DSA, is to be checked in C2PA's specification; R1 believes it uses COSE but has not read that here.
- **COSE takes pure ML-DSA only** (claim 2), so the pre-hash digest question in [[nist-fips-204-ml-dsa-2024]] does not arise inside COSE; ML-DSA hashes the payload itself.
- **The IETF names the record problem that NIST leaves open** (claims 4 and 7): *"future checks on past authenticity"*. **None of the passages read says how to keep an old signature trustworthy after its algorithm falls.** R1's reading; RFC 9955's and 9958's other sections may, and were not read.
- **A seed as the standard private key** (claim 3) is a standardized seed-to-keypair mapping exposed to applications, which bears on the paper that says Dilithium lacks one ([[baldimtsi-post-quantum-readiness-eddsa-chains-2026]], claim 9).
- **Ed25519 composites exist** (claim 8): an Ed25519 signer, as on Sui, can add ML-DSA in one composite signature in X.509 and CMS.

## Open questions

- Whether C2PA has specified ML-DSA, SLH-DSA or composite signatures; its 2.4 specification is held, and a later version was not checked.
- RFC 10033 (hash-based state and backup management), RFC 9881 and RFC 9909, unread.
- Whether any RFC or ETSI standard addresses renewing trust in old signatures (the RFC Editor's index lists RFC 4998, *Evidence Record Syntax (ERS)*, and RFC 6283, its XML form; neither was read).
