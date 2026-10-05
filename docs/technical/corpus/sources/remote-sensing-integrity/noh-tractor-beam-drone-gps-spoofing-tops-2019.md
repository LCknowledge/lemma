---
node: noh-tractor-beam-drone-gps-spoofing-tops-2019
cluster: remote-sensing-integrity
themes: [gnss, threat-models, sensor-root-of-trust]
status: analyzed
title: "Noh et al., Tractor Beam (ACM TOPS 2019): a counter-drone study finding that four popular consumer drones' GPS fail-safes were designed for signal loss, not for spoofing, so a defender could redirect them; the authors warn the same capability threatens legitimate drones and argue for traffic-management infrastructure as the mitigation"
author: "Juhwan Noh, Yujin Kwon, Yunmok Son, Hocheol Shin, Dohyun Kim, Yongdae Kim (KAIST); Jaeyeong Choi (TmaxData)"
url: https://doi.org/10.1145/3309735
source_type: paper
date_published: 2019-04
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (ACM Transactions on Privacy and Security, 22(2), Article 12, April 2019). Read in full from the authors' copy hosted by KAIST (syssec.kaist.ac.kr/pub/2019/noh_tops2019.pdf), 26 pages**, extracted locally with pdfminer (15,119 words; sha256 of the PDF begins `068e6b7be6441024`). **Every quotation below was machine-checked against the extracted text.** ⚠ **Drones of 2015 to 2017** (DJI Phantom 3 Standard, Phantom 4, Parrot Bebop 2, 3DR Solo); one model (3DR Solo) was evaluated in software simulation, not in flight. Experiments were run with government approval. ⚠ **This node records findings and implications only, at the Steward's direction (3 October 2026); it deliberately omits method.** ⚠ The paper says Kerns et al. demonstrated their strategy by simulation; [[kerns-uav-capture-gps-spoofing-jfr-2014]] also reports two field tests."
relevance: "PC-45 from the defender's side: a counter-drone framing that nonetheless documents, for named consumer products, that GPS fail-safes treat signal loss as weather rather than attack. It also names the industry-level mitigation the authors prefer (drone traffic management) rather than on-aircraft fixes."
parents: [kerns-uav-capture-gps-spoofing-jfr-2014]
children: []
cite_authors: "Noh, J., Kwon, Y., Son, Y., Shin, H., Kim, D., Choi, J., & Kim, Y."
cite_year: 2019
cite_title: "Tractor beam: Safe-hijacking of consumer drones with adaptive GPS spoofing"
cite_container: "ACM Transactions on Privacy and Security"
cite_publisher: "Association for Computing Machinery"
cite_volume: "22(2)"
cite_pages: "Article 12"
cite_doi: "10.1145/3309735"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Tractor Beam: Safe-hijacking of Consumer Drones with Adaptive GPS Spoofing

## Summary

**A counter-drone paper.** Its question is how a defender at an airport or critical site could move an intruding drone away rather than drop it where it is. It studies how four consumer drones behave when their GPS is disrupted, classifies them by that behavior, and reports that each could be redirected. The premise is the civil signal: *"the C/A code signals used by civilians are neither encrypted nor authenticated."*

## Key claims (with quotes)

**1. Result.** *"Phantom 3, Phantom 4, Parrot Bebop 2, and 3DR Solo drones moved in any desired hijacking direction with angular error magnitudes of less than 20◦, 3◦, 10◦, and 9◦, respectively."* *"(Note that we obtained government approval for this wireless GPS spoofing and drone experiment in advance.)"* A later DJI model (Mavic Pro) behaved like the Phantom 4.

**2. 🚨 The design finding.** Fail-safes were built for losing GPS in an urban canyon, not for an adversary. Of one DJI model: *"Further, it automatically recovers from the fail-safe when it locks onto any GPS signal even a GPS spoofing signal."* In general: *"Therefore, in contrast to previous assertions, hard GPS spoofing can also be used for safe-hijacking attacks, because the failure recovery procedure, which is used to overcome the GPS shadow area, was designed without considering GPS spoofing."*

**3. Multi-constellation is not a defense by itself.** A drone using both GPS and GLONASS resisted until the second system was also disrupted, and the authors note such disruption equipment is cheaply available.

**4. The dual-use warning, in the authors' words.** *"However, safe-hijacking can be maliciously exploited to hijack legitimate consumer drones, and it can be a significant threat to many civilian applications utilizing drones, such as goods delivery, surveillance, and photography."*

**5. Why on-aircraft fixes are hard, and what they propose instead.** Antenna-array defenses need space: *"However, this is not possible as the space available on consumer drones is insufficient for installing multiple antennas, because their motor-to-motor distance is less than 1m in most cases."* Their recommendation: *"we suggest that an infrastructure that manages drone traffic is required to detect abnormal drone behavior and control them directly in an emergency to mitigate this threat."*

## Relevance to indelible

⭐⭐ **For PC-45, the industry lesson is that the leading consumer drones of the period treated loss of GPS as an environmental fault, and their recovery logic trusted whatever signal returned.** That is the same failure as [[sato-lidar-spoofing-new-gen-ndss-2024]] found in LiDAR: a robustness feature built for accidents, then measured against an adversary.

⭐ **For drone survey data,** the paper names photography and surveillance among the affected applications. A drone's recorded position, and so the georeference on its imagery, inherits this weakness. **The georeferencing point is our inference; the paper is about flight control.**

⛔ **What it is NOT evidence for.** Not current models; not drones using authenticated GNSS; one model simulated only.

**R-CON use (sources only).** *Shown:* four 2015 to 2017 consumer drones could be redirected via GPS spoofing, because their fail-safes were designed for signal loss rather than attack. *Said:* the capability threatens legitimate delivery, surveillance and photography drones; on-aircraft antenna defenses do not fit small drones; drone traffic management is the proposed mitigation. *Left open:* whether current models changed their recovery behavior.

## Open questions

- Have DJI or others changed GPS fail-safe recovery since 2019? A vendor-claims question for PC-49.
