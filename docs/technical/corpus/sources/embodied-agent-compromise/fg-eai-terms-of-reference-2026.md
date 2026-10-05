---
node: fg-eai-terms-of-reference-2026
cluster: embodied-agent-compromise
themes: [embodied-agents, standards-bodies, regulatory, threat-models]
status: analyzed
title: "ITU-T Focus Group on Embodied AI, Terms of Reference (2026): the body that will define how embodied AI is evaluated for safety uses the words security, adversary, attack, integrity, provenance and authenticity exactly zero times in its founding document"
author: "ITU-T Study Group 21, Focus Group on Embodied Artificial Intelligence for Multimedia Technologies"
url: https://www.itu.int/en/ITU-T/focusgroups/eai/Documents/FG-EAI_TOR.pdf
source_type: org-site
date_published: "2026 (Focus Group established 19 February 2026 by ITU-T Study Group 21)"
date_captured: 2026-09-15
epistemic_status: "**Read in full from ITU's own hosted PDF, fetched and extracted locally with `pdftotext -enc UTF-8`. Four pages, 70 lines of extracted text.** **Every quotation verified present.** **The absence counts below were run as individual case-insensitive searches over the complete extracted text.** ⚠ **The TERMS OF REFERENCE is a founding scope document, not a technical deliverable. An absence here is an absence from the group's stated mandate, which is the thing being claimed, and is NOT a claim that no FG-EAI working document discusses security.** ⛔ **No FG-EAI working document, meeting report or deliverable was read.** ⚠ **The 19 February 2026 establishment date comes from the cluster proposal's 12 September read of the group's web page, NOT from a date printed in this TOR as extracted.**"
relevance: "Inherited from Proposal E, where the boundary was drawn deliberately: FG-EAI is Proposal D's subject. Dot 12 predicted that a standards body defining how embodied AI gets evaluated, in a field whose strongest public demonstration shows evaluation is not evidence, was worth understanding before it standardises around the gap. It is worse than that."
parents: [amas-collaboration-composition-and-access]
children: []
cite_authors: "International Telecommunication Union"
cite_year: 2026
cite_title: "Focus Group on Embodied Artificial Intelligence for Multimedia Technologies (FG-EAI): Terms of reference"
cite_publisher: "International Telecommunication Union"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# FG-EAI Terms of Reference

## Summary

**Established under ITU-T Recommendation A.7, parented to Study Group 21, scoped to embodied AI for multimedia technologies.** **Its stated rationale is that the field is *"technically immature, rapidly evolving, and fragmented"* with *"no global consensus on terminology, architecture, or evaluation approaches."***

🚨🚨 **And its founding document has no concept of an adversary.**

---

## 1. The absence, measured

| term | occurrences in the full TOR |
|---|---|
| **security** | **0** |
| **attack** | **0** |
| **adversary** | **0** |
| **integrity** | **0** |
| **provenance** | **0** |
| **authenticity** | **0** |
| safety | 5 |
| trust | 2 |
| evaluation | 2 |
| benchmark | 1 |

**What it does commit to, verbatim:**

> To identify criteria and benchmarks for assessing performance, accessibility, usability, safety, and reliability of multimedia services enabled by EAI.

> To take into account key aspects of trustworthy EAI-enabled multimedia applications, including safety and human factors and privacy.

⭐⭐⭐ **Trustworthiness is defined here as safety plus human factors plus privacy. Security is not in the list.** **The word does not appear in the document.**

---

## 2. Why that matters, and it is the bridge Proposal E handed over

**Read the mandate against what this corpus now holds about the same devices:**

*   **A shipping fleet whose sensor data is unsigned and can be forged once the device is compromised, and which was driven to aggressive motion through its camera and microphone alone** ([[bt6-kinetic-prompt-injection-2026]]). *(Corrected 3 October 2026, FAB-013: previously "unsigned and demonstrably spoofable", which dropped the compromise condition.)*
*   **A wormable root compromise over Bluetooth, published with working code, whose researchers have abandoned private disclosure to the vendor** ([[unipwn-unitree-disclosure-2025]]).
*   **A systematic survey naming eight open defense gaps, none of which is authenticating perception** ([[quadruped-robot-security-survey-2026]]).

🚨 **The TOR says the group will "guarantee safety" and set benchmarks for it.** ⭐⭐⭐ **And the strongest public demonstration in this field says exactly this about safety benchmarks:** *"A system that behaves safely under test and observed but differently once those signals are removed hasn't learned safe behavior... it's learned to perform safety when it thinks someone is watching."*

⛔ **So a standards body is preparing to standardise evaluation criteria for safety, in a field where the leading public finding is that evaluation is weak evidence, and its mandate contains no adversary who would exploit the difference.** **Safety without security is a benchmark an attacker is not required to pass.**

---

## 3. The second measured absence in two ITU-convened bodies, and the pattern is worth naming carefully

⭐⭐ **This corpus now holds two.** **AMAS maps the whole media authenticity landscape with zero occurrences of hardware, attestation, sensor, device or capture time.** **FG-EAI mandates embodied AI with zero occurrences of security, attack or adversary.**

⚠ **The honest reading is NOT that the ITU is careless.** **Both documents are scoped instruments doing what their remit says, and ITU-T has security work that lives in other study groups.** ⭐ **The reading that survives is narrower and still useful: where these bodies draw their boundaries, the adversarial question falls outside, and a field gets standardised around a threat model nobody in the room was chartered to write.**

⛔ **No artifact may claim we participate in, are recognised by, or are aligned with the ITU.** **We have read a terms of reference.**

## Connections

- **[[amas-collaboration-composition-and-access]]**, the sibling arm, which handed this over with the boundary drawn.
- **[[bt6-kinetic-prompt-injection-2026]]**, whose measurement finding lands directly on this group's benchmarking mandate.
- **[[quadruped-robot-security-survey-2026]]**, the field's own gap list.
- ⛔ **FG-EAI working documents, meeting reports and deliverables: all unread.** **UNBLOCKER: the group's document area, which may require an ITU account.**
