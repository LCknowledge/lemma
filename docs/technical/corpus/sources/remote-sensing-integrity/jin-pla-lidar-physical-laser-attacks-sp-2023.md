---
node: jin-pla-lidar-physical-laser-attacks-sp-2023
cluster: remote-sensing-integrity
themes: [perception-spoofing, sensor-root-of-trust, threat-models]
status: analyzed
title: "Jin et al., IEEE S&P 2023 (PLA-LiDAR): with commodity lasers, up to 4,200 fake points injected into a Velodyne VLP-16 and attacks run physically through two LiDARs into three detectors, including Baidu Apollo; a fake wall hid real objects every time, a recorded pedestrian was created up to 98% of the time, it worked in sun, cloud and night, and between two cars at 5 km/h; a LiDAR with pulse randomization lowered success but did not stop it"
author: "Zizhi Jin, Xiaoyu Ji, Bo Yang, Chen Yan, Wenyuan Xu (Zhejiang University); Yushi Cheng (Tsinghua University)"
url: https://doi.org/10.1109/SP46215.2023.10179458
source_type: paper
date_published: 2023-05-21
date_captured: 2026-10-04
epistemic_status: "**Peer-reviewed (2023 IEEE Symposium on Security and Privacy, pp. 1822-1838; DOI 10.1109/SP46215.2023.10179458). Read in full, appendices A to K included, from a Steward-supplied PDF, 18 pages**: the IEEE Xplore file (its metadata carries IEEE article ID 10179458 and the DOI). Extracted locally with pypdf (12,195 words; sha256 of the PDF begins `796ff2a4eaf2a82a`). **Every quotation below was machine-checked against the extracted text** (whitespace- and ligature-tolerant matching). ⚠ **Figures 15 to 18, 27 and 29 are charts whose values do not extract; only numbers stated in text or Table II are used.** ⚠ **Two mechanical 16-line LiDARs only; no solid-state LiDAR was beaten.** The moving test is 5 km/h with manual aiming, 36 trials. **The 'first physical attack on LiDAR' claim in the introduction is broader than the record supports**; see Key claim 7. `date_published` is the symposium's first day, from the PDF's metadata."
relevance: "PC-43. The point at which LiDAR spoofing moved from simulation to physical attacks through real object detectors, and the counterweight to the 'LiDAR is safer than camera' intuition. It also bears on two open items in the cluster: the origin of the '200 points' figure, and the daylight question between Cao 2023 and Sato 2024."
parents: [shin-illusion-dazzle-lidar-ches-2017, sun-carlo-lidar-spoofing-usenix-2020, cao-adv-lidar-ccs-2019]
children: [sato-lidar-spoofing-new-gen-ndss-2024]
cite_authors: "Jin, Z., Ji, X., Cheng, Y., Yang, B., Yan, C., & Xu, W."
cite_year: 2023
cite_title: "PLA-LiDAR: Physical laser attacks against LiDAR-based 3D object detection in autonomous vehicle"
cite_container: "2023 IEEE Symposium on Security and Privacy (SP)"
cite_publisher: "IEEE"
cite_pages: "1822-1838"
cite_doi: "10.1109/SP46215.2023.10179458"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# PLA-LiDAR: Physical Laser Attacks against LiDAR-based 3D Object Detection in Autonomous Vehicle

## Summary

**Earlier work showed that lasers can put fake points into a LiDAR, and separately that a few dozen well-placed points can fool a 3D object detector in simulation.** This paper joins the two physically: it measures the target LiDAR's timing, designs a point cloud that the LiDAR can actually receive, turns it into a laser firing schedule, and fires it at a real LiDAR whose output goes into real detectors. **Four attacks**: hide an object behind a fake wall, create a recorded pedestrian, and optimized versions of each.

**Method level, per the Steward's ruling of 4 October.** The paper publishes its full procedure, including an algorithm. This node records what the attack needs, what it achieved and where it failed; it does not restate the procedure.

## Key claims (with quotes)

**1. Twenty times the injected points.** *"we develop a laser transceiver that can inject up to 4200 points, which is 20 times more than prior work"*. The largest shape, a "wall", spans about 30 by 30 degrees, and the authors claim *"relatively precise control over points within around a 20° horizontal angle."* Even the low-power laser diode used in earlier work did nearly as well: *"Surprisingly, we can still inject up to 4000 points with the same laser diode (SPL-PL90, Ppeak=25W) used in previous work"*.

**2. Physical results, through real detectors.** Two LiDARs (VLP-16, RoboSense RS-16) feeding two academic detectors and Apollo r6.5, 100 frames per cell, 2,400 frames in all. From Table II: the fake-wall hide succeeded 100% on every combination; creating a recorded pedestrian ran from 51% (RS-16, PointPillars) to 98% (VLP-16, SECOND and Apollo); the optimized attacks were weaker, 33% to 79% for hiding and 12% to 72% for creating. *"Nai-Hide attacks can achieve 100% ASRs against all three detection systems."* ⚠ **The test geometry is close**: robustness runs place the target pedestrian 5 m from the LiDAR, and attack distances run from 1 to 15 m.

**3. What the attacker needs.** For the two simple attacks, nothing about the detector: *"For naive hiding attacks and record-based creating attacks, the adversary does not require any prior information of the object detectors."* They do need a LiDAR of the same model to measure and record from. The optimized attacks need white-box access to the detector. The equipment is *"commodity devices such as photoelectric sensors, arbitrary waveform generators, and laser transmitters."*

**4. Light conditions did not matter.** Tested on sunny, cloudy and night frames: *"The results showed in Fig. 27 demonstrate no significant performance difference across different light conditions."* The authors' explanation: *"both the attack laser and the working signal of the victim LiDAR are of 905 nm, and the LiDAR has its own filter mechanism for sunlight."*

**5. Moving vehicles, at walking pace.** With both cars at about 5 km/h, 5 to 15 m apart and the gear on gimbals aimed by hand: *"hiding attacks can achieve an ASR of 94.1% (16/17 trials) and creating attacks can achieve an ASR of 78.9% ASR (15/19 trials)."* **A stationary attacker against a moving victim failed**: *"For Scenario B, however, we have not succeeded in spoofing the LiDAR detection result."*

**6. Randomization helped; it did not stop the attack.** The RS-16 averaged 60.50% against 70.75% for the VLP-16: *"The reason is that RS-16 has pulse randomizing technology which can eliminate the attack."* ⚠ **The authors' wording ("can eliminate") is stronger than their own numbers**, which show the attack still succeeding most of the time on the RS-16. **Solid-state LiDARs with pulse coding were not beaten:** *"we have successfully attacked mechanical LiDARs but have not succeeded on MEMS solid-state LiDARs with pulse coding technology yet."*

**7. ⚠ A priority claim broader than the record.** The introduction says: *"To the best of our knowledge, this is the first work focusing on physical attacks against LiDAR."* The same paper's related work says *"Petit et al. [33] and Shin et al. [37] have proved that LiDARs are vulnerable to laser attacks"* ([[petit-remote-attacks-camera-lidar-blackhat-2015]], [[shin-illusion-dazzle-lidar-ches-2017]]). **The narrower claim the paper supports** is in its discussion: *"We are the first work that spoofs 3D object detection by injecting spoofing points into a LiDAR physically while prior work has not conducted or reported the results of physical attacks in their papers."* **Cite the narrow version.** ⚠ Note also [[cao-adv-lidar-ccs-2019]], which injected points physically indoors but evaluated the detector in simulation; the narrow claim is consistent with that node.

**8. Defenses named.** Changing rotation speed (raises cost, measurable by the attacker); pulse coding and randomized pulses (*"pulse coding and pulse randomization may decrease the robustness and increase the cost of LiDARs"*); and fusion with other sensors, offered without testing: *"Such information fusion and redundancy may help further improve the security of autonomous vehicles."*

## Relevance to indelible

⭐⭐ **The physical gap closes.** Before this paper, the detector-level LiDAR attacks in this cluster were simulations fed with points a laser was assumed able to inject. **Here the points go through the air into a stock LiDAR and out of a production-grade open stack as a pedestrian that is not there, or as no pedestrian where one is.** For any argument that LiDAR's active sensing makes it a trustworthy witness, this is the paper to answer.

⭐ **The same distinction Sato draws.** The RS-16's randomization is a feature, not an authenticator, and it bought about ten points of attack success, not immunity. [[sato-lidar-spoofing-new-gen-ndss-2024]] reaches the same conclusion across nine LiDARs. **Pulse coding on solid-state units held, in this paper; whether that is a security property or a temporary engineering obstacle the authors do not know** (*"We assume that our attacks can also be applied to MEMS solid-state LiDARs by cracking the laser pulse code"*, an assumption, not a result).

⭐ **On the Steward's Tesla question.** Nothing here tests a camera. It does show that **choosing LiDAR does not by itself remove the exposure**: a 16-line mechanical LiDAR can be made to see and unsee people with commodity equipment. Which sensor suite is more exposed depends on which LiDAR, which cameras and how they are fused.

⛔ **What it is NOT evidence for.** Not attacks at road speed, at long range, or by a roadside attacker on a passing car; not solid-state or 1550 nm LiDARs; not a production vehicle's full sensor suite with fusion.

**R-CON use (sources only).** *Shown:* physically injected laser points hid real objects from three detectors in every trial and created phantom pedestrians up to 98% of the time, at 1 to 15 m, in sun, cloud and night, and between cars moving at 5 km/h. *Said:* pulse coding and randomization raise the cost; fusion may help. *Left open:* road speeds, a stationary attacker against a moving car, solid-state LiDAR with pulse coding.

## Open questions

- 🔎 **The "200 points" figure.** This paper attributes the earlier ceiling of about 200 injected points to Sun et al. 2020 (*"state-of-the-art work demonstrated that 200 points can be injected into VLP-16 at most [38]"*, where [38] is Sun et al.), and [[sun-carlo-lidar-spoofing-usenix-2020]] quotes Sun's own hardware as able to *"stably spoof at most 200 points."* **That is consistent with Sato 2024 having credited Sun's figure to Petit 2015, whose white paper gives no count.** This is our reading of three citations, not a statement any of the papers makes. (PC-43)
- **Daylight, against Cao 2023 and Sato 2024.** This paper found no light-condition effect on *injection* into a VLP-16; [[cao-physical-removal-attack-lidar-usenix-2023]] reported reduced *removal* capability in daylight. **Different attacks and different rigs, so it does not resolve that contradiction**; it is a third data point, on the side of Sato. (PC-43)
- The project website with videos and the full equipment list (sites.google.com/view/physical-lidar-attack) was not opened.

## Child links to follow

- Kim, G., & Park, Y. LiDAR pulse coding (refs [22], [23]), the DS-OCDMA verification scheme the paper names as a defense. Unread.
- Zhu, Y., et al. (2021). *Can we use arbitrary objects to attack LiDAR perception in autonomous driving?* ACM CCS 2021. Object-based attack using drones; unread.
