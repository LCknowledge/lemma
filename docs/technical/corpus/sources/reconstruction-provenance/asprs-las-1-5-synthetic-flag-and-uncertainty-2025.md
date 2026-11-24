---
node: asprs-las-1-5-synthetic-flag-and-uncertainty-2025
cluster: reconstruction-provenance
themes: [metrology, reconstruction-provenance, standards-bodies]
status: analyzed
title: "The LAS point cloud format, version 1.5 (ASPRS, approved August 2025): a per-point Synthetic flag for points not directly observed, Extra Bytes for anything else, and no standard per-point uncertainty after an open discussion since 2017 (LAS issue 37)"
author: "ASPRS LAS Working Group"
url: https://github.com/ASPRSorg/LAS
source_type: standard
date_published: 2025-08
date_captured: 2026-11-24
epistemic_status: "**Primary: the specification's source at `ASPRSorg/LAS` (HEAD 997fc22457), fetched 23 November 2026**: `source/01_intro.txt` (sha256 prefix 7c8c72680c94331f; revision history, purpose), `02.05_point.sub` (fc41a3e58d569f88; the classification bit fields read), `04_optional_vlrs.txt` (3d7dce7a427af553; the Extra Bytes VLR read in its opening). **The specification was searched for uncertainty, accuracy, precision, lineage, provenance and calibration: only the Synthetic and Withheld passages matched.** **Issue 37, *Standardization of common extrabytes*** (opened 21 September 2017, open when fetched, 105 comments): the opening post and the first 100 comments fetched through the GitHub API (combined JSON sha256 prefix 260044d70a10096a); **the comments mentioning uncertainty or TPU read**; the last 5 comments not fetched. The Word drafts attached to the issue were not opened. Quotations machine-checked against the fetched texts."
relevance: "Strand (e), threads 3 and 5 of Proposal I: what the main open point-cloud format can carry about whether a point was observed, and about each point's uncertainty."
parents: [asprs-positional-accuracy-standards-ed2-v2-2024]
children: []
cite_authors: "ASPRS LAS Working Group"
cite_year: 2025
cite_title: "LAS specification 1.5 (R00, source at commit 997fc22457)"
cite_container: "GitHub, ASPRSorg/LAS"
cite_url: "https://github.com/ASPRSorg/LAS"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# LAS 1.5: a flag for "not directly observed", and no standard uncertainty

## Summary

**LAS is the open file format for point clouds, from lidar and increasingly from photogrammetry and sonar**; version 1.5 was approved in August 2025.
- **Every point in the newer point formats carries a Synthetic flag**: set when the point was made by a *"technique other than direct observation"*. Withheld, Key-Point and Overlap flags sit beside it.
- **Anything else goes in Extra Bytes**, a self-describing per-point extension that software unaware of it should copy through.
- **There is no standard per-point uncertainty.** The LAS Working Group's issue on standardizing common extra bytes, including horizontal and vertical uncertainty, has been open since 2017. Contributors from NOAA's uncertainty research call coordinate uncertainty fundamental to every point; others ask whether one field can serve sensors whose uncertainty ranges from sub-millimetre to metres.

## Key claims (with quotes)

**1. What LAS is for.** *"The LASer (LAS) file is intended to contain point cloud data records, including those derived from lidar or other sources."* *"Summary of LAS 1.5 revisions"*: *"R00 - Approved Version (August 2025)."*

**2. The Synthetic flag.** *"If set, this point was created by a"* *"technique other than direct observation"* *"such as digitized from a photogrammetric"* *"stereo model or by traversing a"* *"waveform."* (Quoted cell line by cell line from the specification's table.)

**3. Withheld.** *"If set, this point should not be"* *"included in processing (synonymous with"* *"Deleted)."*

**4. Extra Bytes.** *"The Extra Bytes VLR provides a mechanism whereby additional information can be added to the end of a standard Point Record."* *"It is envisioned that software that is not cognizant of the meaning of the extra bytes will simply copy these bytes when manipulating files."*

**5. Standard uncertainty is still a proposal.** The issue opened in 2017: *"We've discussed listing some standardized extrabytes either in the specification itself or a supplementary document."* In 2018 a draft was updated *"adding the horizontal and vertical uncertainty fields."*

**6. Uncertainty as fundamental.** *"I see coordinate uncertainties as fundamental attributes that should accompany all points in all point clouds (and are required for bathymetric lidar data to be used in hydrographic surveying/nautical charting workflows)"*.

**7. One field may not fit every sensor.** A multibeam sonar user: *"A single prescribed field will have not enough range in one case and not enough resolution in another."* And a NOAA tool in use stores *"vertical uncertainty values in extra bytes as floats, rather than uchar, for increased precision. This differs from the LWG's DRAFT Standard ExtraByte Definitions"*.

## Relevance to indelible

- ⭐ **The open point-cloud standard already has a per-point "not directly observed" flag.** It is thread 3's label (observed or filled) in a format the profession uses (claim 2). **It is binary and self-declared:** nothing in the file shows why a point is or is not synthetic, and a producer who clears the flag is not caught by the format. R1's reading; the same limit as DPGS-SLAM's label ([[luo-dpgs-slam-provenance-labels-2026]]).
- ⭐ **Per-point uncertainty, which the foundations found missing from every record form read, has been proposed for LAS since 2017 and is still not standard** (claims 5 to 7; `corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`, section 4). The people who measure for nautical charts call it fundamental. **The obstacle recorded is not principle but encoding**: units, range and precision across sensors. R1's reading.
- **Extra Bytes is where a per-point uncertainty, coverage count or provenance class can go today** (claim 4), at the cost of every reader needing to know what it means. **A field no standard defines is a private convention**, readable by those who agreed to it.
- **A reconstruction exported as a point cloud can carry the observed/synthetic distinction now, and an uncertainty by convention.** A Gaussian splat has no such standard format in the sources read. R1's reading.

## Open questions

- The last five comments on issue 37, and whether a standard extra-bytes list was published elsewhere (a wiki or supplement); not checked.
- The draft Standard ExtraBytes documents attached to the issue; not opened.
- COPC (cloud-optimized point clouds) and E57; not read.
- Whether any splat file format carries per-primitive provenance or uncertainty.
