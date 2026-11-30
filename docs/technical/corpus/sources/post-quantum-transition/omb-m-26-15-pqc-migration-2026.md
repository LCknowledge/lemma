---
node: omb-m-26-15-pqc-migration-2026
cluster: post-quantum-transition
themes: [post-quantum, regulatory]
status: analyzed
title: "OMB Memorandum M-26-15 (24 June 2026), Execution of the Migration to Post-Quantum Cryptography: five phases from discovery (2026 to 2027) to key establishment (by 2030), signatures (2031) and full migration (2035); plans aligned with IR 8547; its technical appendix gives ML-DSA signatures as about 1 to 2 KB, against FIPS 204's 2,420 to 4,627 bytes, and says symmetric-key protocols should be avoided, against IR 8547"
author: "Russell T. Vought, Director, Office of Management and Budget"
url: https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf
source_type: legal
date_published: 2026-06-24
date_captured: 2026-11-25
epistemic_status: "**Primary, OMB's own PDF from whitehouse.gov (linked from OMB's memoranda page), fetched 25 November 2026 (sha256 prefix 515af70472d3a4a2), 11 pages, read in full.** The PDF is a scan with OCR text, with some OCR errors in the header and footnotes; no quotation is taken from those. **It binds federal agencies, not others, and excludes national security systems.** Quotations machine-checked."
relevance: "Proposal G: how the order is carried out, with phases and dates; and two places where the federal guidance and NIST's own texts disagree."
parents: [us-eo-14412-securing-against-advanced-cryptographic-attacks-2026]
children: []
cite_authors: "Vought, R. T."
cite_year: 2026
cite_date: "2026, June 24"
cite_title: "Execution of the migration to post-quantum cryptography (M-26-15)"
cite_container: "Memorandum for the heads of executive departments and agencies"
cite_publisher: "Office of Management and Budget"
cite_url: "https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf"
cite_identifier: "OMB M-26-15"
cite_type: legal
cite_status: agent-verified
cite_provenance: external
---

# OMB M-26-15: how agencies migrate

## Summary

**OMB's implementation of Executive Order 14412**, issued two days after it.
- **Objective:** mitigate as much quantum risk as feasible by 31 December 2030; plans due 120 days after the memo.
- **Five phases:** discovery (2026 to 2027); pilots (2027 to 2028); PQC key establishment for priority systems (2028 to 2030); PQC signatures for them (2031); everything else by 2035.
- **Priority:** high impact systems, high value assets, highly sensitive data, and systems with *data expected to remain mission-sensitive in 2030*.
- **Plans must align with IR 8547.**
- **Technical appendix:** algorithm notes, hybrid designs, TLS 1.3 by 2 January 2030, cryptographic agility, a cryptographic bill of materials, zero trust.
- ⚠ **Two statements disagree with NIST's own texts** (below).

## Key claims (with quotes)

**1. The objective.** *"Agencies must execute a prioritized migration of cryptographic systems used in information systems that they own or operate with the objective of mitigating as much quantum risk as feasible by December 31, 2030."*

**2. The threat as OMB states it.** *"A CRQC is not yet known to exist, but steady advancements in the quantum computing field may yield a CRQC in the coming decade."* And a CRQC *"could take control of or impersonate devices, systems, and people."*

**3. The phases.** *"Phase 4 (Signature Migration – 2031): The signature migration phase should migrate to the use of PQC for digital signatures all HVAs, high impact systems, systems with highly sensitive data"*. And: *"Phase 5 (Full Migration – 2035): The final phase should focus on completing the migration of remaining systems with consideration based on risk assessment and the availability of commercial offerings by 2035."*

**4. Alignment.** *"Agencies must align their plans with NIST Internal Report (IR) 8547, Transition to Post-Quantum Cryptography Standards, or successor document."*

**5. Systems that cannot migrate.** *"Systems incapable of supporting PQC or hybrid cryptography must be identified and given priority for replacement or decommissioning."*

**6. The algorithm notes.** ML-DSA: *"~1–2 KB signatures can strain bandwidth in certain use cases."* SLH-DSA: *"Hash-based approach, robust fallback independent of lattice/code assumptions."* and *"Larger signatures (tens of KB), slower signing."*

**7. Symmetric cryptography.** Beneath its table of quantum-vulnerable algorithms: *"Symmetric-key-based protocols should also be avoided."*

**8. Hybrid signatures.** *"A hybrid signature involves creating two distinct signatures on the same data—one with a traditional algorithm and one with a PQC algorithm."* The verifier *"must validate both signatures for the data to be considered authentic."* Hybrid is *"an intricate and resource-intensive stopgap."*

**9. Long-lived data.** *"Agencies must prioritize identifying and re-encrypting long-lived sensitive data using keys protected by PQC mechanisms."* And for devices: *"Cryptographic device attestation, often rooted in a Trusted Platform Module (TPM), must be migrated to PQC algorithms to prevent device spoofing."*

## Against NIST's texts, recorded and not resolved

- **ML-DSA's size.** OMB gives *"~1–2 KB signatures"* (claim 6). **FIPS 204's Table 2 gives 2,420, 3,309 and 4,627 bytes** ([[nist-fips-204-ml-dsa-2024]]), and RFC 9964 repeats them. OMB's figure is below the smallest. R1 does not know OMB's basis; it may mean public keys (1,312 to 2,592 bytes), but the memo says signatures.
- **Symmetric cryptography.** OMB says symmetric-key protocols *"should also be avoided"* (claim 7). **IR 8547 final says NIST does not expect to transition away from its symmetric standards** ([[nist-ir-8547-final-pqc-transition-2026]], claim 10), and the memo itself says plans must align with IR 8547 (claim 4). The sentence may mean something narrower than it says; it is not explained. **Both are recorded; neither is resolved here.**
- **The memo cites the IR 8547 draft** (footnote 14 points to the `ipd` page), four months before the final.

## Relevance to indelible

- **Re-encryption is required for long-lived data; re-signing is not mentioned** (claim 9). The memo treats old *ciphertext* as a liability to renew and says nothing of old *signatures*, which is the record question again.
- **Device attestation must move to PQC** (claim 9). R1's reading: a sensor that attests its identity at capture is in that category.
- The phrase *"data expected to remain mission-sensitive in 2030"* is the memo's test for priority. A record meant to be evidence for decades meets the spirit of that test on the signature side, though the memo applies it to confidentiality.

## Open questions

- OMB's basis for the ML-DSA size and the symmetric-key sentence.
