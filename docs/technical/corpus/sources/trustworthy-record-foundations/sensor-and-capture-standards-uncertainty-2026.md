---
node: sensor-and-capture-standards-uncertainty-2026
cluster: trustworthy-record-foundations
themes: [metrology, capture-provenance, standards-bodies]
status: analyzed
title: "Do capture and sensor standards carry a measurement's uncertainty and calibration? The C2PA Technical Specification 2.4, and the W3C Semantic Sensor Network Ontology (SOSA/SSN, Recommendation 2017)"
author: "Coalition for Content Provenance and Authenticity; W3C and OGC Spatial Data on the Web Working Group"
url: https://www.w3.org/TR/vocab-ssn/
source_type: standard
date_published: "2017-10-19 (SSN, links corrected 2017-12-08); 2026 (C2PA 2.4)"
date_captured: 2026-11-23
epistemic_status: "**Primaries, fetched 23 November 2026.** (1) W3C, *Semantic Sensor Network Ontology*, W3C Recommendation 19 October 2017 (sha256 prefix e824c6e21a8e18b6): **the definitions of sosa:Observation, sosa:Procedure, sosa:usedProcedure and the ssn-system capability classes read**; the rest not read. (2) C2PA Technical Specification at the 2.4 path on spec.c2pa.org (46b1fab905aee578), the version the corpus already cites as 2.4 (`c2pa-spec-revocation-validation-2.4`); **searched in full for calibration, uncertainty, accuracy, precision and sensor**, and the passages found read. **An absence claim rests on a text search of the HTML as extracted**; the CDDL and JSON schemas were not searched. Quotations machine-checked against the extracted texts."
relevance: "The walk's strand (d) and threads 2 to 6: whether the standards a sensor-sealed record would use can carry what metrology says a measurement result needs (its uncertainty and calibration)."
parents: [jcgm-vim-gum-measurement-uncertainty]
children: []
cite_authors: "Haller, A., Janowicz, K., Cox, S., Le Phuoc, D., Taylor, K., & Lefrançois, M."
cite_year: 2017
cite_title: "Semantic Sensor Network Ontology (W3C Recommendation)"
cite_container: "W3C"
cite_url: "https://www.w3.org/TR/vocab-ssn/"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Capture and sensor standards, and what a measurement needs

## Summary

**Neither standard read carries what the GUM says completes a measurement result.**
- **C2PA 2.4, the content-provenance standard, never mentions calibration, uncertainty, precision or a sensor.** Its one use of "accuracy" disclaims it: a signer is not responsible for the accuracy of GPS metadata in EXIF. **C2PA attests who signed what, not how well anything was measured.**
- **The W3C's sensor ontology (SOSA/SSN)** describes a sensor's accuracy, precision, resolution and drift as capabilities of the system under stated conditions, as on a datasheet. An observation can point to the procedure used. **It has no term for a single result's uncertainty or for a calibration event.**

**The gap between metrology and provenance is open in the standards read.**

## Key claims (with quotes)

**1. C2PA's single use of accuracy is a disclaimer.** *"the signer is not responsible for the accuracy of a GPS location appearing in EXIF metadata, even if that metadata is covered by the hard binding."*

**2. C2PA's capture device is an actor that signs.** An actor is *"A human or non-human (hardware or software) that is participating in the C2PA ecosystem. For example: a camera (capture device), image editing software, cloud service or the person using such tools."* In its example, the camera creates a manifest with *"information about the camera itself, a thumbnail of the image and some cryptographic hashes that bind the photograph to the manifest."*

**3. C2PA's terms, counted.** In the 2.4 text as extracted: *calibration* 0, *uncertainty* 0, *precision* 0, *sensor* 0, *accuracy* 1 (claim 1). R1's count.

**4. SSN's accuracy is metrology's.** Accuracy is *"The closeness of agreement between the Result of an Observation (resp. the command of an Actuation ) and the true value of the observed ObservableProperty"* *"under the defined Conditions"*. (Quoted with the extraction's spacing.)

**5. SSN's precision, drift and resolution.** Precision: *"a measure of a Sensor 's ability to consistently reproduce an Observation , under the defined Conditions"*. Drift: *"a continuous or incremental change in the reported values of Observations over time for an unchanging Property under the defined Conditions"*. Resolution: *"the smallest difference in the value of a ObservableProperty being observed that would result in perceptably different values of Observation Results"*.

**6. These are capabilities of the system, not of a result.** A system capability *"Describes normal measurement, actuation, sampling properties such as accuracy, range, precision, etc. of a System under some specified Conditions such as a temperature range."*

**7. An observation is an estimate, made by a procedure.** An observation is the *"Act of carrying out an (Observation) Procedure to estimate or calculate a value of a property of a FeatureOfInterest"*. A procedure *"explains the steps to be carried out to arrive at reproducible Results."*

**8. SSN's terms, counted.** In the Recommendation as extracted: *calibration* 0, *uncertainty* 0. R1's count.

## Relevance to indelible

- **This is the measurement side of the walk's honesty floor.** The corpus already holds that C2PA attests origin, not truth (Krawetz; the C2PA co-founder quoted in [[ietf-scitt-rfc9943]]). **Here the same limit appears for measurement: C2PA carries no field for how well a capture measured the scene, and disclaims the accuracy of location metadata it binds.** A sealed image is authentic as a file; nothing in the manifest standard speaks to its accuracy.
- **The design scope asks for accuracy built into function, into the sensors.** By the GUM's standard ([[jcgm-vim-gum-measurement-uncertainty]]), **a sensor-sealed record would need to carry each result's uncertainty, the sensor's calibration state and its calibration chain**, none of which C2PA defines. **SSN supplies part of the vocabulary** (accuracy, precision, drift and resolution as sensor capabilities under conditions; the procedure used) **and lacks the rest** (per-result uncertainty; calibration events). R1's reading: **a sensor record format that joins SSN's capability terms, the GUM's uncertainty statement and a sealed calibration history is a gap no standard read fills.** That is a finding about standards, not a candidate mechanism.
- **Drift (claim 5) is why calibration has a time dimension.** A sensor's error changes between calibrations; a record sealed today needs the calibration state as of today. **This meets Proposal G's time dimension** (durability of the anchor) from the measurement side.
- **For CoBuild (deliverable 3)**, the same holds for community measurements: **an indicator reading should name its procedure and its uncertainty** (SSN's procedure; ERS's margins).

## Open questions

- OGC and ISO's Observations, Measurements and Samples (ISO 19156:2023) and SensorML: do they carry per-result uncertainty and calibration? Not read.
- The C2PA CDDL schemas, and any C2PA assertion proposals touching sensor data; not searched.
- Sensor-level standards: EMVA 1288 (image sensor characterization), and calibration practice for low-cost environmental sensors (EPA's performance targets).

```refs
- key: c2pa-technical-specification-2-4
  authors: Coalition for Content Provenance and Authenticity
  title: C2PA Technical Specification (version 2.4)
  year: 2026
  publisher: C2PA
  url: https://spec.c2pa.org/specifications/specifications/2.4/specs/C2PA_Specification.html
  type: standard
  status: agent-verified
```
