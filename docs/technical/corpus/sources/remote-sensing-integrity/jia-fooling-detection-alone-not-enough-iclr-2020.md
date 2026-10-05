---
node: jia-fooling-detection-alone-not-enough-iclr-2020
cluster: remote-sensing-integrity
themes: [perception-spoofing, threat-models]
status: analyzed
title: "Jia, Lu, Shen, Chen, Zhong and Wei, Fooling Detection Alone is Not Enough (2019 preprint; ICLR 2020): object tracking means an attack on a camera detector must succeed in over 98% of frames to change what the car believes, unless it attacks the tracker's own error correction, which takes two or three frames"
author: "Yunhan Jia, Yantao Lu, Zhenyu Zhong, Tao Wei (Baidu X-Lab); Junjie Shen, Qi Alfred Chen (UC Irvine)"
url: https://arxiv.org/pdf/1905.11026
source_type: paper
date_published: 2019-05-30
date_captured: 2026-10-03
epistemic_status: "**Read in full: the arXiv v2 preprint (30 May 2019), 11 pages**, extracted locally with pdfminer (6,481 words; sha256 of the PDF begins `841c63bf27dc5305`). **Every quotation below was machine-checked against the extracted text.** ⚠ **The version read is marked \"Preprint. Under review.\"** **The ICLR 2020 venue is taken from how other papers in this walk cite it** ([[cheng-mde-adversarial-patch-eccv-2022]], reference 24); the published version was not read and may differ. ⚠ **All evaluation is digital**, on recorded video, with an open detector (YOLOv3) and a reference tracker; the authors say so."
relevance: "The source of the caveat in [[shen-sok-semantic-ai-security-ad-2022]]: fooling a detector is not fooling the car. It also shows the caveat cuts both ways, since the tracker's own robustness mechanism becomes the attack surface."
parents: [shen-sok-semantic-ai-security-ad-2022]
children: []
cite_authors: "Jia, Y., Lu, Y., Shen, J., Chen, Q. A., Zhong, Z., & Wei, T."
cite_year: 2020
cite_title: "Fooling detection alone is not enough: First adversarial attack against multiple object tracking"
cite_container: "International Conference on Learning Representations"
cite_identifier: "arXiv:1905.11026"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Fooling Detection Alone is Not Enough

## Summary

**A self-driving camera pipeline does not act on single frames.** A detector finds objects in each frame; a **multiple object tracker** links detections across frames into trajectories, and only stable trajectories reach the planner. **So an attack that fools the detector now and then changes nothing**: *"we find that a success rate of over 98% is needed for them to actually affect the tracking results, a requirement that no existing attack technique can satisfy"*. **Then the twist:** the tracker's own error-correction can be hijacked. A patch that shifts a car's detected box slightly for a few frames gives its trajectory a false velocity that persists after the attack stops.

## Key claims (with quotes)

1. **The caveat.** At 30 frames per second with recommended tracker settings, a detector attack must succeed for about 60 consecutive frames to erase an object, which is the 98% figure above.
2. **The attack.** *"Using our technique, successful AEs on as few as one single frame can move an existing object in to or out of the headway of an autonomous vehicle to cause potential safety hazards."* *"on average when 3 frames are attacked, our attack can have a nearly 100% success rate while attacks that blindly target object detection only have up to 25%"*.
3. **The irony, in the authors' words.** *"Such process is designed for increasing the robustness and accuracy of the tracking results, but ironically, we find that it can be exploited by attackers to substantially alter the tracking results."*
4. **Scope.** *"Our evaluation currently are all conducted digitally with captured video frames"*.

## Relevance to indelible

⭐ **Both halves matter for R-CON honesty.** **The first half bounds the alarm**: most detector-level attack numbers overstate vehicle-level effect, because tracking smooths them out (with [[shen-sok-semantic-ai-security-ad-2022]]). **The second half bounds the comfort**: an attacker who understands the tracker needs only a few frames. **Neither half should be cited without the other.**

⭐ **"A robustness mechanism becomes the attack surface"** recurs across this walk: fusion assuming honest sensors ([[cao-msf-adv-fusion-sp-2021]]), better models more vulnerable ([[sun-carlo-lidar-spoofing-usenix-2020]]), and here, error correction exploited.

⛔ **Not evidence about any production tracker**; digital only.

**R-CON use (sources only).** *Shown (digitally):* tracker hijacking moves objects into or out of a vehicle's path with 2 to 3 attacked frames. *Said:* detector attacks need over 98% per-frame success to matter. *Left open:* physical realization.
