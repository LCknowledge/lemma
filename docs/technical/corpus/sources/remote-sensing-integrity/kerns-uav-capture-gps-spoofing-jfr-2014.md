---
node: kerns-uav-capture-gps-spoofing-jfr-2014
cluster: remote-sensing-integrity
themes: [gnss, perception-spoofing, sensor-root-of-trust, threat-models]
status: analyzed
title: "Kerns, Shepard, Bhatti and Humphreys (Journal of Field Robotics, 2014): civil GPS signals are unencrypted and unauthenticated, so a spoofer can capture a drone's navigation; in a 2012 government exercise and a 2013 cabled test, a hovering rotorcraft was driven off its position and in the second test crashed, and nothing on board noticed"
author: "Andrew J. Kerns, Daniel P. Shepard, Jahshan A. Bhatti, Todd E. Humphreys (The University of Texas at Austin)"
url: http://radionavlab.ae.utexas.edu/images/stories/files/papers/unmannedCapture.pdf
source_type: paper
date_published: 2014
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (Journal of Field Robotics, 31(4), 617-636, 2014; DOI 10.1002/rob.21513, per the citation in [[noh-tractor-beam-drone-gps-spoofing-tops-2019]]). Read in full from the authors' manuscript hosted by their laboratory, 29 pages**, extracted locally with pdfminer (14,986 words; sha256 of the PDF begins `683da8ca6c78d0c5`). ⚠ **The copy read carries no journal pagination**; it is the authors' version, and wording may differ slightly from the published article. **Every quotation below was machine-checked against the extracted text.** ⚠ **Two field tests, one over the air (White Sands Missile Range, June 2012, video data only) and one with the spoofing signal injected by cable (near Austin, June 2013)**; covert post-capture control is shown in simulation only. One UAV model (Hornet Mini)."
relevance: "The PC-45 foundation: the first open demonstration that a GPS spoofer can capture and steer a drone's navigation, with the diagnosis stated as a property of the civil signal itself (no authentication). It also sets out which onboard checks would catch a careless spoofer, and notes the tested aircraft had none."
parents: [shen-drift-with-devil-gps-msf-usenix-2020]
children: [noh-tractor-beam-drone-gps-spoofing-tops-2019]
cite_authors: "Kerns, A. J., Shepard, D. P., Bhatti, J. A., & Humphreys, T. E."
cite_year: 2014
cite_title: "Unmanned aircraft capture and control via GPS spoofing"
cite_container: "Journal of Field Robotics"
cite_publisher: "Wiley"
cite_volume: "31(4)"
cite_pages: "617-636"
cite_doi: "10.1002/rob.21513"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Unmanned Aircraft Capture and Control via GPS Spoofing

## Summary

**GPS spoofing means broadcasting counterfeit satellite signals so a receiver computes the position the attacker chooses.** This paper analyzes when a spoofer can take over a drone's navigation ("capture"), what it can then make the drone do, and demonstrates it in the field. Its starting point is a property of the civil signal: *"civil GPS waveforms—and those of other civil GNSS—are unencrypted, unauthenticated, and openly specified in publicly-available documents"*, and at the time of writing *"Meanwhile, there are no off-the-shelf defenses against GNSS spoofing."*

## Key claims (with quotes)

**1. The field result.** *"A field test demonstrates capture and rudimentary control of a rotorcraft UAV, which results in unrecoverable navigation errors that cause the UAV to crash."* Two tests: in June 2012 at White Sands, *"simulated GPS signals were transmitted over the air from a distance of approximately 620 m."*, and a hovering UAV was driven downward until a safety pilot intervened; in June 2013, *"To avoid unauthorized radio transmission in the protected GPS band, the spoofing signals were directly injected via a lightweight coaxial cable into the UAV’s GPS antenna"*. The authors are explicit that *"the field demonstration reported herein does not validate all of the modeling and analysis in this paper"*.

**2. 🚨 Nothing noticed.** The 2013 attack was overt by the paper's own standard, yet: *"Nonetheless, the the attack went undetected because the UAV’s GPS receiver and navigation system were not designed with even rudimentary checks against spoofing."* (The doubled "the" is in the source.)

**3. Robust receivers are easier to capture.** Commercial receivers locked onto spoofed signals with large errors: *"Ironically, the commercial receivers’ robust tracking makes them more vulnerable to spoofing."*

**4. The cheapest defense the authors identify.** Compare GPS against the drone's other sensors: *"Clearly, innovations testing within the navigation state estimator offers a powerful near-term solution for spoofing detection because it forces the spoofer to perform precise (costly) tracking of the target UAV."* But other sensors only limit the damage: *"Thus, low-but-nonzero drift sensors weaken the control authority possible with a GPS spoofing attack, but do not prevent such an attack."*

**5. Scope.** *"overt methods for UAV capture and control are practical to implement today while covert methods are significantly more challenging for a potential attacker."* And: *"To the knowledge of the authors, all modern commercial civil GPS receivers, even those which provide high-integrity measurements, are vulnerable to civil GPS spoofing."* The conclusion's opening line: *"An attacker who controls critical sensor measurements made by an autonomous system has great authority over that system."*

## Relevance to indelible

⭐⭐ **For PC-45 and for any drone survey record, this is the plainest statement in the walk that a drone's own position is an unauthenticated input.** A drone that geotags its imagery does so with a position a nearby transmitter can choose. **That is our inference for survey and photogrammetry use; the paper is about navigation and control, not about the provenance of data a drone records.**

⭐ **The same pattern as [[petit-remote-attacks-camera-lidar-blackhat-2015]]**: the receiver cannot tell its legitimate signal source from an imitation, and cross-checking against independent sensors is the first mitigation offered.

⛔ **What it is NOT evidence for.** Not covert capture in the field (simulation only); not consumer drones of today; one aircraft model; the over-the-air test produced video only.

**R-CON use (sources only).** *Shown:* in 2012 and 2013 field tests, a GPS spoofer captured a rotorcraft drone's navigation and drove it off its hover point; in the cabled test it crashed, undetected by the aircraft. *Said:* civil GNSS signals are unencrypted and unauthenticated; in 2014 no off-the-shelf defenses existed. *Left open:* covert capture in the field; modern receivers with authentication (see Open questions).

## Open questions

- **Civil signal authentication has since been deployed in part** (for example, Galileo's Open Service Navigation Message Authentication). No node yet; owed under PC-45 so the 2014 statement is not presented as current.
- Published-version pagination and wording, against the manuscript read.
