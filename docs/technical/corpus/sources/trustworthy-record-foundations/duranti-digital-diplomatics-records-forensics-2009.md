---
node: duranti-digital-diplomatics-records-forensics-2009
cluster: trustworthy-record-foundations
themes: [archival-science, evidentiary, metrology, trust-in-function-not-org]
status: analyzed
title: "Duranti, From Digital Diplomatics to Digital Records Forensics, Archivaria 68 (Fall 2009), 39 to 66"
author: "Duranti, L."
url: https://archivaria.ca/index.php/archivaria/article/view/13229
source_type: paper
date_published: 2009
date_captured: 2026-11-23
epistemic_status: "**Primary, peer-reviewed, from Archivaria's own open archive, fetched 23 November 2026 (sha256 prefix 91ff9e6f19dd5c27), 28 pages; volume, season and pages confirmed from the article's own running head (Archivaria 68, Fall 2009, 39 to 66) and Archivaria's metadata.** **Read in full through the methods section** (introduction, the concept of digital record, trustworthiness, the methods of both disciplines); **the closing section, Toward a Digital Records Forensics, was skimmed.** The extraction inserts stray spaces at some line starts, so quotations avoid those words. The legal positions the paper reports (Daubert, Kumho, the business-records exception, presumptions of authenticity) are Duranti's account of 2009 United States and Canadian law and its commentators, not read at their primaries here. Quotations machine-checked against the extracted text."
relevance: "Strand (d), the bridge from diplomatics to digital evidence: the definition of a trustworthy digital record as accurate, reliable and authentic, the design scope's own three facets; and the legal shift for computer-generated records from whether a person told the truth to whether the machine worked properly."
parents: [duranti-diplomatics-part-2-1989, duranti-diplomatics-part-5-1991]
children: []
cite_authors: "Duranti, L."
cite_year: 2009
cite_title: "From digital diplomatics to digital records forensics"
cite_container: "Archivaria"
cite_volume: "68"
cite_pages: "39-66"
cite_url: "https://archivaria.ca/index.php/archivaria/article/view/13229"
cite_type: journal
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# From digital diplomatics to digital records forensics

## Summary

**Twenty years after her series, Duranti brings diplomatics to digital records through the InterPARES project, and compares it with digital forensics.**
- A trustworthy digital record is **accurate, reliable and authentic**.
- **Accuracy**, which older diplomatics folded into the other two, must now be assessed on its own, because digital data are so easily corrupted in transmission and migration.

**For computer-generated records, which contain no human statement, the legal question changes:**
- from whether a person's statement was truthful, which is a question of reliability;
- to whether the program that made the record was working properly, which is a question of authenticity, judged by tests, peer review and **known error rates**.

The paper also records forensic practices that bear directly on sealed records:
- escrowing a hash and device ID with a trusted third party, with a timestamp;
- the principles of non-interference and identifiable interference.

## Key claims (with quotes)

**1. Accuracy, separated.** *"Accuracy is the trustworthiness of the data (i.e., the smallest, meaningful, indivisible pieces of information) within a record"*, defined as their truthfulness, *"exactness, precision, or completeness"* (split at a soft hyphen in the extracted text). *"In the digital environment, it is necessary to consider and assess accuracy as a separate quality of a record because of the ease with which data can be corrupted during transmission across space (between persons and/or systems) and time"*.

**2. Reliability and authenticity.** Reliability *"is the trustworthiness of a record as a statement of fact, as to content"*. Authenticity *"is the trustworthiness of a record as a record, and is defined as the fact that a record has not been tampered with or corrupted"*. And *"while authenticity implies integrity, the opposite is not true"*.

**3. Computer-generated records change the question.** *"As a consequence, the evidentiary issue is no longer whether a human’s statement made out of court was truthful and accurate – a question of reliability – but whether the computer program that generated the record was functioning properly – a question of authenticity."* Among the Daubert criteria she lists for such evidence: *"3) what is the known or potential error rate"*.

**4. A presumption for automated processes.** *"A presumption of authenticity is afforded to evidence such as x-rays, photographs, tape recordings, computer-generated records, or scientific surveys produced by an automated process that is shown to render accurate results."*

**5. Authentication is a moment; authenticity lasts.** *"While authenticity is a quality of the record that accompanies it for as long as it exists as is, authentication only guarantees that a record is authentic at one specific moment in time"*. And *"The authentication provided by a digital signature is considered “extreme” because the test fails if even one bit changes."*

**6. No digital originals.** *"when we close a digital record for the first time we destroy the original and every time we open it we create a copy"*.

**7. Escrowed hashes, from forensics (Mocas, 2004, as Duranti quotes her).** *"One possibility is to have the same technology that is creating the duplicate transmit the hash and a device ID to a trusted database."* And the forensic principle of non-interference: *"The former means that the method used to gather and analyze digital data or records does not change the original digital entities."*

## Relevance to indelible

- ⭐ **The design scope's three facets are this paper's definition of a trustworthy record.** Authenticity, reliability and accuracy (Steward, 17 November) are Duranti and InterPARES's accurate, reliable and authentic. **The corpus now has the archival source for the frame the walk was given.** R1 notes the correspondence. It is not a claim that the Steward drew the frame from this paper.
- ⭐ **Claim 3 is the legal form of the sensor problem.** A sensor record is computer-generated: no person states it. So its evidentiary question is whether the device and its processing worked properly, judged in part by **known error rate**. **That is metrology's uncertainty and calibration** ([[jcgm-vim-gum-measurement-uncertainty]]), and FRE 901(b)(9)'s *process or system that produces an accurate result* ([[rule-901-authentication-federal-montana]]). R1's reading: **a sealed sensor record that carries its calibration state and uncertainty carries the evidence its own admissibility asks for.** That joins the archival, legal and metrological strands into one requirement.
- **Claim 7's escrow (2004) is the anchoring pattern the corpus already holds in its ledger nodes.** A hash and device ID go to a trusted third party, which returns a timestamp. It was described by forensics before blockchains (`blockchain-recordkeeping`; [[evidentiary-standing-hash-and-ledger]]). R1's reading.
- **Claim 5 bounds the seal.** A signature proves authenticity at the moment it is checked, not for all time. **Integrity can be shown and authenticity still fail** (claim 2), as Part VI's facsimile showed ([[duranti-diplomatics-part-6-1991]]).
- **Claim 1 makes accuracy a property of the data, separable from the record.** A record can be authentic and reliable while its measurement is inaccurate. **The design scope's reach into the sensor is what aims at that third property.** R1's reading.

## Open questions

- The closing section and the InterPARES templates for diplomatic analysis of digital entities, not read.
- Whether United States and Canadian evidence law on computer-generated records has changed since 2009 (FRE 902(13) and (14) are held separately in `evidentiary-standing-hash-and-ledger`); not checked here.
- MacNeil's *Trusting Records* (2000), cited, not read.

## Child links to follow

- InterPARES project publications (interpares.org), including the Chain of Preservation model.
- Mocas (2004), *Building Theoretical Underpinnings for Digital Forensics Research*, Digital Investigation 1(1).
- Casey (2002), *Error, Uncertainty and Loss in Digital Evidence*, International Journal of Digital Evidence 1(2): **directly on uncertainty in digital evidence.**
