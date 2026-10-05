---
node: xie-camera-3d-detection-robustness-tmlr-2024
cluster: remote-sensing-integrity
themes: [perception-spoofing, threat-models, verification-rnd]
status: analyzed
title: "Xie, Li, Wang and Xie, On the Adversarial Robustness of Camera-based 3D Object Detection (TMLR 2024): every leading camera-only 3D detector tested was vulnerable, better benchmark scores did not mean more robustness, and clean history from earlier frames helped; a digital benchmark, not a road test"
author: "Shaoyuan Xie (UC Irvine); Zichao Li, Zeyu Wang, Cihang Xie (UC Santa Cruz)"
url: https://arxiv.org/pdf/2301.10766
source_type: paper
date_published: 2024-01
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (Transactions on Machine Learning Research, January 2024, reviewed on OpenReview, forum 6SofFlwhEv). Read in full from the arXiv v2 copy (19 January 2024) marked as the published TMLR version**, 22 pages, extracted locally with pdfminer (8,846 words; sha256 of the PDF begins `af0c17ce219d9d6a`). **Every quotation below was machine-checked against the extracted text.** ⚠ **Digital attacks only**, on the nuScenes dataset (the robustness tests on its mini subset); the authors say so. **Nothing here was tested on a car.** ⚠ Open research models; no production stack."
relevance: "The field's own broad measurement of camera-only 3D perception under attack, from the class of architectures (multi-camera, bird's-eye-view) that camera-only cars use. Useful as the 'what the field knows' frame for PC-44, and as a bound: its results are digital and component-level."
parents: [cheng-mde-adversarial-patch-eccv-2022]
children: []
cite_authors: "Xie, S., Li, Z., Wang, Z., & Xie, C."
cite_year: 2024
cite_title: "On the adversarial robustness of camera-based 3D object detection"
cite_container: "Transactions on Machine Learning Research"
cite_identifier: "arXiv:2301.10766"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# On the Adversarial Robustness of Camera-based 3D Object Detection

## Summary

**A systematic test of leading camera-only 3D object detectors**, including the multi-camera "bird's-eye-view" (BEV) designs that turn several camera images into an overhead map, against standard adversarial attacks: pixel perturbations and patches, white-box and black-box, aimed at classification or at location. In the authors' words, *"we conduct the first comprehensive investigation of the robustness of leading camera-based 3D object detection approaches under various adversarial conditions"*. Why camera-only matters to industry, per the authors: camera approaches attract attention *"due to their low deployment cost, high computational efficiency, and dense semantic information"*.

## Key claims (with quotes)

**1. Every model fell.** *"Overall, we interestingly note that all the existing camera-based detectors are vulnerable to adversarial attacks"*.

**2. Accuracy is not robustness.** *"models that perform better on standard datasets do not necessarily yield stronger adversarial robustness"*. This echoes the LiDAR finding in [[sun-carlo-lidar-spoofing-usenix-2020]] that better models were more vulnerable.

**3. Time helps, if the past is clean.** *"Models utilizing multi-frame benign inputs are less likely to fail under single-frame attacks. However, it is important to note that errors can accumulate under continuous adversarial input over multiple frames."*

**4. Black-box patches transfer.** A universal patch trained on one model degraded others; *"transferring attacks from FCOS3D to PETR led to a relative performance decline exceeding 70%"*.

**5. ⚠ The authors' own scope.** *"This study addresses the threats of adversarial attacks in camera-based 3D detection models, focusing primarily on digital attacks."* And of the strongest attack class they used: *"Note that implementing pixel-based attacks in real-world scenarios is challenging because it requires altering camera-captured images in real-time."*

## Relevance to indelible

⭐ **This is the broad baseline for PC-44:** camera-only 3D perception, across architectures, is attackable, and the best clean scorer is not the most robust. **It frames the specific physical results** ([[cheng-mde-adversarial-patch-eccv-2022]], [[nassi-phantom-of-the-adas-2020]]) **as instances of a general property, not one-off tricks.**

⭐ **"Clean history helps, poisoned history compounds" is a quiet but important finding.** **Systems that integrate over time are only as good as the integrity of what they remember.** This node draws no further conclusion from it.

⛔ **Weight it correctly.** Digital, component-level, open models. **By [[shen-sok-semantic-ai-security-ad-2022]]'s own standard, results like these say nothing about whether a vehicle would behave differently.** On an R-CON slide it supports "the research field finds camera-based 3D detectors broadly vulnerable in the lab", and nothing stronger.

**R-CON use (sources only).** *Shown (digitally):* every leading camera-based 3D detector tested was vulnerable; black-box patches transferred across models. *Said:* better clean accuracy does not mean better robustness; clean temporal context mitigates single-frame attacks. *Left open:* physical-world attacks on these architectures, which the authors name as future work.

## Open questions

- Physical-world attacks on multi-camera BEV detectors: has anyone done them? (PC-44; search leads include "physically realizable adversarial creating attack against vision-based BEV space 3D object detection", IEEE TIP 2025)
