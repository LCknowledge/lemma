---
node: khronos-gltf-khr-gaussian-splatting-2026
cluster: reconstruction-provenance
themes: [reconstruction-provenance, standards-bodies, capture-provenance]
status: analyzed
title: "Khronos Group, KHR_gaussian_splatting (glTF 2.0 extension; status: Complete, Ratified, 2026): the first ratified interchange format for Gaussian splats defines geometry and color only, and lets later extensions add attributes"
author: "Khronos Group; contributors from Cesium, Niantic Spatial, Esri, Nvidia, Huawei, Autodesk and independent members"
url: https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_gaussian_splatting
source_type: standard
date_published: 2026
date_captured: 2026-11-24
epistemic_status: "**Primary: the extension's README in the Khronos glTF repository (HEAD da88a3bbbe), fetched 24 November 2026 (sha256 prefix d01452284b84cd76), 38,845 bytes; copyright line 2026, licensed CC BY 4.0.** **Read: contributors, status, overview, the attribute table's opening and the scale and rotation definitions, and 'Extending the Base Extension'; searched in full for uncertainty, confidence, provenance, lineage, accuracy and metadata**: the only match is the Khronos disclaimer's word *accuracy*. The ratification date is not stated in the file; the year is the copyright line's. Quotations machine-checked against the fetched file."
relevance: "Strand (e), threads 3 to 5 of Proposal I: what the ratified exchange format for Gaussian splats can carry about each splat's provenance or uncertainty, which decides whether thread 3's and thread 5's evidence can travel with a splat model in a standard file."
parents: [asprs-las-1-5-synthetic-flag-and-uncertainty-2025]
children: []
cite_authors: "Khronos Group"
cite_year: 2026
cite_title: "KHR_gaussian_splatting (glTF 2.0 extension specification, commit da88a3bbbe)"
cite_container: "GitHub, KhronosGroup/glTF"
cite_url: "https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_gaussian_splatting"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# KHR_gaussian_splatting: a ratified splat format with no quality fields

## Summary

**Khronos, the body behind glTF, has ratified a standard way to store Gaussian splats in glTF files**, written with Cesium, Niantic Spatial, Esri, Nvidia, Huawei, Autodesk and others.
- Each splat is a point with position, rotation, scale, opacity and spherical-harmonic color.
- Readers that do not know the extension can fall back to a sparse point cloud.
- **The extension is built to be extended**: later extensions may add attributes and properties, prefixed with their own names.

**Nothing in it records whether a splat was observed or generated, how many views supported it, or its uncertainty.** Its only use of *accuracy* is Khronos's disclaimer.

## Key claims (with quotes)

**1. Status.** *"Complete, Ratified by the Khronos Group"*.

**2. What a splat is, in the format.** *"This extension defines 3D Gaussian splats by their position, rotation, scale, opacity, and spherical harmonics, which provide both diffuse and specular color. These values are stored as attributes on a point primitive."*

**3. Fallback.** *"Since the extension treats the 3D Gaussian splats as point primitives, a graceful fallback to treating the data as a sparse point cloud is possible."*

**4. Designed to be extended.** *"the extension is intentionally designed to be extended itself, allowing future extensions to introduce new kernel types, color spaces, projection methods, and sorting methods"*. And: *"Extensions MAY define additional attributes or custom properties as needed to support new features. Attribute semantics SHOULD be prefixed with their respective extension name to avoid naming collisions."*

**5. Training details are optional hints.** The projection property *"is typically provided by the training process for the splats."*

## Relevance to indelible

- ⭐ **The ratified splat format has no place for provenance or uncertainty.** A splat leaves a pipeline as position, shape, opacity and color (claim 2). **Every reliability signal thread 3 found** (DPGS-SLAM's label, PRIMU's coverage, ConFixGS's confidence) **has no standard field to travel in** ([[luo-dpgs-slam-provenance-labels-2026]]; [[gottwald-primu-splat-uncertainty-coverage-2025]]; [[song-confixgs-reprojection-confidence-2026]]). R1's reading.
- **Point clouds are one step ahead.** LAS has a per-point Synthetic flag and an open proposal for per-point uncertainty ([[asprs-las-1-5-synthetic-flag-and-uncertainty-2025]]). **The splat format has neither**, though its fallback treats splats as a point cloud (claim 3).
- **The door is open by design** (claim 4). An extension may add per-splat attributes under its own prefix. **A provenance or uncertainty extension would be a standards contribution through Khronos**, not a fork. R1's reading of the mechanism the format provides; whether anyone should propose one is the Steward's question, and anything describing a mechanism falls under Blocker 9.
- **Who wrote it matters for the ventures.** Cesium, Esri and Niantic Spatial are where geospatial splats are served. A field these platforms ignore carries nothing to users.

## Open questions

- The ratification date and any companion extensions (compression, for example `KHR_gaussian_splatting` extensions under review); not checked.
- Whether glTF's general metadata mechanisms (for example `EXT_structural_metadata`, used in 3D Tiles) could carry per-splat provenance today; not read.
