---
node: forensic-photogrammetry-admissibility
cluster: reconstruction-provenance
themes: [reconstruction-provenance, evidentiary, indelible-infrastructure, anchor-vs-reach, design-inputs]
status: partial
title: "Forensic photogrammetry and admissibility: the field's own transparency problem is that commercial reconstruction software does not disclose its process, which is argued to make the technique legally inappropriate, and the named remedy is open source"
author: "Forensic photogrammetry literature (Boston University thesis and Journal of Forensic Sciences work, surveyed)"
url: https://open.bu.edu/handle/2144/38598
source_type: academic
date_published: "literature surveyed 2019 to 2023; read 16 September 2026"
date_captured: 2026-09-16
epistemic_status: "⚠ **STATUS IS `partial` AND THE SOURCING IS WEAKER THAN THIS CORPUS PREFERS.** **This is a search-level survey of the forensic photogrammetry literature; NO paper was downloaded and extracted locally, and the quoted phrases come from search summaries of abstracts and repository records rather than from full texts.** ⛔ **The Boston University thesis, the Journal of Forensic Sciences footwear-impression study and the Bournemouth work are all NAMED AND UNREAD.** ⭐ **It is recorded because FP-6 asked whether this literature had ever been searched in its own right, the answer was no, and one finding in it is sharp enough to matter even at survey depth.** **FP-6.**"
relevance: "Proposal C recorded that nothing was located on linking a reconstruction back to verified captures, and the audit noted the photogrammetry literature had never been searched separately. It was. It does not answer the capture-linkage question, and it has an admissibility problem that maps exactly onto an argument this corpus already makes on the 2D side."
parents: [gaussian-splatting-watermarking-position-2026]
children: []
cite_authors: "Boston University Open Repository (forensic photogrammetry literature)"
cite_year: 2019
cite_title: "The forensic utility of photogrammetry in surface scene documentation"
cite_publisher: "Boston University"
cite_type: academic
cite_status: unverified
cite_provenance: external
---

# Forensic photogrammetry and admissibility

> ⭐ **BUCKET: `indelible.Infrastructure`, the spatial and reconstruction venture. Lemma open research for the method.**

## 1. ⭐⭐⭐ The field's transparency problem, and it is our argument in their words

**From the surveyed literature:** *"As commercial software does not disclose this process, this documentation technique could be **legally inappropriate**. A potential solution to this problem is **open-source software**."*

⚠ **Quoted from a search summary of the source rather than from the full text, and flagged accordingly.**

⭐⭐⭐ **This corpus already holds an admissibility rubric on which we score strong on everything intrinsic and zero on everything institutional: deterministic, reproducible, WHITE BOX, no deep learning.** **The forensic photogrammetry community has independently identified the same axis, and concluded that a black-box commercial pipeline may be legally inappropriate for evidentiary use.**

🚨 **THE DESIGN INPUT FOR `indelible.Infrastructure` IS THEREFORE CONCRETE: if a reconstruction is ever intended as evidence, the pipeline that produced it has to be inspectable.** ⛔ **That rules out, or at least heavily qualifies, exactly the commercial and neural reconstruction stacks that are otherwise the obvious tools.** ⭐ **And it makes the transparency property a REQUIREMENT rather than a virtue, which is a much better position to design from.**

---

## 2. The admissibility criteria, which the literature states plainly

**New techniques and expert opinions are described as needing to: have established methods; have a known or potential error rate; have widespread acceptance in the relevant scientific community; have been subject to peer review; and be testable and have been tested.**

⚠ **That is a restatement of a well-known evidentiary standard rather than a novel finding, and this corpus's own admissibility rubric already carries the same structure.** ⭐ **What is useful is the confirmation that it applies to RECONSTRUCTIONS specifically, and that a reconstruction is treated as a technique requiring validation rather than as a picture.**

⭐⭐ **And note which criterion a reconstruction fails hardest: a known or potential error rate.** **A structure-from-motion pipeline's error is a function of capture geometry, overlap, texture and software version, which is exactly the class of conditional error rate that [[prnu-non-unique-artifacts-2025]] shows destroys confidence when it is discovered late.**

---

## 3. ⛔ What FP-6 actually settles, which is less than hoped

**It confirms that the photogrammetry and structure-from-motion literature is a FORENSIC DOCUMENTATION literature: how to use reconstruction to record a scene, and whether the result is admissible.**

⛔ **It is NOT a provenance literature.** **Nothing located addresses the question Proposal C asks, which is how a rendered viewpoint is tied back to verified source captures.** ⚠ **Consistent with the two earlier searches, and now from a third direction with different vocabulary.**

⭐ **So Proposal C's finding stands and is better supported: the capture-linkage question is not being asked by the 3D watermarking field, is not addressed in the standards landscape, and is not in the forensic photogrammetry literature either.** ⛔ **Three directions, three absences. 1G still records it as NOT LOCATED rather than as absent, because the standing rule is that failed searches are not evidence of absence, but the hedge is getting thinner.**

⭐⭐ **And the mechanism that WOULD answer it is already in the corpus and came from elsewhere entirely: [[zk-image-transformation-proofs-2022-2024]], whose closing claim is that the techniques *"apply broadly whenever there is a need to prove that an efficient transformation was applied correctly to a large amount of signed private data."*** **A reconstruction is such a transformation.**

## Connections

- **[[gaussian-splatting-watermarking-position-2026]]**, the parent, whose conclusion this supports from a third direction.
- **[[zk-image-transformation-proofs-2022-2024]]** and cluster candidate G, the mechanism the field is missing.
- **The admissibility rubric already in this corpus**, which this independently corroborates for reconstructions.
- ⛔ **Owed: every paper named here, read properly rather than surveyed.**
