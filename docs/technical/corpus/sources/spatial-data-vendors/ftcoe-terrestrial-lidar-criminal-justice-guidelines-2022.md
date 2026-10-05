---
node: ftcoe-terrestrial-lidar-criminal-justice-guidelines-2022
cluster: spatial-data-vendors
themes: [capture-provenance, regulatory, anchor-vs-reach]
status: analyzed
title: "Forensic Technology Center of Excellence (NIJ / RTI International), Guidelines for the Use of Terrestrial LiDAR Scanners in Criminal Justice Applications (March 2022): the US consensus practice guide for forensic laser scanning asks for a hash at transfer to a computer, not at capture, says no manufacturer's software logged processing steps at publication, and its legal appendix finds no reported US case in which TLS data was seriously challenged"
author: "Forensic Technology Center of Excellence (Terrestrial LiDAR Scanning Working Group; Appendix F by Jonathan W. Hak)"
url: https://www.ojp.gov/pdffiles1/nij/grants/304452.pdf
source_type: org-site
date_published: 2022-03-01
date_captured: 2026-10-04
epistemic_status: "**Primary source: a US Department of Justice-funded consensus practice guide, not a standard and not peer-reviewed.** Read in full (44 pages), extracted from the PDF on ojp.gov with pypdf (15,088 words; sha256 of the PDF begins `4e5a933d285923ad`). **Every quotation below was machine-checked against the extraction** (whitespace-insensitive, because the extraction splits some words, e.g. 'proces sing'). Only month and year are printed; `date_published` uses the first of the month. The PDF is a fixed document on a US government host, so no web snapshot is needed. ⚠ The legal appendix is one author's survey of reported cases through about 2020; the cases themselves were not read here. ⚠ **What this node says the guide does not contain (device signatures, capture-time hashing) rests on a full read and a term search of the extraction**, not on the table of contents alone."
relevance: "PC-49, reality capture (Steward, 4 October). This is the practice baseline that FARO's and Leica's capture-time signing are sold into, and the document an operator or a defense expert would be held to in a US court."
parents: [faro-scan-digital-signature-hashing, leica-rtc360-data-security-signing]
children: [osac-2025-n-0022-tls-data-capture-draft-standard]
cite_authors: "Forensic Technology Center of Excellence"
cite_year: 2022
cite_title: "Guidelines for the use of terrestrial LiDAR scanners in criminal justice applications"
cite_publisher: "RTI International; U.S. Department of Justice, National Institute of Justice"
cite_url: "https://www.ojp.gov/pdffiles1/nij/grants/304452.pdf"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# FTCoE: Guidelines for the Use of Terrestrial LiDAR Scanners in Criminal Justice Applications (2022)

## Summary

**The NIJ's Forensic Technology Center of Excellence convened police, federal, NIST and academic practitioners to write the first vendor-neutral US guide to forensic laser scanning.** It covers calibration, training, capture, processing, data management, reporting and disclosure, and ends with a legal appendix on admissibility by Jonathan Hak. It names itself the answer to an absence: *"no standardized, vendor-neutral guidelines for use are currently available for end users."* Its stated aim: *"This guidance document intends to establish a minimum standard for capturing, processing, analyzing, visualizing, presenting, and storing TLS data in a forensic context."* Read for one question: where does the integrity of a forensic scan begin, and what does practice expect of it?

## Key claims (with quotes)

**1. Integrity begins at the computer, not the scanner.** §8.1.4: *"Immediately upon transferring the TLS data to a computer, a hash value should be calculated using the software to provide a baseline value."* and *"This baseline value will then be maintained for later comparison should the data fidelity ever be questioned."* The tool is generic: *"Open-source software exists that allows for data fidelity to be checked to ensure they have not been altered."* **The guide nowhere mentions a scanner hashing or signing data at capture, a device key, or a manufacturer verification tool** (full read and term search).

**2. "Original" means the first copy.** §8.1.2: *"Original data are generated when an exact binary copy is made directly from the primary data."* and *"The original data are evidence and should be stored in a secure location and retained unaltered."* **The baseline hash is therefore taken on a copy made after the card leaves the scanner**, so the interval between capture and transfer is covered by custody, not by cryptography (our reading).

**3. No vendor logged processing in 2022.** §7.4: *"The raw data should always be saved prior to any processing and each processing step should be documented external to the software or within the registration software itself."* And: *"Ideally, the manufacturer's software would automatically record user's input and processing of the dataset; however, at the time of publication, this feature is not available by any manufacturer known to the authors."*

**4. Processing is judgment.** Registration: *"the user must visually verify the quality of the registration accuracy"*. Outlier removal: *"Care must be taken not to remove data of evidentiary value from the point cloud."*, with recommended report language that *"Data that have been removed are available for examination upon request."*

**5. Vendor claims are treated with caution.** On calibration: *"TLS manufacturer recommendations for calibration may not be suitable for forensic applications."* On self-calibrating scanners: *"These devices purportedly do not need calibration and are described as self-calibrating. More research and validation are required to substantiate these claims."* Yet for questions about proprietary registration algorithms, the guide sends the court to the vendor: *"higher-level technical questions about the TLS technology itself, including those related to the underlying algorithms in proprietary registration software, should be directed to a representative from the scanner manufacturer"*.

**6. Long retention.** *"TLS data are often subject to retention periods of 99 years or more."* The answer offered is format, not integrity: *"Possessing a copy of the data in. e57 will ensure it is readable in the future."* *(Spacing as printed.)*

**7. The legal appendix (Hak).** Authentication is required: *"Data generated by TLS devices must be authenticated to be admissible."* Failures are blamed on preparation: *"Technical evidence is prone to exclusion because of lack of authentication, not because it is incapable of being authenticated but because the attorney leading the evidence has not adequately prepared with the technical or expert witness to meet this requirement."* Standards are missing: *"Interestingly, there exists a lack of standards for how digital measurement data should be recorded, preserved, processed, and presented."* (citing [[church-forensic-photogrammetry-thesis-2019]]). Risk: *"digital evidence is fragile and may fall prey to intentional or inadvertent alteration during acquisition or subsequent processing."* Hence *"Integrity verification is an essential precondition."* and *"a comprehensive audit trail recording the digital lifespan of the measurement data should be maintained and available for review."* Personnel: *"No specific minimum legal standards have been set for TLS device operators or TLS data analysts."*

**8. Courts have not tested the data.** Of the reported US cases surveyed: *"The author has not located any cases wherein the court criticized TLS data or the use of it in the case, nor have the authors found any cases where there were serious challenges to the evidence."* In *United States v. Slager*: *"The data and the technology used were not challenged, only the expert's interpretation of it"*. On demonstrative use: *"As a matter of law, it has no independent evidential or probative value."*

## Relevance to indelible

⭐⭐ **The practice standard starts the integrity chain one step too late.** Vendors now hash and sign at capture ([[faro-scan-digital-signature-hashing]], [[leica-rtc360-data-security-signing]]), but the consensus guide asks for a hash on the first copy at the computer and covers capture-to-transfer with custody alone (Key claims 1 and 2). **A capture-time signature is not something this guide asks a court to look for** (our reading).

⭐⭐ **The gap the guide names is the gap the corpus keeps finding.** In 2022 no manufacturer known to the authors logged processing (Key claim 3), and Hak calls an audit trail of the data's "digital lifespan" an essential precondition (Key claim 7). FARO's processing software removes signatures when it saves revisions ([[faro-scan-digital-signature-hashing]]); **nothing found in the corpus signs the processing record from capture to courtroom.**

⭐ **Untested is not the same as sound.** No reported case had seriously challenged TLS data (Key claim 8), and Hak's own explanation is that judges say little unless the parties contest it. **The absence of challenges is a statement about litigation, not about integrity** (our reading). It also means the first serious challenge has no precedent to lean on.

⛔ **What it is NOT evidence for.** Not a standard (see [[osac-2025-n-0022-tls-data-capture-draft-standard]] for the standard drafted from it). Not evidence about any specific vendor's integrity features, which it does not discuss. The case survey is one author's, through about 2020.

**R-CON use (sources only, attributed).** *Said, by the NIJ-funded FTCoE (2022):* hash TLS data on transfer to a computer; no manufacturer's software automatically recorded processing steps at publication; its legal appendix found no reported US case with a serious challenge to TLS data.

## Open questions

- **Has any vendor since added automatic processing logs?** FARO's SCENE revision history ([[faro-scan-digital-signature-hashing]]) may be one; whether it is complete or tamper-evident is unstated.
- **The SWGDE documents the guide relies on** (*Best Practices for Maintaining the Integrity of Imagery*, 2020; position on MD5 and SHA1, 2019). Not read.
- **Post-2020 case law** on TLS or 3D reconstructions. Not searched.

## Child links to follow

- [[osac-2025-n-0022-tls-data-capture-draft-standard]], the OSAC draft standard built from this guide.
- SWGDE, *Best Practices for Maintaining the Integrity of Imagery* (2020) and *Position on the Use of MD5 and SHA1 Hash Algorithms* (2019).
- FTCoE, *Landscape Study on 3D Crime Scene Scanning Devices* (2016, 2018 update).
