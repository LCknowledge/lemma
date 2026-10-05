---
node: cheng-mde-adversarial-patch-eccv-2022
cluster: remote-sensing-integrity
themes: [perception-spoofing, sensor-root-of-trust, threat-models]
status: analyzed
title: "Cheng et al., Physical Attack on Monocular Depth Estimation with Optimal Adversarial Patches (ECCV 2022): a rust-styled sticker covering a ninth of a car's rear made a camera-only depth network place the car over 6 meters farther away, and dropped detection from 90.7% to 5.2% in a road test; the camera-only depth technique the authors say Tesla uses"
author: "Zhiyuan Cheng, Hongjun Choi, Guanhong Tao, Zhiwen Cao, Xiangyu Zhang (Purdue University); James Liang, Dongfang Liu (Rochester Institute of Technology)"
url: https://arxiv.org/pdf/2207.04718
source_type: paper
date_published: 2022-07-11
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (ECCV 2022, Springer LNCS, pp. 514-532, DOI 10.1007/978-3-031-19839-7_30, confirmed through Crossref). Read in full from the arXiv v1 preprint (11 July 2022), 27 pages including appendices**, extracted locally with pdfminer (11,635 words; sha256 of the PDF begins `b9b909d0feb1112e`). ⚠ arXiv version read, not the Springer version. **Every quotation below was machine-checked against the extracted text.** ⚠ **What the road test was:** a printed patch on a 2016 BMW X1, filmed from a following car with an iPhone 11, the footage then run through an open research depth model (Monodepth2). **No production vehicle's perception was attacked.** ⚠ **The paper's statements about Tesla rest on two YouTube links (Tesla AI Day and a Tesla talk)**; they are the authors' reading of Tesla's public talks, not a Tesla document, and this node has not watched them."
relevance: "PC-44's direct answer on the Steward's camera-depth question. Camera-only cars estimate distance from images with learned models; this shows a stealthy physical patch can make such a model misplace a real car by meters, and the authors state that a vision-only system cannot fall back on another sensor type to check."
parents: [cao-msf-adv-fusion-sp-2021, nassi-phantom-of-the-adas-2020]
children: [zheng-pijack-mde-usenix-2024, xie-camera-3d-detection-robustness-tmlr-2024]
cite_authors: "Cheng, Z., Liang, J., Choi, H., Tao, G., Cao, Z., Liu, D., & Zhang, X."
cite_year: 2022
cite_title: "Physical attack on monocular depth estimation with optimal adversarial patches"
cite_container: "Computer Vision – ECCV 2022, Lecture Notes in Computer Science"
cite_publisher: "Springer"
cite_pages: "514-532"
cite_doi: "10.1007/978-3-031-19839-7_30"
cite_identifier: "arXiv:2207.04718"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Physical Attack on Monocular Depth Estimation with Optimal Adversarial Patches

## Summary

**Monocular depth estimation (MDE) means estimating how far away things are from a single camera image**, using a trained neural network. **It is how a camera-only car gets distance without LiDAR or radar.** The authors attach a small printed patch, styled to look like rust or dirt, to the back of a car; the depth network then sees the car as much farther away, and a 3D detector built on that depth loses the car. The opening sentence frames the stakes: MDE is *"a critical component in fully vision-based autonomous driving (AD) systems (e.g., Tesla and Toyota)."*

## Key claims (with quotes)

**1. The road test.** *"Field tests on three different driving routes with a real vehicle indicate that we cause over 6 meters mean depth estimation error and reduce the object detection rate from 90.70% to 5.16% in continuous video frames."* The patch covered a ninth of the target's rear: *"with a patch only 1/9 of the vehicle's rear area"*.

**2. ⚠ What that test actually was.** *"In our physical world experiments, we use 2016 BMW X1 as our target object and Monodepth2 as the target monocular depth estimation model."* *"On the victim side, we use iPhone 11's back camera as the main camera of the victim vehicle."* **So: a real car and a real road, filmed by a phone, analyzed by an open research model.**

**3. The authors on Tesla, sourced to Tesla's talks.** *"For its importance, Tesla has integrated MDE into its production-grade Autopilot system [6,7]"*, and *"Tesla has declared that they use a self-supervised model in monocular depth estimation[7]."* References 6 and 7 are YouTube videos of Tesla presentations.

**4. 🚨 Why vision-only has no fallback, in the authors' words.** *"Since we consider fully vision-based perception system, the defense cannot include other types of sensors like Lidar, Radar or ultrasonic sensors."* Their candidate camera-only mitigation, fusing the image with the depth-derived point cloud, does not close it: *"Note that this cannot fundamentally defeat our attack because the object detected in the RGB image does not have depth information and the spatial relationship between the detected target object and the victim vehicle can still be wrong."*

**5. Defenses.** Five standard input transformations were tried: *"This shows that these techniques cannot effectively defend our attack without greatly harming the benign performance."* *"Hardening self-supervised MDE models with adversarial training effectively and efficiently is still an open problem and we leave it to future work."* And on the field at the time: *"Although many defense techniques against adversarial examples have been proposed , none of them focuses on MDE to the best of our knowledge."*

## Relevance to indelible

⭐⭐⭐ **For the Steward's question (PC-44), this is the closest the walk has come to the specific design: a car that gets depth from cameras alone.** **The authors' point is structural: with no second sensing modality, a manipulated depth estimate has nothing of a different physics to be checked against.** **Read with [[cao-msf-adv-fusion-sp-2021]], which shows a second modality can be fooled too, the answer firms up:**
- **Camera-only removes a check.** The attacker needs to fool one kind of sensing, and the means are cheap: a sticker here, a projector in [[nassi-phantom-of-the-adas-2020]].
- **Camera plus LiDAR raises the cost but does not remove the attack**: one shaped object can fool both.
- ⚠ **Neither paper tested a production Tesla's current stack, and none of the evidence measures how often any of this happens on real roads.** **The defensible statement is "more exposed by design, in the published research", not "more dangerous in practice".**

⭐ **Like MSF-ADV, nothing touches a sensor.** **The camera recorded the car and the sticker faithfully; the model misjudged the distance.** **The boundary carries over: a faithful record of the image would faithfully record a misleading image.**

⛔ **What it is NOT evidence for.** Not an attack on Tesla or any production system; open research models, a phone camera, offline analysis. The Tesla framing is the authors', from public talks.

**R-CON use (sources only).** *Shown:* a printed patch on a real car's rear made a camera-only depth model misjudge its distance by more than 6 m and dropped detection from 90.7% to 5.2% in road footage. *Said:* MDE is critical to fully vision-based driving (the authors name Tesla and Toyota); a vision-only system cannot use other sensor types to defend; no defense at the time targeted MDE. *Left open:* defenses for self-supervised depth models, and tests on production systems.

## Open questions

- Has anyone tested a depth attack against a production vision-only stack? (PC-44)
- What do Tesla's own public materials say about its depth estimation? ⛔ tesla.com blocks automated access; the two YouTube talks are queued.

## Child links to follow

- [[zheng-pijack-mde-usenix-2024]], π-Jack, 3D physical objects that hijack MDE perspective (USENIX Security 2024)
- [[xie-camera-3d-detection-robustness-tmlr-2024]], the field's robustness benchmark for camera-based 3D detection
- [[sato-dirty-road-lane-detection-usenix-2021]] (reference 43), queued under PC-44
- *Forward references, tracked under PC-44.*
