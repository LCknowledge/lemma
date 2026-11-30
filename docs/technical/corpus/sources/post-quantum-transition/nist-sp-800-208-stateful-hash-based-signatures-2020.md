---
node: nist-sp-800-208-stateful-hash-based-signatures-2020
cluster: post-quantum-transition
themes: [post-quantum, standards-bodies, key-custody, anchor-vs-reach]
status: analyzed
title: "NIST SP 800-208 (October 2020), Recommendation for Stateful Hash-Based Signature Schemes (LMS, HSS, XMSS, XMSS^MT): quantum-resistant signatures that rest on hashes alone, approved since 2020, for long-lived uses that cannot change scheme later; every signature must use a fresh one-time key, signing only in non-exportable hardware, and revocation is hard"
author: "David Cooper, Daniel Apon, Quynh Dang, Michael Davidson, Morris Dworkin, Carl Miller (NIST)"
url: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-208.pdf
source_type: standard
date_published: 2020-10-29
date_captured: 2026-11-25
epistemic_status: "**Primary, NIST's own PDF (doi 10.6028/NIST.SP.800-208), fetched 25 November 2026 (sha256 prefix 9ac6bee3da878e88), 59 pages.** **Read in full:** section 1 (introduction, intended applications, maintenance of state), section 7 (distributed multi-tree signatures, its opening), section 8 (conformance) and section 9 (security considerations: key reuse, hash collisions, revocation). **Not read:** the glossary, section 3's general discussion and sections 4 to 6 (parameter sets and algorithms), 7.1 and 7.2's algorithms. The CSRC page gives Final 10/29/20. Quotations machine-checked; exponents extracted flat (2^96, 2^128)."
relevance: "Proposal G: the other hash-only signature NIST approves, and the operational price of using it for a long-lived anchor."
parents: [nist-fips-205-slh-dsa-2024]
children: []
cite_authors: "Cooper, D. A., Apon, D. C., Dang, Q. H., Davidson, M. S., Dworkin, M. J., & Miller, C. A."
cite_year: 2020
cite_title: "Recommendation for stateful hash-based signature schemes"
cite_container: "NIST Special Publication (SP) 800-208"
cite_publisher: "National Institute of Standards and Technology"
cite_url: "https://doi.org/10.6028/NIST.SP.800-208"
cite_identifier: "NIST SP 800-208"
cite_doi: "10.6028/NIST.SP.800-208"
cite_type: standard
cite_status: agent-verified
cite_provenance: external
---

# SP 800-208: stateful hash-based signatures

## Summary

**SP 800-208 approves LMS and XMSS and their multi-tree forms (HSS, XMSS^MT)**, hash-based signatures that NIST has allowed since October 2020, four years before FIPS 204 and 205.
- **Security rests only on hashes**, which NIST believes quantum computers will not break.
- **Each signature uses a one-time key that must never be used again**; reuse lets an attacker forge.
- **So signing is confined to hardware modules** (FIPS 140 Level 3 or higher) that never export the private key and record each use in non-volatile memory before releasing a signature.
- **Intended for long-lived uses that cannot change scheme later**, such as firmware for devices in use for decades; not for general use.
- **Backup means extra keys, not copies**: copying a stateful key risks reuse.

## Key claims (with quotes)

**1. What it rests on.** *"The security of the stateful HBS schemes in this publication depends only on the security of the underlying hash functions—in particular, the infeasibility of finding a preimage or a second preimage—and it is believed that the security of hash functions will not be broken by the development of large-scale quantum computers"*.

**2. Who it is for.** *"Stateful HBS schemes are not suitable for general use because they require careful state management that is often difficult to assure"*. They are for applications where *"1) it is necessary to implement a digital signature scheme in the near future; 2) the implementation will have a long lifetime; and 3) it would not be practical to transition to a different digital signature scheme once the implementation has been deployed."* And: *"Some constrained devices that will be deployed in the near future will be in use for decades."*

**3. Reuse is fatal.** *"If an attacker were able to obtain digital signatures for two different messages that were created using the same OTS key, then it would become computationally feasible for that attacker to forge signatures on arbitrary messages"*.

**4. Hardware only, no export.** *"This recommendation requires that key and signature generation be performed in hardware cryptographic modules that do not allow secret keying material to be exported, even in encrypted form."* The module *"shall store the incremented leaf index value in nonvolatile storage before exporting a signature value or accepting another request to sign a message."*

**5. Why that is hard.** *"With many operating systems, simply writing the update to a file is not sufficient because the write operation will be cached with the actual write to non-volatile memory occurring later."*

**6. Backup by more keys.** *"However, in the case of stateful HBS schemes, simply copying the private key would create a risk of OTS key reuse."* The worked example: two modules, at most 10,000 signatures over the key's life, bottom-level keys signed by one top-level key; *"all of the bottom-level keys should be generated up front as part of the initial key generation ceremony."*

**7. The signer and collisions.** Randomized hashing stops outsiders finding collisions, but *"does not, however, impact the ability of a signer to create a generic collision since the signer, knowing the private key, can choose the random value to prepend to the message."* With the 192-bit hashes, *"one trade-off for the use of 192-bit hash functions in LMS and XMSS is the weakening of the verifier’s assurance that the signer will not be able to change the message once the signature is revealed."*

**8. Revocation.** *"In practice, however, procedures for revocation that are timely, efficient, and robust are often difficult to implement."*

## Relevance to indelible

- **An approved hash-only signature has existed since 2020.** For an anchor that signs rarely, from one place, with a known lifetime count, SP 800-208 fits its own stated profile (claim 2). IR 8547 final lists LMS/HSS and XMSS/XMSS^MT among the approved post-quantum signatures at categories 3 and 5 ([[nist-ir-8547-final-pqc-transition-2026]]).
- ⚠ **The operational burden is the cost** (claims 4 to 6): non-exportable hardware, durable state before every signature, backup by extra keys made in a ceremony. **R1's reading:** a sensor that seals at capture would need that hardware and that discipline on the device; a central anchor key is the easier fit.
- 🚨 **The signer's later repudiation again** (claim 7). Like FIPS 205's message-binding gap, the signer, and only the signer, can find two messages with one signature, more easily with 192-bit hashes. **For evidence, the 256-bit sets keep that assurance stronger.** R1's reading.

## Open questions

- Sections 4 to 6 (the parameter sets and sizes) were not read.
- Whether any capture-provenance or ledger system uses LMS or XMSS.
