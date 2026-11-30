---
node: nato-hq-sact-quantum-zero-beacon-rfp-2026
cluster: post-quantum-transition
themes: [post-quantum, standards-bodies, regulatory, market-demand]
status: analyzed
title: "NATO HQ SACT, Request for Proposal RFP-ACT-SACT-26-90, Quantum Zero Beacon Project (QZBP), Amendment 1 (2026): a 12-month 2027 pilot to prototype and measure NATO's transition to quantum-safe cryptography, with a scored list of what quantum readiness means in practice (ML-KEM and ML-DSA or SLH-DSA on five channels, a full post-quantum PKI, FIPS 140-3 HSMs, category 3 or higher, downgrade protection, a CycloneDX cryptographic bill of materials, crypto-agility with rollback); bids closed 12 November 2026; eligibility requires a NATO SECRET facility clearance; AI-prepared proposals may be rejected"
author: "Headquarters Supreme Allied Commander Transformation (HQ SACT), Purchasing and Contracting Section"
url: https://www.act.nato.int/contracting/
source_type: org-site
date_published: 2026
date_captured: 2026-11-27
epistemic_status: "**Primary, the RFP itself (Amendment 1), 34 pages, supplied by the Steward on 27 November 2026 as a PDF (sha256 prefix 7f299d00648c6b8a).** **Marked NATO UNCLASSIFIED on every page.** ACT's contracting page (https://www.act.nato.int/contracting/) returned HTTP 403 to R1, so **whether and where the RFP is publicly posted was not verified**; ⚠ **treat this node as non-public until the Steward confirms the copy's provenance and that it may be held and quoted** (NATO UNCLASSIFIED is a marking, not a release to the public). **Read in full:** the bidding instructions (sections 1 to 23), the proposal checklist, Annex A (the Statement of Work: introduction, scope, tasks 1 to 10, project management, deliverables, acceptance, schedule, place, travel, furnished materials, physical security, security of deliverables) and Annex B (grading matrices, both tables, scoring rules and definitions). **Not read:** Enclosures 2 to 5 as forms (compliance statement, past performance, price, declaration of eligibility) beyond their headings; Annex C and Appendix 1 are published separately and were not supplied. **The date of Amendment 1 is not printed in the copy**; the text says Annex B was to be updated in Amendment 1 by 16 October 2026. Text extracted with pypdf; quotations machine-checked with whitespace folded and, for five of them, with spaces around hyphens folded too, because the extraction inserts spaces beside hyphens ('public -key', 'machine- readable'); the words are the RFP's."
relevance: "Proposal G and the ventures: the clearest statement held of what a buyer counts as quantum readiness, criterion by criterion, and a guide for CoBuild and indelible. programs and buildouts. It is not a bidding opportunity for them (closed; clearance-gated)."
parents: [nist-ir-8547-final-pqc-transition-2026]
children: []
cite_authors: "Headquarters Supreme Allied Commander Transformation"
cite_year: 2026
cite_title: "Quantum Zero Beacon Project (QZBP): Request for proposal RFP-ACT-SACT-26-90, Amendment 1"
cite_container: "NATO Allied Command Transformation, Purchasing and Contracting"
cite_url: "https://www.act.nato.int/contracting/"
cite_identifier: "RFP-ACT-SACT-26-90"
cite_type: report
cite_archived: "unavailable: supplied as a PDF by the Steward; the contracting page refused automated fetches"
cite_status: agent-verified
cite_provenance: external
---

# NATO's Quantum Zero Beacon Project RFP

## Summary

**NATO's transformation command (HQ SACT) seeks a contractor to build, run and measure a quantum-safe communications pilot in 2027**, to give NATO evidence for migrating its communication and information systems (CIS).
- **Two environments:** a pilot on the CFBLNet AQUA enclave at SHAPE Mons, NATO HQ Brussels and NCIA The Hague, on synthetic data only; and a read-only cryptographic inventory of a NATO UNCLASSIFIED environment in service.
- **Ten tasks:** architecture and profiles; accreditation; quantum-safe networks, PKI and zero trust; crypto-agility with in-service substitution and rollback; security testing; a live VIP demonstration by 30 June 2027; discovery and a cryptographic bill of materials; a migration roadmap; handover; and an assessment of emerging capabilities, **including post-quantum protection for agentic AI, threshold cryptography and zero-knowledge proofs.**
- **Out of scope:** quantum key distribution; **data-centric security, including "post-quantum binding" and data-layer encryption.**
- **Scored 70% technical, 30% price**, with a minimum of 60/100; twelve criteria set the bar for quantum readiness in detail.
- **Who could bid:** entities in NATO nations with a NATO SECRET facility clearance and cleared staff, three past performances in five years. **Bids closed 12 November 2026**; performance 4 January to 31 December 2027.
- **Proposals prepared in whole or part with generative AI may be rejected.**

## Key claims (with quotes)

**1. The purpose.** *"Quantum Zero Beacon Project aims to prototype, test and validate a practical pathway for NATO's transition to quantum-safe cryptography, providing evidence to inform the future migration of NATO CIS."* And: *"The pilot is a prototype, not a production deployment, and will generate technical and operational evidence to inform NATO’s transition to quantum-safe cryptography."*

**2. Why.** *"Advances in quantum computing create a requirement to transition NATO CIS from vulnerable public-key cryptography to quantum-safe solutions."* And: *"The standards required for the transition are now available, while Allied implementation approaches and transition timelines may differ."*

**3. What is excluded.** *"Quantum Key Distribution (QKD) is out of scope of this project and shall not be used to satisfy any requirement of this Statement of Work."* And: *"Data-centric security, including post-quantum binding and data-layer encryption, is out of scope of this project."*

**4. Crypto-agility.** The contractor shall *"Design, implement and validate a crypto-agile approach that enables cryptographic algorithms and profiles to be changed without redesigning the supported applications"*, and *"Demonstrate in-service cryptographic substitution, including rollback, while maintaining the availability of pilot services"*. Also: *"Assess and document the readiness and design considerations for quantum-safe software and firmware signing."*

**5. The PKI.** *"Design, implement and demonstrate a quantum-safe public-key infrastructure supporting hybrid and pure PQC modes and the associated trust arrangements."* And: *"Demonstrate the complete credential lifecycle, including issuance, renewal and revocation, across representative pilot services."*

**6. Inventory.** *"Assess and classify the identified cryptographic dependencies based on their operational relevance and exposure to quantum threats, including harvest-now-decrypt-later risk."* And: *"Deliver and maintain the inventory in a machine-readable format, including a cryptographic bill of materials and identification of residual cryptographic dependencies."*

**7. Emerging capabilities (task 10).** Assess *"post-quantum protection for agentic AI systems, including machine identity, authentication, delegated authority, data protection and provenance"*; *"multi-party threshold cryptography"*; and *"post-quantum privacy-enhancing technologies, including fully homomorphic encryption, secure multi-party computation, zero-knowledge proofs and trusted execution environments"*.

**8. Evidence, not assertion.** *"Acceptance shall be based on objective evidence; assertion alone is not sufficient."* A Critical finding includes *"a successful downgrade to classical-only key establishment, key material recoverable outside the cryptographic boundary, a forged cryptographic policy accepted by an enforcement point"*.

**9. Why the inventory is sensitive.** A list of where classical cryptography remains *"is an aggregation of vulnerability information even when each element is unclassified."*

**10. Eligibility and AI.** Bidders *"shall hold a NATO SECRET Facility Security Clearance (FSC) at the time of the start of performance of the Contract."* And: *"HQ SACT will not accept supplier proposals prepared, in whole or in part, by means of generative artificial-intelligence (AI) tools"*.

**11. Rights.** *"NATO shall receive the right to use, reproduce and share with nations all deliverables, tooling, configurations and measurement data produced under this contract."*

## The readiness bar, from Annex B

**R1's condensation of the twelve scored criteria** (points in brackets); each level is set out in the annex with the evidence it requires.
- **Key establishment (10):** ML-KEM on all five channels (site-to-site VPN, remote access, application TLS, administrative access, PKI services), hybrid and pure. Classical only scores zero.
- **Authentication (10):** ML-DSA or SLH-DSA on all five channels, hybrid and pure; hardware-token multi-factor authentication for remote, administrative and PKI access.
- **PKI (9):** the top score is a full post-quantum chain, root to end entity, with post-quantum-signed revocation (CRL and OCSP) and classical and post-quantum chains run in parallel.
- **Keys and entropy (9):** an HSM whose post-quantum algorithms are covered by FIPS 140-3 validation, plus an entropy source with an SP 800-90B certificate or equivalent (BSI AIS 31).
- **Algorithm strength (9):** every parameter set stated; category 3 or higher; ML-KEM-1024 and ML-DSA-87 or a 256-bit SLH-DSA set available on every channel; full marks only at category 5.
- **Interoperability and downgrade (8):** defined behavior for classical-to-hybrid, hybrid-to-PQC and classical-to-PQC; refuse by default; log every negotiation and refusal; TLS 1.3 and IKEv2 only; downgrade test cases.
- **Measurement (10):** seven KPIs (handshake latency, throughput, message and certificate size, CPU, memory, fragmentation, connection failure rate) against a classical baseline, with repetitions, median and 95th percentile, and two network conditions.
- **Implementation security (7):** FIPS 140-3 or CMVP coverage of the post-quantum algorithms in every component; independent side-channel and fault-attack evaluation for at least one.
- **Discovery tool (7):** non-intrusive discovery from network traffic, certificate and key stores, configuration files, software libraries and HSM/KMS; offline operation; recognizes ML-KEM, ML-DSA, SLH-DSA and hybrids.
- **CBOM (6):** a CycloneDX CBOM with nine fields (system, location, protocol, algorithm, key length, certificate validity, library and version, owner, data sensitivity and lifetime), a documented risk formula, blind spots and a completeness check.
- **Migration (10):** algorithm switching by configuration, with rollback and a stated maximum swap time, phases sequenced by risk, every change tested first in the pilot.
- **Accreditation experience (5).**

## Relevance to indelible

- ⭐ **This is a buyer's definition of quantum readiness, scored.** Where IR 8547 and OMB set dates, this RFP says what a defense buyer counts as ready, with the evidence it will accept ([[nist-ir-8547-final-pqc-transition-2026]], [[omb-m-26-15-pqc-migration-2026]]). R1's reading: it can serve CoBuild and indelible. as a checklist for programs and buildouts; it is not an opportunity to bid (closed 12 November; NATO SECRET clearance required).
- 🚨 **NATO puts the record question out of scope.** "Post-quantum binding" and data-layer security are excluded (claim 3), and firmware signing is only to be assessed (claim 4). **The pilot addresses channels, PKI and inventory, not signed records that must last**, which is the gap the cluster synthesis found in every standard read (`corpus/syntheses/POST_QUANTUM_DURABLE_RECORD.md`). R1's reading: the durable-record half remains unclaimed ground in NATO's own pilot too.
- ⭐ **Task 10 names indelible.'s neighborhood**: post-quantum protection for agentic AI including *provenance*, threshold cryptography and zero-knowledge proofs (claim 7). NATO is asking for maturity assessments there, which signals where it sees the field as immature.
- **"Evidence, not assertion" is claim law in procurement form** (claim 8): every scored level needs a certificate, datasheet or plan, and missing evidence drops the score a level.
- **The CBOM carries "data sensitivity/lifetime"** as a field, the same question Mosca's model asks; Executive Order 14412 orders CISA's minimum CBOM elements ([[us-eo-14412-securing-against-advanced-cryptographic-attacks-2026]]).
- ⚠ **Two cautions for any use.** The RFP refuses AI-prepared proposals (claim 10), so no bid material for this or similar NATO solicitations may be drafted by an agent. And its provenance and public status are unconfirmed (epistemic status).

## Open questions

- Where the Steward's copy came from, whether the RFP is publicly posted, and whether it may be quoted outside Lemma.
- Annex C, Appendix 1 (the evaluation matrix sheet) and the question-and-answer addenda, not held.
- Whether a contract was awarded, and to whom.
