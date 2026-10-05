---
node: fakour-ifc-object-level-digital-signatures-thesis-2025
cluster: spatial-data-vendors
themes: [capture-provenance, anchor-vs-reach]
status: analyzed
title: "Fakour, 2025 (master's thesis, ÉTS Montréal): BIM authentication today signs files, containers or 2D PDFs, so changes to individual model objects can go undetected; the thesis embeds signatures in IFC files in the ISO 10303-21 signature section, but per-object signing nearly doubled file size, so its final design signs collections of objects, which detects that a collection changed but not which object; tested on one IFC file with three signers"
author: "Mehdi Fakour (École de technologie supérieure, Université du Québec)"
url: https://espace.etsmtl.ca/id/eprint/3710/1/Fakour_Mehdi.pdf
source_type: report
date_published: 2025-08-22
date_captured: 2026-10-04
epistemic_status: "**Master's thesis (M.A.Sc., manuscript-based), ÉTS Montréal, dated 22 August 2025**; open access under a Creative Commons licence from the ÉTS repository (189 pages, 46,372 words extracted with pypdf; sha256 of the PDF begins `e8829b1823460be7`). Its chapters are papers: two marked as published (one in the ITC Digital Library, October 2024; one in *Advances in Information Technology in Civil and Building Engineering*) and two marked *'Paper submitted for publication, May 2025'*, including **Chapter 5, the framework itself, which was therefore not yet peer-reviewed when the thesis was deposited** (p. 89; co-authored with Štefan Jaud, Jaud IT GmbH, and Erik A. Poirier, ÉTS). **Scoped read, per the Steward's ruling of 4 October:** abstract; Chapter 1, Sections 1.3.3 (current practice), 1.4 (problem statement), 1.6.1 (limitations); Chapter 5, Sections 5.6.3 to 5.8 (framework tests, evaluation, conclusion); plus searches of the full text for the buildingSMART Validation Service. **Not read:** Chapters 2 to 4 in full, Chapter 6, the remainder of Chapters 1 and 5, appendices. **Every quotation below was machine-checked against the extraction** (ligature-tolerant) **and is pinpointed to the printed page.** ⚠ **Interested partner:** the work was funded through MITACS Grant IT31364 with Notarius, *'a subsidiary of Portage Cybertech'* that *'delivers secure digital and electronic signature solutions'* (p. 4), and one paper acknowledges *'the collaboration of buildingSMART Canada and Portage CyberTech'* (p. 71). A signature vendor sponsoring research on signatures is a declared interest, not a defect."
relevance: "PC-49, AEC and BIM digital twins (Steward, 4 October). The academic counterpart to [[buildingsmart-ifc-digital-application-authentication-2025]]: where buildingSMART signs whole files to prove which tool made them, this thesis asks for signatures on the objects inside a model, which is where accountability in a shared building model actually lies."
parents: []
children: []
cite_authors: "Fakour, M."
cite_year: 2025
cite_title: "Framework for embedding digital signatures into IFC-based BIMs for object-level authentication and data integrity verification"
cite_publisher: "École de technologie supérieure"
cite_url: "https://espace.etsmtl.ca/id/eprint/3710/1/Fakour_Mehdi.pdf"
cite_type: thesis
cite_status: agent-verified
cite_provenance: external
---

# Framework for Embedding Digital Signatures into IFC-Based BIMs (Fakour, 2025)

## Summary

**A building information model is a shared database of objects (walls, beams, pipes) that many firms contribute to and are liable for.** This thesis asks how to sign those objects, not just the file that carries them, so that a later reader can tell who vouched for which part and whether it has changed. It tries extending the IFC schema, abandons that, and instead appends signature blocks to IFC files using the signature section of the underlying ISO 10303-21 format.

## Key claims (with quotes)

**1. Current practice signs containers.** *"Current authentication practices in BIM—as well as in other industries that exchange 3D or data-enriched models, such as manufacturing and aerospace—predominantly rely on securing data by encapsulating digital models within memorandum files."* (pp. 7-8). The consequence: *"the integrity of the overall container can be confirmed, unauthorized changes to the individual contents may go undetected."* (p. 8). *(Em dashes are the source's.)* The thesis lists common data environments (shared project repositories under ISO 19650) as offering access control, versioning and auditing, at file or container level.

**2. Per-object signing was too heavy; collections replaced it.** Signing each object individually nearly doubled the IFC file's size; the final design hashes collections: *"The final solution introduced for practical performance reasons - particularly the size of the signed model - is not strictly at the level of individual objects, but rather at the level of collections or subgroups of objects."* (p. 27). Consequence: *"modification within a collection is detected without identifying the specific object altered."* (p. 132). Signature blocks chain to earlier ones, so later signers can vouch for earlier signatures.

**3. Tested at small scale.** *"The test involved creating three signature blocks for three engineers, each responsible for a distinct subset of objects within the data section and 3 collections in each signature block."* (p. 128); the file grew by under 3 MB with compression, and signing took under 3 seconds.

**4. What it leaves to others.** *"It also does not specify which BIM objects must be signed, who should sign them, or how responsibilities should be allocated in a project's contractual framework"* (p. 27), and the framework *"is not presented as a fully commercialized product"* (p. 27).

## Relevance to indelible

⭐⭐ **Granularity is the AEC provenance problem.** In a shared model, liability attaches to objects and to the firm that produced them; file-level signatures ([[buildingsmart-ifc-digital-application-authentication-2025]]) and vendor ledgers ([[bentley-itwin-imodelhub-changeset-ledger]]) do not reach that level. **This thesis shows the gap is recognised and that closing it costs size and precision**: signing objects individually was impractical in its test, and signing collections loses which object changed (Key claim 2).

⭐ **Both academic and standards work converge on the same carrier.** The thesis and buildingSMART both place signatures in the ISO 10303-21 signature construct, appended to the IFC file. **Signatures then live with the file, not in a vendor's service**, which is the opposite choice from Bentley's ledger (our reading).

⭐ **Signatures attest to people, not to the building.** Like every scheme in this cluster, a valid signature shows that a named party vouched for data, not that the data match what was built.

⛔ **What it is NOT evidence for.** Not a peer-reviewed result for the framework (submitted, May 2025); not a deployed system; one test file, three signers.

**R-CON use (sources only).** *Argued and prototyped (Fakour, 2025):* BIM authentication is file- or container-level in practice; object-level signing in IFC is feasible but, at scale, collapses to collection-level signing for size reasons.

## Open questions

- **Whether the Chapter 5 framework paper has since been published.** Unchecked.
- **Whether buildingSMART's 2025 scheme took up object or collection signing.** Its reference does not mention it.

## Child links to follow

- ISO 21597-1:2020 (information containers for linked document delivery), cited as current practice.
- Li & Kassem (2021), cited on blockchain's limits for BIM.
