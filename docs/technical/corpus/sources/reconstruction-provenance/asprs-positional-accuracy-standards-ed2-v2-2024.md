---
node: asprs-positional-accuracy-standards-ed2-v2-2024
cluster: reconstruction-provenance
themes: [metrology, reconstruction-provenance, standards-bodies, earth-observation]
status: analyzed
title: "ASPRS Positional Accuracy Standards for Digital Geospatial Data, Edition 2, Version 2 (2024): accuracy as RMSE against independent checkpoints, 'tested to meet' against 'produced to meet', and low-confidence areas reported as polygons"
author: "American Society for Photogrammetry and Remote Sensing (ASPRS)"
url: https://publicdocuments.asprs.org/PositionalAccuracyStd-Ed2-V2
source_type: standard
date_published: 2024
date_captured: 2026-11-23
epistemic_status: "**Primary, the full standard (228 pages, with its addenda), read from a copy hosted by France's Conseil national de l'information géolocalisée (cnig.gouv.fr), fetched 23 November 2026 (sha256 prefix 330456404a302733).** **ASPRS's own link (publicdocuments.asprs.org) redirects to a SharePoint page that returned HTTP 403**; the CNIG copy carries ASPRS's cover, copyright notice, foreword and table of contents, and is taken as the published text. **Read: sections 1.2 (limitations), 7.1 and 7.2 (statistical assessment; systematic error and blunders), 7.7 (low confidence areas), 7.13 and 7.14 (checkpoints), 7.16 (accuracy reporting, both statements).** Addendum V (UAS) read in the passages on SfM, flight reporting, control and checkpoints. The definitions, the accuracy class tables, the appendices and the other addenda were not read beyond Addendum III's contents page. Text extracted with pypdf; quotations machine-checked against the extracted text."
relevance: "Strand (e), thread 5 of Proposal I (toward the whole trustworthy record): the established profession's answer to 'measured error against independent checkpoints, carried with the model', and its distinction between accuracy shown by test and accuracy promised by process."
parents: [jcgm-vim-gum-measurement-uncertainty]
children: []
cite_authors: "American Society for Photogrammetry and Remote Sensing"
cite_year: 2024
cite_title: "ASPRS positional accuracy standards for digital geospatial data (Edition 2, Version 2)"
cite_container: "American Society for Photogrammetry and Remote Sensing"
cite_url: "https://publicdocuments.asprs.org/PositionalAccuracyStd-Ed2-V2"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026). Copy read: https://cnig.gouv.fr/IMG/pdf/251007_gt_cnig_quadogeo_251007_2024_asprs_positional_accuracy_standards_edition2_version2.pdf"
cite_status: agent-verified
cite_provenance: external
---

# ASPRS Positional Accuracy Standards, Edition 2, Version 2 (2024)

## Summary

**The ASPRS standard is how the mapping profession states the accuracy of orthoimagery, elevation models and 3D data in the United States**; the USGS incorporates it by reference. Its core:
- **Accuracy is RMSE against checkpoints**: horizontal (RMSE_H), vertical (RMSE_V) and three-dimensional.
- **Checkpoints must be at least twice as accurate as the product, kept away from the control used to make it, and at least thirty in number.**
- **Bias and blunders are handled openly.** Mean error above a quarter of the target RMSE is investigated and reported; an error over three times the target is a blunder that may not be discarded without investigation and a record.
- **Two kinds of accuracy statement:** *tested to meet*, against independent checkpoints, with the measured RMSE; and *produced to meet*, a producer's statement resting on mature, documented procedures when no independent checkpoints were used.
- **Low-confidence areas** (vegetation, shadow, weak returns) are drawn as polygons and reported in the metadata.

**Its stated gaps include rigorous total propagated uncertainty, and statistics for errors that are not normally distributed.**

## Key claims (with quotes)

**1. How accuracy is expressed.** *"Horizontal accuracy is to be expressed as RMSEH, derived from two horizontal error components, RMSEX and RMSEY (see Section 7.3). Vertical accuracy is to be expressed as RMSEV (see Section 7.4)."*

**2. Checkpoints: better and independent.** Checkpoints *"shall be at least two times more accurate than the required accuracy of the geospatial product being evaluated."* *"To avoid a biased accuracy assessment, a checkpoint should be located away from any ground control points used in the initial processing and data calibration."*

**3. How many.** *"In no case shall the assessment of planimetric accuracy of digital orthoimagery be based on fewer than thirty (30) checkpoints."* And the method's own gap: *"A quantitative methodology for the characterization of and specification for the spatial distribution of checkpoints which accounts for land cover type and project shape does not currently exist."*

**4. Bias and blunders go on the record.** *"As a rule, these Standards recommend that the mean error be less than 25% of the target RMSE specified for the project."* A discrepancy exceeding *"3 times the target RMSE threshold in any component of the coordinate (X, Y, or Z) shall be interpreted as a blunder."* *"Blunders may not be discarded without proper investigation. Removal of blunders should be explained and reported in the project metadata."*

**5. What is reported.** Beyond the accuracy class: *"Residual errors at each checkpoint"*, maximum, minimum, mean and median error, standard deviation and RMSE.

**6. Tested to meet.** Reporting by a data user or consultant *"should only be based on a set of independent checkpoints."* The statement reads: *"This data set was tested to meet ASPRS Positional Accuracy Standards for Digital Geospatial Data, Edition 2, Version 2 (2024) for a __(cm) RMSEH Horizontal Positional Accuracy Class. The tested horizontal positional accuracy was found to be RMSEH = __(cm)”."* (Quoted with the source's closing marks.)

**7. Produced to meet.** *"In most cases, data producers do not have access to independent checkpoints to assess product accuracy. If rigorous testing is not performed by the data producer due to the absence of independent checkpoints, accuracy statements should specify that the data was “produced to meet” a stated accuracy."* It *"is appropriate for data producers who employ mature technologies, and who follow best practices and guidelines through established and documented procedures"*.

**8. Low-confidence areas.** *"These Standards recommend that such low confidence areas be delineated by polygons and reported in the metadata. Low confidence polygons are the digital equivalent to the dashed contours referred to in legacy standards."*

**9. Its own limits.** Needs not addressed include *"Rigorous total propagated uncertainty (TPU) error modeling."* and *"Robust statistics for data sets that do not meet the criteria for normally-distributed error."* Also: *"To date, these Standards do not reference existing international Standards."*

**10. For drones (Addendum V, UAS), the process record and its independence.** Each flight gets a log with *"date, location, project name, start and end times of flight, ground station instrument point ID, battery set, wind speed and direction, temperature"*; *"Flight reporting is imperative to the success of any project, as it provides essential information when investigating potential issues with the data that may crop up during processing."* *"Checkpoints are an independent collection of surveyed ground control points that validate the reported accuracy for a photogrammetric (or lidar) product and have been excluded from the processing in the aerial triangulation."* And on SfM's limits: key-point matching *"may be limited or uncertain in areas with dense foliage or homogenous textures (such as new asphalt with no paint or bodies of water)."*

## Relevance to indelible

- **Addendum V names the process record a drone reconstruction already keeps by best practice** (claim 10): flight logs, control, and checkpoints held out of processing. R1's reading: **that is Duranti's record of the procedure (Part IV), written as surveying practice**; what thread 5 adds is sealing it and binding it to the model, so a later reader can check it rather than take it on the producer's word.

- ⭐ **"Tested to meet" and "produced to meet" are the foundations' two routes to trust, in the mapping profession's own words.** *Tested to meet* is accuracy shown against independent evidence: the GUM's evaluated result and FRE 901(b)(9)'s showing (claim 6). *Produced to meet* is reliability by process: Duranti's account books, valid *"because their process of creation validates them"* ([[duranti-diplomatics-part-5-1991]]; claim 7; `corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`, sections 3 and 4). **The standard keeps them apart in the wording a data set must carry.** R1's reading: that is the line claim law draws, already drawn by the profession whose products a reconstruction would compete with.
- ⭐ **This is thread 5's "measured error against independent checkpoints, carried with the model", already standardized for maps.** Proposal I asked for it as an open question. **For orthoimagery and elevation data it is settled practice**: residuals at each checkpoint, RMSE, mean error, blunders investigated and recorded (claims 2 to 6). R1's reading: what is missing for splat reconstructions is not the method but its application, and a record that binds the checkpoints and residuals to the model.
- **Independence is written in** (claim 2): checkpoints away from the control used to make the product, at twice its accuracy. **That is the independent reference the corpus keeps finding necessary** (the offset-credit finding, OSFI E-23's independent review, C2's ground truth).
- **Low-confidence polygons are thread 3's "unverifiable" region, standardized** (claim 8). The profession already marks where data cannot be trusted, as dashed contours once and polygons now. **Reconstruction methods read in thread 3 compute such signals and discard them** ([[song-confixgs-reprojection-confidence-2026]]; [[gottwald-primu-splat-uncertainty-coverage-2025]]).
- **Its own gaps meet the foundations' gap.** It does not do total propagated uncertainty (claim 9), the GUM's propagation ([[jcgm-vim-gum-measurement-uncertainty]]). **RMSE against checkpoints is a Type A evaluation of the product's error, not an uncertainty for each point.** R1's reading.
- **Blunders may not be silently discarded** (claim 4). That is the honesty floor as a surveying rule, and the opposite of a pipeline that drops inconvenient data without a record.

## Open questions

- Addendum III (photogrammetry) in full, and Addendum V beyond the passages read.
- The accuracy class tables and Appendix C (checkpoint density); not read.
- USGS's Lidar Base Specification (2025 rev. A), which incorporates this standard and changed checkpoint rules; next.
- Whether a published copy exists on an ASPRS page that opens to automated fetches; the official link returned 403.
