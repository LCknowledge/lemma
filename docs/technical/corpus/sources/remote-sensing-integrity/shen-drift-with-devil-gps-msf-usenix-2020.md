---
node: shen-drift-with-devil-gps-msf-usenix-2020
cluster: remote-sensing-integrity
themes: [gnss, sensor-root-of-trust, threat-models]
status: analyzed
title: "Shen et al., Drift with Devil (USENIX Security 2020): multi-sensor fusion, widely believed to neutralize GPS spoofing in self-driving cars, usually does resist it, but in the sensor-noisy moments real driving produces, spoofed GPS can take over the fusion and push a production-grade localizer off the road in simulation"
author: "Junjie Shen, Jun Yeon Won, Zeyuan Chen, Qi Alfred Chen (University of California, Irvine)"
url: https://www.usenix.org/system/files/sec20-shen.pdf
source_type: paper
date_published: 2020-08-12
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (Proceedings of the 29th USENIX Security Symposium, 2020, pp. 931-948). Read in full from the open-access proceedings PDF, 19 pages**, extracted locally with pdfminer (17,119 words; sha256 of the PDF begins `d606d91ec89c8bd9`). **Every quotation below was machine-checked against the extracted text.** ⚠ **No real vehicle was attacked**: results come from recorded real-world sensor traces and simulation (Apollo, LGSVL). One production-grade fusion implementation (Baidu Apollo's). ⚠ The paper's claim that GPS spoofing has been shown against 'Tesla cars' cites a GPS World trade article, not a primary; tracked as PC-45 lead. ⚠ **Findings and implications only, per the Steward's direction of 3 October 2026.**"
relevance: "The PC-45 source on whether sensor fusion is a defense against GNSS spoofing. Its answer is the same shape as the camera and LiDAR findings in this walk: fusion helps on average and fails in specific conditions, and the conditions come from ordinary sensor noise."
parents: []
children: [kerns-uav-capture-gps-spoofing-jfr-2014]
cite_authors: "Shen, J., Won, J. Y., Chen, Z., & Chen, Q. A."
cite_year: 2020
cite_title: "Drift with devil: Security of multi-sensor fusion based localization in high-level autonomous driving under GPS spoofing"
cite_container: "Proceedings of the 29th USENIX Security Symposium"
cite_publisher: "USENIX Association"
cite_pages: "931-948"
cite_identifier: "ISBN 978-1-939133-17-5"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Drift with Devil: Security of Multi-Sensor Fusion based Localization in High-Level Autonomous Driving under GPS Spoofing

## Summary

**Self-driving cars locate themselves by fusing GPS with LiDAR map-matching and inertial sensors.** The common belief, stated by the authors: *"AV systems today predominantly use Multi-Sensor Fusion (MSF) algorithms that are generally believed to have the potential to practically defeat GPS spoofing."* The paper tests that belief against Baidu Apollo's production-grade fusion, noting that *"However, state-of-the-art MSF algorithms are mainly designed for improving accuracy and robustness, instead of security."*

## Key claims (with quotes)

**1. Fusion mostly works.** *"This shows that MSF can indeed generally enhance the security against GPS spoofing."*

**2. 🚨 But not always.** In some periods, spoofed GPS grew into the dominant input: *"This allows the spoofed GPS to become the dominating input source in the fusion process and eventually cause the MSF to reject other input sources, which thus fundamentally defeats the design principle of MSF."* The cause is ordinary: *"This suggests that sensor noises in the real world can generally degrade the security of MSF."*

**3. Effect size, on recorded traces and in simulation.** *"FusionRipper can achieve at least 97% and 91.3% success rates in all traces for off-road and wrong-way attacks respectively."* End to end: *"Our simulation results show that FusionRipper can successfully deviate the victim AV to hit the road barrier or traffic sign even with the complete end-to-end Baidu Apollo AD system operating."*

**4. Limits, stated by the authors.** *"Nevertheless, due to the cost and legal regulation for GPS spoofing, we did not conduct attack experiments on real-world AVs, which thus can be a valuable future work."* And on other companies: *"Thus, due to the lack of information, it is unclear whether other leading AV companies, e.g., Waymo and GM, are vulnerable to our attack."*

**5. Defenses.** Authenticated GNSS is the fundamental fix, with caveats: *"On the prevention side, cryptographic authentication based civilian GPS infrastructure can fundamentally prevent direct fabrications of GPS signals [101]."* *"However, it requires significant modifications to the existing satellite infrastructure and GPS receivers, and is still vulnerable to replay attacks [105]."* Short term, cross-check with independent sources: *"One promising direction is to leverage independent positioning sources to cross-check the localization results and thus serve as fail-safe features for AD localization."*, though *"Moreover, camera-based lane detection itself is vulnerable to physical-world attacks"* ([[sato-dirty-road-lane-detection-usenix-2021]]).

**6. Context figures the authors cite (secondary in this node).** *"a low-end spoofer is as cheap as $223"*; *"Recently, a year-long investigation identified 9,883 spoofing events that affected 1,311 civilian vessel systems in Russia since 2016"*. ⚠ Both are the authors' citations of other work; not to be used from this node.

## Relevance to indelible

⭐⭐ **The walk's three sensor families now tell one story.** Camera-only perception is fooled by printed patterns, and fusion with LiDAR blocks that ([[wang-adversarial-poster-bev-tip-2025]]); LiDAR is spoofed, and fusion did not save detection ([[cao-physical-removal-attack-lidar-usenix-2023]]); GPS is spoofed, and fusion usually resists, until noise gives the attacker an opening (this paper). **Fusion is a probabilistic defense whose strength depends on which input the system trusts least at that moment.** That synthesis is ours, drawn across the three papers.

⭐ **The authors' fundamental fix is authentication of the signal at its source**, with replay named as the residual risk. **That is the same architecture this corpus examines for content provenance: sign at origin, and expect replay to be the remaining attack.**

⛔ **What it is NOT evidence for.** No real vehicle attacked; one production stack; drones are not studied here.

**R-CON use (sources only).** *Shown:* on real sensor traces, Apollo's production-grade fusion usually resisted GPS spoofing but could be taken over in noisy periods, enough to drive a simulated car off the road. *Said:* fusion was designed for accuracy, not security; signal authentication is the fundamental fix but needs infrastructure changes and leaves replay. *Left open:* real vehicles; other companies' stacks.

## Open questions

- The "Tesla cars" claim rests on a GPS World article reporting a 2019 vendor demonstration (Regulus Cyber). Owed under PC-45 as a vendor claim, separately sourced.
