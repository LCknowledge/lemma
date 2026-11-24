---
node: ogc-iso-19156-observations-measurements-samples-2023
cluster: reconstruction-provenance
themes: [metrology, standards-bodies, sensor-root-of-trust]
status: analyzed
title: "OGC Abstract Specification Topic 20, Observations, Measurements and Samples, version 3.0.0 (published 26 May 2023; the OGC text of ISO 19156:2023): every observation may carry resultQuality and parameters such as instrument settings and calibrations, and observed values are defined as having finite uncertainty"
author: "Open Geospatial Consortium (editors Schleidt, K., & Rinne, I.)"
url: https://docs.ogc.org/as/20-082r4/20-082r4.html
source_type: standard
date_published: 2023-05-26
date_captured: 2026-11-24
epistemic_status: "**Primary, OGC's own HTML of document 20-082r4, fetched 24 November 2026 (sha256 prefix 510ec2a13713f175).** **Read: the front matter; the passage defining observations as estimates with finite uncertainty; the resultQuality and parameter attributes (9.2.4, 9.2.5) with their notes; the migration table from ISO 19156:2011; and every passage mentioning calibration (four) or uncertainty (one).** The rest of the model (sampling, the conceptual schemas) was not read. **That this OGC text is the content of ISO 19156:2023 rests on its own migration tables naming ISO 19156:2023 classes**; the ISO edition, which is paywalled, was not read. Quotations machine-checked against the extracted text."
relevance: "Strand (e), sensors throughout, and the foundations' finding on uncertainty: whether the standard model for observations has a place for a single result's quality and for calibration."
parents: [sensor-and-capture-standards-uncertainty-2026]
children: []
cite_authors: "Schleidt, K., & Rinne, I. (Eds.)"
cite_year: 2023
cite_title: "OGC abstract specification topic 20: Observations, measurements and samples (Version 3.0.0, OGC 20-082r4)"
cite_container: "Open Geospatial Consortium"
cite_url: "https://docs.ogc.org/as/20-082r4/20-082r4.html"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Observations, Measurements and Samples (ISO 19156:2023)

## Summary

**The standard model for observations in geospatial and environmental data treats every observation as an estimate made by an identifiable procedure, with finite uncertainty.** Each observation can carry:
- **resultQuality**: *"Information pertaining to the data quality of the result"*, assessed by the ISO 19157 data-quality series, with multiple measures allowed;
- **parameters**: event-specific values such as *"instrument settings, calibrations or inputs, local position, detection limits, asset identifier or operator"*.

**So, unlike C2PA and W3C SSN, this model has a per-result quality slot and a place to record calibration for each observation.** Both are optional, and resultQuality's type is open (*Any*).

## Key claims (with quotes)

**1. Observations have uncertainty.** *"Observations concern properties (e.g. shape, colour) whose values are determined using an identifiable procedure, in which there is a finite uncertainty in the result. This can be contrasted with properties whose values are specified by assertion (e.g. name, owner) and are therefore exact."*

**2. Per-result quality.** resultQuality is *"Information pertaining to the data quality of the result ."* *"This instance-specific description complements the description of the observation Procedure, which provides information concerning the quality of all observations using this procedure. The quality of a result can be assessed following the procedures in the ISO 19157 series. Multiple measures can be provided."* (Quoted with the extraction's spacing.)

**3. Calibration per observation.** *"parameters bound to the observation act, such as instrument settings, calibrations or inputs, local position, detection limits, asset identifier or operator may augment the description of a standard procedure."*

**4. Instruments measure through calibration.** *"For modern instruments, the primary observable property is almost always voltage or resistance or frequency from some kind of sensing element, so the "procedure" typically involves calibrations, etc. built on a theory of operation for the sensor."*

**5. Optional and open.** In the model, *"resultQuality: Any [0..*]"* and *"parameter: NamedValue [0..*]"*.

## Relevance to indelible

- ⭐ **This corrects the scope of the foundations' finding.** The foundations synthesis found no per-result uncertainty or calibration in the record forms read, and listed ISO 19156 as unread (`corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`, section 4 and "What this does not establish"). **ISO 19156:2023 has both, as optional slots** (claims 2, 3 and 5). R1's reading: the gap is narrower than the synthesis stated. Observation standards provide a place for a result's quality and calibration; **capture-provenance standards (C2PA) and the sensor ontology read (SSN) do not, and nothing makes the slots mandatory.** The synthesis is revised accordingly.
- **Its definition of an observation is the GUM's** (claim 1): an estimate with finite uncertainty, by a procedure ([[jcgm-vim-gum-measurement-uncertainty]]). It also draws Duranti's line between what is measured and what is asserted.
- **Per-observation quality complements per-procedure quality** (claim 2). That is EMVA 1288's datasheet (the procedure's quality, [[emva-1288-linear-4-0-camera-characterization-2021]]) against a quality statement for this one result. **ASPRS's "produced to meet" and "tested to meet" are the same pair** ([[asprs-positional-accuracy-standards-ed2-v2-2024]]).
- **Open types travel poorly.** resultQuality is *Any*, so two systems can both comply and not understand each other's quality statements. That is the same encoding problem LAS issue 37 has been working on since 2017 ([[asprs-las-1-5-synthetic-flag-and-uncertainty-2025]]).

## Open questions

- ISO 19157 (data quality), which defines the measures resultQuality would use; paywalled at ISO, not read.
- SensorML and the OGC SensorThings API, which implement observation models; not read.
- Whether any capture-provenance or reconstruction system writes observations in this model; none found in the corpus.
