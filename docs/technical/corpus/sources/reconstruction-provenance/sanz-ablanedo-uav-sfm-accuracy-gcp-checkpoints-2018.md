---
node: sanz-ablanedo-uav-sfm-accuracy-gcp-checkpoints-2018
cluster: reconstruction-provenance
themes: [metrology, reconstruction-provenance, earth-observation]
status: analyzed
title: "Sanz-Ablanedo, Chandler, Rodríguez-Pérez and Ordóñez, Accuracy of UAV and SfM Photogrammetry Survey as a Function of the Number and Location of Ground Control Points Used (Remote Sensing 10(10), 1606, 2018): accuracy measured at control points overstates real accuracy by a factor of 3 to 8"
author: "Sanz-Ablanedo, E., Chandler, J. H., Rodríguez-Pérez, J. R., & Ordóñez, C. (Universidad de León; Loughborough University; Universidad de Oviedo)"
url: https://doi.org/10.3390/rs10101606
source_type: paper
date_published: 2018-10-09
date_captured: 2026-11-24
epistemic_status: "**Primary, peer-reviewed (Remote Sensing, MDPI, open access), the published version (v2 PDF) from Loughborough University's repository (figshare file 17071079), fetched 24 November 2026 (sha256 prefix c72176e2d4b20771), 19 pages.** MDPI's own PDF returned HTTP 403. **Read: the abstract, the introduction's opening, section 3.1 (control point RMSE against check point RMSE) and the conclusions.** Methods, the other results and the discussion were not read. One case study (a 1,200 ha high-relief site, 102 ground points, 2,500+ photographs); the authors state the generalization as belief. Text extracted with pypdf; quotations machine-checked against the extracted text."
relevance: "Strand (e), thread 5 of Proposal I: field evidence for why accuracy must be measured at independent checkpoints, and how far a producer's own numbers overstate it."
parents: [asprs-positional-accuracy-standards-ed2-v2-2024]
children: []
cite_authors: "Sanz-Ablanedo, E., Chandler, J. H., Rodríguez-Pérez, J. R., & Ordóñez, C."
cite_year: 2018
cite_title: "Accuracy of unmanned aerial vehicle (UAV) and SfM photogrammetry survey as a function of the number and location of ground control points used"
cite_container: "Remote Sensing"
cite_volume: "10"
cite_issue: "10"
cite_pages: "1606"
cite_identifier: "https://doi.org/10.3390/rs10101606"
cite_url: "https://doi.org/10.3390/rs10101606"
cite_type: journal
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026). Copy read: https://ndownloader.figshare.com/files/17071079"
cite_status: agent-verified
cite_provenance: external
---

# Drone SfM accuracy: control points overstate it

## Summary

**Over 3,465 combinations of ground control in one large drone survey, the error measured at the control points was always much smaller than the error at independent checkpoints.** The model bends to fit the points it is controlled by, so those points cannot test it.

**The authors' rules from the case study:**
- with few control points, checkpoint RMSE is about **5 times** the average ground sample distance (GSD), falling slowly toward about **2 times** with many;
- vertical error is about **2.5 times** horizontal;
- well-distributed control gives about **twice** the accuracy of poorly distributed control;
- **without checkpoints, real accuracy can be estimated as 3 times the control-point RMSE with dense control, or 4 to 8 times with sparse control.**

## Key claims (with quotes)

**1. Accuracy is rarely tested.** *"However, the geometric accuracy of such representations is rarely evaluated fully [2]."*

**2. The design.** *"Three thousand, four hundred and sixty-ﬁve different combinations of control points were introduced in the bundle adjustment, whilst the accuracy of the model was evaluated using both control points and independent check points."* (Quoted with the source's ligature.)

**3. Control points flatter the model.** *"the RMSE measured for the control points remains much smaller than the RMSE achieved for the check points."* The ratio *"can be considered as an overestimation of the accuracy of a SfM survey when measured only through RMSEs for control rather than check points."*

**4. The rule.** *"Accuracy should not be measured using the ground points used to control the BA. However, if independent check points are not available, real accuracy could be estimated by multiplying the 3D-RMSE derived from the GCP by a factor of 3 if the project has a high (more than 3.5 GCPs per 100 photos in our case study) or 4–8 if the project has a low number of GCPs (less than 2 GCPs per 100 photos)."*

**5. Accuracy against GSD.** *"If few GCPs are used, the RMSE in check points will be about±5 times the averaged GSD of the project."* With more control, *"the RMSE will converge slowly to a value approximately double the average GSD."* (Quoted with the extraction's spacing.)

**6. Its scope.** *"it is believed that the general trends found could extend to other UAV-based SfM projects."*

## Relevance to indelible

- ⭐ **This is the measured case for ASPRS's independence rule.** A model fitted to its control points reports small errors there and larger ones everywhere else (claim 3), by a factor of 3 to 8 in this study (claim 4). **A producer's own residuals are not evidence of accuracy**; only held-out checkpoints are ([[asprs-positional-accuracy-standards-ed2-v2-2024]]). R1's reading: it is the same lesson as the scorer that grades what it was trained on (Goodhart), and as the grader-integrity finding in [[openai-metr-hugging-face-incident-reports-2026]].
- **For a provenance record, the checkpoints' role must be part of the record.** ODM separates control and checkpoints in its report ([[opendronemap-opensfm-quality-report-checkpoints-2026]]). **If the record does not show which points were withheld from the adjustment, the reported RMSE cannot be read as accuracy.** R1's reading.
- **The rules of thumb match what ODM's documentation cites**: about 2 to 5 times GSD in 3D. They are one case study's, as the authors say (claim 6); a field claim of accuracy for a particular survey still needs its own checkpoints.
- **For thread 3**: a reconstruction's internal agreement (coverage, reprojection) is the control-point side of this finding. **It can look consistent and still be off in the world by several times its internal error.**

## Open questions

- The methods and the other results (accuracy against GSD; distribution); not read.
- Later studies on direct georeferencing (RTK or PPK drones) without ground control, now common; not read.
