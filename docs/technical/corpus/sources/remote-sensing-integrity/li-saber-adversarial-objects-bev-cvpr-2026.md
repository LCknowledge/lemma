---
node: li-saber-adversarial-objects-bev-cvpr-2026
cluster: remote-sensing-integrity
themes: [perception-spoofing, threat-models]
status: analyzed
title: "Li et al., SABER (CVPR 2026): a printed, textured cylinder placed beside a car, touching nothing, degraded multi-camera bird's-eye-view detection of nearby vehicles (mAP down 55.6 percent in digital tests); a physical proof of concept used one camera moved through six positions"
author: "Aixuan Li, Mochu Xiang, Bosen Hou, Zhexiong Wan, Yuchao Dai (Northwestern Polytechnical University); Jing Zhang (Australian National University)"
url: https://arxiv.org/abs/2505.22499
source_type: paper
date_published: 2025-05-28
date_captured: 2026-10-03
epistemic_status: "**Accepted to CVPR 2026 (arXiv comment). Read in full from the arXiv v4 PDF (3 March 2026), 18 pages including the supplementary material**, extracted locally with pdfminer (11,243 words; sha256 of the PDF begins `5f3f768a487d4dab`). **Every quotation below was machine-checked against the extracted text.** ⚠ **Proceedings pages not yet confirmed; cited to the arXiv version read.** ⚠ **Open research models trained on nuScenes** (BEVDet, BEVDet4D, BEVFormer, GeoBEV); **white-box** optimization, with transfer results in the supplement. ⚠ **The physical test is a qualitative proof of concept**: one stereo camera on a tripod, moved through six positions to emulate a six-camera rig, static scenes, results shown as figures with no success rate."
relevance: "The strongest open PC-44 source for multi-camera BEV detectors attacked by a physical object off the target: nothing is attached to the victim vehicle. It extends the π-Jack pattern (alter the scene, not the object) from monocular depth to the multi-camera detectors camera-only stacks use."
parents: [xie-camera-3d-detection-robustness-tmlr-2024]
children: [wang-advroad-road-poster-bev-aaai-2026]
cite_authors: "Li, A., Xiang, M., Hou, B., Wan, Z., Zhang, J., & Dai, Y."
cite_year: 2026
cite_title: "SABER: Spatially consistent 3D universal adversarial objects for BEV detectors"
cite_container: "Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)"
cite_identifier: "arXiv:2505.22499v4"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# SABER: Spatially Consistent 3D Universal Adversarial Objects for BEV Detectors

## Summary

**Most physical attacks on camera detectors alter the target**: a sticker on the car, a pattern on a shirt. The authors call that "invasive" and argue it is impractical: *"Existing invasive attacks require altering the target vehicle itself (e.g. attaching patches), making them unrealistic and impractical for real-world evaluation."* **SABER instead optimizes one universal 3D object, here a textured cylinder about 2 m tall, placed next to a vehicle without touching it**, so that a multi-camera bird's-eye-view (BEV) detector misjudges *other* vehicles: *"The mesh exploits a contextual vulnerability: vehicles that perceive it suffer degraded detection of other legitimate vehicles (e.g. mis-localization or missed detections), enabling scalable, non-invasive attacks without physical access to targets."* The authors frame camera-only BEV as the cheap path industry is taking, *"offering a low-cost and highly scalable alternative"* to LiDAR.

## Key claims (with quotes)

**1. Digital effect size.** On BEVDet, against a plain gray cylinder of the same shape, the adversarial object produced *"a remarkable 41.4% drop in NDS and a 55.6% drop in mAP."* Attack success at IoU 0.3 ranged from 0.467 to 0.720 across the three detectors (Table 1). More objects scatter more damage, and *"increasing object density boosts attack efficacy but also raises deployment cost and complexity."*

**2. The mechanism the authors propose.** *"BEV systems, which should be robust to irrelevant environmental context, are instead over-reliant on learned priors."* The textures that emerged are suggestive: *"the object optimized for BEVFormer exhibits pedestrian-like textures, suggesting the model may have learned semantically incorrect associations, potentially stemming from significant dataset deficiencies."*

**3. Robustness.** Against a detector adversarially trained with PGD examples: *"This demonstrates that our proposed method is capable of bypassing simple defense measures."* It also degraded GeoBEV, a camera-only model trained with LiDAR supervision (supplement Sec. 13).

**4. Physical test, and what it was.** *"We conduct a proof-of-concept experiment to validate the physical-world feasibility of our non-invasive attack."* *"Due to hardware limitations, we emulate this configuration"* (six synchronized cameras) *"using a single ZED2i stereo camera."* *"we capture six views sequentially by placing the camera at fixed positions corresponding to the vertices of a regular hexagon marked on the ground"*. Only the texture was optimized for printing. Reported effects, shown in figures: shifted boxes, vanished boxes, false positives, misclassification, and one that matters for multi-camera systems: *"The attack successfully transfers to views where the attack mesh is not directly visible, corrupting the predictions in these unobserved views."* Candidly: *"While our physical attack remains effective, we observe a performance gap compared to digital simulations."*

**5. The authors' conclusion, which outruns the test.** *"This experiment confirms that our non-invasive, 3D-consistent attack framework is physically plausible and effective in real-world deployments."* ⚠ **The test was static scenes from a tripod with no reported success rate; "real-world deployments" is the authors' phrase, not a measured result.**

## Relevance to indelible

⭐⭐ **For PC-44, this is the multi-camera counterpart of [[zheng-pijack-mde-usenix-2024]]**: the attacker alters the scene beside the target rather than the target, and the network draws a wrong conclusion from a true picture. **The cross-view result is the notable one for multi-camera systems: an object visible to one camera corrupted predictions in a view where it does not appear**, because the cameras are fused into one BEV representation before detection.

⭐ **The boundary first noted at [[cao-msf-adv-fusion-sp-2021]] holds again**: every camera recorded the scene faithfully. **An authentic record of a scene does not make the inference drawn from it correct.**

⛔ **What it is NOT evidence for.** Not an attack on any production stack; white-box on open models; the physical evidence is qualitative and emulates a six-camera rig with one camera.

**R-CON use (sources only).** *Shown:* a universal 3D object placed beside, not on, a vehicle cut open multi-camera BEV detectors' mAP by up to 55.6 percent in digital tests, survived simple adversarial training, and in a proof of concept corrupted views where the object was not visible. *Said:* BEV models over-rely on learned context. *Left open:* production systems, moving vehicles, a measured physical success rate, fused LiDAR and camera detectors.

## Open questions

- Is the cross-view corruption also seen in fused camera and LiDAR BEV detectors? Not tested. (PC-44)
- CVPR 2026 proceedings pages, for the citation.

## Child links to follow

- Li, L., Lian, Q., & Chen, Y.-C. (2024). Adv3D: Generating 3D adversarial examples for 3D object detection in driving scenarios with NeRF. *IEEE IROS*, 10813-10820. Unread.
- Zhu, Z., et al. (2023). Understanding the robustness of 3D object detection with bird's-eye-view representations in autonomous driving. *CVPR*, 21600-21610. Unread.
