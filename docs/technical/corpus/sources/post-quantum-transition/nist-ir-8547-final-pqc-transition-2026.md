---
node: nist-ir-8547-final-pqc-transition-2026
cluster: post-quantum-transition
themes: [post-quantum, standards-bodies, regulatory, anchor-vs-reach]
status: analyzed
title: "NIST IR 8547 (final, October 2026), Transition to Post-Quantum Cryptography Standards: every quantum-vulnerable signature and key-establishment scheme, EdDSA included, deprecated after 2030 and disallowed under NIST standards after 2035; high-impact federal systems must use PQC key establishment by 31 December 2030 and PQC signatures by 31 December 2031; hash functions significantly less vulnerable; nothing said about signatures made before disallowance"
author: "Dustin Moody, Ray Perlner, Andrew Regenscheid, Angela Robinson, David Cooper (NIST)"
url: https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
source_type: report
date_published: 2026-10-27
date_captured: 2026-11-25
epistemic_status: "**Primary, NIST's own PDF (doi 10.6028/NIST.IR.8547), fetched 25 November 2026 (sha256 prefix 3049cdfdd7c20417), 34 pages, read in full through section 4 and the reference entries for EO 14412 and EO 14306; the glossary was searched, not read line by line.** The publication date is from the CSRC page (fetched the same day, sha256 prefix 8f3d7cfa3dad68de): 'Document History: 11/12/24: IR 8547 (Draft); 10/27/26: IR 8547 (Final)'; the report itself says 'October 2026' and 'Approved by the NIST Editorial Review Board on 2026-10-21'. The draft's CSRC page now marks it withdrawn. **The tables extracted with pypdf in reading order and were read as rendered rows; Table 4's RSA row extracted out of place and is read from its position under SP 800-56B.** **For comparison, the draft (sha256 prefix bed27fff9520b6e0) was fetched and its Table 2 and section 4.1.3 read.** Executive Order 14412, OMB M-26-15, NSM-10, SP 800-131A and SP 800-57 were not read; what this report says of them is NIST's account. Quotations machine-checked against the extracted text."
relevance: "Proposal G: the dates that bind, from NIST's final text, and the successor to the ratified draft node the corpus has relied on since September."
parents: [post-quantum-transition-anchor-durability]
children: []
cite_authors: "Moody, D., Perlner, R., Regenscheid, A., Robinson, A., & Cooper, D."
cite_year: 2026
cite_title: "Transition to post-quantum cryptography standards"
cite_container: "NIST Internal Report (IR) NIST IR 8547"
cite_publisher: "National Institute of Standards and Technology"
cite_url: "https://doi.org/10.6028/NIST.IR.8547"
cite_identifier: "NIST IR 8547"
cite_doi: "10.6028/NIST.IR.8547"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# NIST IR 8547, final: the transition and its dates

## Summary

**The final IR 8547 (27 October 2026) is NIST's plan for moving from quantum-vulnerable public-key cryptography to the post-quantum standards.** It replaces the November 2024 draft.
- **The NIST dates:** every quantum-vulnerable signature scheme (ECDSA, EdDSA, RSA) and key-establishment scheme (finite-field and elliptic-curve Diffie-Hellman and MQV, RSA) is **deprecated after 2030 and disallowed under NIST standards and guidelines after 2035**, at every strength.
- **Earlier federal deadlines:** under Executive Order 14412 and OMB M-26-15, high value assets and high impact systems must use **post-quantum key establishment by 31 December 2030 and post-quantum signatures by 31 December 2031.**
- **The overall target stays 2035** (National Security Memorandum 10).
- **Hash functions and other symmetric primitives are significantly less vulnerable** and NIST does not expect to transition away from them; SHA-1 and the 112-bit symmetric standards go in 2030.
- **The approved post-quantum signatures:** ML-DSA, SLH-DSA, and the stateful LMS/HSS and XMSS/XMSS^MT; a Falcon-based FIPS is in development. **The approved KEM:** ML-KEM; HQC is selected and its FIPS in development.
- ⚠ **What the report does not say:** what becomes of signatures made with a scheme before it is disallowed, beyond defining "legacy use".

## Key claims (with quotes)

**1. The NIST timeline.** *"NIST will deprecate quantum-vulnerable public-key cryptography after 2030 and disallow its use under NIST standards and guidelines after 2035."* For signatures: *"NIST will instead deprecate all quantum-vulnerable digital signature algorithms after 2030 and disallow their use under NIST standards and guidelines after 2035."* Table 2 gives ECDSA (≥ 112 bits), **EdDSA (≥ 128 bits)** and RSA (≥ 112 bits) each as *"Deprecated after 2030"* and *"Disallowed after 2035"*.

**2. The earlier federal deadlines.** *"These systems must adopt post-quantum cryptography for key establishment by December 31, 2030, and for digital signatures by December 31, 2031."* The systems are high value assets and high impact systems, and *"Agencies must give the same priority to other systems with highly sensitive data or that are likely to be particularly vulnerable to attack by a cryptanalytically relevant quantum computer."* The window *"does not alter the earlier deadlines that apply to high value assets, high impact systems, and other high-sensitivity federal systems under EO 14412 and OMB M-26-15."*

**3. 2035 remains the overall goal.** *"National Security Memorandum 10 [NSM10] established 2035 as the target for completing the federal migration to post-quantum cryptography. That overall goal remains in place."*

**4. How long transitions take.** *"Historically, the journey from algorithm standardization to full integration into information systems can take 10 to 20 years."* And: *"Organizations should treat the migration to PQC as a current operational priority, beginning with cryptographic inventories, migration planning, and early deployments of PQC-enabled products and services."*

**5. The status words.** *"Deprecated means that the algorithm and key length/strength may be used, but there is some security risk."* *"Disallowed means that the algorithm, key length/strength, parameter set, or scheme is no longer allowed for the stated purpose."* And: *"Legacy use means that the algorithm, scheme, or parameter set may only be used to process already protected information (e.g., to decrypt ciphertext data or to verify a digital signature)."*

**6. Signatures and "harvest now, decrypt later".** *"While signatures are not vulnerable to HNDL attacks, transitioning to post-quantum signatures is also urgent due to the longer duration and greater complexity of the transition process and the need for a greater number of parties to coordinate."* For authentication: *"an authentication system remains secure as long as the cryptographic algorithms and keys used to perform the authentication are secure when the authentication is performed."*

**7. Devices that cannot be updated.** *"When this is the case, it is important for the devices to be designed to require quantum-resistant signatures on the executable code if there is a risk that the devices will still be in use after cryptanalytically relevant quantum computers become available."*

**8. Document signing is named, without a rule of its own.** *"Email, PDF files, and document signing employ digital signatures to verify the authenticity and integrity of electronic communications and documents."*

**9. Hybrid and dual signatures.** *"When used, hybrid solutions are typically expected to be temporary measures that lead to a second transition to cryptographic tools that use only PQC algorithms."* And: *"Existing NIST standards and guidelines accommodate their use provided that at least one component digital signature algorithm is NIST-approved."*

**10. Symmetric cryptography and hashes.** The symmetric standards, hash functions included, *"are significantly less vulnerable to known quantum attacks than the public-key cryptography standards in SP 800-56A, SP 800-56B, and FIPS 186."* And: *"NIST does not expect to need to transition away from these standards as part of the PQC migration."* Table 8 gives SHA-256 collision security category 2 and preimage category 5; SHA-512 category 5 for both. SHA-1 *"will be disallowed for use in FIPS-validated cryptographic modules after 2030."*

**11. Pre-hashing.** *"the digest algorithm used to perform the pre-hashing must provide the at least the same classical security strength as the ML-DSA or SLH-DSA parameter set."* (The doubled "the at least" is NIST's.)

**12. Stateful hash-based signatures.** *"The security of these schemes relies on the signer to ensure that no individual OTS key is ever used to sign more than one message."* They *"are not intended for general use but may be useful for applications like software and firmware signing."*

**13. What is coming.** *"NIST is developing a FIPS that specifies a digital signature algorithm derived from FALCON as an additional alternative to these standards."* And: *"NIST selected HQC as an alternative to ML-KEM [NISTIR8545]. A FIPS that specifies HQC-KEM is under development."* NIST *"has no current plans to select any additional KEMs for standardization, although that could change in the future."*

**14. The order.** The reference list gives Executive Order 14412 as *"Executive Order on Securing the Nation Against Advanced Cryptographic Attacks"*, dated June 22, 2026 (DCPD-202600417).

## Against the draft, and against the nodes that cite it

- **The draft and the final differ on the timeline.** **R1's comparison of the two Table 2s:** the draft deprecated only the 112-bit signatures after 2030 and listed EdDSA and the ≥ 128-bit ECDSA and RSA as *disallowed after 2035* only. **The final deprecates every quantum-vulnerable signature after 2030, at every strength, EdDSA included** (claim 1). The draft's tables did not extract when the ratified node was written, so that node recorded no dates.
- **The ratified node's central sentence holds in the final.** [[post-quantum-transition-anchor-durability]] rests on the draft's statement that the symmetric standards, hashes included, are significantly less vulnerable than public-key cryptography. **The final says the same** (claim 10), adding AEADs to the list and references after each family. **No statement of the ratified node is contradicted by the final.**
- ⚠ **A form defect in the ratified node, for the Steward.** Its section 1 blockquote gives the draft's sentence with the source's em dashes turned into commas and words set in bold without saying emphasis was added. The words are the source's; the punctuation is not. House style keeps captured quotations verbatim, punctuation included. **R1 has not edited the ratified node; re-ratification is the Steward's.**
- **Sui's post reports these dates correctly** ([[sui-quantum-ready-post-quantum-accounts-2026]], claim 5): deprecation by 2030, disallowance by 2035, and the earlier 2030 and 2031 deadlines for sensitive federal systems.
- **Baldimtsi et al. attribute different wording to NIST** ([[baldimtsi-post-quantum-readiness-eddsa-chains-2026]], claim 10): that NIST's guidance *"recommends that systems managing long-lived secrets begin transitioning by 2030"* and *"mandates full migration for embedded and national security systems by 2035"* (the paper's words). They cite an NCCoE page, not this report, and that page was not read. **IR 8547 says neither in those words.** Recorded as the authors' summary, not checked at its source; not logged as a fabrication.

## Relevance to indelible

- ⭐ **EdDSA, the scheme Sui signs with, is on NIST's list: deprecated after 2030, disallowed after 2035** (claim 1). NIST's standards bind federal systems, not Sui. **R1's reading:** a federal or regulated party relying on a record anchored by EdDSA signatures will, after 2035, be relying on a scheme its own standards disallow.
- 🚨 **The report is silent on old signatures, which is the record question.** It defines "legacy use" as processing already-protected information, *"to verify a digital signature"* among its examples (claim 5), **and then assigns no scheme to legacy use in Table 2.** Whether verifying a pre-2035 EdDSA signature after 2035 counts as legacy use, and on what evidence a verifier should accept it, is not said. **That is the exact question the ratified node left open (what happens to an old anchor), and NIST's final text does not answer it.**
- **"Secure when performed" does not carry over to records.** NIST lets authentication keep classical algorithms until a quantum computer exists, because authentication is judged at the moment it happens (claim 6). **A record is judged later, by whoever checks it.** R1's reading: a seal is closer to a signed document (claim 8) than to a login, and the report gives signed documents no rule of their own.
- **The hash half holds** (claim 10). SHA-256 keeps preimage category 5 and collision category 2. For a record checked by matching bytes to a published digest, that is the property that counts. With the pre-hash rule (claim 11), a 256-bit digest suits ML-DSA-44 and SLH-DSA at 128 bits, not stronger sets ([[nist-fips-204-ml-dsa-2024]]).
- **Devices that cannot be updated must require post-quantum signatures from the start** if they may outlive the transition (claim 7). R1's reading: a sensor that seals at capture and stays in the field for a decade is such a device.

## Open questions

- Executive Order 14412 and OMB M-26-15 at their sources (batch 4).
- SP 800-131A's revision, where NIST says the detailed schedules will go; whether it assigns legacy use for verifying old signatures.
- Whether any archival or long-term-signature standard (for example, re-timestamping) addresses signatures made before disallowance; not in this report.
- The NCCoE crypto-agility page that Baldimtsi et al. cite.
