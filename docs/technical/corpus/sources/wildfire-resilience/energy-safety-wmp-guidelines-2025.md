---
node: energy-safety-wmp-guidelines-2025
cluster: wildfire-resilience
themes: [regulatory, evidentiary, model-supply-chain, capture-provenance]
status: analyzed
title: "Office of Energy Infrastructure Safety, Wildfire Mitigation Plan Guidelines (adopted 21 February 2025, for the 2026-2028 plans): utilities must report inspection methods including LiDAR, find rates and sample-based QA/QC with confidence levels, verify how monitoring measurements are checked, and obtain independent review of risk-model software; their records are described in 'a summary narrative of no more than three pages', 'data integrity' is defined as 'accuracy, completeness, and quality of data', retention is the utility's own policy, and none of the 255 pages mentions authenticity, tampering, chain of custody, hashing or signatures"
author: "Office of Energy Infrastructure Safety (Energy Safety), California Natural Resources Agency"
url: https://efiling.energysafety.ca.gov/eFiling/Getfile.aspx?fileid=58026&shareable=true
source_type: report
date_published: 2025-02-24
date_captured: 2026-10-04
epistemic_status: "**Primary regulatory guidance, the adopted text**, fetched by R1 from Energy Safety's e-filing system (energysafety.ca.gov refuses R1, but its e-filing host does not): a cover memo dated 24 February 2025 ('Re: Final WMP Guidelines') and the adopted guidelines, 255 pages (sha256 begins `8c85bd4004d2b99b`; pypdf, 53,278 words). **Scoped read, per the Steward's ruling of 4 October, cited by the guidelines' own page numbers:** the cover memo; Section 8.3 (asset inspections, pp. 86-87); Section 8.5 (QA/QC, pp. 93-95); Section 10.3 (grid operation monitoring, p. 131); Section 12.2 (enterprise systems, p. 167); Appendix B on model substantiation (pp. B-9, B-10). **The absence claims rest on a full-text search of all 255 pages** for authentic, tamper, chain of custody, hash, digital signature, immutable, falsif, retention phrasing and photo; 'data integrity' occurs once. **Every quotation was machine-checked against the extraction.** Cited live at the e-filing URL; no third-party snapshot (Steward, 4 October 2026)."
relevance: "PC-55, the R-CON wildfire walk (topic 1, risk before a fire). What California's wildfire regulator now requires of utility inspection, QA/QC, monitoring and data records, five years after the Camp Fire report: the regulatory baseline any pre-fire risk record would meet or exceed."
parents: [energy-safety-wsab-recommendations-evaluation-2024]
children: []
cite_authors: "Office of Energy Infrastructure Safety"
cite_year: 2025
cite_date: "2025, February 24"
cite_title: "Wildfire mitigation plan guidelines"
cite_publisher: "California Natural Resources Agency"
cite_url: "https://efiling.energysafety.ca.gov/eFiling/Getfile.aspx?fileid=58026&shareable=true"
cite_type: report
cite_status: agent-verified
cite_provenance: external
cite_archived: "unavailable: the Wayback Machine is not a usable referent (Steward, 4 October 2026); cited live, read 4 October 2026"
---

# Energy Safety: Wildfire Mitigation Plan Guidelines (adopted February 2025)

## Summary

**California's electrical corporations must file Wildfire Mitigation Plans, and these guidelines say what a plan must contain.** Adopted on 21 February 2025, they replaced earlier multi-document guidance and govern the 2026-2028 plans. Read for the question set by [[butte-county-da-camp-fire-public-report-2020]]: **what must a utility now show about its inspections, and about the records behind them?**

## Key claims (with quotes)

**1. Inspections are reported as programs, methods and rates.** Utilities must give, among other items, the *"Method of inspection: Identify the methods used to perform the inspection (e.g., patrol, detailed, aerial, climbing, and LiDAR)."* and the *"Find rate: Identify the find rate of level 1, 2, and 3 conditions over the three calendar years prior to the Base WMP submission."* (p. 87).

**2. QA/QC is by sample, with stated confidence.** For each QA and QC program: *"Type of audit (e.g. desktop or field)"*, population and sample sizes, *"Confidence level and Margin of Error (MOE)"* and *"Target pass rate for each audited initiative/activity for each year of the three-year WMP cycle"* (p. 94). The example objective for inspection QC: *"Ensure inspections are following electrical corporation procedures for inspections."* (p. 93). The example table includes drone inspections audited by desktop review (p. 95).

**3. Monitoring systems must say how measurements are verified.** Among required descriptions: *"How measurements from the system are verified"* and, *"For intermittent systems (e.g., aerial imagery, line patrols), description of what triggers collection."* (p. 131).

**4. Risk-model software gets independent review.** Model verification must include *"Independent review"*, one option being *"Independent third-party review of software implementation and data integration where the third-party is neither an employee nor a subcontractor of the electrical corporation or software supplier."* (p. B-10).

**5. The records themselves: a short narrative, defined by the utility.** *"Electrical corporations must provide a summary narrative of no more than three pages that discusses how its enterprise systems contain, account, or allow for the following:"*, including *"Any database(s) the electrical corporation used for data storage"* and *"Processes to ensure data integrity (accuracy, completeness, and quality of data), accessibility (ability of the electrical corporation to access data across formats and locations), and retention (any policies the electrical corporation for how long it stores data and how it disposes of data after any retention period)"* (p. 167, as printed).

**6. What is not there.** **A full-text search of all 255 pages finds no occurrence of "authentic", "tamper", "chain of custody", "hash", "digital signature", "immutable", "falsif" or "photo"** (R1's search; see `epistemic_status`).

## Relevance to indelible

⭐⭐ **After the Camp Fire showed inspection records that described towers which did not exist, the regulator's answer is statistical QA/QC of inspections, verification of monitoring measurements and independent review of risk models** (Key claims 2 to 4). **Those control whether an inspection followed procedure; none addresses whether a record is what it claims to be** (Key claims 5 and 6; our reading). **"Data integrity" is defined as accuracy, completeness and quality, not as protection against alteration** (Key claim 5).

⭐⭐ **Movement 3, for utilities:** the record is held in the utility's own databases, described in at most three pages, and kept for as long as the utility's own policy says (Key claim 5). **The regulator receives a narrative about the record, not a means to check it** (our reading). Read with [[energy-safety-wsab-recommendations-evaluation-2024]] (some submitted data "not public") and [[utility-wmp-asset-data-governance-workshop-2022]] ("data governance" as fidelity to the utility's own system).

⭐ **The independent-review requirement for models** (Key claim 4) is stronger than the 2024 deck suggested, and is the guidelines' one place where a party other than the utility must check the utility's work product.

⛔ **What it is NOT evidence for.** Not evidence that utilities' records are unreliable today. The scoped read did not cover every chapter; the absence claims rest on full-text search, which would miss the concepts only if expressed in other words.

**R-CON use (sources only).** *Required by Energy Safety's WMP Guidelines (2025):* utilities report inspection methods (including LiDAR), find rates and sample-based QA/QC with confidence levels, describe how monitoring measurements are verified, and obtain independent review of risk-model software; their data systems are described in a narrative of up to three pages, with "data integrity" meaning "accuracy, completeness, and quality of data". *Not found in the 255 pages:* any requirement on the authenticity or tamper-evidence of inspection records or imagery.

## Open questions

- **What do utilities write in their Section 12.2 narratives** for the 2026-2028 plans? (PG&E's and SCE's plans are public.)
- **Do the separate data guidelines or GIS data standard** require anything more of inspection imagery?

## Child links to follow

- Energy Safety, Data Guidelines and GIS Data Standard.
- PG&E 2026-2028 Base WMP, Section 12.2.
