---
node: opendronemap-opensfm-quality-report-checkpoints-2026
cluster: reconstruction-provenance
themes: [metrology, reconstruction-provenance, software-licensing]
status: analyzed
title: "OpenDroneMap's quality report, read from its code (OpenSfM fork, November 2026): per-point residuals at ground control and checkpoints, RMSE, CE90 and LE90, with checkpoints reported separately; and its documentation's accuracy rules of thumb"
author: "OpenDroneMap contributors"
url: https://github.com/OpenDroneMap/OpenSfM
source_type: code
date_published: "2026 (main branch as fetched)"
date_captured: 2026-11-24
epistemic_status: "**Primary: source files fetched 24 November 2026 from each repository's main branch, with HEAD recorded.** (1) `OpenDroneMap/OpenSfM` (HEAD a851e8d2c7): `opensfm/stats.py` (sha256 prefix e8daadebb1d28952; the error statistics, CE90 and LE90, and `gcp_errors` read) and `opensfm/report.py` (88bc2a634362bde2; the GCP and checkpoint checks and the graded error rows read). (2) `OpenDroneMap/docs` (HEAD 74b0fbb308): `source/map-accuracy.rst` (c91ff192d404ba4d), read in its accuracy definitions and rules of thumb. **Nothing was run.** **Checkpoint exclusion from alignment and bundle adjustment was traced in the code on 24 November** (see Open questions). The ODM repository's license is held in `openmvs-opendronemap-license-2026`. Quotations machine-checked against the fetched files."
relevance: "Strand (e), thread 5 of Proposal I: what an open photogrammetry pipeline already reports about measured error at independent checkpoints, and in what form, compared with the ASPRS standard."
parents: [asprs-positional-accuracy-standards-ed2-v2-2024]
children: []
cite_authors: "OpenDroneMap contributors"
cite_year: 2026
cite_title: "OpenSfM, OpenDroneMap fork (source code, commit a851e8d2c7): opensfm/stats.py and opensfm/report.py"
cite_container: "GitHub"
cite_url: "https://github.com/OpenDroneMap/OpenSfM"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# OpenDroneMap's quality report: errors at control and checkpoints

## Summary

**OpenDroneMap (ODM), the open-source drone photogrammetry pipeline, ends each run with a quality report.** Read from its code:
- for every ground point with surveyed coordinates, it triangulates the point from the images and records **the error in x, y and z, the number of inlier observations, the point's role (ground control or checkpoint), and its stated standard deviation**;
- it computes mean, standard deviation, RMSE per axis, average error, and **CE90 and LE90** (the 90th-percentile horizontal and vertical errors);
- **it computes these separately for control points and for checkpoints**, and grades control-point error against multiples of the ground sample distance.

Its documentation gives rules of thumb: relative accuracy of about one to three times the ground sample distance, and absolute accuracy with control of about 2.5 times horizontally and 4 times vertically, citing a 2016 study.

**The report is a statistics file and a PDF. Nothing read binds it to the model it describes.**

## Key claims (with quotes)

**1. Each ground point's role and error are recorded.** *"role_str = "gcp" if gcp.role == pymap.GroundControlPointRole.GCP else "checkpoint""*; each detail carries *""error": {"x": float(error[0]), "y": float(error[1]), "z": float(error[2])},"*, *""n_inliers": sum(inliers_mask),"* and *""sigma": sigma_xyz,"*. (Quoted from the code, line by line.)

**2. Control and checkpoints are separated.** *"# Separate GCP-only and CP-only errors"* and *"# Add separate stats for GCP and CP"*.

**3. The statistics.** RMSE per axis (*"math.sqrt(m_squared[0])"*), and *""""Compute CE90 (horizontal) and LE90 (vertical) accuracy""""*. (Quoted from the code.)

**4. Grading against ground sample distance.** *"# GCP error graded row (based on GSD, same Z thresholds: good <= 3*GSD, avg <= 4*GSD, bad > 5*GSD)"*.

**5. Rules of thumb, from the documentation.** *"In general terms, one can expect the relative accuracy to be in the order of 1 to 3 times the average GSD for the dataset."* *"When using GCP, absolute accuracy can be improved to 2.5 times GSD for the horizontal accuracy and 4 times the GSD for the vertical accuracy (Madawalagama 2016)."*

**6. Relative and absolute are different.** *"Relative accuracy is independent of the location of the map in the world, so a map can have a high relative accuracy (in size and shape) but its position in the world can be shifted (Figure 1)."*

## Relevance to indelible

- ⭐ **The checkpoint method of the ASPRS standard is already implemented in open-source drone photogrammetry.** ODM records residuals per ground point, separates checkpoints from control, and reports RMSE and 90th-percentile errors (claims 1 to 3), much as ASPRS requires (residuals at each checkpoint, mean, standard deviation, RMSE; [[asprs-positional-accuracy-standards-ed2-v2-2024]]). R1's reading: **for thread 5's accuracy half, measuring error against independent checkpoints is not research; it ships.**
- **What does not ship is the binding.** The report is a separate statistics file and PDF. **Nothing read ties it, by hash or signature, to the model, the images and the surveyed checkpoints it describes.** A report could be swapped, or a model edited after its report, and the files would not show it. R1's reading, in Duranti's terms: the record of the test exists, and its bond to the record tested is not kept (`corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`, sections 2 and 3).
- **The grading uses ODM's own thresholds and a different statistic from ASPRS's.** ODM grades average error against multiples of the ground sample distance (claim 4), where ASPRS states RMSE against an accuracy class. **A "good" ODM grade is not an ASPRS statement**, and the two should not be conflated. R1's reading.
- **Each ground point carries its stated standard deviation** (claim 1), so the checkpoint's own uncertainty is recorded. That is the input ASPRS's twice-as-accurate rule and USGS's 2025 change (including checkpoint survey accuracy in product accuracy) both depend on.
- **Claim 6 is the accuracy distinction a provenance record must keep.** A reconstruction can be internally consistent and misplaced in the world. Thread 3's coverage and the internal metrics read so far speak to relative accuracy; **only surveyed checkpoints speak to absolute accuracy.**
- **These numbers are for the photogrammetric model**, the point cloud and orthophoto. A Gaussian splat trained afterward has no such report in the sources read.

## Open questions

- **Answered from the code, 24 November 2026: checkpoints are excluded from both alignment and bundle adjustment.** `opensfm/align.py` (sha256 prefix 71a21a7f6588fd9f): *"# Skip check points — they are not used for alignment"*. `opensfm/src/lib/sfm/src/ba_helpers.cc` (2a3e6710a4044ab9): *"// Skip check points — they are not used in optimization"* and *"continue;  // checkpoints are not used in optimization"*. **So ODM's checkpoint errors are independent of the adjustment, as ASPRS and Sanz-Ablanedo et al. require.** Nothing was run.
- Whether ODM's report states how many checkpoints were used and warns below thirty, as ASPRS requires; not read.
- Madawalagama (2016), the source of the documentation's rules of thumb; not read.
