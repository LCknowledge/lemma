---
node: nassi-phantom-of-the-adas-2020
cluster: remote-sensing-integrity
themes: [perception-spoofing, sensor-root-of-trust, threat-models, anchor-vs-reach]
status: analyzed
title: "Nassi et al., Phantom of the ADAS (ACM CCS 2020): a stop sign flashed for half a second inside a billboard ad made a Tesla Model X (HW 3) on autopilot stop in the middle of the road, and a projected pedestrian made a HW 2.5 brake, although the car carried radar; the authors say how a car resolves disagreement between its sensors is a policy no standard addresses"
author: "Ben Nassi, Yisroel Mirsky, Dudi Nassi, Raz Ben-Netanel, Yuval Elovici (Ben-Gurion University of the Negev; Mirsky also Georgia Tech); Oleg Drokin (independent researcher)"
url: https://dl.acm.org/doi/10.1145/3372297.3423359
source_type: paper
date_published: 2020-11-09
date_captured: 2026-10-03
epistemic_status: "**REPLACED 3 October 2026, the same day it was first written, when the full peer-reviewed text arrived** (the corpus rule: a node written from a partial source is replaced and says so). **PRIMARY: the ACM CCS 2020 paper, 16 pages, read in full** from a PDF the Steward downloaded from the ACM Digital Library (the publisher site blocks automated fetching), extracted locally with pdfminer (15,325 words; sha256 of the file begins `e9823fbde1d52c76`). **Every quotation below was machine-checked against the extracted text.** **SECONDARY: the January 2020 IACR ePrint preprint (2020/085, CC BY), also read in full**, which tested HW 2.5 only and carries draft artifacts. **Where the two versions differ, it is said below.** ⚠ **Peer-reviewed, but the vehicle results are demonstrations, not trials:** single runs on closed or campus roads, low speed, a TV screen standing in for a billboard, and a constant (not split-second) projection for the moving-pedestrian test, for safety. ⚠ **Hardware tested: Tesla Model X HW 2.5 and HW 3, firmware current in 2019 to 2020.** **It says nothing about later Tesla hardware or software.** ⚠ **Every statement about why Tesla behaves as it does is the authors' hypothesis, and they say so.**"
relevance: "The walk's primary source on attacking a production Tesla's perception, and the core of the Steward's camera-versus-LiDAR question. The car carried radar and ultrasonics, and the authors found it acted on the camera alone when the sensors disagreed; they argue the same challenge applies to cars with LiDAR, and that no standard tells a manufacturer how to resolve sensor disagreement."
parents: [sun-carlo-lidar-spoofing-usenix-2020]
children: [yan-tesla-sensor-attacks-defcon-2016, keen-lab-tesla-autopilot-2019, eykholt-robust-physical-attacks-cvpr-2018, shen-sok-semantic-ai-security-ad-2022, regulus-tesla-gps-spoofing-2019]
cite_authors: "Nassi, B., Mirsky, Y., Nassi, D., Ben-Netanel, R., Drokin, O., & Elovici, Y."
cite_year: 2020
cite_title: "Phantom of the ADAS: Securing advanced driver-assistance systems from split-second phantom attacks"
cite_container: "Proceedings of the 2020 ACM SIGSAC Conference on Computer and Communications Security"
cite_publisher: "Association for Computing Machinery"
cite_pages: "293-308"
cite_doi: "10.1145/3372297.3423359"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Phantom of the ADAS: Securing ADASs from Split-Second Phantom Attacks

## Summary

**A "phantom" is a flat image, projected or shown on a screen, of something a car should react to: a pedestrian, a car, a road sign.** A **split-second phantom** appears for only a fraction of a second, too briefly for a driver to notice. The authors attacked two commercial driver-assistance systems: **Mobileye 630**, an aftermarket camera-only unit, and the **Tesla Model X (HW 2.5 and HW 3)**. The abstract: the attack *"causes two commercial advanced driver-assistance systems (ADASs), Telsa Model X (HW 2.5 and HW 3) and Mobileye 630, to treat a depthless object that appears for a few milliseconds as a real obstacle/object."* **They then built a camera-only detector, GhostBusters.**

## Key claims (with quotes)

**1. What the Tesla did.**
- **HW 3, billboard.** A stop sign was embedded in *"nine consecutive frames (500 ms)"* of a McDonald's ad played on a 42-inch TV standing in for a roadside billboard. With autopilot engaged: *"The attack was successful, since Tesla's autopilot identified the phantom stop sign and immediately triggered the car to stop in the middle of the road."*
- **HW 2.5, projector.** A projected pedestrian on a closed road, cruise control at 18 MPH; the car braked to 14 MPH. ⚠ *"Furthermore, we projected a constant phantom instead of projecting it for a split second"*, for safety.
- **Duration matters, and the two systems differ.** Phantoms over 416 ms were detected 100% of the time by both; *"a phantom road sign that appears for 333 milliseconds is detected by Mobileye 100% of the time, but it is detected by Tesla just 35.3% of the time."*

**2. 🚨 The radar was there, and the camera won.**

> however we show that the most advanced semi-autonomous vehicle (the Tesla Model X) resolves the disagreement between the camera and the integrated depth sensors (radar and ultrasonic sensors) regarding a phantom by treating the phantom as real, despite the fact that it does not have any depth

**The authors' three reasons why a fused car still follows its camera:**
- *"Pedestrian detection via radar becomes unreliable from a range of 10-15 meters in real scenes due to reflections from other objects"*;
- *"Large areas of the vehicle are only covered by video cameras"*. Their sensor-coverage figure: *"Most of the areas around the car are covered only by video cameras."*;
- *"It is common practice in the automobile industry to program cars to ignore stationary objects identified by radar in order to focus on moving objects [56]."*

**And their hypothesis, labeled as one:** *"We can only hypothesize how Teslas are programmed, because Telsa's engineers did not provide any details."* They believe *"the Tesla is programmed to consider classifications that were made from just a single sensor if they have crossed a predefined level of confidence"*, which would also explain earlier radar and ultrasonic spoofing of a Tesla ([[yan-tesla-sensor-attacks-defcon-2016]]).

**3. A camera alone cannot check what it sees.** *"Since some commercial ADASs rely purely on imagery input obtained from video cameras (e.g., Mobileye 630) which does not have any depth, the authenticity of the detected objects cannot be verified at all"*.

**4. 🚨 The authors' conclusion about LiDAR, and about standards.**

> In our opinion, phantoms are the result of a policy regarding how the car should behave when there is a case of disagreement between sensors. This question is not addressed specifically by any of the recent standards, leaving car manufacturers the space to implement a policy based on their experience.

On cars with LiDAR, the authors call the question of whether the attack transfers irrelevant, *"because attackers can create the same sort of challenge for self-driving cars that rely on LiDAR and video cameras."* ⚠ **That is their argument, not a test:** *"We approached two self-driving car manufacturers (level 4) and asked them to allow us to evaluate the behavior of their cars in response to split-second second phantom attacks, however neither of them responded positively."*

**5. Why it is not "a bug".** *"We consider phantoms a scientific gap, because they exploit a perceptual weakness that cannot be effectively addressed without decreasing the level of safety."* Raising the time an object must persist before the car reacts would slow its reaction to a real obstacle.

**6. The authors' own disclaimer.** *"Our research is not aimed at casting doubt on the car industry's many years of experience, discounting the use of sensor fusion for cyber-physical systems, or taking any side in the ongoing debate regarding the use of LiDAR or radar for semi/fully autonomous cars [1]."*

**7. The manufacturers' responses, which differ between versions.**
- **Mobileye, CCS version (dated 28 June 2019):** *"There was no exploit here, no vulnerability, no flaw, and nothing of interest. The system saw an image of a street sign-good enough, accept it and move on."* ⚠ The January 2020 preprint quotes it in different words: *"There was no exploit, no vulnerability, no flaw, and nothing of interest: the road sign recognition system saw an image of a street sign, and this is good enough, so Mobileye 630 PRO should accept it and move on."* **Neither is a published Mobileye statement; both are the authors' renderings of an email. Quote the CCS version, and say it is the researchers' quotation.**
- **Tesla, CCS version:** *"This is an interesting concept. Rest assured that Tesla is doing ongoing research to ensure the operational safety of our vehicles..."*; asked later whether the cars are immune, *"At the time of writing, Tesla has not responded to our question."* ⚠ **The preprint instead says Tesla dismissed the findings** because some experiments enabled an experimental stop-sign feature. **The two accounts are not contradictory (they may describe different exchanges) but they are not the same, and the peer-reviewed one is cited.**

**8. The detector.** Four small networks judging light, context, surface and depth (from optical flow), combined: *"it obtains a TPR of 0.994 with an FPR of zero"*, and across seven sign detectors *"we were able to reduce the attack success rate from 99.7-81.2% without our module to 0.01% when using our module."* The authors' caveat: *"it is important to note that adversarial attacks are a cat and mouse game and our solution is not impervious to future adversarial attacks."*

## Relevance to indelible

⭐⭐⭐ **For the Steward's question (PC-44), the most useful finding is that the sensor mix did not decide the outcome; the car's policy for disagreement did.** **A HW 3 Tesla with radar and ultrasonics stopped for a half-second image**, because, on the authors' account, its radar is unreliable for pedestrians, most of the car is covered only by cameras, and the industry ignores stationary radar returns. **The authors argue a LiDAR car faces the same choice, and that no standard tells a manufacturer how to make it.** ⚠ That last step is their opinion; nobody let them test a LiDAR car.

⭐⭐ **"The authenticity of the detected objects cannot be verified at all" is a peer-reviewed sentence about camera-only systems.** **The authors' answer is a better detector**, which is the same detection-not-prevention pattern [[shen-sok-semantic-ai-security-ad-2022]] finds across the field, and their own caveat is that it is a cat-and-mouse game.

⭐ **The two versions of the manufacturer quotes are a small sourcing lesson in their own right**: the same email reads differently in a preprint and in the published paper. **Cite the published wording, attribute it to the researchers, and never present it as the company's statement.**

⛔ **What this is NOT evidence for.** Not evidence about Tesla hardware or software after 2020, nor about Tesla's later removal of radar, which this paper predates and does not discuss. Not a measurement of real-world attack likelihood: single demonstrations, low speed, controlled roads.

**R-CON use (sources only).** *Shown:* a half-second billboard image stopped a HW 3 Tesla on autopilot; a projected pedestrian braked a HW 2.5 despite radar; a 125 ms projection fooled Mobileye 630. *Said:* camera-only systems cannot verify what they see; how a car resolves sensor disagreement is a manufacturer policy no standard addresses; LiDAR cars face the same challenge (opinion). *Left open:* any test on a LiDAR car, or on current Tesla hardware.

## Open questions

- Has any independent work tested phantom attacks against a Tesla since the radar was removed, or against a LiDAR-equipped L4 vehicle? (PC-44)
- Did any standard since 2020 address sensor-disagreement policy? The authors hoped their work would *"result in guidelines/standards regarding such edge cases"*. (PC-44)

## Child links to follow

- [[yan-tesla-sensor-attacks-defcon-2016]], radar and ultrasonic spoofing of a Tesla (reference 65)
- [[keen-lab-tesla-autopilot-2019]], road stickers steering a Tesla into oncoming traffic (reference 31)
- [[regulus-tesla-gps-spoofing-2019]], GPS spoofing a Tesla Model 3 off the highway (reference 51) → PC-45
- [[eykholt-robust-physical-attacks-cvpr-2018]] (reference 17)
- NTSB HAR-20/01, the Mountain View crash report on stationary obstacles (reference 47), queued under PC-44
- *Forward references, tracked under PC-44 and PC-45.*
