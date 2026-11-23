---
node: pandit-iso-27560-consent-records-dpv-2024
cluster: consent-and-contribution
themes: [consent, privacy, standards-bodies]
status: analyzed
title: "Implementing ISO/IEC TS 27560:2023 Consent Records and Receipts for GDPR and DGA (Pandit, Lindquist & Krog, 2024); with the W3C Data Privacy Vocabulary's consent concepts (DPV legal basis module, Final Community Group Report)"
author: "Pandit, H. J., Lindquist, J., & Krog, G. P.; W3C Data Privacy Vocabularies and Controls Community Group (editor Pandit, H. J.)"
url: https://arxiv.org/abs/2405.04528
source_type: paper
date_published: "2024-05 (arXiv preprint); DPV module as published by the W3C Community Group, 2024"
date_captured: 2026-11-21
epistemic_status: "**Two primaries; the standard itself is not one of them.** (1) Pandit, Lindquist and Krog (2024), arXiv:2405.04528v1, PDF fetched 21 November 2026 (sha256 prefix 39dd94a101097711), extracted with pdfminer: **read sections 1 to 3 (overview of ISO/IEC TS 27560, records and receipts, structure, the mapping table's opening) and section 6.1 (trust and security) in full; sections 4 and 5 (the DPV implementation and the Data Governance Act) and the rest of the mapping table not read.** A preprint; its authors include the DPV's editor and members of national standards bodies, so it is an insiders' account of the standard. (2) The DPV *Legal Basis* module, Final Community Group Report, from w3.org (fetched at `CG-FINAL-dpv-20240801/modules/legal_basis.html`, sha256 prefix 93addf90acf156aa; **the page's own header gives '28 January 2024' and a 'This version' link to CG-FINAL-dpv-20240128**, a discrepancy recorded as found): section 5 (Consent; consent types, status, indication, controls) read in full. **DPV is a Community Group report, not a W3C Standard.** ⛔ **ISO/IEC TS 27560:2023 is paywalled and was not read**; every statement about it here is the paper's. ⛔ **Kantara's Consent Receipt Specification v1.1.0 (2018), the standard 27560 is based on, could not be retrieved: its download page returns 404.** Quotations machine-checked against both extracted texts."
relevance: "PC-64 area A (consent recorded in a form a machine can check) and deliverable 1 (what a consent record must contain); bears on the record-integrity strand: consent records need tamper evidence."
parents: [edpb-guidelines-consent-gdpr-2020]
children: []
cite_authors: "Pandit, H. J., Lindquist, J., & Krog, G. P."
cite_year: 2024
cite_title: "Implementing ISO/IEC TS 27560:2023 consent records and receipts for GDPR and DGA"
cite_container: "arXiv"
cite_identifier: "arXiv:2405.04528"
cite_url: "https://arxiv.org/abs/2405.04528"
cite_type: preprint
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); arXiv is the referent"
cite_status: agent-verified
cite_provenance: external
---

# Consent records a machine can check: ISO/IEC TS 27560 and the Data Privacy Vocabulary

## Summary

**ISO/IEC TS 27560:2023 is the international technical specification for consent records and receipts**, built on Kantara's earlier Consent Receipt Specification and paired with ISO/IEC 29184 (privacy notices). **A record holds the processing, the notice, how data were obtained, and a history of consent events**; a receipt is an authoritative copy given to another party. **The W3C Data Privacy Vocabulary supplies machine-readable terms for the record**, including ten consent states, of which only two permit processing. **Neither the standard nor the vocabulary makes a record tamper-evident by itself**; the paper points to hashes, signatures and verifiable credentials for that.

## Key claims (with quotes)

**1. What a consent record holds (Pandit et al., on 27560).** The objective is a record *"which contains: (1) Information about the processing of personal data; (2) Privacy notices where this information was provided; (3) How data was obtained; and (4) Events related to consent (giving, withdrawing, etc.)."* Its four sections: header fields, processing fields, parties fields and events fields; events carry *"the type of event, time, duration, associated entity, and how it was expressed."*

**2. A record supports claims; it does not prove validity by itself.** *"a consent record, despite containing a link to the notice, is not by itself sufficient to determine the validity of consent"*. Its purpose is *"supporting claims for who is the subject, who is the controller, what is the consent about (e.g. which purpose, what recipients), what is the state of consent (e.g. request, given, terminated), and where/when/how it occurred"*.

**3. A receipt is an authoritative copy, and almost unspecified.** A consent receipt is *"an authoritative document that is used to communicate the existence of a consent record or to provide information contained within it."* It *"only requires a metadata section providing information about the consent receipt such as its identifier."* And: *"Consent receipts are a relatively newer and under-utilised practice, with no legal requirements existing that refer to the concept"*.

**4. Who holds the record.** Under 27560, *"records are generated and maintained by organisations (Controller, Third Party), and are utilised to provide receipts to a Data Subject. In contrast, the Kantara Consent Receipts specification [ref], upon which ISO-27560 is based, defines Consent Receipts as being provided by a Data Subject to a Controller."* The authors allow either: *"Any entity, be it a Controller or a Data Subject, can maintain their own consent record or issue receipts."*

**5. It is a technical specification, not yet a standard.** *"unlike ISO-29184 which is an international standard, ISO-27560 is what ISO terms a Technical Specification (TS) which only provides guidance and is intended to obtain feedback to create a (future) international standard."*

**6. Integrity is left to implementers.** Records *"require measures to ensure they maintain their consistency and correctness, and are not tampered with. This includes best practices for information management such as using cryptographic hashes to ensure information has not changed"*. Receipts *"may require cryptographic measures to provide assurance to prove its immutability and non-repudiation"*, and *"effective implementation requires consensus amongst stakeholders to create an interoperable ecosystem."*

**7. The record itself is sensitive.** *"ISO-27560 recommends not putting such information directly in records and receipts, and if necessary then implementations should utilise techniques such as information masking or pseudonymisation"*.

**8. DPV's ten consent states, two valid for processing.** *"There are (currently) only two statuses that are valid for processing: ConsentGiven representing the individual has consented, and RenewedConsentGiven"*. The invalid ones include *"ConsentRequested"*, *"ConsentRefused"*, *"ConsentExpired"*, *"ConsentRevoked"* (by *"an entity other than the data subject"*) and *"ConsentWithdrawn"* (*"specifically by the data subject"*).

**9. DPV declares, it does not judge.** *"DPV does not explicitly provide constraints on what should be considered a ‘valid’ consent. Instead, it focuses on providing declaration of information about consent so as to aid in the determination of its validity, and to record its use and changes over time."*

**10. Who indicated consent, and delegation.** *"To indicate which entity is responsible for a specific consent stage (e.g. individual for given consent, requestor for consent requested), the relation isIndicatedBy is provided."* It is also how consent *"provided by delegation, such as in the case of a parent or guardian"* is recorded.

## Relevance to indelible

- **This is the nearest thing to a ready-made data structure for CoBuild's deliverable 1.** The four sections (header, processing, parties, events) plus DPV's states give the Hub a consent record it does not have to invent, and one other systems can read. **The events section is the history the GDPR's withdrawal rule needs** (claim 3 of [[edpb-guidelines-consent-gdpr-2020]]): each consent event is timestamped, so a later use can be checked against the state at its time.
- **Collectives are missing.** DPV's `isIndicatedBy` handles a parent or guardian consenting for a child. **Nothing read here models a collective's consent beside each member's** (FAO, OCAP®, Te Mana Raraunga 3.1). **That is a real gap CoBuild would have to design, and it may be worth proposing back to the DPV community group**, which invites contributions.
- **Claim 4 matters for CoBuild's principle that data belongs to its creators.** 27560 puts the record with the organization; Kantara put the receipt in the contributor's hands. **A Hub built on ownership by contributors should let each contributor hold their own copy of every consent record**, signed so either side can check it.
- **Claim 6 is where the walk's capture work meets this request.** A consent record that the organization can quietly edit is an assertion by an interested party. **Tamper evidence (hashes, signatures, an append-only event log) is exactly the trustworthy-record discipline**, applied to consent rather than to images, and the standard leaves it open.

## Open questions

- What does ISO/IEC TS 27560's Annex E (security of records and receipts) actually require? Needs the paywalled text.
- Has any community or cooperative deployed 27560-style records or Kantara receipts in practice?

## Child links to follow

- ISO/IEC TS 27560:2023 (paywalled; ISO catalogue 80392).
- Kantara Initiative, Consent Receipt Specification v1.1.0 (2018), editors Lizar and Turner; download page 404 on 21 November 2026.
- DPV Profile for implementing ISO/IEC TS 27560:2023, named in the DPV module.
- ISO/IEC 29184:2020, online privacy notices and consent.

```refs
- key: w3c-dpv-legal-basis-module-2024
  authors: W3C Data Privacy Vocabularies and Controls Community Group
  title: Legal basis concepts in Data Privacy Vocabulary (DPV): Final Community Group Report
  year: 2024
  publisher: World Wide Web Consortium
  url: https://www.w3.org/community/reports/dpvcg/CG-FINAL-dpv-20240801/modules/legal_basis.html
  type: standard
  status: agent-verified
```
