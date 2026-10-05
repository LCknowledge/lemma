---
node: shen-sok-semantic-ai-security-ad-2022
cluster: remote-sensing-integrity
themes: [perception-spoofing, sensor-root-of-trust, threat-models, verification-rnd]
status: analyzed
title: "Shen et al., SoK: On the Semantic AI Security in Autonomous Driving (arXiv 2203.05314, 2022): the field's own survey of 53 papers finds no defense aimed at prevention, no work on authenticity, and that an attack scoring near 100% on a detector often changes nothing about how the car drives"
author: "Junjie Shen, Ningfei Wang, Ziwen Wan, Yunpeng Luo, Takami Sato, Qi Alfred Chen (UC Irvine); Zhisheng Hu (Zoox); Xinyang Zhang, Shengjian Guo, Zhenyu Zhong, Kang Li (Baidu Security); Ziming Zhao, Chunming Qiao (University at Buffalo)"
url: https://arxiv.org/pdf/2203.05314
source_type: paper
date_published: 2022-04-26
date_captured: 2026-10-03
epistemic_status: "**Read in full from the arXiv v2 preprint (26 April 2022), 19 pages including appendices**, extracted locally with pdfminer (19,084 words; sha256 of the PDF begins `f40d8516b4d741f2`). **Every quotation below was machine-checked against the extracted text.** ⚠ **Peer-review status not verified**: no venue was found through Crossref on 3 October and dblp did not respond. **Treat as a preprint until a venue is confirmed.** ⚠ **A survey, so a secondary source for any individual attack**; its counts are of papers in its own scope (top-tier venues, 2017 to 2021). ⚠ **Four years old**: the field has grown since, and its gap statements describe the literature up to 2021."
relevance: "The field's own statement of what remains open, from a group that includes industry authors (Baidu Security, Zoox). It is the strongest single source for the R-CON 'what does the field know, and what does it leave open' frame, and it carries the most important caveat in the walk: attack success on a component is not harm to a vehicle."
parents: [nassi-phantom-of-the-adas-2020]
children: [eykholt-robust-physical-attacks-cvpr-2018, sato-dirty-road-lane-detection-usenix-2021, cao-msf-adv-fusion-sp-2021, shen-gps-spoofing-msf-localization-usenix-2020, jia-fooling-detection-alone-not-enough-iclr-2020]
cite_authors: "Shen, J., Wang, N., Wan, Z., Luo, Y., Sato, T., Hu, Z., Zhang, X., Guo, S., Zhong, Z., Li, K., Zhao, Z., Qiao, C., & Chen, Q. A."
cite_year: 2022
cite_title: "SoK: On the semantic AI security in autonomous driving"
cite_container: "arXiv"
cite_identifier: "arXiv:2203.05314"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# SoK: On the Semantic AI Security in Autonomous Driving

## Summary

**A systematization of knowledge (SoK) is a survey that classifies a research field and names its gaps.** This one covers 53 papers, 2017 to 2021, on attacks and defenses against the AI components of self-driving systems, restricted to work that shows an effect a real vehicle could suffer rather than a purely digital one. **It names six scientific gaps**, and builds a simulation platform (PASS) to address the first.

## Key claims (with quotes)

**1. Where the field looks.** *"In total, we collect and analyze 53 such papers"*. *"Among the perception works, the two most popular ones are camera (60.0%) and LiDAR (21.5%) perception."*

**2. 🚨 Attacks outnumber defenses, and no defense aims at prevention.**

> Scientific Gap 2: Compared to AD AI security attacks, their effective defense solutions are substantially lacking today, especially those on attack prevention.

*"Furthermore, all existing defenses focus on attack detection and mitigation, and none studied prevention, which is a more ideal form of defense."* By comparison, the survey reports drone security at roughly half attacks and half defenses, with a third of the defenses on prevention.

**3. What the defenses are.** Two-thirds are **consistency checking**: *"Consistency checking is a general attack detection technique that cross-checks the attacked information either with other (ideally independent) measurement sources, or with invariant properties of itself."* The rest improve model robustness, which *"is not designed to detect the attack, and also cannot fundamentally eliminate/prevent AI vulnerabilities."*

**4. 🚨 Authenticity is unstudied.** *"So far, no existing works consider authenticity in AD context"*. ⚠ **When the authors suggest what authenticity could mean, they name authenticating people**: safety drivers, robotaxi passengers, delivery recipients. **They do not name the sensor data.** **(Their platform diagram does list "signal authentication" as an example of a sensor defense, as a figure label only, without discussion.)**

**5. Fusion is attackable too.** *"Prior works found that MSF perception is vulnerable to adversarial 3D objects [38, 90]."* MSF means multi-sensor fusion, the combining of camera, LiDAR and other inputs. And for localization: *"Prior work [92] finds that Kalman Filter based MSF design is vulnerable to strategic attacks leveraging a single attack source, such as GPS spoofing, to inject large deviations in the localization results."*

**6. ⛔ The caveat that bounds every attack paper in this walk.** Fooling a detector is not the same as crashing a car:

> This means that even with high attack success rates shown at the AI component level, it is actually possible that such an attack cannot cause any meaningful effect to the AD vehicle driving behavior.

*"for camera object detection-only AI attacks, a component-level success rate of up to 98% can still be not enough to affect object tracking results."* **The authors tested three published stop-sign attacks in their simulator.** All three were highly effective against the detector, yet *"RP2 and SIB are not able to cause STOP sign violations at all across all driving scenario combinations"*, and the third succeeded only at 10 mph. The reason is object tracking: once the car has seen the sign, a few fooled frames do not make it forget. **Only 25.4% (16/63) of the surveyed works *"adopted some forms of system-level evaluation"*.**

**7. Reproducibility.** For sensor attacks, *"only 1 (8.3%) out of 12 works released its attack code."*

## Relevance to indelible

⭐⭐⭐ **"None studied prevention" and "no existing works consider authenticity" are the two sentences R-CON needs, and they come from the field, not from us.** **Every defense surveyed is detection or mitigation**, which is consistent with what the two named LiDAR detectors say about themselves ([[sun-carlo-lidar-spoofing-usenix-2020]], [[hau-shadow-catcher-esorics-2021]]). ⚠ **The survey covers 2017 to 2021.** Whether prevention or input authenticity has been taken up since is a question this walk must answer before R-CON says "still", and it is queued.

⭐⭐ **Gap 6 is the honesty floor for R-CON, and it must travel with every attack figure we show.** **Most attack papers report success against a detector, and most never test whether the car does anything different.** **An expert audience will know this.** Presenting component-level attack rates as vehicle-level danger is exactly the overclaim claim law forbids. **Phantom of the ADAS is one of the few in the walk with real-vehicle effects** ([[nassi-phantom-of-the-adas-2020]]), and its effects were at 18 MPH.

⭐ **For the Steward's camera question (PC-44):** camera perception is the most attacked surface in the literature (60%), which reflects where researchers looked as much as where systems are weak. **Fusion is not a refuge**: attacks on fused perception and fused localization exist (items 5). The fusion attacks are queued as children.

⛔ **What it is NOT evidence for.** It is not evidence about any production vehicle; it is a survey of research, mostly against open research stacks, through 2021.

**R-CON use (sources only).** *Shown:* 53 papers, camera and LiDAR perception most attacked, fusion attackable. *Said:* defenses lag attacks; none aim at prevention; authenticity is unstudied; component-level success is not system-level harm. *Left open:* prevention, authenticity, and system-level evaluation.

## Open questions

- Has any work since 2021 studied prevention, or the authenticity of sensor input, in autonomous driving? **Owed before R-CON may say "still".**
- Where was this SoK published? Venue unverified.

## Child links to follow

- [[eykholt-robust-physical-attacks-cvpr-2018]], RP2, the stop-sign stickers (reference 18)
- [[sato-dirty-road-lane-detection-usenix-2021]], lane-detection attacks on a production-grade L2 system (reference 78)
- [[cao-msf-adv-fusion-sp-2021]], attacking camera and LiDAR fusion together (reference 38)
- [[shen-gps-spoofing-msf-localization-usenix-2020]], GPS spoofing against fused localization (reference 92), for PC-45
- [[jia-fooling-detection-alone-not-enough-iclr-2020]], the tracking caveat (reference 17)
- *Forward references, tracked under PC-44 and PC-45.*
