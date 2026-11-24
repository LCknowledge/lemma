---
node: jcgm-vim-gum-measurement-uncertainty
cluster: trustworthy-record-foundations
themes: [metrology, epistemic-infrastructure, sensor-root-of-trust]
status: analyzed
title: "The International Vocabulary of Metrology (JCGM 200:2012, VIM 3) and the Guide to the Expression of Uncertainty in Measurement (JCGM 100:2008, GUM): what accuracy, uncertainty, calibration and traceability mean"
author: "Joint Committee for Guides in Metrology (BIPM, IEC, IFCC, ILAC, ISO, IUPAC, IUPAP, OIML)"
url: https://www.bipm.org/documents/20126/2071204/JCGM_200_2012.pdf
source_type: report
date_published: "2012 (VIM 3, 2008 version with minor corrections); 2008 (GUM 1995 with minor corrections)"
date_captured: 2026-11-23
epistemic_status: "**Primary, normative international guidance, from BIPM's own copies, fetched 23 November 2026.** (1) JCGM 200:2012 (sha256 prefix 41bbf068fbc0d798), 108 pages: **definitions 2.3, 2.9, 2.13 to 2.15, 2.26, 2.39 and 2.41 read in full with their notes as far as quoted**; the rest not read. (2) JCGM 100:2008 (8a603e99d236a65d), 134 pages: **clauses 0.1, 2.3.2 to 2.3.4, 3.1.2 to 3.1.3, 3.3.1, 3.4.1 and 3.4.8 read**; the propagation method (clause 5) and annexes not read. Text extracted with pypdf; hyphenated line breaks in the extraction are joined by the checker. Quotations machine-checked against the extracted texts."
relevance: "The walk's strand (d), measurement and uncertainty: the design scope's 'accuracy', and what a sensor record must carry for its accuracy to be checkable. Bears on threads 2 to 6 (sensors), on CoBuild's deliverable 3 (indicators), and on C2 (scoring against authenticated ground truth)."
parents: []
children: []
cite_authors: "Joint Committee for Guides in Metrology"
cite_year: 2012
cite_title: "International vocabulary of metrology: Basic and general concepts and associated terms (VIM) (3rd ed., JCGM 200:2012)"
cite_container: "BIPM"
cite_url: "https://www.bipm.org/documents/20126/2071204/JCGM_200_2012.pdf"
cite_type: report
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Metrology's definitions: accuracy, uncertainty, calibration, traceability

## Summary

**Metrology, the science of measurement, has precise words for the third facet of the design scope.**
- **Accuracy** is how close a measured value is to the true value of what was meant to be measured. **It is never given a number**, because the true value is not known.
- **What a measurement can state is its uncertainty**: a quantified spread of values that could reasonably be attributed to what was measured.
- **A result without its uncertainty is incomplete.**
- **Traceability** ties a result to a reference through an unbroken, documented chain of calibrations, each adding to the uncertainty.

The GUM ends its general clauses by saying that **no framework substitutes for the critical thinking and integrity of the people who measure.**

## Key claims (with quotes)

**1. What is measured must be defined.** A measurand is the *"quantity intended to be measured"* (VIM 2.3). The GUM: *"The measurand should be defined with sufficient completeness with respect to the required accuracy"* (3.1.3).

**2. A result is a set of values plus information, not a single number.** A measurement result is a *"set of quantity values being attributed to a measurand together with any other available relevant information"*; it *"is generally expressed as a single measured quantity value and a measurement uncertainty"* (VIM 2.9, note 2).

**3. Accuracy is a closeness, never a number.** Measurement accuracy is *"closeness of agreement between a measured quantity value and a true quantity value of a measurand"*. *"The concept 'measurement accuracy' is not a quantity and is not given a numerical quantity value. A measurement is said to be more accurate when it offers a smaller measurement error."* (VIM 2.13.)

**4. Trueness and precision are different things.** Trueness is closeness of the average of replicate values to *"a reference quantity value"*; it *"is inversely related to systematic measurement error, but is not related to random measurement error"* (VIM 2.14). Precision is *"closeness of agreement between indications or measured quantity values obtained by replicate measurements on the same or similar objects under specified conditions"* (VIM 2.15).

**5. Uncertainty is what can be stated.** Measurement uncertainty is a *"non-negative parameter characterizing the dispersion of the quantity values being attributed to a measurand, based on the information used"* (VIM 2.26). It *"includes components arising from systematic effects"* (note 1).

**6. A result is incomplete without its uncertainty.** *"the result of a measurement (B.2.11) is only an approximation or estimate (C.2.26) of the value of the measurand and thus is complete only when accompanied by a statement of the uncertainty (B.2.18) of that estimate."* (GUM 3.1.2.) And: *"it is obligatory that some quantitative indication of the quality of the result be given so that those who use it can assess its reliability."* (GUM 0.1.)

**7. Even a corrected result is an estimate.** *"The result of a measurement after correction for recognized systematic effects is still only an estimate of the value of the measurand"* (GUM 3.3.1).

**8. Two ways to evaluate uncertainty.** Type A: *"by the statistical analysis of series of observations"*; Type B: *"by means other than the statistical analysis of series of observations"* (GUM 2.3.2, 2.3.3).

**9. Calibration and traceability.** Calibration establishes *"a relation between the quantity values with measurement uncertainties provided by measurement standards and corresponding indications with associated measurement uncertainties"* (VIM 2.39). Metrological traceability is the *"property of a measurement result whereby the result can be related to a reference through a documented unbroken chain of calibrations, each contributing to the measurement uncertainty"* (VIM 2.41).

**10. No framework replaces integrity.** *"Although this Guide provides a framework for assessing uncertainty, it cannot substitute for critical thinking, intellectual honesty and professional skill."* (GUM 3.4.8.)

## Relevance to indelible

- **This sharpens the design scope's word "accuracy".** Archival science uses accuracy for the exactness and correctness of a record's content, dependent on the author's competence and on the controls over how data are recorded and transmitted ([[interpares-authenticity-reliability-duranti]]). **Metrology says accuracy itself cannot be stated as a number; what a measurement record can carry is a measured value, its uncertainty, how that uncertainty was evaluated (Type A or B), and its calibration chain** (claims 3, 5, 6, 9). R1's reading: **a sensor record that seals a value without its uncertainty and calibration state is, by the GUM's standard, an incomplete result made tamper-evident.**
- **Traceability is the metrological twin of provenance.** An unbroken, documented chain of calibrations, each adding uncertainty (claim 9), has the same shape as the chain of custody the walk seals, and as PROV's derivation ([[w3c-prov-data-model-2013]]). **Sealing a record at the sensor collapses the handoff from measurement to file; it does not collapse the calibration chain behind the sensor**, which must travel with the record. That joins the Steward's design scope (into the sensors themselves) to a standard vocabulary.
- **Trueness against a reference is the C2 question.** A subnet scoring forecasts against ERA5 scores trueness against a reference someone else keeps (PC-62). **Authenticated field measurements would be a reference value with a stated uncertainty**, which is what a fair score needs. R1's reading.
- **For CoBuild (deliverable 3):** survey indicators and modeled county figures are measurements too. **Each should carry its uncertainty** (ERS's margin of error, CHR's confidence intervals), which the GUM makes obligatory for any result used to compare.
- **Claim 10 is the honesty floor, stated by metrologists.** It is the same position as SCITT's (registering a statement proves only who issued it, [[ietf-scitt-rfc9943]]): a mechanism can carry an uncertainty or a signature; it cannot supply the integrity of whoever produced it.

## Open questions

- The GUM's propagation method (clause 5) and its Supplement 1 (Monte Carlo); the VIM's chapters on measuring instruments and measurement standards.
- How sensor standards (for image sensors, environmental monitors) state uncertainty and calibration, and whether any capture-provenance standard carries them (C2PA, OSAC).
- ISO/IEC 17025 (calibration laboratories), paywalled.

```refs
- key: jcgm-100-2008-gum
  authors: Joint Committee for Guides in Metrology
  title: Evaluation of measurement data, Guide to the expression of uncertainty in measurement (JCGM 100:2008)
  year: 2008
  publisher: BIPM
  url: https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf
  type: report
  status: agent-verified
```
