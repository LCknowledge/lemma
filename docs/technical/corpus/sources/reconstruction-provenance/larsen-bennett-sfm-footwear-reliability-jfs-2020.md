---
node: larsen-bennett-sfm-footwear-reliability-jfs-2020
cluster: reconstruction-provenance
themes: [reconstruction-provenance, evidentiary]
status: analyzed
title: "Larsen and Bennett (Bournemouth University, Journal of Forensic Sciences 2020): repeated 3D models of the same footwear impression from open-source photogrammetry agreed closely (about 97 percent repeatability), even across a smartphone and a full-frame camera; the authors warn that commercial software silently fills holes, so the raw point cloud must be examined"
author: "Hannah J. Larsen, Matthew R. Bennett (Bournemouth University)"
url: https://eprints.bournemouth.ac.uk/34012/7/1556-4029.14455.pdf
source_type: paper
date_published: 2020-09
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (Journal of Forensic Sciences, 65(5), 1722-1729, 2020; DOI 10.1111/1556-4029.14455; open access under CC BY). Read in full from the Bournemouth University repository PDF, 9 pages**, extracted locally with pdfminer (4,825 words; sha256 of the PDF begins `5620d3885abe901d`). **Every quotation below was machine-checked against the extracted text.** ⚠ Two operators; one software package (DigTrace, by the authors' group); sand, mud and snow impressions. Authors have an interest in DigTrace."
relevance: "PC-51's peer-reviewed reliability evidence for open-source forensic 3D capture, and a specific warning about commercial automation (hole filling) that turns 'inspect the raw data' into a stated forensic requirement."
parents: [church-forensic-photogrammetry-thesis-2019]
children: []
cite_authors: "Larsen, H. J., & Bennett, M. R."
cite_year: 2020
cite_title: "Empirical evaluation of the reliability of photogrammetry software in the recovery of three-dimensional footwear impressions"
cite_container: "Journal of Forensic Sciences"
cite_publisher: "Wiley"
cite_volume: "65(5)"
cite_pages: "1722-1729"
cite_doi: "10.1111/1556-4029.14455"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Empirical Evaluation of the Reliability of Photogrammetry Software in the Recovery of Three-Dimensional Footwear Impressions

## Summary

**Footwear evidence has been criticized as subjective**: *"Footwear evidence relies upon human pattern-matching, analysis of those matches and ultimately the opinion of the examiner."* Its traditional 3D method has no validation literature: *"Casting has been used for over a century to collect the three-dimensional data of an impression but is not underpinned by a body of peer-reviewed research"*. The paper measures how consistently open-source photogrammetry reproduces the same impression. The software matters: *"Unlike commercial photogrammetry solutions, DigTrace was developed specifically for the capture and analysis of footwear and fossil footprint impressions and uses open-source code for the SfM process (OpenMVG)"*.

## Key claims (with quotes)

**1. Repeatability.** *"3D footwear impressions can, in many substrates, be collected with a repeatability of 97%"*. Snow was hardest: *"The average error rate for snow at 99% is 3.123 mm."*

**2. Camera independence.** *"The smartphone model gave results comparable to a high quality forensic grade camera."*

**3. 🚨 The raw-data requirement.** Commercial pipelines mesh automatically, which fills gaps: *"This is a natural hole filling profile, and it is essential that in all cases the original point clouds, that is the raw data, is examined"*.

**4. The forensic test.** *"For DigTrace or similar programmes to be used as a forensic tool, we need to be able to say with certainty that the results of each model would be the same if the process were to be repeated by the same user or a different one."*

**5. Limits.** *"The limitations surrounding this study include the participation of only two users"*. Casting could not be compared directly: *"The reliability of casting cannot be assessed as SfM photogrammetry has been in this study due to being a destructive technique."* (sentence as printed).

## Relevance to indelible

⭐⭐ **Finding 3 sharpens the argument of [[church-forensic-photogrammetry-thesis-2019]]: a rendered surface can contain material the cameras never recorded, so the evidence is the raw capture plus a reproducible process, not the finished model.** That is the line between capture and inference this walk keeps finding.

⛔ **What it is NOT evidence for.** Not courtroom acceptance; two operators; the authors' own software.

**R-CON use (sources only).** *Shown:* repeated open-source SfM models of the same footwear impression agreed to within fractions of a millimetre in sand and mud, about 97 percent repeatability, including from a smartphone. *Said:* commercial meshing fills holes automatically, so the raw point cloud must always be examined. *Left open:* more operators; courtroom use.
