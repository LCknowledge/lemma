---
node: cesium-ext-structural-metadata-property-attributes-2026
cluster: reconstruction-provenance
themes: [reconstruction-provenance, standards-bodies]
status: analyzed
title: "EXT_structural_metadata (glTF 2.0 vendor extension, Cesium; status in the copy read: Draft): property attributes attach typed metadata to each vertex of a point primitive, which is how splats are stored"
author: "Cesium (glTF vendor extension authors)"
url: https://github.com/CesiumGS/glTF/tree/3d-tiles-next/extensions/2.0/Vendor/EXT_structural_metadata
source_type: standard
date_published: "2026 (branch head as fetched)"
date_captured: 2026-11-24
epistemic_status: "**Primary: the extension README on the `3d-tiles-next` branch of `CesiumGS/glTF` (HEAD 9d7c566e08), fetched 24 November 2026 (sha256 prefix 2f5579b8d6698a0b), 30,885 bytes.** The file was not found at the same path in `KhronosGroup/glTF`. **Read: the status, the overview of storage formats, and the Property Attributes section with its point-cloud example.** The schema definition, property tables and property textures were not read. **The status line in this copy reads 'Draft'**; whether a later or ratified version exists elsewhere was not checked. Quotations machine-checked against the fetched file."
relevance: "Strand (e), threads 3 and 5 of Proposal I: whether per-splat provenance, coverage or uncertainty can travel in a standard glTF file today, given that KHR_gaussian_splatting defines no such field."
parents: [khronos-gltf-khr-gaussian-splatting-2026]
children: []
cite_authors: "Cesium"
cite_year: 2026
cite_title: "EXT_structural_metadata (glTF 2.0 vendor extension, draft, commit 9d7c566e08)"
cite_container: "GitHub, CesiumGS/glTF"
cite_url: "https://github.com/CesiumGS/glTF/tree/3d-tiles-next/extensions/2.0/Vendor/EXT_structural_metadata"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# EXT_structural_metadata: per-point metadata in glTF

## Summary

**EXT_structural_metadata lets a glTF file declare a schema of metadata classes and attach their values to the geometry.** One of its storage forms, **property attributes**, ties metadata to each vertex of a mesh primitive; its own example is a point cloud with a direction and magnitude for every point. **Since KHR_gaussian_splatting stores splats as point primitives, a per-splat provenance class, coverage count or uncertainty could be declared and carried this way**, readable by any software that implements the extension and knows the class. The copy read is marked Draft.

## Key claims (with quotes)

**1. Status.** *"Draft"*, under the README's Status heading.

**2. What it stores.** *"The storage formats that are defined in this extension allow storing metadata in standard glTF vertex attributes, or in the channels of a texture."*

**3. Property attributes.** *"Property attributes associate vertex attributes of a mesh primitive with a metadata class."* The types allowed *"are therefore restricted to the types that are supported by standard glTF accessors."*

**4. Point clouds are the example.** *"An example of a property attribute that represents information about the movement of points in a point cloud."*

## Relevance to indelible

- **A carrier exists; a meaning does not.** Per-splat values can ride in a glTF file through property attributes (claims 3 and 4), against KHR_gaussian_splatting's point primitives ([[khronos-gltf-khr-gaussian-splatting-2026]]). **What no standard read defines is the class itself**: what "observed", "coverage" or "uncertainty" mean for a splat and how they were computed. R1's reading: as with LAS's Extra Bytes ([[asprs-las-1-5-synthetic-flag-and-uncertainty-2025]]), a field with no shared definition is a private convention.
- **Carrying a value is not binding it.** A metadata field in the file can be edited like any other. **Whether the value is the one the pipeline computed is a question of sealing**, which no format read addresses. That is the same gap as ODM's unbound report ([[opendronemap-opensfm-quality-report-checkpoints-2026]]).

## Open questions

- Whether EXT_structural_metadata has a later or ratified version (for example in 3D Tiles 1.1's specification); not checked.
- Whether any viewer used for geospatial splats (Cesium, Esri) reads property attributes on splat primitives; not checked.
