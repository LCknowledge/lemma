---
node: xu-sok-sensor-spoofing-robotic-vehicles-2023
cluster: embodied-agent-compromise
themes: [perception-spoofing, sensor-root-of-trust, threat-models, gnss]
status: analyzed
title: "Xu et al., SoK: Rethinking Sensor Spoofing Attacks against Robotic Vehicles from a Systematic View (arXiv v2, 2023): a systematization of 71 papers across six sensor types finds the same unsafe outcome reachable through different sensors, models 103 spoofing vectors of which 26 had been shown and 77 had not, and demonstrates two of the new ones only on a dataset and a simulator; defenses are explicitly out of scope"
author: "Yuan Xu, Xingshuo Han, Gelei Deng, Jiwei Li, Yang Liu, Tianwei Zhang"
url: https://arxiv.org/abs/2205.04662
source_type: paper
date_published: 2023-03-02
date_captured: 2026-10-04
epistemic_status: "**Peer-reviewed according to its acknowledgments, which thank a shepherd and anonymous reviewers; the venue is not named in the paper or the arXiv record.** The Xing et al. survey ([[xing-embodied-ai-vulnerabilities-survey-2025]]) cites it as EuroS&P 2023; **that attribution is secondary and was not confirmed from a primary.** Read: arXiv:2205.04662v2 (2 March 2023), 19 pages, extracted with pypdf (18,525 words; sha256 of the PDF begins `7278c8d9ebfa5052`). **Read in full except §5's two attack methodologies, which were read for setting and results only**, per the standing direction that embodied material is written as weakness classes, consequences and defenses with no operational detail; the attack-vector table (Table 2) is summarized by counts. **Every quotation was machine-checked against the extraction.** A fixed arXiv version, so no web snapshot is needed."
relevance: "PC-53 follow-on (named in [[xing-embodied-ai-vulnerabilities-survey-2025]]). The broadest map in the corpus of how a false sensor reading becomes a robot's or vehicle's unsafe action, across GPS, LiDAR, camera, IMU, microphone, ultrasonic and radar."
parents: [xing-embodied-ai-vulnerabilities-survey-2025]
children: []
cite_authors: "Xu, Y., Han, X., Deng, G., Li, J., Liu, Y., & Zhang, T."
cite_year: 2023
cite_title: "SoK: Rethinking sensor spoofing attacks against robotic vehicles from a systematic view"
cite_container: "arXiv"
cite_identifier: "arXiv:2205.04662v2"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Xu et al.: SoK on sensor spoofing against robotic vehicles (2023)

## Summary

**A systematization of knowledge (SoK) on sensor spoofing**: feeding false data to a vehicle's sensors so that its own software makes it act unsafely. It covers autonomous cars, drones and automated guided vehicles; six sensor types; 71 papers. It then builds a model of how data flows from sensors through perception and planning to control, and uses it to list attack paths the literature had not tried. Read for the corpus's question: what does the field know about how a machine's picture of the world can be falsified from outside, and what does it say about defenses?

## Key claims (with quotes)

**1. Scope and threat model: physical, from outside.** *"Then we categorize existing attacks from 71 relevant papers, covering 6 types of mainstream sensors and 3 types of RV systems."* The attacker does not hack the vehicle: *"we assume that the adversary cannot directly access the victim RV, altering its configuration settings or installing malware apps."* Software and network attacks are excluded, as are end-to-end learned systems: *"We do not consider the end-to-end robotic systems which utilize single machine learning models to directly output the control command from the sensor data"*.

**2. The root weakness for GPS is stated plainly.** *"The lack of signal authentication makes GPS vulnerable to spoofing attacks"*, consistent with [[kerns-uav-capture-gps-spoofing-jfr-2014]] and qualified for Galileo by [[euspa-galileo-osnma-info-note-2021]].

**3. The same harm through different sensors.** *"Since some sensors provide similar functionalities to RVs (e.g., LiDAR and camera), attackers can achieve the same attack goal through different attack paths."* For example, a position-dependent attack shown with GPS can in principle be reached by fooling camera- or LiDAR-based localization instead.

**4. The headline counts, and how far they go.** *"With this model, we successfully discover 103 spoofing attack vectors, 26 of which have been verified by prior works, while 77 attacks are never considered."* The paper says *"importantly, 77 attacks have the potential to cause fatal accidents."* and *"We find most of them can be easily realized using similar techniques from prior works"*. **But the 77 are model-derived possibilities, not demonstrations**: the authors prototype two new methods and say *"We evaluate the attacks with the dataset and simulator. Physical experiments will make the results more convincing."*

**5. Stealth.** The least noticeable attacks use signals people cannot sense: *"the imperceptible signal (e.g., GPS, laser, ultrasonic and MMW radar) allows the victim to detect the attack only by observing the cheater at a distance"*.

**6. Defenses are out of scope.** *"We focus on spoofing attacks, and the systematization of defense solutions is not covered in this paper."* The one proposal is monitoring across the pipeline: *"So we can design methodologies for system monitoring at the function level, and combine them to detect anomalies in different flows."* (stated as future work).

**7. Internal count inconsistency.** The paper reviews *"71 relevant papers"*, says *"the majority of works (38/48) target autonomous vehicles"*, and elsewhere *"we observe there are only 3 out of 42 works exploring two specific multi-round attacks"*. **Three different denominators (71, 48, 42) are given for the reviewed literature without reconciliation** (our observation).

## Relevance to indelible

⭐⭐ **A machine's account of the world is only as good as inputs anyone nearby can influence.** The SoK's central finding (Key claim 3) is that the unsafe outcome is reachable through whichever sensor is easiest, so **hardening one sensor does not secure the state estimate** (our reading). For the family's thesis, this is the upstream half of the capture-provenance problem: a signature on sensor data proves which device produced it, not that the world matched it ([[sun-carlo-lidar-spoofing-usenix-2020]], [[bt6-kinetic-prompt-injection-2026]]).

⭐ **The count of 77 should not be cited as 77 demonstrated attacks** (Key claim 4). It is a modeled list; two were prototyped off-vehicle. **Cite it as "a model of 103 possible vectors, 26 previously demonstrated".**

⭐ **The field's own systematization leaves defense unsystematized** (Key claim 6), the same gap [[shen-sok-semantic-ai-security-ad-2022]] identifies for autonomous driving.

⛔ **What it is NOT evidence for.** Not evidence that any of the 77 new vectors works on a real vehicle. Not a survey of defenses. Not evidence about software or network compromise of robots, which it excludes (see [[mayoral-vilches-offensive-robot-cybersecurity-thesis-2025]], [[quarta-industrial-robot-controller-security-sp-2017]]).

**R-CON use (sources only, attributed).** *Said, by Xu et al. (2023):* across 71 papers, sensor spoofing reaches the same unsafe outcomes through different sensors; their model yields 103 vectors, 26 previously demonstrated; "The lack of signal authentication makes GPS vulnerable to spoofing attacks."

## Open questions

- **The published venue and version.** EuroS&P 2023 per a secondary citation; unconfirmed.
- **Yan et al.'s sensor security model** (the SoK's reference [17]), which it calls complementary and points to for defenses. Not read.

## Child links to follow

- Yan, Xu, et al., the sensor-security model the SoK cites as [17] (defenses).
