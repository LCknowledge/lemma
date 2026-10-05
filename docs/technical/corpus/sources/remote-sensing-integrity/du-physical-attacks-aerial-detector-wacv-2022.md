---
node: du-physical-attacks-aerial-detector-wacv-2022
cluster: remote-sensing-integrity
themes: [earth-observation, perception-spoofing, remote-sensing]
status: analyzed
title: "Du et al., WACV 2022: printed patterns on or around real cars cut an overhead car detector's confidence by 25 to 85 percent, imaged from a drone at 60 m and a balcony at 40 m; framed as a threat to satellite image analysis, but nothing was imaged from orbit"
author: "Andrew Du, Bo Chen, Tat-Jun Chin, Michele Sasdelli, Ramesh Rajasegaran, Dillon Campbell (The University of Adelaide); Yee Wei Law (University of South Australia)"
url: https://arxiv.org/abs/2108.11765
source_type: paper
date_published: 2022-01
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (IEEE/CVF Winter Conference on Applications of Computer Vision, WACV 2022; DOI 10.1109/WACV51458.2022.00385 per Semantic Scholar). Read in full from the arXiv version, 13 pages including supplementary material**, extracted locally with pdfminer (7,593 words; sha256 of the PDF begins `edbcbd04a3ab4c3e`). **Every quotation below was machine-checked against the extracted text.** ⚠ **The title and abstract speak of satellite imagery; every physical test was imaged from a drone at 60 m or a building at 40 m.** One detector (YOLOv3 fine-tuned by the authors), white-box. ⚠ Findings only, per the Steward's direction of 3 October 2026."
relevance: "PC-46's physical evidence: the first printed-patch attack on overhead object detection the authors could find in the open literature, with the gap between its satellite framing and its drone-altitude tests stated plainly."
parents: [eykholt-robust-physical-attacks-cvpr-2018, czaja-adversarial-examples-remote-sensing-2018]
children: [denhollander-patch-camouflage-aerial-spie-2020]
cite_authors: "Du, A., Chen, B., Chin, T.-J., Law, Y. W., Sasdelli, M., Rajasegaran, R., & Campbell, D."
cite_year: 2022
cite_title: "Physical adversarial attacks on an aerial imagery object detector"
cite_container: "Proceedings of the IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)"
cite_publisher: "IEEE"
cite_doi: "10.1109/WACV51458.2022.00385"
cite_identifier: "arXiv:2108.11765"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Physical Adversarial Attacks on an Aerial Imagery Object Detector

## Summary

**Overhead imagery is now analyzed mostly by neural networks**: *"Deep neural networks (DNNs) have become essential for processing the vast amounts of aerial imagery collected using earth-observing satellite platforms."* This paper asks whether a printed pattern placed in the scene can stop such a network from finding cars. Earlier aerial work had stayed digital: *"However, [9, 10] did not demonstrate their physical attacks in the real world, i.e., their patches were not printed and imaged from an aerial platform."* Here, *"Adversarial patches were trained, printed and imaged from overhead using a UAV and from the balcony of a tall building"*.

## Key claims (with quotes)

**1. Effect size.** *"significant reductions in objectness scores (25% to 85%) were achievable (depending on the car and environmental factors)."* A pattern laid on the ground around a car also worked, which the authors note needs no change to the car itself.

**2. Altitude, stated.** One scene was a *"Street viewed from the 10th floor (40 m height) of a building"*; the other was imaged by a drone *"at a fixed height of 60 m."* ⚠ **No satellite or high-altitude test.**

**3. Threat model.** *"The attacker is assumed to have white-box (i.e., complete) knowledge of the detector model"*, which the authors frame as the defender's worst case.

**4. Conclusion and limits.** *"Our results indicate that, while the efficacy of the attack is subject to atmospheric factors (lighting, weather, seasons) and the target-observer distance, physical adversarial attacks are a realistic threat."* Practical limits: *"Due to the cost of performing physical experiments (e.g., civil aviation approval, availability of personnel) and uncontrollable environmental factors, not all the combinations above were explored."* An unexpected result: *"Curiously, our ablation tests showed that augmenting patch optimisation with weather effects did not result in higher effectiveness, even in the digital domain."*

## Relevance to indelible

⭐⭐ **For PC-46, this carries the camera-only lesson of PC-44 to overhead imagery**: a true photograph of a real car beside a printed pattern can be misread by the network that analyzes it. **For earth-observation and drone-survey records, the integrity of the image does not settle the integrity of what an automated pipeline extracts from it.** That connection is ours.

⛔ **What it is NOT evidence for.** Not satellite-altitude attacks (the title's framing outruns the tests); one detector, white-box; small number of cars.

**R-CON use (sources only).** *Shown:* printed patterns on or around real cars reduced an overhead detector's confidence by 25 to 85 percent in images from 40 m and 60 m. *Said:* the authors consider physical attacks on aerial and satellite analysis a realistic threat, subject to atmosphere and distance. *Left open:* orbit-altitude tests; black-box transfer; operational detectors.

## Open questions

- Has any physical attack been demonstrated in actual satellite imagery? Not found yet. (PC-46)
