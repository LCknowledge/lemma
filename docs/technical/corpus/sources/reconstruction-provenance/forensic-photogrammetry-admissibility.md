---
node: forensic-photogrammetry-admissibility
cluster: reconstruction-provenance
themes: [reconstruction-provenance, evidentiary, anchor-vs-reach]
status: analyzed
title: "Forensic photogrammetry and admissibility: a crime-scene reconstruction from undisclosed commercial software is argued to fail the Daubert and Kumho standards because the expert cannot show how it was built; the named remedy is open source, and forensic practice already specifies reproducibility and a write-protected master copy"
author: "Synthesis by R1 of Church (2019, Boston University thesis) and Larsen & Bennett (2020, Journal of Forensic Sciences, Bournemouth University)"
url: https://open.bu.edu/handle/2144/38598
source_type: academic
date_published: "literature surveyed 2019 to 2023; read 16 September 2026"
date_captured: 2026-09-16
epistemic_status: "**Re-grounded 3 October 2026 by R1 on two primaries read in full: [[church-forensic-photogrammetry-thesis-2019]] (the Boston University thesis) and [[larsen-bennett-sfm-footwear-reliability-jfs-2020]] (the Journal of Forensic Sciences footwear study, which is also the Bournemouth work).** Quotations below are from those nodes and were machine-checked. ⚠ **Until 3 October this node was a search-level survey and quoted a search summary's paraphrase as the thesis's words; recorded as FAB-014.** This node remains a synthesis of its children; cite the children, not this node."
relevance: "Proposal C recorded that nothing was located on linking a reconstruction back to verified captures. The forensic photogrammetry literature does not offer a mechanism for that link, but it does specify the procedure (reproducibility by a third party, step-wise file history, a write-protected master copy), and it makes inspectability of the pipeline an admissibility requirement, which maps onto an argument this corpus already makes on the 2D side."
parents: [gaussian-splatting-watermarking-position-2026]
children: [church-forensic-photogrammetry-thesis-2019, larsen-bennett-sfm-footwear-reliability-jfs-2020]
cite_authors: "Boston University Open Repository (forensic photogrammetry literature)"
cite_year: 2019
cite_title: "The forensic utility of photogrammetry in surface scene documentation"
cite_publisher: "Boston University"
cite_type: academic
cite_status: unverified
cite_provenance: composite
---

# Forensic photogrammetry and admissibility

> ⭐ **BUCKET: `indelible.Infrastructure`, the spatial and reconstruction venture. Lemma open research for the method.**

## 1. ⭐⭐⭐ The field's transparency problem, in the author's own words

**From [[church-forensic-photogrammetry-thesis-2019]], read in full:** *"As commercial software does not disclose the adjustment algorithms, this documentation technique, while very useful in other disciplines that regularly apply SfM such as archaeology, would fail to meet the standards of the Daubert and Kumho criteria in a forensic setting."* And: *"A potential solution to this problem is to use open-source software, which discloses the adjustment algorithms to the user."*

⚠ **Corrected 3 October 2026 (FAB-014).** Until then this section quoted a search summary's paraphrase, including the phrase "legally inappropriate", which is not in the thesis.

⭐⭐⭐ **This corpus already holds an admissibility rubric on which we score strong on everything intrinsic and zero on everything institutional: deterministic, reproducible, WHITE BOX, no deep learning.** **The forensic photogrammetry literature reaches the same axis independently: a model from undisclosed software is unlikely to be admitted because, in the thesis's words, *"the witness would not be able to “show” the process of model construction as these steps are hidden in PhotoScan."*** ⚠ The legal reasoning is the thesis author's, relying largely on another thesis (Ruotsala 2016); it is not legal authority.

🚨 **THE DESIGN INPUT FOR `indelible.Infrastructure` IS THEREFORE CONCRETE: if a reconstruction is ever intended as evidence, the pipeline that produced it has to be inspectable**, and, per [[larsen-bennett-sfm-footwear-reliability-jfs-2020]], the raw point cloud has to be examined, because commercial meshing fills holes the cameras never recorded.

---

## 2. The admissibility criteria, which the literature states plainly

**New techniques and expert opinions are described as needing to: have established methods; have a known or potential error rate; have widespread acceptance in the relevant scientific community; have been subject to peer review; and be testable and have been tested.**

⚠ **That is a restatement of a well-known evidentiary standard rather than a novel finding, and this corpus's own admissibility rubric already carries the same structure.** ⭐ **What is useful is the confirmation that it applies to RECONSTRUCTIONS specifically, and that a reconstruction is treated as a technique requiring validation rather than as a picture.**

⭐⭐ **And note which criterion a reconstruction fails hardest: a known or potential error rate.** **A structure-from-motion pipeline's error is a function of capture geometry, overlap, texture and software version, which is exactly the class of conditional error rate that [[prnu-non-unique-artifacts-2025]] shows destroys confidence when it is discovered late.**

---

## 3. ⛔ What FP-6 actually settles, which is less than hoped

**It confirms that the photogrammetry and structure-from-motion literature is a FORENSIC DOCUMENTATION literature: how to use reconstruction to record a scene, and whether the result is admissible.**

⛔ **It is NOT a provenance-mechanism literature.** **Nothing located addresses, as a mechanism, how a rendered viewpoint is tied back to verified source captures.** ⭐ **Qualified 3 October 2026:** the field does address it **procedurally**. [[church-forensic-photogrammetry-thesis-2019]] carries forensic principles from the DigTrace manual (a third party able to reproduce every stage; files saved at each step; all raw data available) and Baier and Rando's chain of editing with a write-protected master copy. ⚠ **Consistent with the two earlier searches, and now from a third direction with different vocabulary.**

⭐ **So Proposal C's finding stands and is better supported: the capture-linkage question is not being asked by the 3D watermarking field, is not addressed in the standards landscape, and is not in the forensic photogrammetry literature either.** ⛔ **Three directions, three absences. 1G still records it as NOT LOCATED rather than as absent, because the standing rule is that failed searches are not evidence of absence, but the hedge is getting thinner.**

⭐⭐ **And the mechanism that WOULD answer it is already in the corpus and came from elsewhere entirely: [[zk-image-transformation-proofs-2022-2024]], whose closing claim is that the techniques *"apply broadly whenever there is a need to prove that an efficient transformation was applied correctly to a large amount of signed private data."*** **A reconstruction is such a transformation.**

## Connections

- **[[gaussian-splatting-watermarking-position-2026]]**, the parent, whose conclusion this supports from a third direction.
- **[[zk-image-transformation-proofs-2022-2024]]** and cluster candidate G, the mechanism the field is missing.
- **The admissibility rubric already in this corpus**, which this independently corroborates for reconstructions.
- **[[church-forensic-photogrammetry-thesis-2019]]** and **[[larsen-bennett-sfm-footwear-reliability-jfs-2020]]**, the primaries now read (3 October 2026). Still owed: Budka et al. (2016), the DigTrace manual; Baier and Rando (2016), *Forensic Science International* 261:19-25; *United States v. Quinn* (1994).
