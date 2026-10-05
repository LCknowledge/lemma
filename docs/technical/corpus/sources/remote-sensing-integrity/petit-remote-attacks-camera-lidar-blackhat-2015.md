---
node: petit-remote-attacks-camera-lidar-blackhat-2015
cluster: remote-sensing-integrity
themes: [perception-spoofing, sensor-root-of-trust, threat-models]
status: analyzed
title: "Petit et al., Black Hat Europe 2015: the first published LiDAR spoofing. With under 60 US dollars of parts, a lab bench made an automotive LiDAR report walls 40 to 70 m away that were not there, and a laser pointer blinded a Mobileye camera; the authors' diagnosis is that the LiDAR's pulses carry nothing identifying them as its own"
author: "Jonathan Petit (Security Innovation; University of Twente); Bas Stottelaar, Michael Feiri (University of Twente); Frank Kargl (University of Twente; University of Ulm)"
url: https://www.blackhat.com/docs/eu-15/materials/eu-15-Petit-Self-Driving-And-Connected-Cars-Fooling-Sensors-And-Tracking-Drivers-wp1.pdf
source_type: paper
date_published: 2015-11
date_captured: 2026-10-03
epistemic_status: "**Conference white paper, not peer-reviewed** (Black Hat Europe 2015; the session is titled 'Self-Driving and Connected Cars: Fooling Sensors and Tracking Drivers', the paper 'Remote Attacks on Automated Vehicles Sensors: Experiments on Camera and LiDAR'). **Read in full from the PDF on blackhat.com, 13 pages**, extracted locally with pdfminer (10,834 words; sha256 of the PDF begins `a9d4b67c9eb47f7e`). **Every quotation below was machine-checked against the extracted text**, with ligatures normalized. ⚠ **Laboratory only**, on two 2015-era sensors (an ibeo LUX 3 four-layer LiDAR and a Mobileye C2-270 driver-assistance camera), tested at the raw-data level, not in a vehicle. ⚠ **The paper gives no count of injected points**; see the discrepancy noted at [[sato-lidar-spoofing-new-gen-ndss-2024]]. ⚠ blackhat.com refused automated access earlier on 3 October and served this file later the same day; no third-party snapshot taken."
relevance: "The root of the LiDAR spoofing line (PC-43): every later attack in the walk cites it. It states the underlying weakness plainly, that a LiDAR cannot tell its own returning pulses from an attacker's, and proposes the first countermeasure (randomized pulse timing) that Sato et al. measured nine years later."
parents: [sun-carlo-lidar-spoofing-usenix-2020, cao-adv-lidar-ccs-2019]
children: [cao-physical-removal-attack-lidar-usenix-2023, sato-lidar-spoofing-new-gen-ndss-2024]
cite_authors: "Petit, J., Stottelaar, B., Feiri, M., & Kargl, F."
cite_year: 2015
cite_title: "Remote attacks on automated vehicles sensors: Experiments on camera and LiDAR"
cite_container: "Black Hat Europe 2015"
cite_publisher: "Black Hat"
cite_type: conference
cite_status: agent-verified
cite_provenance: external
---

# Remote Attacks on Automated Vehicles Sensors: Experiments on Camera and LiDAR

## Summary

**A LiDAR measures distance by timing how long its own laser pulse takes to bounce back.** This paper asks what happens if someone else sends a pulse back first, or later. *"This paper presents remote attacks on camera-based system and LiDAR using commodity hardware."* The constraint was deliberate: *"we only use commodity hardware (below 60 US$) and perform black-box attacks."* and *"we only consider remote attacks."* Against the LiDAR the authors relayed and spoofed pulses to create objects that were not there; against the camera they used lasers and LEDs to blind it.

## Key claims (with quotes)

**1. 🚨 The diagnosis.** From the relay experiment: *"This attack shows that pulses are not encoded for the LiDAR that emits them, and that pulses can be replayed and relayed to generate fake echoes."*

**2. Fake objects, classified and tracked.** Using the LiDAR's own pulse as a trigger and a delay to set the distance: *"These fake walls are detected at 40, 50 and 70 meters away from the LiDAR."* *"The ibeo LUX 3 classified the walls as ‘Unknown big’ (and sometimes even as ‘Car’)."* *"This attack proves that fake objects can be spoofed, classified and (tentatively) tracked by the LiDAR."*

**3. The camera.** *"For the MobilEye C2-270, a simple laser pointer was sufficient to blind the camera and prevent detection of vehicle ahead."* *"Results for the 650 nm laser show that the camera does not recover from the intense beam, therefore the blinding time is infinity."*

**4. Limits, stated by the authors.** *"the closest we could inject fake objects was at 20 meters from the LiDAR, while the original object was located at 1 meter."* (cable and circuit delay). *"All attacks presented here were performed in laboratory conditions."* *"Performing such attacks outdoor, on moving vehicles, is more challenging and might require additional hardware."* And on scope: *"the sensor was only tested on raw data level."*

**5. The first countermeasure proposed.** Randomize when pulses fire: *"By varying this period non-predictably, it will be harder for the attacker to synchronize on the original signal."* Also proposed: skipping pulses, probing multiple times, shorter listening windows, multiple wavelengths, and vehicle-to-vehicle cross-checks.

## Relevance to indelible

⭐⭐ **"Pulses are not encoded for the LiDAR that emits them" is the sensor-level version of the question this corpus keeps asking of records: can the receiver tell its own signal from an injected one?** In 2015 the answer for this LiDAR was no. **[[sato-lidar-spoofing-new-gen-ndss-2024]] measures what happened when manufacturers added timing randomization and pulse fingerprinting**: they help, they were built for interference rather than security, and the fingerprinting measured was not strong enough to stop injection. The camera half of the paper sits beside [[yan-tesla-sensor-attacks-defcon-2016]].

⛔ **What it is NOT evidence for.** Not a vehicle test, not a perception-stack test, not a modern LiDAR. Two sensors from 2015, on a bench.

**R-CON use (sources only).** *Shown:* in a lab, under 60 US dollars of parts made a 2015 automotive LiDAR report and classify fake walls 40 to 70 m away, and a laser pointer blinded a driver-assistance camera. *Said:* the LiDAR's pulses carried nothing identifying them as its own. *Left open:* outdoor, moving, full-system effects (the authors' own future work).

## Open questions

- Did the authors' planned outdoor and full-system follow-up appear? Not searched yet. (PC-43)

## Child links to follow

- Petit, J., & Shladover, S. E. (2015). Potential cyberattacks on automated vehicles. *IEEE Transactions on Intelligent Transportation Systems, 16*(2), 546-556. Unread.
