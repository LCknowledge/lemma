---
node: hau-shadow-catcher-esorics-2021
cluster: remote-sensing-integrity
themes: [perception-spoofing, remote-sensing, sensor-root-of-trust, threat-models, anchor-vs-reach]
status: analyzed
title: "Hau, Demetriou, Muñoz-González and Lupu, Shadow-Catcher (ESORICS 2021): the second detector the robotics field names against LiDAR spoofing, which works only inside 10 meters and states that no defense is viable once the attacker matches the sensor's resolution"
author: "Zhongyuan Hau, Soteris Demetriou, Luis Muñoz-González, Emil C. Lupu (Imperial College London)"
url: https://arxiv.org/pdf/2008.12008
source_type: paper
date_published: 2021-05-03
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (ESORICS 2021, Springer LNCS 12972, pp. 691-711, DOI 10.1007/978-3-030-88418-5_33, venue confirmed through Crossref). Read in full from the arXiv v3 preprint (3 May 2021), 21 pages including appendices**, extracted locally with pdfminer (9,424 words; sha256 of the PDF begins `6ab3cfb33fc718aa`). ⚠ **The version read is the arXiv preprint, not the paywalled LNCS version; they may differ.** **Every quotation below was machine-checked against the extracted text.** ⚠ **Evaluated entirely on the KITTI dataset with injected traces**, 2D/3D simulated; no physical attack on a vehicle is reported."
relevance: "The second named detector against LiDAR spoofing is, like CARLO, a physics plausibility check, and its authors fix its working range at 10 meters and state outright that if the attacker matches the sensor's resolution, no defense would be viable. Also records that the field's other answer, sensor fusion, assumes most sensors are honest."
parents: [quadruped-robot-security-survey-2026, sun-carlo-lidar-spoofing-usenix-2020]
children: [cao-adv-lidar-ccs-2019, shin-illusion-and-dazzle-ches-2017, petit-remote-attacks-camera-lidar-2015]
cite_authors: "Hau, Z., Demetriou, S., Muñoz-González, L., & Lupu, E. C."
cite_year: 2021
cite_title: "Shadow-Catcher: Looking into shadows to detect ghost objects in autonomous vehicle 3D sensing"
cite_container: "Computer Security – ESORICS 2021, Lecture Notes in Computer Science"
cite_publisher: "Springer"
cite_volume: "12972"
cite_pages: "691-711"
cite_doi: "10.1007/978-3-030-88418-5_33"
cite_identifier: "arXiv:2008.12008"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Shadow-Catcher: Looking Into Shadows to Detect Ghost Objects

## Summary

**A real object casts a "3D shadow" in a LiDAR scan**: the region behind it, which the laser cannot reach, comes back empty. **A spoofed "ghost" object usually does not cast a proper one.** Shadow-Catcher checks every detected object for the expected shadow, flags those without one, and classifies whether the anomaly is a ghost or an attack on a real object's shadow. **It extends the defense to pedestrians and cyclists, where CARLO fails.** It is the second of the two detectors [[quadruped-robot-security-survey-2026]] names as the field's answer to LiDAR spoofing.

## Key claims (with quotes)

**1. Small objects are the harder problem, and the earlier defense did not cover them.**

> Existing defenses are either impractical or focus only on vehicles. Unfortunately, it is easier to spoof smaller objects such as pedestrians and cyclists, but harder to defend against and can have worse safety implications.

*"However CARLO is limited when considering smaller objects, such as pedestrians, cyclists or motorcycles."* The paper's appendix implements CARLO and shows its two tests do not separate real from spoofed pedestrians.

**2. The field's other answer, sensor fusion, assumes the sensors are honest.** *"Unfortunately, sensor fusion approaches [13, 31] rely on the assumption that a majority of the sensors are not under attack."* And again: *"Multi-modal sensor fusion makes strong assumptions about the integrity of sensors."*

**3. The detector has a working range, and it is short.** At ordinary distances the LiDAR's point density is low enough that an attacker within the stated capability can *"spoof objects with a corresponding shadow region that would be indistinguishable from a real shadow."* *"Therefore, the effective distance of Shadow-Catcher is determined to be 10m."* The authors argue this covers the threat that matters most, a fake obstacle just ahead of the vehicle.

**4. Results, inside that range.** *"we obtain an overall accuracy of 0.94, TPR of 0.94 and FPR of 0.069"* for detecting ghost-object shadows. Against an adversary attacking the classifier itself: *"Thus, an attacker needs to inject 200 or more points to evade the non-linear SVM model which shows that our model is robust against an adversary that can reliably spoof up to 200 points."*

**5. 🚨 The authors' own statement of the ceiling.**

> If the adversary's capability matches the LiDAR point density, no defense would be viable.

And: *"With technological improvements, adversarial capabilities can potentially improve beyond 200 points"*; *"the attacker's current capabilities to inject points reliably is limited by hardware."*

## Relevance to indelible

⭐⭐ **Two detectors, one ceiling, stated by both sets of authors.** CARLO's authors say a physically plausible spoof is *"arguably no way to distinguish ... at the model level"* ([[sun-carlo-lidar-spoofing-usenix-2020]]). Shadow-Catcher's say *"no defense would be viable"* once the attacker matches the sensor's resolution. **Both defenses rest on the attacker's hardware being worse than the sensor's**, and both papers say that margin is temporary. **That is a reach-tier defense whose authors have written down its expiry condition.**

⭐ **The fusion assumption is the useful second finding.** The common intuition is that a vehicle with several sensor types is safe because they cross-check. **This paper states the premise that intuition rests on: that most of the sensors are not under attack.** That bears directly on the Steward's camera-versus-LiDAR question (PC-44), and is followed up there.

⛔ **What it is NOT evidence for.** No physical attack against a moving vehicle; no production system tested; the 10-meter figure is for one sensor (Velodyne HDL-64E, the KITTI sensor), and the authors say higher-resolution LiDARs would extend it.

**R-CON use (sources only).** *Shown:* a shadow-based check detects injected ghost objects at 94% accuracy, within 10 m, on a public dataset. *Said:* sensor fusion assumes a majority of honest sensors; no defense is viable once spoofing capability matches sensor resolution. *Left open:* physical validation, and what happens as attack hardware improves.

## Open questions

- Has anyone demonstrated more than 200 reliably injected points? The later LiDAR spoofing literature (PC-43) is where this is answered.
- Do modern automotive LiDARs with pulse fingerprinting or randomization change the attacker-capability assumption both detectors rest on?

## Child links to follow

- The three attack papers this one builds its threat model on → [[cao-adv-lidar-ccs-2019]], [[shin-illusion-and-dazzle-ches-2017]], [[petit-remote-attacks-camera-lidar-2015]] *(forward references, tracked under PC-43)*
- Ivanov, Pajic and Lee, *Attack-resilient sensor fusion* (DATE 2014), its reference 13, the fusion assumption at source. Queued under PC-44.
