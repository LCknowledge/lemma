---
node: denhollander-patch-camouflage-aerial-spie-2020
cluster: remote-sensing-integrity
themes: [earth-observation, perception-spoofing, remote-sensing]
status: analyzed
title: "Adhikari, den Hollander et al. (TNO and Dutch Ministry of Defence, SPIE 2020): a pattern covering a small part of an aircraft hid it from an automated detector in aerial imagery, digitally; framed as camouflage against automated surveillance, where whatever the detector misses never reaches the human analyst"
author: "Ajaya Adhikari, Richard den Hollander, Ioannis Tolios, Michael van Bekkum, Kit Buurman, Stephan Raaijmakers, Maarten Kruithof (TNO); Anneloes Bal, Stijn Hendriks (Netherlands Ministry of Defence); Dennis Gross, Nils Jansen (Radboud University); Guillermo Pérez (University of Antwerp)"
url: https://arxiv.org/abs/2008.13671
source_type: paper
date_published: 2020
date_captured: 2026-10-03
epistemic_status: "**Conference paper (SPIE Artificial Intelligence and Machine Learning in Defense Applications II, vol. 11543, pp. 77-86, 2020, per the citation in [[du-physical-attacks-aerial-detector-wacv-2022]]). Read in full from the arXiv version, 9 pages**, extracted locally with pdfminer (4,685 words; sha256 of the PDF begins `dbcf821f43afca06`). **Every quotation below was machine-checked against the extracted text.** ⚠ **Digital only**: patterns pasted into images of the DOTA dataset; one detector (YOLOv2), white-box. ⚠ Findings only, per the Steward's direction of 3 October 2026."
relevance: "PC-46: names the human-in-the-loop consequence plainly. Automated triage decides what an analyst sees, so fooling the detector removes the object from human review altogether."
parents: [du-physical-attacks-aerial-detector-wacv-2022]
children: []
cite_authors: "Adhikari, A., den Hollander, R., Tolios, I., van Bekkum, M., Bal, A., Hendriks, S., Kruithof, M., Gross, D., Jansen, N., Pérez, G., Buurman, K., & Raaijmakers, S."
cite_year: 2020
cite_title: "Adversarial patch camouflage against aerial detection"
cite_container: "Artificial Intelligence and Machine Learning in Defense Applications II (Proceedings of SPIE)"
cite_publisher: "SPIE"
cite_volume: "11543"
cite_pages: "77-86"
cite_identifier: "arXiv:2008.13671"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Adversarial Patch Camouflage Against Aerial Detection

## Summary

**Defence researchers ask whether a printed pattern could replace a camouflage net**, by hiding an object from the automated detector that screens drone and aerial footage rather than from the human eye. The pipeline matters: *"Indeed, when the military asset is not detected by the automatic analysis, it will not be forwarded to the operator."* The claim: *"The patch can prevent automatic detection of the whole object while only covering a small part of it."*

## Key claims (with quotes)

**1. Effect, digitally.** On aircraft in the DOTA dataset (*"which contains about 2800 images from Google Earth and specific satellites."*): *"The large patch decreases the Average Precision (AP) of the model to 5.6%, and is therefore very effective."* The control matters: *"However, the baseline noise patch also has a considerable effect (52.3% AP) simply due to its size."* The small pattern's gain over noise was larger: *"a decrease from 94.0% AP to 37.8% AP."*

**2. Not tested physically.** *"We have not yet performed a test with a printed patch on top of an actual airplane, in order to validate its performance in real-life."*

**3. Conclusion and direction.** *"Our results show that adversarial patch attacks form a realistic alternative to traditional camouflage activities, and should therefore be considered in the automated analysis of aerial surveillance imagery."* And: *"Finally, the hardening of object detectors against potential patch attacks is an important research topic."*

## Relevance to indelible

⭐ **The triage point generalizes beyond defence.** Wherever automation screens imagery before a person looks (insurance claims, environmental monitoring, infrastructure inspection), a miss by the detector is a miss by the whole process. **That generalization is ours; the paper speaks only to military surveillance.**

⛔ **What it is NOT evidence for.** Not a physical result; one detector, white-box.

**R-CON use (sources only).** *Shown, digitally:* a pattern covering a small part of an aircraft sharply reduced an aerial detector's ability to find it. *Said:* automated triage means undetected objects never reach the analyst. *Left open:* physical validation; other detectors.
