---
node: ju-still-camouflage-trajectory-2026
cluster: remote-sensing-integrity
themes: [perception-spoofing, threat-models]
status: analyzed
title: "Ju et al., Still Camouflage, Moving Illusion (preprint, 2026): a static wrap on a vehicle, seen from the changing angles of normal driving, made camera-only detectors place it progressively closer, so that downstream planners braked hard in 55 to 62 percent of dataset trials; digital and simulated only"
author: "Shuo Ju, Huashan Chen, Wanqian Zhang, Feng Liu (Institute of Information Engineering, CAS); Qingzhao Zhang, Haotang Li, Sen He (University of Arizona); Xuheng Wang (Beijing Jiaotong University); Kebin Peng (East Carolina University)"
url: https://arxiv.org/abs/2605.12743
source_type: paper
date_published: 2026-05-12
date_captured: 2026-10-03
epistemic_status: "**Preprint, not peer-reviewed** (arXiv v1, dated 14 May 2026 on the PDF; no venue stated). **Read in full from the arXiv PDF, 13 pages**, extracted locally with pdfminer (7,165 words; sha256 of the PDF begins `428fa99e076cbe28`). **Every quotation below was machine-checked against the extracted text.** ⚠ **No physical experiment.** The camouflage is rendered onto nuScenes vehicles digitally, and the braking outcomes come from two research tracking, prediction and planning pipelines the authors assembled. **Victims are open models (BEVDet, BEVDepth, FastBEV++), white-box.** ⚠ **The abstract's 87.5 percent is the best scenario-specific result; the cross-validated averages are 55.3 and 62.2 percent.**"
relevance: "Extends the PC-44 camera-only record from perception to decisions: a static pattern is shown, in simulation, to propagate through tracking and prediction into a planner's braking. It names Tesla as a representative camera-based stack; that is the authors' framing, not a test."
parents: [jia-fooling-detection-alone-not-enough-iclr-2020, nassi-phantom-of-the-adas-2020, cao-msf-adv-fusion-sp-2021]
children: []
cite_authors: "Ju, S., Zhang, Q., Chen, H., Wang, X., Li, H., Zhang, W., Liu, F., Peng, K., & He, S."
cite_year: 2026
cite_title: "Still camouflage, moving illusion: View-induced trajectory manipulation in autonomous driving"
cite_container: "arXiv"
cite_identifier: "arXiv:2605.12743"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Still Camouflage, Moving Illusion: View-Induced Trajectory Manipulation in Autonomous Driving

## Summary

**A camera sees a nearby car from a steadily changing angle as the two vehicles move.** Earlier attacks treated that as a nuisance to be overcome; this paper uses it: *"In contrast, we show that viewing-angle variation itself can be turned into an attack tool."* A static camouflage wrap on an attacker's vehicle is optimized so that, frame by frame, the detector places that vehicle progressively closer to the victim's path. **Downstream tracking and prediction read this as a car cutting in, and the planner brakes.** The headline claim: *"a parked vehicle with a natural camouflage can induce hard braking in passing autonomous vehicles."*

## Key claims (with quotes)

**1. Threat model.** *"During attack optimization, the attacker has white-box access to the victim perception model, or alternatively performs transfer attacks"*. No intrusion: *"The attacker does not compromise the victim AD system through sensor spoofing, signal injection, software exploitation, or other direct system intrusion"*. On the target class: *"Tesla [3] is one representative example of such a vision-based AD system."* ⚠ **Tesla's system was not tested.**

**2. Effect size.** *"We demonstrate the novel attack on nuScenes dataset, showing the effectiveness with an end-to-end success rate of up to 87.5%, measured by hard-braking events"*, where hard braking means at least 3.0 m/s². Under cross-validation on unseen scenarios, *"As a result, the attack achieves average hard-braking ASRs of 55.3%/62.2% under Pipeline A/B."* The box shifts that cause this are small, under a meter by the third frame.

**3. Transfer is weak.** *"Camouflage optimized on one detector generally fails to preserve strong displacement on another detector, with the best transferred final-frame displacement reaching only 0.13 m."*

**4. The authors' own limits.** *"In addition, our experiments are conducted on existing datasets and simulation-driven pipelines, which may not fully capture real-world deployment conditions."* *"We evaluate attacks on public datasets without harming real systems."* On defenses, including sensor fusion: *"these approaches mitigate but do not fundamentally eliminate the vulnerability exploited in this work"*. ⚠ **That last sentence is an assertion; no defense was tested.**

## Relevance to indelible

⭐ **For PC-44, this is the clearest statement in the walk that a perception error matters only if it survives tracking and prediction into a decision**, the point [[jia-fooling-detection-alone-not-enough-iclr-2020]] made for 2D tracking. Here the chain is modeled end to end, if only in simulation.

⭐ **The same boundary as [[zheng-pijack-mde-usenix-2024]] and [[li-saber-adversarial-objects-bev-cvpr-2026]]**: nothing is forged and no sensor is touched; a real car with a real wrap, seen truly, is misread.

⛔ **What it is NOT evidence for.** Not a physical attack, not a production system, not peer-reviewed. **Weak cross-model transfer means a white-box attacker is assumed for the strong results.** The abstract's 87.5 percent is a best case.

**R-CON use (sources only, and flag it as a preprint).** *Shown, in simulation:* a static vehicle wrap shifted open camera-only detectors' estimates progressively, and research planners braked hard in 55 to 62 percent of cross-validated trials. *Said:* a parked, camouflaged vehicle could cause passing vehicles to brake. *Left open:* any physical test, production stacks, transfer beyond white-box.

## Open questions

- Has any physical replication been published? None found on 3 October 2026. (PC-44)

## Child links to follow

- Ma, C., Wang, N., Zhao, Z., Wang, Q., Chen, Q. A., & Shen, C. (2025). ControlLoc: Physical-world hijacking attack on camera-based perception in autonomous driving. *ACM CCS 2025*, 738-752. Unread.
- Muller, R., et al. (2025). Investigating physical latency attacks against camera-based perception. *IEEE S&P 2025*, 4588-4605. Unread.
- Lou, Y., et al. (2024). A first physical-world trajectory prediction attack via LiDAR-induced deceptions in autonomous driving. *USENIX Security 2024*, 6291-6308. Unread; also relevant to PC-43.
