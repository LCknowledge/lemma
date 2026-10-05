---
node: osac-2025-n-0022-tls-data-capture-draft-standard
cluster: spatial-data-vendors
themes: [capture-provenance, regulatory]
status: analyzed
title: "OSAC 2025-N-0022, Standard for Terrestrial LiDAR Scanner Data Capture (draft proposed standard, v1.0, July 2025): the US forensic standards body's draft for laser-scanning a scene, drawn largely verbatim from the 2022 FTCoE guide, covers capture only and carries no data-integrity requirement; hashing appears only in its bibliography. Its two Registry-listed companions (scene documentation, v2.0; diagramming, v2.1) leave data integrity to agency policy and defer 3D data to a separate standard"
author: "Organization of Scientific Area Committees for Forensic Science (OSAC), Crime Scene Investigation and Reconstruction Subcommittee"
url: "https://www.nist.gov/system/files/documents/2025/06/25/2025-N-0022_Standard_for_Terrestrial_LiDAR_Scanner_Data_Capture_OPEN%20COMMENT_VERSION_1.0.pdf"
source_type: org-site
date_published: 2025-07-01
date_captured: 2026-10-04
epistemic_status: "**Primary source: a draft standard released for open comment, subject to change.** Read in full (24 pages), extracted from the PDF on nist.gov with pypdf (5,215 words; sha256 of the PDF begins `e9299b675b6cbec3`). **Every quotation below was machine-checked against the extraction after removing the draft's printed line numbers**, which pypdf appends to each line. Only month and year are printed; `date_published` uses the first of the month. ⚠ **Whether the draft has since been revised, submitted to a standards body or published was not established from a primary**: a search summary listed it as under development, which is not a source. ⚠ The claim that it carries no integrity requirement rests on a full read and a term search for hash, integrity, custody, authentication, tamper and signature. **Its two normative companions were also read in full, in their OSAC Registry versions on nist.gov, line numbers removed and quotations machine-checked:** OSAC 2023-N-0002, *Standard for Scene Documentation Procedures*, v2.0, January 2024 (12 pages; sha256 begins `aaa5cff8bf69c2e7`), and OSAC 2023-N-0003, *Standard for Diagramming Scenes*, v2.1, May 2025 (14 pages; sha256 begins `7e3c4a155e582b80`). The January 2023 open-comment version of 2023-N-0003 was also read and says the same on integrity."
relevance: "PC-49, reality capture (Steward, 4 October). The first attempt to turn forensic laser-scanning practice into a US consensus standard; what it leaves out is what a court will not be told to expect."
parents: [ftcoe-terrestrial-lidar-criminal-justice-guidelines-2022]
children: []
cite_authors: "Organization of Scientific Area Committees for Forensic Science"
cite_year: 2025
cite_title: "OSAC 2025-N-0022, Standard for terrestrial LiDAR scanner data capture (Draft OSAC proposed standard, Version 1.0)"
cite_publisher: "National Institute of Standards and Technology"
cite_identifier: "OSAC 2025-N-0022"
cite_url: "https://www.nist.gov/system/files/documents/2025/06/25/2025-N-0022_Standard_for_Terrestrial_LiDAR_Scanner_Data_Capture_OPEN%20COMMENT_VERSION_1.0.pdf"
cite_type: standard
cite_status: agent-verified
cite_provenance: external
---

# OSAC 2025-N-0022: Standard for Terrestrial LiDAR Scanner Data Capture (draft, 2025)

## Summary

**OSAC is the NIST-administered body that drafts and registers forensic science standards in the United States.** Its crime-scene subcommittee drafted this standard for capturing scene data with a terrestrial laser scanner and released it for comment in July 2025: *"This Proposed Standard will be submitted to a standards developing organization and is subject to change."* It is openly derived from [[ftcoe-terrestrial-lidar-criminal-justice-guidelines-2022]]: *"This standard draws heavily from and takes language verbatim from the Forensic Technology Center of Excellence."* Read for one question: does the standard carry the guide's integrity practice forward?

## Key claims (with quotes)

**1. Capture only.** The sections are scope, references, definitions, an overview, preparation and operating at the scene, plus annexes on equipment, point spacing and a bibliography. **The guide's data-management, hash-checking, reporting and disclosure sections are not in it.** Compliance is mandatory where claimed: *"If compliance with this standard is claimed, justification for any deviation from this standard shall be documented."*

**2. Two evidentiary tiers.** For general documentation: *"Because the data is not relied upon for scientific analysis, strict metrological accuracy is not required."* For critical evidence: *"TLS data collected for these purposes may be introduced as substantive evidence in court. As such, the reliability of the measurements is paramount."*

**3. Integrity is named, then left to notes.** The one integrity requirement is documentary: *"Scanner operators shall document their activities in notes and/or diagrams to support transparency, repeatability, and the integrity of the scan data."* Note fields may be skipped when they are *"unless captured in the individual scan metadata"* (i.e. recorded by the scanner instead).

**4. Hashing survives only in the bibliography.** The bibliography lists NIST SP 800-107, *"Recommendation for Applications Using Approved Hash Algorithms"*, and two SWGDE integrity documents, **but no clause of the draft uses a hash, a signature or a chain of custody** (full read and term search).

**5. Verification is metrological.** Reference measurements at the start and, preferably, the end of a project: *"This process provides the ability to independently verify that the TLS instrument functioned properly throughout the entire project."* What is verified is the instrument's accuracy, not the data's integrity.

**6. The companions leave integrity to the agency, and 3D data to a later standard.** OSAC 2023-N-0002 (v2.0, listed on the OSAC Registry: *"It is a completed work product of the OSAC and has been approved for listing on the OSAC Registry."*) sets the aim: *"Proper documentation procedures ensure that the integrity of the documentation is maintained from the point of recording to the presentation of the documentation or content therein at the time of judicial proceedings."* Its mechanism for images and diagram data is copying with care: *"Original scene images shall be copied and stored for archival purposes using methods and devices that minimize any potential for alteration, destruction, or loss of the images."* and *"Copies shall be made using methods and devices that minimize any potential for alteration, destruction, or loss of the data."* It defers point clouds: *"Enhanced use of 3D data is subject to coverage in a separate standard of operation (e.g., point clouds, 3D models, etc.)."* OSAC 2023-N-0003 (v2.1): *"All data handling should adhere to local protocols for evidence handling and protection from data loss. The integrity of data procedures should be established."* and *"All output/deliverables and supporting data shall be preserved according to agency evidence handling requirements."* **Neither names a hash, a signature or a verification step.**

## Relevance to indelible

⭐⭐ **The first draft standard for forensic laser scanning verifies the instrument and says nothing binding about the data** (Key claims 4 and 5). The integrity practice in the guide it copies (a hash on transfer) did not make it into the capture standard, and **the two companion standards hand data integrity to agency policy ("should be established") and defer 3D data to a separate standard** (Key claim 6). Across the three OSAC documents read, **no clause requires a hash, a signature or any check that scan data is unaltered.** **Vendors' capture-time signatures ([[faro-scan-digital-signature-hashing]], [[leica-rtc360-data-security-signing]]) have no clause here to satisfy** (our reading).

⭐ **Scanner metadata may substitute for the operator's notes** (Key claim 3), so the standard already leans on what the device records, without asking whether that record can be trusted.

⛔ **What it is NOT evidence for.** Not a published standard: an open-comment draft. Not evidence about OSAC documents not read (for example its digital-evidence and imaging standards, or the "separate standard" for 3D data that 2023-N-0002 anticipates).

**R-CON use (sources only, attributed).** *Said, by OSAC's 2025 draft standard for terrestrial LiDAR scanner data capture:* scan data may be introduced as substantive evidence; operators shall document their activities to support the integrity of the scan data. *Said, by OSAC 2023-N-0003 (v2.1):* "The integrity of data procedures should be established." *Our reading of all three:* none requires a hash or signature.

## Open questions

- **Current status** of the draft after its comment period. Not established from a primary.
- **The "separate standard of operation" for 3D data** anticipated by OSAC 2023-N-0002. Whether it exists is unknown.
- **OSAC 2021-N-0015, *Guiding Principles for Scene Investigation and Reconstruction***, normative for 2023-N-0002. Not read.

## Child links to follow

- OSAC 2021-N-0015, *Guiding Principles for Scene Investigation and Reconstruction*.
- OSAC (VITAL subcommittee), *Standard Guide for Crime Scene Photography* (draft, 2022), listed in 2023-N-0002's bibliography.
