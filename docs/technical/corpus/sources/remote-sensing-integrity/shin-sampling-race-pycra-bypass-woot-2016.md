---
node: shin-sampling-race-pycra-bypass-woot-2016
cluster: remote-sensing-integrity
themes: [perception-spoofing, sensor-root-of-trust, threat-models]
status: analyzed
title: "Shin, Son, Park, Kwon and Kim, USENIX WOOT 2016 (Sampling Race): PyCRA, the only defense against active-sensor spoofing claimed to be robust and generalizable, reduces to a race between the attacker's reaction time and the victim's sampling interval; with two Arduinos and a crude comparator the attacker reacted in 2.8 µs (about 358 kHz), beating the 200 kHz PyCRA cited, so robust, general active-sensor authentication 'remains as an open problem'"
author: "Hocheol Shin, Yunmok Son, Youngseok Park, Yujin Kwon, Yongdae Kim (KAIST; Park also NAVER Labs)"
url: https://www.usenix.org/system/files/conference/woot16/woot16-paper-shin.pdf
source_type: paper
date_published: 2016-08-08
date_captured: 2026-10-04
epistemic_status: "**Peer-reviewed workshop paper** (10th USENIX Workshop on Offensive Technologies, WOOT 2016). **Read in full from the USENIX open-access PDF, 11 pages** (7,918 words, extracted with pypdf; sha256 of the PDF begins `1cfba71cce498dfe`). **Every quotation below was machine-checked against the extracted text** (ligature-tolerant). ⚠ **The experiment attacks the authors' own implementation of PyCRA on a medical IR drop counter**, not PyCRA's original magnetic-encoder setup or any ranging sensor; the theoretical argument is general, the demonstration is one device. `date_published` is the workshop's first day, not checked against the paper. ⚠ **Findings and limits only**: the attack is described at the level of its principle."
relevance: "PC-43, owed in the tracker since 3 October: the PyCRA bypass. It closes the question [[shoukry-pycra-active-sensors-ccs-2015]] opened and [[shin-illusion-dazzle-lidar-ches-2017]] continued: a physical challenge-response defense for active sensors is not a root of trust."
parents: [shoukry-pycra-active-sensors-ccs-2015]
children: []
cite_authors: "Shin, H., Son, Y., Park, Y., Kwon, Y., & Kim, Y."
cite_year: 2016
cite_title: "Sampling race: Bypassing timing-based analog active sensor spoofing detection on analog-digital systems"
cite_container: "10th USENIX Workshop on Offensive Technologies (WOOT 16)"
cite_publisher: "USENIX Association"
cite_url: "https://www.usenix.org/system/files/conference/woot16/woot16-paper-shin.pdf"
cite_type: conference
cite_status: agent-verified
cite_provenance: external
---

# Sampling Race: Bypassing Timing-based Analog Active Sensor Spoofing Detection on Analog-digital Systems

## Summary

**An active sensor is one that emits a signal and measures what comes back**: LiDAR, radar, sonar, an infrared drop counter. PyCRA ([[shoukry-pycra-active-sensors-ccs-2015]]) proposed detecting spoofers by switching the emitter off at random moments: a genuine echo vanishes, a spoofer's signal lingers for at least its reaction time. This paper shows the scheme is only as strong as the victim's sampling rate, and that a cheap attacker can out-sample it.

## Key claims (with quotes)

**1. Why active sensors cannot use ordinary authentication.** *"They cannot adopt conventional challenge-response authentication procedures with the object of measurement, because they cannot determine the response signal in advance, and their emitted signal is transparently delivered to the attacker as well."* PyCRA's only shared secret is timing: *"the only private information shared between the emitter and the receiver is the timing"* of the emitter's level changes.

**2. The flaw: a sampling race.** *"Analytically, we show that PyCRA reduces to a race of sampling rate between the attacker and the victim, unless the victim's sampling rate is high enough to detect the fundamental physical delay of the attacker."* If the attacker notices the challenge and stops transmitting before the victim's next sample, every PyCRA detector, including its confusion phase and statistical detector, sees nothing.

**3. The asymmetry that decides the race.** *"Because sensors are generally produced in large quantities, sensor manufacturers cannot adopt expensive microcontrollers or sensing structures irrelevant to the sensors' measuring capability. However, attackers can invest all their resources"* *"into the fabrication of one advanced attacking device."* *(Split at a page break.)*

**4. The demonstration.** Against the authors' PyCRA implementation on an unmodified commercial infusion-pump drop counter, with Arduino boards, an IR LED and phototransistor and a crude op-amp comparator: *"After all manipulations mentioned above, the total attacker delay was reduced to 2.8 µs."*, *"approximately equivalent to the sampling rate of 358 kHz"*, against the 200 kHz PyCRA's authors cited as high-end. PyCRA's own experiment sampled at 30 kHz (note 1).

**5. PyCRA does not reach ranging sensors anyway.** Because the timing depends on the channel, *"PyCRA is applicable only to active sensors with fixed channels, where such timings become predictable (e.g. magnetic encoders). However, this does not hold for active sensors for ranging: radars, lidars, and sonars."* (note 2).

**6. No robust, general defense.** Shielding works only where the measured object is fixed; redundancy and fusion *"cannot guarantee its robustness, because an attacker might still compromise the sensing system by simultaneously conducting sensor spoofing attacks against multiple sensors."* Conclusion: *"Existence of our attack shows that design of robust and generalizable defense mechanism for active sensors remains as an open problem."*

## Relevance to indelible

⭐⭐ **The sensor cannot authenticate the world.** Key claim 1 is the structural reason the perception walk keeps finding spoofable sensors: an active sensor has no secret its target shares, so it cannot tell a true echo from a forged one by cryptography. PyCRA tried physics instead, and physics turned into an arms race the cheaper party (the sensor) loses (Key claim 3). **What can be bound to a device is its record of what it measured, not the truth of what reached it** (our reading).

⭐ **Closes a PC-43 loop.** With [[shin-illusion-dazzle-lidar-ches-2017]] (PyCRA does not transfer to LiDAR) this settles the corpus's PyCRA question: not a deployable root of trust for ranging sensors.

⛔ **What it is NOT evidence for.** Not an attack on PyCRA's original hardware or any LiDAR; one IR drop counter. Not evidence that fusion is useless, only that it is not a guarantee.

**R-CON use (sources only).** *Shown:* a timing-based physical challenge-response defense for active sensors bypassed with low-cost parts (2.8 µs reaction). *Argued:* robust, general authentication of active sensors is an open problem; PyCRA cannot apply to radar, LiDAR or sonar.

## Open questions

- **Later physical challenge-response schemes** (pulse coding and randomization in LiDAR, per [[jin-pla-lidar-physical-laser-attacks-sp-2023]] and [[sato-lidar-spoofing-new-gen-ndss-2024]]): do they escape the sampling race? Not addressed here.

## Child links to follow

- Son et al., USENIX Security 2015, *Rocking drones with intentional sound noise on gyroscopic sensors* (side-channel spoofing), cited here.
