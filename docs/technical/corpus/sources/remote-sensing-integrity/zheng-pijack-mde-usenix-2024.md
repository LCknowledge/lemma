---
node: zheng-pijack-mde-usenix-2024
cluster: remote-sensing-integrity
themes: [perception-spoofing, threat-models, sensor-root-of-trust]
status: analyzed
title: "Zheng et al., π-Jack (USENIX Security 2024): an ordinary ladder, barrier pole or clump of grass, placed beside the road and touching nothing, made camera-only depth networks misjudge other objects' distance by about 10 meters in real scenes, black-box; the authors say all-vision systems have no depth sensor to correct it"
author: "Tianyue Zheng, Yinqian Zhang (Southern University of Science and Technology); Jingzhi Hu, Rui Tan, Ying He, Jun Luo (Nanyang Technological University)"
url: https://www.usenix.org/system/files/usenixsecurity24-zheng.pdf
source_type: paper
date_published: 2024-08-14
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (Proceedings of the 33rd USENIX Security Symposium, 2024, pp. 7321-7334). Read in full from the open-access proceedings PDF, 19 pages**, extracted locally with pdfminer (13,709 words; sha256 of the PDF begins `dfb4b723c801f892`). **Every quotation below was machine-checked against the extracted text.** ⚠ **Real scenes, open models:** 200 real-world scenes were captured at test sites and closed roads, robustness tests used an Audi Q7's factory front camera, but **the depth networks attacked are open research models** (MonoDepth2, DepthHints, ManyDepth). **The collision figures come from a simulator** (AWSIM with Autoware). **No production vehicle's perception was attacked.** ⚠ Statements about Tesla are the authors', cited to Tesla's public material; the paper text contains one unresolved cross-reference (\"Section ??\")."
relevance: "The strongest PC-44 source on camera-only depth: black-box, real scenes, everyday objects placed off the road, and a plain statement from the authors that all-vision systems lack a depth sensor to correct the error. It also bounds the remedy: their fusion suggestion is the one an all-vision manufacturer has chosen not to have."
parents: [cheng-mde-adversarial-patch-eccv-2022]
children: []
cite_authors: "Zheng, T., Hu, J., Tan, R., Zhang, Y., He, Y., & Luo, J."
cite_year: 2024
cite_title: "π-Jack: Physical-world adversarial attack on monocular depth estimation with perspective hijacking"
cite_container: "Proceedings of the 33rd USENIX Security Symposium"
cite_publisher: "USENIX Association"
cite_pages: "7321-7334"
cite_identifier: "ISBN 978-1-939133-44-1"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# π-Jack: Physical-World Adversarial Attack on Monocular Depth Estimation with Perspective Hijacking

## Summary

**Camera-only depth estimation infers distance partly from perspective**: converging road edges, building lines, how textures blur with distance. **π-Jack places an ordinary object beside the road, chosen and posed by optimization, so that its lines or texture "hijack" those cues**, and the network misjudges how far away *another* object is, such as a tree, building, truck or sign. *"It is based on an observation that MDE relies heavily on perspective cues to infer depth, yet these cues can be manipulated by strategically placing common 3-D objects in AD scenes."* **Nothing is attached to the target, and nothing is projected.** The attacker needs only to query the system: *"π-Jack focuses on the black-box setting"*.

## Key claims (with quotes)

**1. Effect size.** In composited scenes, *"The average depth error is 14.75m"*. In 200 real-world scenes: *"The average mean depth error is 10.14 m"*. Robustness tests used real hardware: *"We evaluate π-Jack on an Audi Q7 vehicle, utilizing a factory-installed front camera."*

**2. Attack vectors are mundane.** Barrier poles, flags, grass clumps, ladders, safety and traffic signs, garbage bins, roadblocks, hydrants. *"These objects are readily obtainable and accessible to the attacker."*

**3. Consequences, in simulation.** *"Even in a traffic-free scenario, π-Jack lead to high incidences of improper lane changes and abrupt braking at rates of 63.4% and 55.0%, respectively."* *"When introducing traffic into the scene, the compromised MDE results in a 42.4% likelihood of collisions with other vehicles or pedestrians."* Without the attack, all three rates were 0%. ⚠ *"It is important to note that we do not aim to involve performing evaluations on a real AV in the physical world due to the associated costs and safety considerations."*

**4. 🚨 The all-vision point, in the authors' words.** *"In fact, any deficiencies in MDE could lead to AVs generating low-quality models of their surroundings (the absence of depth sensors in all-vision AD solutions renders it nearly impossible to correct such deficiencies)"*. And on the obvious remedy, fusing LiDAR or radar: *"Moreover, they might be infeasible as some car manufacturers such as Tesla rely on the all-vision AV solution [1, 59]."*

**5. The authors' generalization, and its limit.** *"Since most vision-based commercial AD/robotics systems rely on either explicit or implicit depth estimation in their object detection and segmentation modules, they should be universally vulnerable to the π-Jack attack. Testing all of these systems is beyond the capability of the authors"*. ⚠ **"Should be universally vulnerable" is a prediction, not a measurement.**

**6. Defenses.** Adversarial training helped modestly: *"Table 2 indicates that this defense can improve the MDE model's robustness and raise the attack difficulty."* The reductions were roughly 1 to 3 meters of a 9 to 14 meter error.

## Relevance to indelible

⭐⭐⭐ **For the Steward's question (PC-44), this is the clearest statement in the literature of what "camera-only" costs in security terms**, and it comes from peer-reviewed researchers, not from us: **with no depth sensor, there is no independent measurement against which a manipulated depth estimate can be checked.** **Together with [[cheng-mde-adversarial-patch-eccv-2022]] (a sticker on the target) and [[nassi-phantom-of-the-adas-2020]] (a projection), the camera-only attack surface now spans three mechanisms**: alter the object, project a fake, or alter the scene around the object.

⭐⭐ **No sensor is touched and no signal is forged.** **The camera faithfully records a real ladder next to a real tree; the network draws the wrong conclusion from a true picture.** **This is the walk's sharpest example of the boundary first noted in [[cao-msf-adv-fusion-sp-2021]]: an authentic record of a scene does not make the inference drawn from it correct.** The corpus should keep that boundary visible.

⛔ **What it is NOT evidence for.** Not an attack on any production stack; open models, simulator collisions. "Universally vulnerable" is the authors' extrapolation.

**R-CON use (sources only).** *Shown:* ordinary objects placed beside the road shifted camera-only depth estimates by about 10 m in real scenes, black-box; in simulation this caused lane changes, braking and collisions. *Said:* all-vision systems lack a depth sensor to correct such errors; fusion may be infeasible for all-vision manufacturers (the authors name Tesla). *Left open:* tests on production systems; defenses beyond modest adversarial-training gains.

## Open questions

- Has any production all-vision system been evaluated against scene-level attacks like this? (PC-44)
