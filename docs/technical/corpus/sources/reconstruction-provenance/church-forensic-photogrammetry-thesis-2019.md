---
node: church-forensic-photogrammetry-thesis-2019
cluster: reconstruction-provenance
themes: [reconstruction-provenance, evidentiary, capture-provenance]
status: analyzed
title: "Church, Boston University MSc thesis (2019): crime-scene 3D models from commercial black-box software are unlikely to be admitted because the expert cannot show how the model was built; open-source software matched its accuracy in mock outdoor scenes, and the thesis carries a forensic field's own principles for reproducibility, file history and a write-protected master copy"
author: "Elizabeth Church (Boston University School of Medicine); first reader James T. Pokines; second reader Christopher Ames"
url: https://hdl.handle.net/2144/38598
source_type: academic
date_published: 2019
date_captured: 2026-10-03
epistemic_status: "**Master's thesis (Boston University, 2019), not a peer-reviewed article. Read in full from the PDF in the BU OpenBU repository, 165 pages**, extracted locally with pdfminer (25,541 words; sha256 of the PDF begins `c62b1d9c75180d22`); results tables and appendix figures read for substance, not quoted. **Every quotation below was machine-checked against the extracted text.** ⚠ **Legal statements are the author's reading of the literature, mostly via Ruotsala (2016), a Helsinki MA thesis; they are not legal authority.** The *Quinn* quotation is the thesis's quotation of the court, not read in the opinion. Experiments: ten 10 m by 10 m mock outdoor scenes and eight small scenes in a New England forest, PhotoScan (commercial) versus MicMac (open source) versus total station. **This node replaces the search-level sourcing in [[forensic-photogrammetry-admissibility]]; see FAB-014.**"
relevance: "The primary behind the corpus's line that black-box reconstruction is an admissibility problem. It states the reason precisely (the expert cannot show the model's construction), gives empirical evidence that open-source pipelines can match commercial accuracy, and records a field's own provenance practices for 3D evidence."
parents: [forensic-photogrammetry-admissibility]
children: [larsen-bennett-sfm-footwear-reliability-jfs-2020]
cite_authors: "Church, E."
cite_year: 2019
cite_title: "The forensic utility of photogrammetry in surface scene documentation"
cite_publisher: "Boston University"
cite_identifier: "hdl:2144/38598"
cite_type: thesis
cite_status: agent-verified
cite_provenance: external
---

# The Forensic Utility of Photogrammetry in Surface Scene Documentation

## Summary

**Structure-from-motion (SfM) photogrammetry builds a 3D model from overlapping photographs.** For a crime scene, the model has to be admissible: *"a photogrammetric reconstruction of a crime scene needs to be admissible in legal proceedings, and at this time SfM as a methodology has not been used within an applied forensic case"*. The thesis's core argument: *"As commercial software does not disclose the adjustment algorithms, this documentation technique, while very useful in other disciplines that regularly apply SfM such as archaeology, would fail to meet the standards of the Daubert and Kumho criteria in a forensic setting."* Its proposed remedy: *"A potential solution to this problem is to use open-source software, which discloses the adjustment algorithms to the user."* It then tests whether open source is accurate enough.

## Key claims (with quotes)

**1. 🚨 Why black boxes fail, stated precisely.** *"Based on current evidentiary standards and previous legal admissions of photogrammetric principles, a model produced using “black-box” software is not likely to be admitted, as there is no explicit understanding of the parameters used to render the 3D model."* *"However, the witness would not be able to “show” the process of model construction as these steps are hidden in PhotoScan."* The precedent the author draws on is *United States v. Quinn* (1994), where, in the thesis's account, the judge ruled that the process used by the analyst was *"… nothing more than a series of computer-assisted calculations that did not involve any novel or questionable scientific techniques"* (quoted by the thesis; the opinion was not read).

**2. Results.** Open-source (MicMac) and commercial (PhotoScan) models were statistically indistinguishable from total-station measurement in all but one of nine large scenes, and point clouds from the two were very similar. But not every model was usable: *"Failure to produce a useable model even 12.5% of the time is still too high of a failure rate."* So: *"This suggests that SfM documentation, for now, should not be the sole documentation technique employed."*

**3. The forensic field's own provenance principles**, which the thesis takes from the DigTrace manual (Budka et al., 2016, Bournemouth University), including *"A third party should be able to reproduce all stages of an analysis independently"*, a detailed file history with processing notes, files saved at every significant step, transparency about data limitations, and all data available including the raw photographs.

**4. Chain of editing.** *"A potential solution to this, and to the problem of digital manipulation, would be a digital chain-of-editing solution (Baier and Rando 2016)."* *"A write-protect master copy would be created, and documentation about processing and editing would have to be obligatory"*. And the context requirement: *"Models do not stand in isolation."*

**5. The baseline it starts from.** *"Law-enforcement standards for outdoor and surface scatter documentation are essentially nonexistent at this time"*. Conclusion: *"Ensuring good practice within forensic SfM application means recognizing the need for open-source software adoption, which is required to meet basic transparency and legal requirements."*

## Relevance to indelible

⭐⭐⭐ **Findings 3 and 4 are prior art, from forensic practice, for the reconstruction-provenance question this corpus has recorded as unanswered** ([[forensic-photogrammetry-admissibility]] section 3). **The field has asked for:** a third party able to reproduce every stage; files saved at each step; a write-protected master copy of the raw photographs; obligatory edit documentation. **That is a chain from verified captures to a rendered model, stated as practice rather than as mechanism.** The corpus's earlier note that the forensic literature does not address capture-to-reconstruction linkage needs qualifying: it addresses it procedurally. That qualification is ours.

⭐⭐ **Finding 1 makes inspectability a requirement, not a preference**, for any reconstruction meant as evidence: the expert must be able to show how the model was made.

⛔ **What it is NOT evidence for.** Not legal authority; a master's thesis relying on another thesis for its law; mock scenes in one environment.

**R-CON use (sources only).** *Said:* a model from undisclosed commercial software is unlikely to be admitted because the expert cannot show its construction; forensic practice calls for third-party reproducibility, step-wise file history and a write-protected master copy. *Shown:* in mock outdoor scenes, open-source SfM matched commercial SfM and total-station measurement in all but one large scene, with 12.5 percent of small-scene models unusable. *Left open:* any court ruling on SfM evidence.

## Open questions

- Budka et al. (2016), the DigTrace manual, and Baier & Rando (2016), *Forensic Science International* 261:19-25: primaries for the principles above. (PC-51)
- *United States v. Quinn* (1994): the opinion itself, before any use of the quotation.
