---
node: shoukry-pycra-active-sensors-ccs-2015
cluster: remote-sensing-integrity
themes: [sensor-root-of-trust, perception-spoofing, threat-models]
status: analyzed
title: "Shoukry et al., CCS 2015 (PyCRA): an active sensor can authenticate its own echoes physically, by switching its emitter off at secret random moments and treating any signal that arrives during the silence as an attacker; shown on magnetic wheel-speed encoders and an RFID reader, not on LiDAR or radar, and argued by later work not to transfer to them"
author: "Yasser Shoukry, Paul Martin, Yair Yona, Suhas Diggavi, Mani Srivastava (University of California, Los Angeles)"
url: https://doi.org/10.1145/2810103.2813679
source_type: paper
date_published: 2015-10-12
date_captured: 2026-10-04
epistemic_status: "**Peer-reviewed (ACM CCS 2015, Denver, pp. 1004-1015; DOI 10.1145/2810103.2813679). Read in full from a Steward-supplied PDF, 12 pages**, which carries the ACM copyright block, the DOI and the proceedings page numbers, so it is the published text. Extracted locally with pypdf (11,968 words; sha256 of the PDF begins `3a213bf838e068f9`). **Every quotation below was machine-checked against the extracted text** (whitespace- and ligature-tolerant matching). ⚠ **A defense paper by its designers.** Tested on a hand-built magnetic encoder against an attacker coil on a bench, and on a 125 kHz RFID reader; **no LiDAR, radar or camera was tested**, although the paper says the method should extend to them. `date_published` is the conference's first day, as printed on the paper."
relevance: "PC-43, as the defense side of the walk, and the cleanest statement in the corpus of authenticating a measurement at the physical layer rather than after digitization. Paired with Shin 2017, which says PyCRA does not apply to LiDAR, it marks where physical challenge-response helps and where it stops."
parents: [shin-illusion-dazzle-lidar-ches-2017]
children: []
cite_authors: "Shoukry, Y., Martin, P., Yona, Y., Diggavi, S., & Srivastava, M."
cite_year: 2015
cite_title: "PyCRA: Physical challenge-response authentication for active sensors under spoofing attacks"
cite_container: "Proceedings of the 22nd ACM SIGSAC Conference on Computer and Communications Security (CCS '15)"
cite_publisher: "Association for Computing Machinery"
cite_pages: "1004-1015"
cite_doi: "10.1145/2810103.2813679"
cite_identifier: "ISBN 978-1-4503-3832-5"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# PyCRA: Physical Challenge-Response Authentication For Active Sensors Under Spoofing Attacks

## Summary

**An active sensor sends out energy and measures what comes back; LiDAR, radar, ultrasound and RFID readers all work this way.** PyCRA's idea is that the thing being measured is passive: it only reflects. **So if the sensor stops transmitting at a moment nobody else knows in advance, the echo must stop too, and anything still arriving is someone else's signal.** The paper builds this into a detector, adds a low-power "confusion" phase meant to make the switch-off hard to sense, and tests it on two kinds of sensor.

**The premise, in the authors' words:** *"If an adversary manipulates a physical/analog signal prior to digitization, no amount of digital security mechanisms after the fact can help."*

## Key claims (with quotes)

**1. Challenge-response, moved into physics.** *"Unlike traditional schemes, the proposed physical challenge operates in the analog domain and is designed so that an adversary cannot issue the correct response because of immutable physical constraints rather than computational or combinatorial challenges."* The detector in its simplest form: select a random time, switch the emitter off, and *"If y(tchallenge ) > 0, declare an attack"*.

**2. What the security rests on.** Two physical limits: an attacker's hardware cannot react instantly (*"no physical signal can arbitrarily jump from one state to another without suffering from delays imposed by physics"*), and noise means the attacker cannot detect the switch-off instantly either. The paper's theorem states that lowering the sensor's signal during the confusion phase by a factor β increases the attacker's expected detection delay by β². ⚠ **Only a proof sketch is given.**

**3. No shared secret is needed.** *"PyCRA relies only on private randomness compared to shared randomness in classical cryptographic authentication schemes."* Because the measured object never has to answer, nothing has to be distributed to it: *"This in turn eliminates the classical problem of random data distribution (e.g., key distribution)"*.

**4. What was shown, and on what.** On a magnetic encoder of the kind used for wheel speed, with a test bench built around a Mazda RX7 tone ring and an attacker coil: *"between τattack = 500 and 700 µs is all that is necessary for PyCRA to accurately distinguish attacked signals from normal signals"* at 10 kHz sampling, falling to 100 to 200 µs at 30 kHz. The authors claim commercial attack hardware would be much slower (*"will have τ≫ 200µs"*), from a survey they do not reproduce. On RFID, against an eavesdropping antenna: *"PyCRA successfully detected the existence of an"* *"attacker with 100% accuracy"* (page break in the source), limited to *"those experiments where the attacker was close enough to observe the RFID communication"*. In total, *"more than 90 experiments"*.

**5. Resilience, not only detection.** For the encoder, the attack signal can be characterized during the confusion phase and subtracted, with *"accurate attack characterization and mitigation even for τattack delays as low as 5 ms"*.

**6. The assumptions, which are where it breaks.** The attacker has no access to the sensor hardware or firmware (*"the attacker is not allowed direct access to the sensor hardware"*), and the measured entity is trusted: *"We assume that the physical entity to be measured by the sensor is trusted and incapable of being compromised."* The paper also says it does not cover an eavesdropper reading backscatter: *"PyCRA is not designed to protect against a passive eavesdropper that measures backscattered waves"*.

**7. The cost.** *"A PyCRA-secured sensor will occasionally cease measurement of the physical phenomena it is measuring."* The authors answer it by oversampling, and concede *"Higher sampling rate comes at the cost of increased power consumption"*.

**8. The claim of generality.** *"We believe that the methods demonstrated in this work can be applied to a broad array of active sensors beyond those studied directly in this work, including ultrasound, optical sensors, active radar, and more."* ⚠ **Not tested in the paper, and disputed for LiDAR and radar** (below).

## Relevance to indelible

⭐⭐ **This is authentication at the point of measurement, before there is any data to sign.** The corpus's other answers to "is this reading real" sign or attest data after it has been digitized. PyCRA's premise is that by then it is too late if the signal was forged in the air. **It is the strongest published statement in the corpus that a sensor can check its own input physically, and it needs no key held by anyone else.**

⚠ **And the limit is just as instructive.** [[shin-illusion-dazzle-lidar-ches-2017]]: *PyCRA "cannot be applied to lidars or radars because it assumes the channel between the transmitter and receiver to be fixed"*. A wheel-speed sensor always looks at the same gear; a LiDAR looks at a changing world, so an unexpected echo is not evidence of anything. The same authors (Shin et al., WOOT 2016) report bypassing PyCRA on analog-digital systems. **The general lesson is that a physical challenge works where the sensor knows what the right answer looks like, and that is a narrow class.** Randomized pulse timing in later LiDARs ([[sato-lidar-spoofing-new-gen-ndss-2024]]) is the nearest thing that does transfer, and it serves a different purpose.

⛔ **What it is NOT evidence for.** Not that any LiDAR, radar or camera can be protected this way; not a production deployment; not the two-way trust case, since the measured entity is assumed honest.

**R-CON use (sources only).** *Shown:* on a bench magnetic encoder and an RFID reader, randomly switching the emitter off detected injected signals and an eavesdropping antenna. *Said:* digital security cannot repair a signal forged before digitization; physical challenge-response needs no shared secret. *Left open:* whether it can work for sensors whose scene changes, such as LiDAR; the WOOT 2016 bypass.

## Open questions

- **Shin et al., WOOT 2016, *Sampling Race***, the published bypass, is unread. Until it is read, the corpus can say only that Shin 2017 reports it.
- Whether any shipping sensor implements physical challenge-response. Nothing in this paper says so.

## Child links to follow

- Shin, H., Son, Y., Park, Y., Kwon, Y., & Kim, Y. (2016). *Sampling race: Bypassing timing-based analog active sensor spoofing detection on analog-digital systems.* USENIX WOOT 2016.
- Shoukry, Y., Martin, P., Tabuada, P., & Srivastava, M. (2013). *Non-invasive spoofing attacks for anti-lock braking systems.* CHES 2013. The attack PyCRA's encoder study answers.
