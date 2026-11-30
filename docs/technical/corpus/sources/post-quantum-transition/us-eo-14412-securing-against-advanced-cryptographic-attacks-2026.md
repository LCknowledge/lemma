---
node: us-eo-14412-securing-against-advanced-cryptographic-attacks-2026
cluster: post-quantum-transition
themes: [post-quantum, regulatory]
status: analyzed
title: "Executive Order 14412 of 22 June 2026, Securing the Nation Against Advanced Cryptographic Attacks (91 FR 38483): federal high value assets and high impact systems must use PQC for key establishment by 31 December 2030 and for digital signatures by 31 December 2031; a proposed FAR rule to require covered contractors to comply with NIST's FIPS, PQC included, by 31 December 2030; national security systems excluded"
author: "Executive Office of the President"
url: https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks
source_type: legal
date_published: 2026-06-25
date_captured: 2026-11-25
epistemic_status: "**Primary, the Federal Register's printing (91 FR 38483 to 38486, FR Doc. 2026-12909), PDF from govinfo.gov, fetched 25 November 2026 (sha256 prefix b444eef342ad85f3), read in full.** The Federal Register API returned this as the one presidential document matching '14412'. The Compilation of Presidential Documents copy (DCPD-202600417, sha256 prefix 2bcfc7189acefb09) was also fetched and not compared line by line. **What an order directs is not what has been done**: whether the deadlines and rules it orders have been met or issued is not recorded here, except OMB's memorandum ([[omb-m-26-15-pqc-migration-2026]]). Quotations machine-checked."
relevance: "Proposal G: the binding federal dates, at their source, which Sui's post and IR 8547 both report."
parents: [nist-ir-8547-final-pqc-transition-2026]
children: []
cite_authors: "Executive Office of the President"
cite_year: 2026
cite_date: "2026, June 25"
cite_title: "Securing the Nation against advanced cryptographic attacks (Executive Order 14412)"
cite_container: "Federal Register, 91(121), 38483–38486"
cite_url: "https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks"
cite_identifier: "Executive Order 14412; FR Doc. 2026-12909"
cite_type: legal
cite_status: agent-verified
cite_provenance: external
---

# Executive Order 14412: the federal PQC deadlines

## Summary

**Signed 22 June 2026, printed in the Federal Register on 25 June.** It makes the post-quantum transition federal policy and sets dates.
- **High value assets and high impact systems** (excluding national security systems): **PQC key establishment by 31 December 2030; PQC digital signatures by 31 December 2031.** OMB was to issue guidance requiring this within 90 days.
- **Contractors:** within 180 days, a proposed rule amending the Federal Acquisition Regulation **to require covered contractors to comply with NIST's FIPS, including the PQC ones, by 31 December 2030.**
- **A cryptographic bill of materials**: CISA, with NIST, to publish minimum elements within 270 days.
- **Faster module validation:** NIST to revise the Cryptographic Module Validation Program within 180 days.
- **The stated reason:** quantum computers and "collect now, decrypt later".

## Key claims (with quotes)

**1. Why.** *"The advent of large-scale quantum computers, particularly in the hands of adversaries, will pose a significant threat to widely used cryptographic security systems."* And: *"Ongoing cyber activity against our Nation also presents the risk of adversaries collecting United States information now, and decrypting it later once large-scale quantum computers are operational."*

**2. Policy.** To execute *"the transition of Federal information systems to National Institute of Standards and Technology (NIST)-approved Federal Information Processing Standards (FIPS) for Post-Quantum Cryptography (PQC), and to assist critical infrastructure owners and operators with their transitions."*

**3. The deadlines.** OMB's guidance must require each agency to *"(ii) transition all HVAs and high impact systems to use PQC for key establishment by December 31, 2030; (iii) transition all HVAs and high impact systems to use PQC for digital signatures by December 31, 2031"*, reviewing inventories *"excluding National Security Systems"*.

**4. Contractors.** The FAR Council shall propose a rule *"to require covered contractors to comply by December 31, 2030, with NIST’s FIPS, including all applicable FIPS incorporating PQC compliant algorithms."*

**5. A cryptographic bill of materials.** CISA, with NIST, shall publish *"the minimum elements for a cryptographic bill of materials. These elements shall enable the automated assessment of the cryptographic assets utilized by a hardware or software element."*

**6. Abroad.** The Secretary of State is to *"engage foreign governments and industry groups in key countries to encourage their transition to PQC algorithms standardized by NIST."*

**7. Limits.** *"This order shall be implemented consistent with applicable law and subject to the availability of appropriations."* It *"is not intended to, and does not, create any right or benefit"* enforceable by any party.

## Relevance to indelible

- **The dates Sui and IR 8547 report are confirmed at the source** (claim 3; [[sui-quantum-ready-post-quantum-accounts-2026]], [[nist-ir-8547-final-pqc-transition-2026]]).
- ⭐ **The contractor clause reaches any venture that sells to federal agencies** (claim 4). R1's reading: if the rule is made as ordered, a capture or records product sold to an agency would need FIPS-compliant, PQC-capable cryptography by the end of 2030. Whether the rule has been proposed was not checked.
- **The order speaks to systems, not to records already signed.** Nothing in it addresses signatures made before the deadlines, the question IR 8547 also leaves open.
- **A cryptographic bill of materials** (claim 5) is a record of which cryptography a product uses; R1 notes it as a neighbor to a capture record's statement of its own process.

## Open questions

- Whether the FAR proposed rule (due about December 2026) and CISA's CBOM guidance (due about March 2027) have been issued.
