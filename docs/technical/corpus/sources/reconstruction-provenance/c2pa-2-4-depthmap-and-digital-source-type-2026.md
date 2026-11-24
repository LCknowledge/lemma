---
node: c2pa-2-4-depthmap-and-digital-source-type-2026
cluster: reconstruction-provenance
themes: [capture-provenance, standards-bodies, metrology, reconstruction-provenance]
status: analyzed
title: "C2PA Technical Specification 2.4: the depthmap assertion (optically captured depth, with an optional per-pixel confidence image and the capturing device's make, model and software) and the digital source type field, bound to IPTC's vocabulary"
author: "Coalition for Content Provenance and Authenticity (C2PA)"
url: https://spec.c2pa.org/specifications/specifications/2.4/specs/C2PA_Specification.html
source_type: standard
date_published: 2026
date_captured: 2026-11-24
epistemic_status: "**Primary: the specification at the 2.4 path on spec.c2pa.org, fetched 24 November 2026 (sha256 prefix 46b1fab905aee578, the same bytes read on 23 November for `sensor-and-capture-standards-uncertainty-2026`).** **Read: section 18.22 (Depthmap) in full, including its CDDL schema and example; the passages defining the digitalSourceType field's allowed values; one generative-AI example.** Text extracted from the HTML; quotations machine-checked against the extraction. **This node refines `sensor-and-capture-standards-uncertainty-2026`**, whose text search for calibration, uncertainty, precision and sensor found none: that remains true of those words, but the depthmap assertion carries a per-pixel confidence image, which that search did not look for."
relevance: "Strand (e), threads 4 and 6 of Proposal I, and the foundations' finding on uncertainty: what C2PA can say about depth captured with an image, whether depth may be inferred, and how a rendered view would have to declare its source."
parents: [sensor-and-capture-standards-uncertainty-2026, iptc-digital-source-type-vocabulary-2024]
children: []
cite_authors: "Coalition for Content Provenance and Authenticity"
cite_year: 2026
cite_title: "C2PA technical specification (version 2.4)"
cite_container: "C2PA"
cite_url: "https://spec.c2pa.org/specifications/specifications/2.4/specs/C2PA_Specification.html"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# C2PA 2.4: the depthmap assertion and the digital source type

## Summary

**Two parts of C2PA 2.4 bear on 3D capture and rendered views.**
- **The depthmap assertion** binds a depth map to a captured image. **Depth must be captured optically, never inferred from a single image by a machine-learning model.** It may carry a per-pixel **confidence image**, and the make, model and software of the device that produced the depth.
- **The digital source type field** says how an asset came to be. Its value **must be an IPTC term or one of two C2PA additions** (empty, and trained algorithmic data). So C2PA inherits IPTC's gap: no term for a view rendered from a reconstruction of real captures ([[iptc-digital-source-type-vocabulary-2024]]).

## Key claims (with quotes)

**1. What a depthmap assertion is.** *"A depthmap assertion provides a 3D description of the scene being captured by a camera."*

**2. Depth must be measured, not inferred.** *"C2PA depthmap assertions shall be captured optically, not inferred from a single 2D image via, for example, a machine learning model."*

**3. A confidence image is allowed.** The schema includes *""GDepth:Confidence": base64-string-type, ; The base64 encoded confidence image."* and *"The confidence map should have the same size as the depthmap"*. (Quoted from the CDDL as extracted.)

**4. The device is named.** *""GDepth:Manufacturer""*, *""GDepth:Model""* and *""GDepth:Software""* record *"The manufacturer of the device that created this depthmap"*, its model and *"The software that created this depthmap"*.

**5. The source type is IPTC's.** The digitalSourceType value *"shall be one of the terms defined by the IPTC or a C2PA specific value from the list below"*; the C2PA values are *"http://c2pa.org/digitalsourcetype/empty"* and *"http://c2pa.org/digitalsourcetype/trainedAlgorithmicData"*.

## Relevance to indelible

- ⭐ **C2PA already draws thread 3's line for depth: measured, not inferred.** A depth map in a C2PA manifest must be captured optically (claim 2). **That is exactly the distinction DPGS-SLAM's "observed" Gaussians blur**, whose depth comes from a learned predictor ([[luo-dpgs-slam-provenance-labels-2026]]). R1's reading: by C2PA's rule, predicted depth could not be asserted as a C2PA depth map.
- ⭐ **This corrects the foundations' table on C2PA.** The foundations synthesis recorded no per-result uncertainty term in C2PA 2.4, from a word search ([[sensor-and-capture-standards-uncertainty-2026]]). **The depthmap assertion does carry an optional per-pixel confidence image** (claim 3). It is a confidence in GDepth's sense, with no stated method or calibration, not a measurement uncertainty in the GUM's sense; and nothing comparable exists for the image's own pixel values. R1's reading; the synthesis is revised to say so.
- **The device that made the depth is named** (claim 4): make, model, software. **Calibration state is not among the fields.** For thread 6, a drone's depth sensor could be named in the manifest; its calibration could not, in the schema read.
- **A rendered view has to borrow a label** (claim 5). Under C2PA 2.4 it must use an IPTC term, none of which fits ([[iptc-digital-source-type-vocabulary-2024]]). **For thread 4, a checkable rendered view first needs a truthful declaration that it is rendered, and the standard offers none.**

## Open questions

- Whether C2PA has other 3D assertions (for example for meshes, point clouds or splats) in 2.4 or under development; only section 18.22 was read.
- What a GDepth confidence value means and how capture devices compute it; Google's GDepth reference not read.
