---
node: wang-advroad-road-poster-bev-aaai-2026
cluster: remote-sensing-integrity
themes: [perception-spoofing, threat-models]
status: analyzed
title: "Wang et al., AdvRoad (AAAI 2026): a printed poster made to look like road surface, laid flat on the road, made camera-only bird's-eye-view 3D detectors report a car that is not there in 37 to 63 percent of digital trials, and in 19.5 to 49.4 percent of physical trials on the authors' own rig"
author: "Jian Wang, Lijun He, Yixing Yong, Haixia Bi, Fan Li (Xi'an Jiaotong University)"
url: https://arxiv.org/abs/2511.08015
source_type: paper
date_published: 2025-11-11
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (AAAI 2026, Main Track; journal reference per arXiv: AAAI Conference on Artificial Intelligence, 40(12), 9903-9911). Read in full from the arXiv v2 PDF, 13 pages including the supplementary material**, extracted locally with pdfminer (8,422 words; sha256 of the PDF begins `14f893b66b3bb423`). **Every quotation below was machine-checked against the extracted text**, with ligatures normalized (the PDF sets 'fi' as one glyph). ⚠ **Open research models, not production:** the victims are BEVDet, BEVDet4D and BEVFormer trained by the authors on nuScenes. **The physical test used a custom detector the authors trained for their own camera rig**, not a vehicle's perception stack. ⚠ **The predecessor, Wang et al., IEEE TIP 34 (2025), is now its own node, [[wang-adversarial-poster-bev-tip-2025]], read in full on 3 October from a copy the Steward supplied.** Figures this paper gives for it are this paper's report, made under its own aligned settings; they differ from the TIP paper's own (see Key claims 1)."
relevance: "The openly accessible follow-up to the PC-44 lead [[wang-adversarial-poster-bev-tip-2025]], by the same group, with its own physical test. It adds the false-positive direction to the camera-only record (a phantom car from a flat poster) and states the cost comparison with LiDAR attacks in the authors' words."
parents: [wang-adversarial-poster-bev-tip-2025, xie-camera-3d-detection-robustness-tmlr-2024, sato-dirty-road-lane-detection-usenix-2021]
children: []
cite_authors: "Wang, J., He, L., Yong, Y., Bi, H., & Li, F."
cite_year: 2026
cite_title: "Invisible triggers, visible threats! Road-style adversarial creation attack for visual 3D detection in autonomous driving"
cite_container: "Proceedings of the AAAI Conference on Artificial Intelligence"
cite_publisher: "Association for the Advancement of Artificial Intelligence"
cite_volume: "40(12)"
cite_pages: "9903-9911"
cite_identifier: "arXiv:2511.08015"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Invisible Triggers, Visible Threats! Road-Style Adversarial Creation Attack for Visual 3D Detection in Autonomous Driving

## Summary

**Multi-camera "bird's-eye-view" (BEV) detectors turn several camera images into a top-down map of the 3D objects around a car. They are the mainstream camera-only way to do what a LiDAR does.** This paper attacks them with **a flat poster on the road, optimized so the detector reports a vehicle near it** (a false positive, or "ghost"), and styled to look like road surface so a human driver does not notice it. It extends the group's earlier work: *"Previous work has demonstrated the feasibility of placing adversarial posters on the road surface to induce hallucinations in the detector."* The new contribution is concealment: *"The adversaries have naturalistic appearances resembling the road surface while compromising the detector to perceive non-existent objects at the attack locations."*

## Key claims (with quotes)

**1. The predecessor, as this paper reports it.** *"Wang et al. (Wang et al. 2025) pioneered physical FP attack targeting visual 3D detectors by placing a carefully optimized poster on the road"*. *"Since the poster is 2D and lacks thickness, it is flexible to print and launch the attack."* Under aligned settings, *"AdvPoster achieves superior attack performance compared to our method, attaining ASR of 91% and 82.6% under CD2.0m on BEVDet and BEVFormer respectively."* ⚠ **These are this paper's re-run under its own aligned settings (2 m by 4 m posters, 7 to 10 m). The TIP paper itself reports 65.2 to 76.9 percent at the same 2 m threshold with 2 m by 3 m posters at 6 to 12 m.** The settings differ, so the two are not a contradiction; cite each paper for its own figures.

**2. Digital effect size.** Across six detector variants, the road-style posters produced a phantom vehicle within 2 m of the poster in roughly 37 to 63 percent of 2,000 attempts (Table 2, posters 2 m by 4 m, 7 to 10 m ahead or behind). The authors' reading: *"For AD systems, such an error rate (exceeding 40%) is catastrophic."* A control matters: a plain photograph of a car laid on the road also fooled the detectors, reaching an *"ASR of up to 45.1% under CD2.0m for BEVDet4D-R50."* In the authors' words, *"taking a real vehicle image as the spoofing poster may also lead to FP errors"*.

**3. Physical test, and what it was.** *"we built a physical detection platform with a front-view RGB camera and a 16-line LiDAR"*; the LiDAR *"sensor is only used to annotate the scene objects for training the custom 3D detector."* Printed on banner fabric: *"Despite some color deviations in the printing process (we use cost-effective banner fabric for printing), the poster remains effective."* Success by condition (Table 5): sunlit *"49.4%(170/344)"*, shaded 28.3%, wrinkled 40.2%, partly occluded 43.8%, indoor *"19.5%(57/292)"*. Untested: *"Although we didn’t test under rain or night conditions, we suspect both methods would perform poorly"*.

**4. Defense.** After fine-tuning the detector on the known posters, *"We observe that AdvPoster only achieves less than 2% ASR against the defended detectors."* The road-style posters kept about 20 percent, because a generator produces many different ones. A segmentation defense that masks out poster regions left 19.7 percent (AdvPoster) and 32.4 percent (AdvRoad) at the loosest threshold (supplementary Table 2).

**5. The cost comparison, in the authors' words.** *"However, altering LiDAR data typically requires complex equipment like laser diodes, photodiodes, or industrial-grade 3D printers."* Camera attacks, they say, use more affordable printed patterns.

## Relevance to indelible

⭐⭐ **For the Steward's camera-only question (PC-44), this adds the phantom-object direction to the multi-camera record.** [[cheng-mde-adversarial-patch-eccv-2022]] and [[zheng-pijack-mde-usenix-2024]] corrupt depth; this makes a camera-only 3D detector see a car where there is none, from something lying flat on the road. **The real-car-photograph control is the plainest line in the paper: a 2D picture of a car was taken for a 3D car up to 45 percent of the time.** A sensor that measures depth directly would see a flat surface. **This paper does not test a LiDAR or fused detector; its predecessor does, and the poster alone failed against fusion (under 5 percent) until about 20 fake laser points were added** ([[wang-adversarial-poster-bev-tip-2025]]).

⭐ **The cost asymmetry is stated by the authors, not inferred by us**: LiDAR spoofing needs lasers and photodiodes ([[sun-carlo-lidar-spoofing-usenix-2020]], [[cao-adv-lidar-ccs-2019]]); camera attacks need a printer.

⛔ **What it is NOT evidence for.** Not an attack on any production vehicle. The physical test is a single front camera feeding a detector the authors trained for that rig, at short range, in daylight.

**R-CON use (sources only).** *Shown:* flat printed posters induced phantom vehicles in open multi-camera BEV detectors in 37 to 63 percent of digital trials and 19.5 to 49.4 percent of physical trials on a research rig; a photograph of a car also worked. *Said:* LiDAR attacks need specialized equipment; camera attacks are cheaper. *Left open:* production systems, rain and night, fused detectors.

## Open questions

- Does a fused camera and LiDAR BEV detector reject the road-style poster? Not tested here; the predecessor's fusion test used its own poster. (PC-44)

## Child links to follow

- Wang, J., Li, F., & He, L. (2025). A unified framework for adversarial patch attacks against visual 3D object detection in autonomous driving. *IEEE TCSVT*. Unread.
