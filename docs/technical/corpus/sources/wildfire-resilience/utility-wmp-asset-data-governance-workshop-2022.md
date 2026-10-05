---
node: utility-wmp-asset-data-governance-workshop-2022
cluster: wildfire-resilience
themes: [capture-provenance, regulatory, model-supply-chain]
status: analyzed
title: "PG&E and SCE, 2022 Wildfire Mitigation Plan technical workshop on asset management and data governance (Energy Safety, 10 March 2022): after the Camp Fire, California's two largest utilities describe drone, infrared and LiDAR inspection at scale, machine learning over millions of field images, and 'data governance' defined as fidelity to their own system of record; neither deck mentions any way to show that an inspection record or image is authentic"
author: "Pacific Gas and Electric Company (Mark Esguerra, Ali Moazed and others); Southern California Edison (Ray Fugere, Angie Torres)"
url: https://efiling.energysafety.ca.gov/eFiling/Getfile.aspx?fileid=52175&shareable=true
source_type: org-site
date_published: 2022-03-10
date_captured: 2026-10-04
epistemic_status: "**Utilities' own presentations to their regulator: interested parties describing their own programs.** One PDF from the Office of Energy Infrastructure Safety's e-filing system (27 pages, slide decks; sha256 begins `ea8311d16bbb7a5f`), holding PG&E's deck (with an appendix) followed by SCE's; **read in full** (2,573 words as extracted by pypdf). Slide charts and diagrams extract only as labels. **Every quotation was machine-checked against the extraction.** **The absence claim (no authenticity, signature or tamper-evidence term) rests on a search of the full extraction**, not on reading charts. ⚠ Energy Safety's own WMP guidelines, which say what the regulator requires, were **not** reachable (energysafety.ca.gov returned 403); this node is the utilities' side only. Cited live; no third-party snapshot (Steward, 4 October 2026)."
relevance: "PC-55, the R-CON wildfire walk (topic 1, risk before a fire). What California's utilities said, three years after the Camp Fire, about how they capture and govern inspection data: the record base for pre-fire risk on the grid."
parents: [butte-county-da-camp-fire-public-report-2020]
children: [energy-safety-wsab-recommendations-evaluation-2024]
cite_authors: "Pacific Gas and Electric Company, & Southern California Edison"
cite_year: 2022
cite_date: "2022, March 10"
cite_title: "2022 wildfire mitigation plan: Asset management & data governance [Workshop presentations]"
cite_publisher: "Office of Energy Infrastructure Safety"
cite_url: "https://efiling.energysafety.ca.gov/eFiling/Getfile.aspx?fileid=52175&shareable=true"
cite_type: report
cite_status: agent-verified
cite_provenance: external
cite_archived: "unavailable: the Wayback Machine is not a usable referent (Steward, 4 October 2026); cited live, read 4 October 2026"
---

# PG&E and SCE: 2022 WMP workshop on asset management and data governance

## Summary

**California's investor-owned utilities file annual Wildfire Mitigation Plans with the state's Office of Energy Infrastructure Safety, and present parts of them at technical workshops.** This filing holds PG&E's and Southern California Edison's slides on inspections and data governance from the March 2022 workshop. Read for one question, set by [[butte-county-da-camp-fire-public-report-2020]]: **after the Camp Fire showed inspection records could not be trusted, what did the utilities say they now capture, and what does "data governance" mean to them?**

## Key claims (with quotes)

**1. Inspection at scale, with new sensors.** PG&E's 2022 targets include *"Complete detailed inspections on 396,000 distribution poles"* and *"Complete detailed aerial inspections on 39,000transmission structures"* (as extracted). Its methods: *"USING infrared technology to identify potential risks not easily detectable, and LiDAR imaging to improve our knowledge about our assets"*, and for 2022 *"PERFORMING LiDAR data acquisition on distribution and transmission facilities."* Drone assessments of the highest-threat tier *"began in 2019"*.

**2. Record keeping named as an upgrade.** *"UPGRADING our intrusive pole inspection Program’s field hardware and software to enhance record keeping and data system integrations."* The deck does not say what the upgrade records.

**3. "Data governance" means agreement with the utility's own system of record.** PG&E's target process: *"Data Fidelity Validation ensures data delivered to Foundry is a faithful representation of the System of Record."* *"Data Quality Testing determines quality of data delivered by System of Record is acceptable. Results are logged."* The platform is *"Target State Architecture – Palantir Foundry"*. **The check is that downstream copies match the utility's source systems; nothing describes how the source record is shown to match what happened in the field** (our reading).

**4. Machine learning over field imagery.** PG&E: *"Intelligent Image Processing (IIP) uses machine learning to automatically identify assets & damages in imagery captured from the field"*. SCE reports *"Near real-time data ingestion with quality checks, data management, and workflows to automatically process and organize data (>11 million images to-date)"* and plans to *"Expand the use of AI/ML models for automated asset defect detection"* and *"Enable LiDAR data management capability"*.

**5. Sharing outward.** SCE describes a *"Portal for external data sharing"* and *"Secure data sharing with internal & external stakeholders"*. PG&E's situational-intelligence product aims to *"provide foundation for external data sharing and event documentation"*.

**6. What is not there.** **A search of the full extraction finds no mention of authenticity, signatures, hashing, tamper evidence or chain of custody for inspection records or images** (complete-text search; charts not read).

## Relevance to indelible

⭐⭐ **After a fire in which inspection records proved unreliable, the utilities' answer is more sensors, more images, more machine learning and better internal consistency, with no stated means for anyone outside the utility to verify that a record reflects what was captured** (Key claims 3 and 6; our reading). **"Faithful representation of the System of Record" is integrity relative to the utility's own database**, which is exactly the party whose records failed in [[butte-county-da-camp-fire-public-report-2020]].

⭐ **Eleven million images and LiDAR at scale are the raw material a pre-fire risk record would be built from** (Key claim 4), and they are being interpreted by models; Movement 2 of part 2 (processing that interprets) applies.

⛔ **What it is NOT evidence for.** Not evidence that current inspection records are unreliable. Not the regulator's requirements, which were not reachable. Slides summarize programs and are not complete specifications.

**R-CON use (sources only, attributed).** *Said, by PG&E and SCE to Energy Safety (2022):* inspection programs now use drones, infrared and LiDAR, machine learning over field imagery (SCE: more than 11 million images), and data-governance processes that validate copies against the utility's system of record. *Not described:* any means for a third party to verify an inspection record or image.

## Open questions

- **What do Energy Safety's WMP guidelines and data standards require of inspection records and imagery?** ⛔ energysafety.ca.gov refused R1 (403); a Steward unblock.
- **Do the 2026-2028 plans add any authenticity requirement** for inspection records or LiDAR?

## Child links to follow

- Energy Safety, WMP Technical Guidelines and GIS Data Standard (blocked to R1).
- [[energy-safety-wsab-recommendations-evaluation-2024]], the regulator's 2024 account of what it would require (supplied by the Steward, 4 October 2026).
- PG&E 2026-2028 Base WMP, inspections chapter (pge.com).
