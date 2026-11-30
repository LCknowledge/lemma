---
node: nist-ir-8545-hqc-selection-and-fn-dsa-status-2025
cluster: post-quantum-transition
themes: [post-quantum, standards-bodies]
status: analyzed
title: "NIST IR 8545 (March 2025), Status Report on the Fourth Round of the NIST Post-Quantum Cryptography Standardization Process, read with NIST's HQC release and its PQC project page: HQC selected as the backup KEM on code-based mathematics, its final standard expected in 2027; FN-DSA (Falcon) and HQC both still in standardization; no draft FIPS for either found at NIST on 25 November 2026"
author: "Gorjan Alagic et al. (NIST)"
url: https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8545.pdf
source_type: report
date_published: 2025-03-11
date_captured: 2026-11-25
epistemic_status: "**Three NIST primaries, fetched 25 November 2026.** (1) **IR 8545** (doi 10.6028/NIST.IR.8545; sha256 prefix d802f4849a52d180; 34 pages): **read** section 1, section 2.3 (selection) with the end of 2.2 (HQC's patent statement), and section 4 (conclusion); **not read:** section 3's summaries of the four candidates. (2) **NIST news release, 'NIST Selects HQC as Fifth Algorithm for Post-Quantum Encryption', 11 March 2025** (sha256 prefix 21e84ad995288c34), read in full. (3) **CSRC's Post-Quantum Cryptography project page** (sha256 prefix 4b884fbcb13f3ffa), its overview read. **On FN-DSA and HQC drafts:** csrc.nist.gov/pubs/fips/206/ipd, /fips/206/final and /fips/207/ipd returned 404; CSRC's FIPS listing shows only final FIPS; its search pages render by script. **So R1 found no draft, which is not proof that none exists.** Quotations machine-checked against the three texts combined."
relevance: "Proposal G: what the backups are and when they arrive. HQC backs up the secrecy half; FN-DSA would add a smaller lattice signature."
parents: [nist-first-pqc-standards-release-2024]
children: []
cite_authors: "Alagic, G., Bros, M., Ciadoux, P., Cooper, D., Dang, Q., Dang, T., Kelsey, J., Lichtinger, J., Liu, Y.-K., Miller, C., Moody, D., Peralta, R., Perlner, R., et al."
cite_year: 2025
cite_title: "Status report on the fourth round of the NIST post-quantum cryptography standardization process"
cite_container: "NIST Internal Report (IR) NIST IR 8545"
cite_publisher: "National Institute of Standards and Technology"
cite_url: "https://doi.org/10.6028/NIST.IR.8545"
cite_identifier: "NIST IR 8545"
cite_doi: "10.6028/NIST.IR.8545"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# HQC selected; FN-DSA and HQC still in standardization

## Summary

- **HQC was selected in March 2025** as the second post-quantum KEM, a backup to ML-KEM built on error-correcting codes rather than lattices.
- **NIST expected a draft in about a year and a final in 2027.** IR 8547 final (October 2026) still says the HQC FIPS is *under development*.
- **The other fourth-round KEMs are out:** SIKE was broken; BIKE and Classic McEliece were not selected (McEliece may follow an ISO standard later).
- **FN-DSA (Falcon):** the March 2025 release said a draft FIPS 206 *"will be released shortly"*; IR 8547 final (October 2026) says NIST *is developing* it. **R1 found no draft on NIST's site on 25 November 2026.**
- **ML-KEM stays the recommended choice**; HQC is the fallback.

## Key claims (with quotes)

**1. HQC's role.** *"NIST has chosen a new algorithm for post-quantum encryption called HQC, which will serve as a backup for ML-KEM, the main algorithm for general encryption."* And: *"HQC is not intended to take the place of ML-KEM, which will remain the recommended choice for general encryption"*.

**2. Why a different mathematics.** *"While the ML-KEM algorithm is built around a mathematical idea called structured lattices, the HQC algorithm is built around another concept called error-correcting codes, which have been used in information security for decades."* Moody: *"it’s essential to have a fallback in case ML-KEM proves to be vulnerable."*

**3. When.** *"NIST plans to issue a draft standard incorporating the HQC algorithm in about a year, with a finalized standard expected in 2027."* IR 8545: *"NIST will create a draft standard based on HQC and post it for public comment. After the comments are adjudicated, NIST will publish a final version in approximately two years."*

**4. Why HQC over BIKE.** *"NIST does not consider the DFR analysis for BIKE to be as mature as that for HQC."* And: *"Given the critical need for strong IND-CCA2 security in a general-purpose KEM, HQC was selected for standardization."*

**5. Classic McEliece.** *"However, Classic McEliece is no longer under consideration for standardization as part of the current NIST PQC Standardization Process."* NIST *"may consider developing a standard for Classic McEliece based on the ISO standard"* once ISO finishes.

**6. HQC's patents.** The holders *"agreed to grant to any interested party on a worldwide basis a non-exclusive license for the purpose of implementing the standard without compensation"*.

**7. FN-DSA, as of March 2025.** *"A draft of the fourth standard, built around the FALCON algorithm, also concerns digital signatures and will be released shortly as FIPS 206."*

**8. The current state, NIST's project page.** *"the Falcon digital signature algorithm and HQC key encapsulation mechanism were selected for ongoing standardization; that process is underway."* And: *"They can and should be put into use now."* (of ML-DSA, SLH-DSA and ML-KEM).

## Relevance to indelible

- **Neither backup is a standard yet.** A design today can use ML-KEM, ML-DSA, SLH-DSA and SP 800-208's schemes; HQC and FN-DSA are plans ([[nist-ir-8547-final-pqc-transition-2026]], claim 13).
- **FN-DSA has slipped against NIST's own 2025 wording** ("shortly", claim 7; still in development in October 2026). R1 states only what was found; the reason is not given in any source read.
- **For signatures, the hedge against lattices failing is SLH-DSA**, not HQC, which is a KEM ([[nist-fips-205-slh-dsa-2024]]).

## Open questions

- A draft FIPS 206 or the HQC draft, if published under another address.
- Section 3 of IR 8545 (HQC's sizes and performance) was not read.
