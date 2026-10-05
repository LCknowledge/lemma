---
node: sato-dirty-road-lane-detection-usenix-2021
cluster: remote-sensing-integrity
themes: [perception-spoofing, threat-models, sensor-root-of-trust]
status: analyzed
title: "Sato, Shen, Wang, Jia, Lin and Chen, Dirty Road Can Attack (USENIX Security 2021): a road patch printed to look like ordinary grime bent a production lane-centering system's lanes in under a second, faster than a driver reacts; on a real Toyota Camry, an injected attack trace caused collisions in 10 of 10 trials with automatic emergency braking on"
author: "Takami Sato, Junjie Shen, Ningfei Wang, Qi Alfred Chen (UC Irvine); Yunhan Jia (ByteDance); Xue Lin (Northeastern University)"
url: https://www.usenix.org/system/files/sec21-sato.pdf
source_type: paper
date_published: 2021-08-11
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (Proceedings of the 30th USENIX Security Symposium, 2021, pp. 3309-3326). Read in full from the open-access proceedings PDF, 19 pages**, extracted locally with pdfminer (17,230 words; sha256 of the PDF begins `282f2820d6788f2c`). **Every quotation below was machine-checked against the extracted text.** ⚠ **Target: OpenPilot**, an open-source production Level 2 system, **not Tesla**; the authors say they could not test Tesla or GM. ⚠ **What was physical:** a miniature (1:12) printed road and patch viewed by OpenPilot's own dashcam; **the real-car collisions were produced by injecting the attack trace at the lane-detection output**, not by a patch on a real road; the 100% figures for barrier and truck collisions are from a simulator (LGSVL)."
relevance: "PC-44's lane-keeping case on a production-grade camera-only system, with the clearest evidence in the walk that the car's other safety features did not catch a perception attack: lane-departure warning shares the fooled camera model, forward-collision warning came too late, and emergency braking never fired."
parents: [shen-sok-semantic-ai-security-ad-2022, keen-lab-tesla-autopilot-2019]
children: []
cite_authors: "Sato, T., Shen, J., Wang, N., Jia, Y., Lin, X., & Chen, Q. A."
cite_year: 2021
cite_title: "Dirty road can attack: Security of deep learning based automated lane centering under physical-world attack"
cite_container: "Proceedings of the 30th USENIX Security Symposium"
cite_publisher: "USENIX Association"
cite_pages: "3309-3326"
cite_identifier: "ISBN 978-1-939133-24-3"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Dirty Road Can Attack: Security of Deep Learning based Automated Lane Centering

## Summary

**Automated lane centering (ALC)** is the Level 2 feature that steers a car to stay in its lane, using a front camera and a neural network that finds the lane lines. **The attack is a road patch, like those used to repair cracks, printed with a grayscale pattern that looks like ordinary dirt**, optimized so the network sees the lanes bending. The target was **OpenPilot**: *"OpenPilot is an open-source production Level-2 driving automation system that can be easily installed in over 80 popular vehicle models"*. **It is the only production lane-centering system the authors could open; they did not test Tesla.**

## Key claims (with quotes)

**1. Faster than a human can react.** *"We evaluate our attack on a production ALC using 80 scenarios from real-world driving traces. The results show that our attack is highly effective with over 97.5% success rates and less than 0.903 sec average success time, which is substantially lower than the average driver reaction time."* The authors use 2.5 seconds as average reaction time to a road hazard.

**2. Stealthy to the driver.** In a 100-person user study, *"this suggests that the majority of human drivers today do not treat dirty road patches as road conditions where ALC systems cannot handle"*.

**3. Deployable in seconds.** *"our attack can achieve a high success rate (93.8%) with only 8 pieces of quickly-deployable road patches, each requiring only 5-10 sec to deploy for 2 people"*.

**4. 🚨 The car's other safety features did not catch it.** On a real Toyota Camry running OpenPilot, *"In this experiment we evaluate the safety impact by directly injecting an attack trace at the LD model output level"*. Result: *"The results show that our attack can cause a 100% collision rate in different scenarios, including when tested with common safety features such as automatic emergency braking."* Why, feature by feature:
- *"We examine the attack process and find that LDW is not triggered since it relies on the same lane detection module as ALC and thus are affected simultaneously by our attack."*
- *"FCW is triggered 5 times out of the 10 collisions, but it is only a warning and thus cannot prevent the collision by itself."*
- *"we were not able to observe any triggering of AEB among the 10 attack trials"*.

**5. Defenses.** Standard input transformations: *"In particular, when the benign-case success rates are still kept at 100%, the attack success rates are still 99 to 100% for all methods."* On fusion: LiDAR could detect lanes, but *"However, while LiDARs are commonly used in high-level (e.g., Level-4) AD systems such as Google Waymo [78] that provide self-driving taxi/truck, so far they are not generally used in production low-level (e.g., Level-2) AD such as ALC"*.

**6. A boundary on the earlier Tesla result.** Simple lane-line stickers, the style Keen Lab used on Tesla ([[keen-lab-tesla-autopilot-2019]]), barely worked on roads that already have lane lines: *"The drawing-lane-line attack only has 2.5% success rate when the length is 12m; the length used in the Tencent work is actually even shorter (<5m) [6]."*

**7. The authors' limits.** *"all our evaluations are performed on only one production ALC in OpenPilot. Thus, it is still unclear whether other popular ALC, e.g., Tesla Autopilot and GM Cruise, are vulnerable to our attack."* And: *"However, these setups still have a gap to real-world attacks as we did not perform direct end-to-end attack evaluation with real vehicles in the physical world."*

## Relevance to indelible

⭐⭐⭐ **For PC-44, item 4 is the decisive finding: the safety features that look independent were not.** **The lane-departure warning used the same fooled camera model, so it agreed with the attack.** **"Defense in depth" built from several features that share one perception source is one defense counted several times.** That is the camera-only question in miniature: **independence comes from a different source of evidence, not from a different feature name.**

⭐ **Item 6 tempers the Keen Lab result**: the sticker style that fooled a 2018 Tesla on an unmarked intersection barely works on marked lanes. **Both should be cited together, so neither overstates.**

⛔ **What it is NOT evidence for.** Not a Tesla result. The real-car collisions came from an injected trace, not a physical patch on a public road; the physical patch test was miniature.

**R-CON use (sources only).** *Shown:* a dirt-like road patch bent a production lane-centering system's lanes in under a second in 97.5%+ of 80 real-trace scenarios; on a real Camry, an injected attack trace produced collisions in 10 of 10 trials with AEB on. *Said:* lane-departure warning shares the fooled module; AEB never fired; Level 2 cars generally lack LiDAR. *Left open:* Tesla and GM systems, and a fully physical end-to-end test.

## Open questions

- Do any production Level 2 systems cross-check camera lane detection against an independent source today? (PC-44)
