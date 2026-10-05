---
node: sun-carlo-lidar-spoofing-usenix-2020
cluster: remote-sensing-integrity
themes: [perception-spoofing, remote-sensing, sensor-root-of-trust, threat-models, anchor-vs-reach]
status: analyzed
title: "Sun, Cao, Chen and Mao, Towards Robust LiDAR-based Perception in Autonomous Driving (USENIX Security 2020): the paper that introduced CARLO, the detector the robotics field names as its answer to LiDAR spoofing, and which states in its own threat model that the defender may not touch the sensor"
author: "Jiachen Sun and Yulong Cao (University of Michigan), Qi Alfred Chen (UC Irvine), Z. Morley Mao (University of Michigan)"
url: https://www.usenix.org/system/files/sec20-sun.pdf
source_type: paper
date_published: 2020-08-12
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (USENIX Security 2020). Read in full** from the open-access proceedings PDF, 19 pages, extracted locally with pdfminer (15,745 words; sha256 of the PDF begins `d0d7bbf10a93c2ed`). **Every quotation below was machine-checked against the extracted text.** ⚠ **The attack results are mostly DIGITAL**: spoofed traces injected into the KITTI dataset, with only two physical traces fired in a lab. **The authors say so themselves**, and that limit travels with every figure below. ⚠ The figures are for 2019-era open models (Baidu Apollo 5.0, PointPillars, PointRCNN), not for any production vehicle's perception stack."
relevance: "PC-43's seed. The detector the robotics security field names as its answer to LiDAR spoofing is a physics plausibility check, and its own authors say it carries no guarantee and fails once an attacker can inject a physically plausible object. That is the field's own statement of what remains open."
parents: [quadruped-robot-security-survey-2026]
children: [cao-adv-lidar-ccs-2019, shin-illusion-and-dazzle-ches-2017, petit-remote-attacks-camera-lidar-2015, hau-shadow-catcher-esorics-2021, nassi-phantom-of-the-adas-2020]
cite_authors: "Sun, J., Cao, Y., Chen, Q. A., & Mao, Z. M."
cite_year: 2020
cite_title: "Towards robust LiDAR-based perception in autonomous driving: General black-box adversarial sensor attack and countermeasures"
cite_container: "Proceedings of the 29th USENIX Security Symposium"
cite_publisher: "USENIX Association"
cite_pages: "877-894"
cite_identifier: "ISBN 978-1-939133-17-5"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Towards Robust LiDAR-based Perception in Autonomous Driving

## Summary

**One paper, three contributions.** A **black-box spoofing attack** that fools three families of LiDAR object detectors into seeing a car that is not there; **CARLO**, a detector that flags the fake car by checking it against the physics of how laser light is blocked; and **SVF**, a retrained model architecture that is harder to fool. **The robotics security survey that seeded this walk names CARLO as the field's answer to LiDAR spoofing** ([[quadruped-robot-security-survey-2026]]).

**What a LiDAR is, for the reader who needs it.** A LiDAR fires laser pulses and times their return, building a 3D "point cloud" of its surroundings. **A spoofing attack listens for the victim's pulses and fires back fake returns at a chosen delay, so the sensor records objects that do not exist.**

## Key claims (with quotes)

**1. The weakness: detectors do not check whether a car's points obey occlusion.** A real car that is far away, or partly hidden behind another car, legitimately shows few points. The models learn to accept such sparse shapes, and do not check that a sparse shape *near* the vehicle has no reason to be sparse:

> the ignored occlusion patterns in LiDAR point clouds make self-driving cars vulnerable to spoofing attacks

**The gap it exploits is large.** *"Cao et al. [17] found that an attack trace with merely 60 points is sufficient to spoof a front-near vehicle in Apollo 2.5, while a valid one should have ∼2000 points [31], which is almost two magnitudes more."*

**2. The attack works without knowing the model.** The black-box attack *"universally achieves around 80% mean success rates on all target models."* The authors' own hardware could *"stably spoof at most 200 points."*

**3. Better models were more vulnerable, not less.** Testing intermediate training checkpoints, the authors found the attack success rate rose as detection accuracy rose, *"which implies that a model with better performance could be more vulnerable to such attacks."*

**4. The sensor accepts the forged signal because it cannot tell it apart.** The paper's definition, verbatim:

> In the context of sensors, a spoofing attack is the injection of a deceiving physical signal into a victim sensor [46]. Since they share the same physical channels, the victim sensor accepts the malicious signal, trusting it as legitimate.

**5. The defense is a plausibility check.** *"CARLO detects spoofed data by treating ignored occlusion patterns as invariant physical features, which reduces the mean attack success rate to 5.5%."* **And at the time, nothing shipped one:** *"We find that no existing open-source AV platforms enable such physical checking [6, 7]."*

**6. 🚨 The threat model rules the sensor out of scope, by assumption.**

> We also assume that defenders can only strengthen the software-level design, but cannot modify the AV hardware (e.g., sensors) due to cost concerns.

**7. 🚨 The authors' own statement of what stays open.**

> The main limitation of our mitigation strategies is the lack of guarantees.

> We argue that if attackers can spoof a set of points located in the distribution of physical invariants for valid vehicles (e.g., injecting around 1500 points into the point cloud), there is arguably no way to distinguish them at the model level and it is safer for AVs to engage emergency brakes in that situation.

And on the attack side: *"One major limitation of our proposed attack is that the presented results cannot directly demonstrate attack practicality in the physical world"*, and *"the identified vulnerability does not provide completeness."*

## Relevance to indelible

⭐⭐ **This is the field's own boundary statement, in the paper that founded its best-known defense.** **CARLO detects a forgery by its implausibility.** **Its authors state that once a forgery is physically plausible, "there is arguably no way to distinguish them at the model level."** **That is the corpus's anchor-versus-reach distinction, arrived at independently inside autonomous-vehicle security**: a plausibility check is reach, and its ceiling is set by how good the forger is.

⭐ **The threat model's exclusion is a finding in its own right.** **The defender "cannot modify the AV hardware (e.g., sensors) due to cost concerns."** **The paper is explicit that this is an assumption it chose, not a result it reached.** **It joins [[quadruped-robot-security-survey-2026]], where "unsigned" appears zero times in 2,613 lines: both papers keep the sensor outside what the defender is allowed to change.** ⚠ **What the field would find if it relaxed that assumption, this paper does not say, and this node does not speculate.**

⭐ **"Better models were more vulnerable" is the strongest single sentence here for an expert audience.** It runs against the intuition that progress in perception buys security.

⛔ **What this is NOT evidence for.** It is not evidence that any production vehicle is vulnerable today: the models are open research models from 2019, and the attack was demonstrated digitally, with only a lab proof of concept. **It is not evidence about cameras**; see PC-44.

**R-CON use (sources only).** *Shown:* black-box LiDAR spoofing at about 80% success on three open detector families, digitally. *Said:* the defense has no guarantee, and a physically plausible spoof is indistinguishable at the model level. *Left open:* physical-world practicality, completeness, and anything below the software layer, which the threat model excludes by assumption.

## Open questions

- Has any later paper demonstrated this class of attack physically, against a moving vehicle? (Follow [[cao-adv-lidar-ccs-2019]], and the later LiDAR work cited by the field.)
- Has any later work broken CARLO with an adaptive attack the authors did not consider? They say *"future research may present more powerful attacks."*
- Do newer LiDARs with pulse randomization change the attacker's capability? Owed: the later sensor-level literature.

## Child links to follow

- **Adv-LiDAR**, the white-box attack this paper generalizes → [[cao-adv-lidar-ccs-2019]] (Cao et al., CCS 2019)
- **The sensor-level attacks it builds on** → [[shin-illusion-and-dazzle-ches-2017]] (Shin et al., CHES 2017) and [[petit-remote-attacks-camera-lidar-2015]] (Petit et al., Black Hat Europe 2015)
- **The other detector the survey names** → [[hau-shadow-catcher-esorics-2021]]
- **Camera-side phantoms, which this paper cites as reference 44** → [[nassi-phantom-of-the-adas-2020]]
- *Forward references: these slugs are spawned and not yet written. They are tracked under PC-43 and PC-44.*
