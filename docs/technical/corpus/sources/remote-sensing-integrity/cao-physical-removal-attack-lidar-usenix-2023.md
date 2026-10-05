---
node: cao-physical-removal-attack-lidar-usenix-2023
cluster: remote-sensing-integrity
themes: [perception-spoofing, sensor-root-of-trust, threat-models]
status: analyzed
title: "Cao et al., You Can't See Me (USENIX Security 2023): invisible laser pulses fired from the roadside made a LiDAR discard the real points of a pedestrian or car, by placing fake returns inside the near zone the sensor automatically ignores; 92.7 percent success on a car at 5 km/h, and fusion with a camera did not save the detection"
author: "Yulong Cao, Z. Morley Mao (University of Michigan); S. Hrushikesh Bhupathiraju, Pirouz Naghavi, Sara Rampazzi (University of Florida); Takeshi Sugawara (The University of Electro-Communications)"
url: https://www.usenix.org/system/files/sec23summer_349-cao-prepub.pdf
source_type: paper
date_published: 2023-08
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (32nd USENIX Security Symposium, 2023; pages 2993-3010 as cited by later papers, not confirmed in the copy read). Read in full from USENIX's pre-publication PDF, 18 pages**, extracted locally with pdfminer (14,099 words; sha256 of the PDF begins `a8974f3494f506e3`). ⚠ **The pre-publication version, not the final proceedings PDF** (the proceedings URL returned 404 on 3 October); the arXiv version 2210.09482 is an alternative. **Every quotation below was machine-checked against the extracted text.** ⚠ **One first-generation LiDAR (Velodyne VLP-16)**; open driving stacks (Apollo, Autoware, PointPillars); the driving-consequence results are simulated (LGSVL) under an ideal-removal assumption; the moving tests were a robot at 0.1 m/s approaching a pedestrian and a car at about 5 km/h approaching a traffic cone. ⚠ **[[sato-lidar-spoofing-new-gen-ndss-2024]] contradicts two of this paper's observations** (daylight and distance weaken the attack) and finds the attack inapplicable to newer LiDARs; see Open questions."
relevance: "The removal direction for PC-43: not a fake object added, but a real one taken away, which is the failure that leads to collisions. It also tests three camera and LiDAR fusion models and finds fusion did not prevent the miss, which bounds the 'fusion as defense' reading of [[wang-adversarial-poster-bev-tip-2025]]."
parents: [petit-remote-attacks-camera-lidar-blackhat-2015, cao-adv-lidar-ccs-2019, sun-carlo-lidar-spoofing-usenix-2020, hau-shadow-catcher-esorics-2021]
children: [sato-lidar-spoofing-new-gen-ndss-2024]
cite_authors: "Cao, Y., Bhupathiraju, S. H., Naghavi, P., Sugawara, T., Mao, Z. M., & Rampazzi, S."
cite_year: 2023
cite_title: "You can't see me: Physical removal attacks on LiDAR-based autonomous vehicles driving frameworks"
cite_container: "Proceedings of the 32nd USENIX Security Symposium"
cite_publisher: "USENIX Association"
cite_identifier: "arXiv:2210.09482"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# You Can't See Me: Physical Removal Attacks on LiDAR-based Autonomous Vehicles Driving Frameworks

## Summary

**Earlier LiDAR attacks added fake points. This one takes real ones away.** *"our research discovers how to leverage laser-based spoofing techniques to selectively remove the LiDAR point cloud data of genuine obstacles at the sensor level before being used as input to the AV perception."* **The trick uses two ordinary design choices**: a spinning LiDAR keeps only the strongest return by default, and it discards anything closer than a minimum distance (the "minimum operational threshold"). Fire a strong fake return that lands inside that near zone, and the sensor keeps the fake as strongest, then throws it away as too close, and the real pedestrian behind it is gone. *"The laser pulses sent by the attacker are fully invisible to the human eye"*.

## Key claims (with quotes)

**1. No model knowledge needed.** *"Our attack requires neither knowledge of the perception module output nor the generation of adversarial examples dependent on the perception ML model used by the victim AV."* The near zone is set in the sensor itself: *"we discover that the LiDAR VLP-16 has an internal MOT of 40 cm from the LiDAR enclosure."* Configuration cannot remove it: *"the spoofing region width ultimately depends on the LiDAR sensor’s internal MOT, which usually cannot be accessed and modified."*

**2. Moving targets.** *"We demonstrate a 92.7% success rate in removing 90% of obstacle cloud points with a vehicle driving at 5km/h."* The obstacle in the car test was a cone: *"due to safety concerns, we use a traffic cone as the obstacle"*. A walking pedestrian was fully removed in a static-vehicle test.

**3. 🚨 Fusion did not save the detection.** Against three camera and LiDAR fusion models, with only the LiDAR attacked: *"the detection rate of our high-confidence objects drops by at least 43% in all three fusion models."* *"This confirms that our attack can cause severe performance drops and failures even if fusion is implemented."* *"We demonstrate the attack success over LiDAR-camera fusion models by only attacking the spinning LiDAR."*

**4. Consequences, in simulation.** *"Our results show that PRA can cause AVs to fail to brake and stop before colliding with an obstacle even if the obstacle is inside the attack region for only 40% of the entire AV’s route time."*

**5. Defenses.** Two published defenses failed against it; the authors propose two of their own. The simpler looks for gaps in the sensor's angular coverage: on synthesized attacks *"we achieve 100% TPR"*, and it *"observed an average runtime of 7.9 ms/scene over the KITTI dataset."*

**6. Limits and disclosure.** *"One limitation of our attack is that it can only affect a single LiDAR sensor."* Outdoors, *"the attacker capability is reduced under daylight condition."* *"We have notified the LiDAR manufacturer companies and developers of the tested AD frameworks about our findings."*

## Relevance to indelible

⭐⭐ **For the Steward's camera-versus-LiDAR question, this is the counterweight to [[wang-adversarial-poster-bev-tip-2025]].** There, adding LiDAR defeated a camera-only trick. Here, attacking only the LiDAR defeated three fusion models, because they lean on it. **The two together say fusion helps only against attacks on the sensor the fused system trusts less**, which is our reading of two papers, not a claim either makes.

⭐ **A sensor's own housekeeping became the attack surface**: a filter meant to drop noise drops real people. **The data the stack received was clean, well-formed and wrong.**

⛔ **What it is NOT evidence for.** Not newer LiDARs (see Sato), not highway speeds, not a production vehicle. Collision results are simulated with perfect removal.

**R-CON use (sources only).** *Shown:* roadside invisible laser pulses removed an obstacle's points from a first-generation LiDAR, including from a car moving at 5 km/h (92.7 percent success removing 90 percent of points), and cut detection in three fusion models by at least 43 percent. *Said:* the near-zone filter usually cannot be changed. *Left open:* newer LiDARs, higher speeds, real vehicle consequences.

## Open questions

- ⚠ **Contradiction, unresolved by picking:** this paper reports reduced capability in daylight and at distance; [[sato-lidar-spoofing-new-gen-ndss-2024]] reports the opposite with better optics and suspects this setup's beam diverged. Neither is a replication of the other's exact rig. (PC-43)
- Final proceedings PDF and pages, for the citation.
