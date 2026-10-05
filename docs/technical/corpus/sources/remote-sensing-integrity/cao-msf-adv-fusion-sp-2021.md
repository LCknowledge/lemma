---
node: cao-msf-adv-fusion-sp-2021
cluster: remote-sensing-integrity
themes: [perception-spoofing, sensor-root-of-trust, threat-models, anchor-vs-reach]
status: analyzed
title: "Cao, Wang, Xiao, Yang et al., Invisible for both Camera and LiDAR (IEEE S&P 2021): one 3D-printed, slightly misshapen traffic cone evaded camera and LiDAR at once, breaking the assumption that sensor fusion is safe because not every sensor can be attacked together; in an industry simulator the car hit it every time"
author: "Yulong Cao, Ningfei Wang, Chaowei Xiao, Dawei Yang (equal-contribution first authors), Jin Fang, Ruigang Yang, Qi Alfred Chen, Mingyan Liu, Bo Li (University of Michigan, UC Irvine, NVIDIA Research, Arizona State, Baidu Research, Inceptio, UIUC)"
url: https://arxiv.org/pdf/2106.09249
source_type: paper
date_published: 2021-05
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (IEEE Symposium on Security and Privacy 2021, pp. 176-194, DOI 10.1109/SP40001.2021.00076, venue confirmed through Crossref). Read in full from the arXiv preprint (17 June 2021), 19 pages**, extracted locally with pdfminer (18,622 words; sha256 of the PDF begins `b0709f2df0431046`). ⚠ The version read is the arXiv copy, not IEEE's. **Every quotation below was machine-checked against the extracted text.** ⚠ **What was physical and what was not:** the LiDAR-only test used a full-size 3D-printed object and a real car-mounted LiDAR; the camera-plus-LiDAR test was a 1:6.67 miniature with an iPhone 8 Plus and a VLP-16; **the 100% crash figure is from a simulator (LGSVL running Baidu Apollo 5.0)**. ⚠ **White-box attacker**, against the open-source Apollo and Autoware fusion stacks, which use rule-based fusion; the authors did not test DNN-based fusion."
relevance: "The answer to the fusion half of the Steward's question. The field's standing defense, 'fuse several sensors so one attacked sensor is outvoted', rests on an assumption these authors name and then break with a single physical object."
parents: [shen-sok-semantic-ai-security-ad-2022, hau-shadow-catcher-esorics-2021]
children: []
cite_authors: "Cao, Y., Wang, N., Xiao, C., Yang, D., Fang, J., Yang, R., Chen, Q. A., Liu, M., & Li, B."
cite_year: 2021
cite_title: "Invisible for both camera and LiDAR: Security of multi-sensor fusion based perception in autonomous driving under physical-world attacks"
cite_container: "2021 IEEE Symposium on Security and Privacy (SP)"
cite_publisher: "IEEE"
cite_pages: "176-194"
cite_doi: "10.1109/SP40001.2021.00076"
cite_identifier: "arXiv:2106.09249"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Invisible for both Camera and LiDAR

## Summary

**Self-driving stacks combine camera and LiDAR ("multi-sensor fusion") partly as a security measure**: if one sensor is fooled, the other should catch it. **This paper attacks both at once with a single physical object**, a traffic cone (or bench, or toy car) whose shape is subtly deformed so that neither the camera network nor the LiDAR network detects it. **Changing an object's shape changes both what the LiDAR measures and what the camera sees**, which is why one object can fool both.

## Key claims (with quotes)

**1. 🚨 The assumption, stated by the authors.**

> However, production AD systems today predominantly adopt a Multi-Sensor Fusion (MSF) based design, which in principle can be more robust against these attacks under the assumption that not all fusion sources are (or can be) attacked at the same time.

*"This basic security design assumption is believed to hold in general [27], [28], and MSF is thus widely recognized as a general defense strategy against existing attacks on AD perception [10], [27]–[29]."*

**2. The mechanism, in one sentence.** *"Our key insight is that different shapes of a 3D object can lead to not only point position changes in LiDAR point clouds but also pixel value changes in camera images."* The deformation is small: *"our attack only needs to move each vertex by 3.4 cm on average"*.

**3. Results, by setting.**
- **Digital, on real driving scenes:** at least 91% success across object types and fusion combinations; 100% for the cone.
- **Physical, LiDAR only, full size:** *"we find that our 3D-printed adversarial object can successfully evade LiDAR detection in 99.1% (107) of the total 108 collected frames"*.
- **Physical, camera and LiDAR, miniature:** *"our adversarial object has a 85-90% success rate to evade both LiDAR and camera detection at 20 randomly-sampled positions"*.
- **Simulator, end to end:** *"it can cause a 100% vehicle collision rate for an industry-grade AD system"*. *"In contrast, the collision rate with a normal traffic cone is 0%."*

**4. Defenses tried.** *"Overall, the most effective defense found in these experiments can only decrease the attack success rate to 66%, which is not quite enough to render this attack vector practically unexploitable."* On adding radar: *"Note that this cannot fundamentally defeat our attack since RADAR point clouds may also be affected by shape manipulations"*.

**5. The authors' limits.** *"However, we did not perform an end-to-end attack evaluation on a real AV in the physical world due to the cost and safety considerations."* And the threat model: *"we mainly focus on a white-box attack setting, i.e., assuming that the attacker has a full knowledge of the MSF algorithm used in the victim AD system"*.

## Relevance to indelible

⭐⭐⭐ **For the Steward's question (PC-44), this changes the shape of the answer.** **"Add LiDAR to the cameras" is defended as a security measure on the assumption that both cannot be fooled together. This paper fools both together with one object.** Read with [[nassi-phantom-of-the-adas-2020]] (the car followed its camera when the radar disagreed) and [[hau-shadow-catcher-esorics-2021]] (fusion assumes a majority of honest sensors): **more sensor types raise the attacker's cost, and none of these papers finds that they remove the attack.**

⭐⭐ **The attack never touches a sensor.** It changes the physical world the sensors measure. **Every sensor here reported faithfully what was in front of it**; the failure is in what the perception networks concluded from honest measurements. ⚠ **That is a boundary worth stating plainly for any audience: a perfectly faithful record of what a sensor saw would have recorded a slightly misshapen cone, correctly.** Authenticating a measurement and interpreting it correctly are separate problems.

⛔ **What it is NOT evidence for.** Not a demonstration on a real moving vehicle; not a black-box attack; not a test of DNN-based fusion; not evidence about any production vehicle's perception, since Apollo and Autoware are open research-and-industry stacks.

**R-CON use (sources only).** *Shown:* one 3D-printed object evaded camera and LiDAR together (85-90% in a physical miniature; 99.1% LiDAR-only at full size); in an industry simulator, 100% collisions. *Said:* fusion's security rests on not all sources being attacked at once; the best defense tried cut success only to 66%. *Left open:* a real-vehicle end-to-end test, black-box attacks, and DNN fusion.

## Open questions

- Has any later work attacked DNN-based fusion, or a fused stack in black-box conditions? (PC-44)
- Does the same shape-manipulation idea extend to radar, as the authors suggest? (PC-44)
