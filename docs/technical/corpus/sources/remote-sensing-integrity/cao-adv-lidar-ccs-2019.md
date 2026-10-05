---
node: cao-adv-lidar-ccs-2019
cluster: remote-sensing-integrity
themes: [perception-spoofing, remote-sensing, sensor-root-of-trust, threat-models]
status: analyzed
title: "Cao et al., Adversarial Sensor Attack on LiDAR-based Perception in Autonomous Driving (ACM CCS 2019): the first study to turn laser spoofing into a fake obstacle a self-driving stack acts on, and the defenses its authors listed, each with its cost"
author: "Yulong Cao, Chaowei Xiao, Benjamin Cyr, Yimeng Zhou, Won Park, Sara Rampazzi, Z. Morley Mao, Kevin Fu (University of Michigan); Qi Alfred Chen (UC Irvine)"
url: https://arxiv.org/pdf/1907.06826
source_type: paper
date_published: 2019-11-11
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (ACM CCS 2019, DOI 10.1145/3319535.3339815). Read in full from the arXiv v2 preprint (20 August 2019), 15 pages**, extracted locally with pdfminer (13,587 words; sha256 of the PDF begins `7421c2995ac153f3`). ⚠ The version read is the arXiv preprint; the ACM version may differ in detail. **Every quotation below was machine-checked against the extracted text.** ⚠ **The sensor attack was performed indoors against a Velodyne VLP-16; the fake obstacle was then synthesized into recorded road data and run through Baidu Apollo's perception and its simulator**, which the authors state has no physics engine. **No attack on a moving vehicle is reported.**"
relevance: "The root of the LiDAR attack line both named detectors defend against. Its defense section is the field's own early inventory of what could be done at the system, sensor and model levels, and states the cost of each, including that sensor fusion requires most sensors to be working correctly."
parents: [sun-carlo-lidar-spoofing-usenix-2020, hau-shadow-catcher-esorics-2021]
children: [shin-illusion-and-dazzle-ches-2017, petit-remote-attacks-camera-lidar-2015, yan-tesla-sensor-attacks-defcon-2016]
cite_authors: "Cao, Y., Xiao, C., Cyr, B., Zhou, Y., Park, W., Rampazzi, S., Chen, Q. A., Fu, K., & Mao, Z. M."
cite_year: 2019
cite_title: "Adversarial sensor attack on LiDAR-based perception in autonomous driving"
cite_container: "Proceedings of the 2019 ACM SIGSAC Conference on Computer and Communications Security"
cite_publisher: "Association for Computing Machinery"
cite_pages: "2267-2281"
cite_doi: "10.1145/3319535.3339815"
cite_identifier: "arXiv:1907.06826"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Adversarial Sensor Attack on LiDAR-based Perception in Autonomous Driving

## Summary

**The paper that connected two things nobody had connected:** laser spoofing of a LiDAR sensor, which had been shown to inject fake points, and the machine-learning detector that decides what those points are. **Blind spoofing failed: nothing the authors fired came out of Baidu Apollo's perception as an obstacle.** **Optimizing where the fake points go succeeded about 75% of the time with 60 points**, and in Apollo's simulator the fake obstacle made the car brake from 43 km/h to a stop within a second, or stay frozen at a green light.

## Key claims (with quotes)

**1. It describes itself as the first such study.** *"we perform the first security study of LiDAR-based perception in AV settings, which is highly important but unexplored."*

**2. Why sensor spoofing is hard for the sensor to notice**, in the authors' words:

> Sensor spoofing attacks use the same physical channels as the targeted sensor to manipulate the sensor readings. This strategy makes it very difficult for the sensor system to recognize such attack, since the attack doesn't require any physical contact or tampering with the sensor, and it doesn't interfere with the processing and transmission of the digital sensor measurement.

*"In AV settings, these attacks are stealthy since the laser pulses are invisible and laser shooting devices are relatively small in size."*

**3. Capability and result.** *"we find that around 60 points can be reliably spoofed in our experiments."* Blind replay of spoofing traces produced no obstacle: *"blindly applying existing spoofing techniques cannot easily succeed."* With optimization, *"the attack is able to achieve around 75% success rate using our improved optimization method."*

**4. Driving consequence, in simulation only.** The spoofed obstacle *"causes the victim AV to decrease its speed from 43 km/h to 0 km/h within 1 second."* ⚠ *"Sim-control does not consist of a physics engine to simulate the control of the vehicle."*

**5. The authors' limitation.** *"One major limitation is that our current results cannot directly demonstrate attack performance and practicality in the real world."*

**6. 🚨 The defense inventory, with each cost stated by the authors.**

- **Sensor fusion:** *"However, the sensor fusion defense requires the majority of sensors to be functioning correctly."* The authors add that it *"can significantly increase the effort of an attacker."*
- **Hardening the receiver** (narrower receiving angle, light filtering): *"However, these techniques also reduce the capacity of the LiDAR to measure the reflected laser pulses, which limits the range and the sensitivity of the device."*
- **Randomizing the LiDAR's own pulses**, so that an attacker cannot predict which returns the sensor expects: *"Adding randomness makes it difficult for an attacker to influence the measurements, but this approach also adds significant complexity to the overall system and trades off with performance."*
- **Model-level:** adversarial retraining, proposed without evaluation.

**7. A lead for the Steward's Tesla question.** The related work records that *"Yan et al. used spoofing and jamming attacks to attack the ultrasonic sensors, radar, and camera on a Tesla Model S [55]."*

## Relevance to indelible

⭐ **The fusion caveat recurs.** This is the third paper in the walk to state it, after [[hau-shadow-catcher-esorics-2021]], and the earliest: fusion helps only while most sensors are honest. **It is the premise of the "more sensors means safer" intuition, stated by the people who would know.**

⭐ **The sensor-level options are listed and each one is priced in range, sensitivity, complexity or performance.** **The field's own inventory therefore does not present any sensor-side defense as free**, which is consistent with CARLO's threat model ruling the sensor out "due to cost concerns" ([[sun-carlo-lidar-spoofing-usenix-2020]]).

⛔ **What it is NOT evidence for.** It is not evidence that production vehicles can be attacked this way: the target was an open-source stack from 2019, the attack was indoor plus simulation, and the authors say real-world practicality is undemonstrated.

**R-CON use (sources only).** *Shown:* 60 reliably spoofed laser points, placed by optimization, become a phantom obstacle in Baidu Apollo about 75% of the time, and in Apollo's simulator force a stop. *Said:* spoofing travels on the sensor's own channel and needs no contact; fusion needs most sensors honest; every sensor-level mitigation costs range, sensitivity or performance. *Left open:* a road test.

## Open questions

- Was the road test ever done? The later literature should say (PC-43).
- Have LiDAR makers shipped pulse randomization or fingerprinting since 2019, and has anyone attacked it? The newer sensor-attack papers address this (PC-43).

## Child links to follow

- [[shin-illusion-and-dazzle-ches-2017]] and [[petit-remote-attacks-camera-lidar-2015]], the sensor attacks it reproduced (references 44 and 42)
- [[yan-tesla-sensor-attacks-defcon-2016]], Yan, Xu and Liu on a Tesla Model S (reference 55), for PC-44
- Shoukry et al., the transmitter-off challenge it cites as reference 46 (PyCRA, CCS 2015), queued under PC-43
- *Forward references, tracked under PC-43 and PC-44.*
