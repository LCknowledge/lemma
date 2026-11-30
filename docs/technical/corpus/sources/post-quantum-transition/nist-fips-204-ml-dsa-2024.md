---
node: nist-fips-204-ml-dsa-2024
cluster: post-quantum-transition
themes: [post-quantum, standards-bodies, evidentiary, key-custody]
status: analyzed
title: "NIST FIPS 204, Module-Lattice-Based Digital Signature Standard (ML-DSA), 13 August 2024: the primary post-quantum signature, effective on publication, believed strongly unforgeable against a large-scale quantum computer, with signatures of 2,420 to 4,627 bytes and a pre-hash variant whose digest must carry the scheme's full collision strength"
author: "National Institute of Standards and Technology"
url: https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf
source_type: standard
date_published: 2024-08-13
date_captured: 2026-11-25
epistemic_status: "**Primary, NIST's own PDF (doi 10.6028/NIST.FIPS.204), fetched 25 November 2026 (sha256 prefix 57239b9f84c03227), 65 pages.** **Read in full: the announcement (clauses 1 to 18), section 1 (purpose, scope, context), section 3 (overview, security properties, hedged and deterministic signing, use of digital signatures, additional requirements), section 4 (parameter sets, Tables 1 and 2) and section 5 (external functions, including 5.4, pre-hash ML-DSA).** **Not read as findings:** the glossary, the internal and auxiliary algorithms (sections 6 to 7) and Appendix D's list of changes from CRYSTALS-Dilithium, beyond its headings. Text extracted with pypdf; quotations machine-checked against the extracted text. Some table cells extracted out of order; the sizes and categories below were read from Table 1 and Table 2 rows that extracted intact."
relevance: "Proposal G, the post-quantum durability of the anchor: the signature standard any long-lived seal will be migrated to, and what it costs in size."
parents: [post-quantum-transition-anchor-durability]
children: []
cite_authors: "National Institute of Standards and Technology"
cite_year: 2024
cite_title: "Module-lattice-based digital signature standard"
cite_container: "Federal Information Processing Standards Publication (FIPS) NIST FIPS 204"
cite_publisher: "U.S. Department of Commerce"
cite_url: "https://doi.org/10.6028/NIST.FIPS.204"
cite_identifier: "NIST FIPS 204"
cite_doi: "10.6028/NIST.FIPS.204"
cite_type: standard
cite_status: agent-verified
cite_provenance: external
---

# FIPS 204: ML-DSA, the primary post-quantum signature

## Summary

**FIPS 204 specifies ML-DSA, a lattice-based digital signature derived from CRYSTALS-Dilithium.** It was published and took effect on 13 August 2024.
- **Its security rests on lattice problems** (Module Learning With Errors), not on factoring or discrete logarithms, and NIST believes it secure against a large-scale quantum computer.
- **Three parameter sets:** ML-DSA-44 (security category 2), ML-DSA-65 (category 3) and ML-DSA-87 (category 5).
- **Signatures are 2,420, 3,309 and 4,627 bytes**; public keys 1,312, 1,952 and 2,592 bytes (Table 2).
- **It is designed to be strongly unforgeable and to support non-repudiation**, the property a signature needs to serve as evidence to a third party.
- **A pre-hash variant (HashML-DSA) signs a digest**, and the digest must carry at least the scheme's own collision strength.
- **The standard is reviewed every five years.**

## Key claims (with quotes)

**1. What it is and what it rests on.** *"The digital signature scheme approved in this standard is the Module-Lattice-Based Digital Signature Algorithm (ML-DSA), which is based on the Module Learning With Errors problem"*. And: *"ML-DSA is believed to be secure, even against adversaries in possession of a large-scale fault-tolerant quantum computer"*.

**2. Strong unforgeability and non-repudiation.** *"In particular, ML-DSA is believed to be strongly unforgeable, which implies that the scheme can be used to detect unauthorized modifications to data and to authenticate the identity of the signatory (one bound to the possession of the private-key)."* And: *"This is known as non-repudiation since the signatory cannot easily repudiate the signature at a later time."* Section 3.1 defines the target: *"ML-DSA is designed to be strongly existentially unforgeable under chosen message attack (SUF-CMA)."*

**3. Where it applies.** *"Either this standard, FIPS 205, FIPS 186-5, or NIST Special Publication 800-208 shall be used in designing and implementing public-key-based signature systems that federal departments and agencies operate or that are operated for them under contract."* And: *"The adoption and use of this standard are available to private and commercial organizations."* It lists *"data storage"* among intended applications.

**4. Effective at once, reviewed every five years.** *"This standard becomes effective immediately upon final publication."* And: *"this standard will be reviewed every five years in order to assess its adequacy."*

**5. Conformance is not security.** *"conformance to this standard does not ensure that a particular implementation is secure."*

**6. A signature means most when bound to an identity.** *"Digital signatures are most useful when bound to an identity. Binding a public key to an identity requires proof of possession of the private key."* And: *"In order for digital signatures to be valid, additional assurances are required, such as assurance of identity and of private key possession."*

**7. The message is hashed together with the public key.** *"To obtain beyond unforgeability (BUFF) properties noted in [14], ML-DSA does not directly sign the message 𝑀 but rather signs a message representative 𝜇 that is obtained by hashing the concatenation of a hash of the public key and 𝑀 ."*

**8. Hedged signing by default.** *"By default, this standard specifies the signing algorithm to use both types of randomness. This is referred to as the “hedged” variant of the signing procedure."* A deterministic variant is permitted, but *"this variant should not be used on platforms where side-channel attacks are a concern and where they cannot be otherwise mitigated."*

**9. Pre-hashing, and the strength the digest must carry.** *"In general, the “pure” ML-DSA version is preferred."* And: *"In order to maintain the same level of security strength when the content is hashed at the application level or using HashML-DSA , the digest that is signed needs to be generated using an approved hash function or XOF (e.g., from FIPS 180 [8] or FIPS 202 [7]) that provides at least 𝜆 bits of classical security strength against both collision and second preimage attacks"*. The footnote: *"Obtaining at least 𝜆 bits of classical security strength against collision attacks requires that the digest to be signed be at least 2𝜆 bits in length."* Table 1 sets 𝜆 at 128, 192 and 256 for the three parameter sets. **R1's arithmetic from those values: a 256-bit digest suffices for ML-DSA-44; ML-DSA-65 needs at least 384 bits and ML-DSA-87 at least 512.**

**10. Key pairs are single-purpose.** *"Agencies are advised that digital signature key pairs shall not be used for other purposes."* For the two variants: *"While a single key pair may be used for both ML-DSA and HashML-DSA signatures, it is recommended that each key pair only be used for one version or the other ."*

## Relevance to indelible

- **This is the signature a long-lived seal would migrate to.** The ratified draft node holds NIST's view that hash functions age far better than public-key signatures ([[post-quantum-transition-anchor-durability]]). **FIPS 204 is the signature half's answer, and it has been in force since August 2024** (claim 4).
- ⭐ **The size cost is concrete.** A signature of 2,420 to 4,627 bytes and a public key of 1,312 to 2,592 bytes per seal (Table 2). For a record that seals every frame or every sensor reading, that is the size to budget. R1's reading; no comparison with today's signatures is made here, because none was read at source.
- ⭐ **Pre-hashing ties the hash to the signature's strength** (claim 9). A record that is hashed first and the hash signed, as capture-provenance systems commonly do, keeps ML-DSA-65's strength only if the digest is at least 384 bits. **A 256-bit digest under ML-DSA-65 or ML-DSA-87 lowers the whole seal to the digest's strength.** This bears directly on Sui's choice of ML-DSA-65 accounts ([[sui-quantum-ready-post-quantum-accounts-2026]]), whose digest length is not recorded there.
- **Non-repudiation and identity binding are the evidentiary hinge** (claims 2 and 6). The standard says a signature is evidence to a third party only with assurance of identity and of key possession, which it hands to SP 800-89. That is Duranti's point that a signer answers for formation, in the standards body's own terms ([[duranti-diplomatics-part-3-1990]]).
- **Conformance is not security** (claim 5), the same distinction as EMVA 1288's self-certification and C2PA's conformance program.

## Open questions

- SP 800-89 (assurances of identity and key possession) was not read.
- Whether C2PA or any capture-provenance specification names ML-DSA, and with what digest; to be checked in batch 4 with the IETF's certificate RFCs.
- The five-yearly review: whether a review of FIPS 204 has begun (due by August 2029 at the latest, R1's arithmetic).
- Appendix D's changes from the draft were not read.
