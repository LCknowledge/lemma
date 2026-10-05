---
node: quadruped-robot-security-survey-2026
cluster: embodied-agent-compromise
themes: [embodied-agents, threat-models, anchor-vs-reach, sensor-root-of-trust]
status: analyzed
title: "Sabouri, Cybersecurity of Teleoperated Quadruped Robots (arXiv 2602.23404, 2026): eight named open defense gaps and not one of them is authenticating the sensor reading, because the field answers spoofing with better detectors"
author: "Mohammad Sabouri, DIBRIS, University of Genoa"
url: https://arxiv.org/pdf/2602.23404
source_type: academic
date_published: 2026-03-02
date_captured: 2026-09-15
epistemic_status: "**Read from the arXiv PDF, fetched and extracted locally with `pdftotext -enc UTF-8`, 2,613 lines.** **Quotations and term counts below were taken from the extracted text.** ⚠ **AUTHORITY CAVEAT, stated because it matters: this is a SINGLE-AUTHOR arXiv PREPRINT and the contact address given is a student address at the University of Genoa. It is not peer reviewed and no journal version was located.** **It is treated here as a well-organised secondary synthesis of primary CVEs and papers, which is what a survey is, and NOT as an authority in its own right.** ⚠ **The tables survive extraction unevenly; the gap list and scoring rubric were read as text, not cell by cell.**"
relevance: "Proposal D's first thread asked about unsigned sensor input as a general class. This survey is the systematic answer from inside the robotics security field, and the answer is that the field does not frame it as an authentication problem at all. That is our own thesis, in an adjacent domain, arrived at from the other side."
parents: []
children: []
cite_authors: "Sabouri, M."
cite_year: 2026
cite_title: "Cybersecurity of teleoperated quadruped robots: A systematic survey of vulnerabilities, threats, and open defense gaps"
cite_container: "arXiv"
cite_identifier: "arXiv:2602.23404"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Cybersecurity of Teleoperated Quadruped Robots

## Summary

**A six-layer attack taxonomy mapped onto STRIDE, a platform-by-platform security scoring exercise, and eight named open research gaps.**

🚨🚨 **Not one of the eight gaps is "authenticate the sensor reading."** **Layer 1 is sensor spoofing, and the proposed answer to it is Gap 4, "Perception Attack Detection Adapted for Legged Platform Dynamics."**

---

## 1. The finding: this field answers spoofing with detection

**The eight gaps, verbatim from the summary table:** *Gap 1: Gait-Phase-Aware IDS · Gap 2: FDIA Detection · Gap 3: Recovery Control · Gap 4: Perception Defense · Gap 5: Operator Monitoring · Gap 6: Locomotion-Aware Comm · Gap 7: Cross-Layer Correlation · Gap 8: Fleet-Level Security.*

**Gap 4's proposed research direction, verbatim:** *"Motion-Compensated Perception Attack Detection (addresses Gap 4): Adapt LiDAR spoofing detection (CARLO, Shadow-Catcher) and VO integrity monitoring for quadruped-specific operating conditions."*

**And the author's own framing of the difficulty, verbatim:**

> The detection challenge is therefore not merely computational (adapting algorithms to new data) but signal-theoretic: distinguishing adversarial perception manipulation from the rich, structured noise inherent in legged locomotion.

⭐⭐⭐ **That sentence is our Constitution's argument, written by someone who is not us and is not trying to make it.** **The problem is framed as telling a manipulated signal apart from a noisy genuine one, and that is a discrimination problem whose difficulty grows with the quality of the manipulation.** **Detection is structurally losing ground here for exactly the reason it is losing ground in media: every advance in the detector is a specification for the next spoof.**

⚠ **Measured, not asserted: the word "unsigned" appears ZERO times in 2,613 lines of a security survey of these platforms.**

---

## 2. Where the field DOES apply authentication, and it is never the sensor

**Authentication appears 55 times and it attaches to channels, operators and interfaces**: SROS2 and the DDS Security specification's five plugins, TLS 1.2+ with mutual X.509, the unauthenticated `rosmaster` node, an unauthenticated control channel, and *"exposed and unauthenticated physical interfaces, including three RJ-45 ports and a USB-C port"* (CVE-2025-41109).

**And the survey states the structural problem in its own introduction, verbatim:**

> Each layer presents distinct attack surfaces where authentication enforced at one layer does not automatically extend to adjacent layers

⭐⭐ **That is the whole argument for authenticating the reading rather than the pipe, said by someone who then does not propose it.** **You can authenticate the operator, the channel and the firmware and still have a machine acting on bytes whose origin nothing vouches for.**

**Firmware signing with hash trees does appear as a defense.** ⭐ **So the field is comfortable signing code and uncomfortable signing perception.** ⚠ **Why, this survey does not say, and 1G is not inventing a reason.**

---

## 3. Two structural pieces worth keeping

**The adversary tiers.** *"(1) Opportunistic attackers, who operate remotely and exploit well-known CVEs, exposed services, and default credentials... (2) Sophisticated attackers, who have proximity-based access and can perform wireless injection, jamming, and sensor spoofing."* ⭐ **Proximity is the dividing line, and proximity is what the claimant has in our own vertical and what the operator has here.**

**The STRIDE mapping, and one row is ours.** *"Repudiation is captured under Layer 6 via logging and provenance manipulation."* ⚠ **Provenance appears exactly once in the whole survey, as something an attacker manipulates in logs.** ⛔ **It is not treated as a defense anywhere.**

---

## 4. What this is and is not evidence for

⭐⭐ **It is good evidence that an adjacent field with a serious spoofing problem has no authentication-of-perception research programme, and that its own framing contains the argument for one.**

⛔ **It is NOT evidence that our architecture solves it, and no artifact may suggest we address robots.** **The Constitution fixes `indelible.Imagery` to insurance permanently and exclusively.** ⭐ **This sits with `indelible.Systems` and is Lemma-wide.**

⛔ **And a real difference must travel with the observation: our anchor answers whether bytes existed and are unchanged, which is an after-the-fact question. A robot needs its perception trustworthy in the control loop, in real time, which is a harder problem and a different one.** ⚠ **The overlap is the question, not the answer.**

## Connections

- **[[unipwn-unitree-disclosure-2025]]**, the primary disclosure behind many of the CVEs this survey aggregates.
- **[[bt6-kinetic-prompt-injection-2026]]**, whose speakers found the robot's sensor data unsigned and forgeable **once an attacker has a shell on the device**. *(Corrected 3 October 2026, FAB-013: this line previously quoted the sentence without that condition and called it "the same finding from the demonstration side". It is adjacent, not the same: this survey concerns spoofing from outside; BT6 showed forgery inside a compromised device.)*
- **[[oyama-cis-puf-optee-tampering-2024]]**, which built a sensor-to-host MAC for precisely this gap.
- **[[fg-eai-terms-of-reference-2026]]**, the standards body that does not name security at all.
