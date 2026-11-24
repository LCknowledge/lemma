---
node: casey-error-uncertainty-digital-evidence-2002
cluster: trustworthy-record-foundations
themes: [evidentiary, metrology, threat-models]
status: analyzed
title: "Casey, Error, Uncertainty, and Loss in Digital Evidence, International Journal of Digital Evidence 1(2), Summer 2002"
author: "Casey, E."
url: https://www.utica.edu/academic/institutes/ecii/publications/articles/A0472DF7-ADC9-7FDE-C80B5E5B306A85C4.pdf
source_type: paper
date_published: 2002
date_captured: 2026-11-23
epistemic_status: "**Primary, from the journal's own archive at Utica University's Economic Crime Institute, fetched 23 November 2026 (sha256 prefix b3bcee4c6e4a8fc0).** **Read: the abstract, the introduction, all of section 2 (temporal and origin uncertainty, estimating uncertainty, and the certainty scale in Table 1), the opening of section 3, and the conclusions; the worked log-tampering, corruption and loss examples in the rest of section 3 were skimmed.** The journal issued no DOIs; citing works give the pages as 1 to 45, not checked here. Casey's legal remarks are his 2002 reading of US practice. Quotations machine-checked against the extracted text, including the source's own spelling *probabitive*."
relevance: "Strand (d): the first systematic treatment of uncertainty in digital evidence. It joins metrology's complete result to the law of evidence, with an ordinal certainty scale for records that cannot be given a numeric uncertainty, in which tamper protection and independent corroboration raise certainty."
parents: [duranti-digital-diplomatics-records-forensics-2009]
children: []
cite_authors: "Casey, E."
cite_year: 2002
cite_title: "Error, uncertainty, and loss in digital evidence"
cite_container: "International Journal of Digital Evidence"
cite_volume: "1"
cite_issue: "2"
cite_url: "https://www.utica.edu/academic/institutes/ecii/publications/articles/A0472DF7-ADC9-7FDE-C80B5E5B306A85C4.pdf"
cite_type: journal
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Error, uncertainty and loss in digital evidence

## Summary

**Casey argues that every piece of digital evidence carries uncertainty, that in 2002 nobody was evaluating it, and that forensic examiners must.** Digital records are separated in time, space and layers of abstraction from the events they represent. So clocks drift, origins can be masked, and logs are lost, corrupted or fabricated.

Numeric uncertainty can sometimes be computed: his worked clock-offset example gives ±13 hours at 95% confidence, while warning that it is suspect. **Where it cannot, he proposes a seven-level certainty scale, C0 to C6**:
- C0: evidence contradicts known facts;
- C2: a single source not protected against tampering;
- C4: evidence protected against tampering, or several independent sources that agree;
- C5: several independent, tamper-protected sources that agree;
- C6: tamper-proof and unquestionable, a level that **he says did not exist**.

## Key claims (with quotes)

**1. The gap in 2002.** *"Despite the potentially grave ramifications of relying on faulty information in the investigative or probabitive stages, the uncertainty in digital evidence is not being evaluated at present"*. His definition: *"Uncertainty is the probable upper bound of the error."*

**2. Judge the process.** *"Ideally, we should evaluate computer-generated records based on the reliability of the system and process that generated the records."* *"All digital evidence has some degree of uncertainty and an expert should be capable of describing and estimating the level of certainty that can be placed in a given piece of evidence."*

**3. Separation from events.** *"Digital data are separated by both time and distance from the events they represent."* Clocks are *"inherently limited, with resolutions in the millisecond or microsecond range and can drift over time"*.

**4. Signing raises certainty, and corroboration raises it further.** *"A standard syslog entry has a lower certainty level (C2) than a cryptographically signed entry (C4) unless there is some indication that the signed logs have been compromised"*. C5 is *"Agreement of evidence from multiple, independent sources that are protected against tampering."* C6, *"The evidence is tamper proof and unquestionable."*, did not exist: *"Currently, there are no tamper proof sources of digital evidence (C6) but future developments may provide this level of certainty."*

**5. Certainty belongs to data, not conclusions.** *"The certainty levels in Table 1 apply to data, not to conclusions based on digital evidence since erroneous conclusions can be drawn from reliable data."*

**6. Networks leave many traces.** *"it is difficult for criminals to destroy or alter all digital traces of their network activities"*. And the limit: *"Even when uncertainty is addressed, completely reliable sources of digital evidence do not exist and digital data is circumstantial at best"*. On camera footage: *"Some video surveillance is stored in digital form and is subject to the uncertainties of any other digital data."*

## Relevance to indelible

- ⭐ **Casey's scale ranks exactly what the capture ventures add.** By his levels:
  - a record sealed at capture moves from C2 (one source, unprotected) to C4 (protected against tampering);
  - several independent sealed sources that agree reach C5;
  - **C6 he defines as tamper-proof and unquestionable, and says did not exist.**

  R1's reading, and a claim-law caution: **nothing read here or elsewhere supports describing any record as C6.** Sealing raises a record's certainty level. It does not make the record unquestionable, because certainty is about the data and conclusions can still err (claim 5).
- **Claim 2 restates Duranti's 2009 point seven years earlier** ([[duranti-digital-diplomatics-records-forensics-2009]]). Computer-generated records should be judged by the reliability of the process. **For a sensor, that is its calibration and uncertainty** ([[jcgm-vim-gum-measurement-uncertainty]]).
- **Claim 3's clock drift is temporal uncertainty, the same drift that gives calibration a time dimension** ([[sensor-and-capture-standards-uncertainty-2026]]). **A sealed timestamp is only as good as the clock that produced it.** R1's reading: the time a sensor record carries needs its own uncertainty.
- **Claim 6 on video:** digital capture inherits every uncertainty of digital data. That is why the design scope goes into the sensor rather than stopping at the file.
- **Claim 4's corroboration** (C4 to C5 from independent sources) is the logic of the Bittensor trust test's anchors: scores checkable against independent evidence (`corpus/syntheses/PC62_BITTENSOR_TRUST_TEST.md`). R1's reading.

## Open questions

- Section 3's worked examples of log tampering, corruption and loss, skimmed only.
- Whether later forensic standards (SWGDE's error-mitigation guidance, found in the search) adopted a certainty scale; not read.
- Casey's later work on evaluative opinions on digital evidence, found in the search; not read.

## Child links to follow

- SWGDE, *Establishing Confidence in Digital and Multimedia Evidence Forensic Results by Error Mitigation Analysis* (swgde.org).
- Casey, *Standardization of forming and expressing preliminary evaluative opinions on digital evidence* (later work).
