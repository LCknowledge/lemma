---
node: shin-illusion-dazzle-lidar-ches-2017
cluster: remote-sensing-integrity
themes: [perception-spoofing, sensor-root-of-trust, threat-models]
status: analyzed
title: "Shin et al., CHES 2017: against a Velodyne VLP-16, relayed laser pulses placed fake points closer to the LiDAR than the attacker stood, which Petit 2015 had listed as a limitation, and strong same-wavelength light blinded a sector outright; the authors judged every mitigation they listed either infeasible or not definitive"
author: "Hocheol Shin, Dohyun Kim, Yujin Kwon, Yongdae Kim (Korea Advanced Institute of Science and Technology)"
url: https://eprint.iacr.org/2017/613
source_type: paper
date_published: 2017-09-25
date_captured: 2026-10-04
epistemic_status: "**Peer-reviewed (Cryptographic Hardware and Embedded Systems, CHES 2017, LNCS 10529, pp. 445-467; DOI 10.1007/978-3-319-66787-4_22). Read in full from a Steward-supplied PDF, 21 pages**: the authors' LaTeX version (PDF created 25 June 2017), which matches IACR ePrint 2017/613 by title and authors. ⚠ **Not the Springer proceedings PDF**; page numbers here are the paper's own section numbers. Extracted locally with pypdf (9,632 words; sha256 of the PDF begins `6bbdb8f4cc3b315c`). **Every quotation below was machine-checked against the extracted text** (whitespace- and ligature-tolerant matching). ⚠ **One LiDAR (VLP-16), indoor and some outdoor runs, VeloView output only**: no object detector and no vehicle stack was tested, so every effect is at the point-cloud level. The appendices (videos, packet captures, circuit) are on a Google Sites page that R1 did not open. `date_published` is the CHES conference opening day, from the IACR CHES 2017 index, not from the paper."
relevance: "PC-43. The link between Petit 2015 and every later LiDAR attack: it is the source later papers cite for the relay-and-delay technique and the closer-than-the-attacker result, and it names the defenses (randomized pulse timing, randomized waveforms) that Sato 2024 later measured in shipping LiDARs. It also states why PyCRA does not transfer to LiDAR."
parents: [petit-remote-attacks-camera-lidar-blackhat-2015, quadruped-robot-security-survey-2026]
children: [jin-pla-lidar-physical-laser-attacks-sp-2023, shoukry-pycra-active-sensors-ccs-2015, sato-lidar-spoofing-new-gen-ndss-2024, cao-adv-lidar-ccs-2019]
cite_authors: "Shin, H., Kim, D., Kwon, Y., & Kim, Y."
cite_year: 2017
cite_title: "Illusion and dazzle: Adversarial optical channel exploits against lidars for automotive applications"
cite_container: "Cryptographic Hardware and Embedded Systems – CHES 2017 (Lecture Notes in Computer Science, Vol. 10529)"
cite_publisher: "Springer"
cite_pages: "445-467"
cite_doi: "10.1007/978-3-319-66787-4_22"
cite_identifier: "IACR ePrint 2017/613"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Illusion and Dazzle: Adversarial Optical Channel Exploits against Lidars for Automotive Applications

## Summary

**Two attacks on a spinning LiDAR using light alone, both shown on a Velodyne VLP-16.** The first relays the LiDAR's own pulses back with a chosen delay to create points that are not there (the *illusion*). The second floods the receiver with light at the LiDAR's wavelength until it can no longer see a sector (the *dazzle*). **The paper's stated advance on [[petit-remote-attacks-camera-lidar-blackhat-2015]] is placing fake points closer than the attacker**, which Petit's group could not do: *"they were only able to induce fake dots, further than the location of spoofer (this has even been specified as a limitation of their work)."*

**Method level, per the Steward's ruling of 4 October.** The paper publishes its procedure on purpose (*"such that the described process and parametric setup would be sufficient for other researchers to reproduce this work"*). This node records what the attack depends on and what it costs, because that is what bounds the threat; it does not reproduce the timing arithmetic.

## Key claims (with quotes)

**1. Fake points closer than the attacker.** *"We demonstrated that it is possible to induce fake dots closer than the spoofer location."* The trick is that the attacker's receiver sees the LiDAR's beam one or more pulse periods before the LiDAR's receiver faces the attacker, so a delay that looks positive to the hardware is negative relative to the true echo. Measured: *"The lidar-to-spoofer distance and the delay were 12m and 1.959µs, respectively."* The paper also states the condition it rests on: *"the ping waveform remains unchanged or at least changes predictably. We confirmed that most of the real-world lidar products for autonomous applications would meet this condition. We could not find any product with a random ping waveform as part of the specification."*

**2. How much one attacker can inject, on this sensor.** At most ten points: *"no matter how large the cycle was, no more than ten fake dots were observable."* The authors attribute the cap to the receiver's acceptance angle, about 2 degrees, and argue it still matters: *"the size of an object spanning 2.0◦, 55m away from the lidar would be 1.9m wide, which is almost as wide as most vehicles."* They add that 55 m is the UK braking distance at 60 mph, so *"even autonomous vehicles have no room for checking the authenticity of the observed dots"*. ⚠ **That last step is the authors' inference**; no vehicle stack was tested. The relay *"works outdoor under sunlight"*.

**3. Blinding.** *"We discovered that the lidar became completely blind in a sector, in the field of view"* under an 800 mW, 905 nm laser module the authors price at about USD 350; a 30 mW module (about USD 40) produced scattered fake points instead. **Saturation can be detected but not prevented:** *"The victim systems can easily detect the attack"*, *"but cannot prevent the sensor from saturating."* (A footnote marker falls between the two in the source.) In that footnote they add: *"However, we could not find any function alerting the occurrence of saturation."*

**4. The receiving angle is wider than it needs to be.** The authors compute the minimum required angle for the VLP-16 as 0.0048 degrees and measure about 2.0: *"the receiving angle of VLP-16 (2.0◦) is considerably larger than the minimum required size (0.0048◦) for meeting the specifications."* A wider angle is what lets one attacker blind or spoof a wider sector.

**5. Curved reception glass sends light sideways.** Strong light hitting the VLP-16's curved cover obliquely produced fake points in a different direction from the attacker: *"we found that an oblique incidence of strong light onto the curved reception glass of VLP-16 can cause the appearance of fake dots in directions other than that of the"* *"attacking light source."* (A footnote and a page break fall inside the sentence in the source.) The cause is the authors' best guess (*"we are not 100% sure because we were only able to conduct a non-destructive analysis"*), and a spoofing version of the same effect was not shown: *"we did not experimentally confirm if spoofing attack using refraction/reflection on the curved glass is possible"*.

**6. Practicality, as the authors argue it.** Aiming is *"one of the main obstacles in deploying attacks in practice"*; they propose matching speed with a following vehicle or a roadside installation, and note that *"most vehicles are mass produced, and are identical in terms of their sensors"*, so parameters can be measured in advance. **None of the deployment scenarios was tested.**

**7. Defenses, and the authors' verdict on them.**
- Redundancy and fusion: *"not a definitive solution because attackers can blind multiple lidars simultaneously."*
- Randomized timing, which they rank first: *"the best cost/performance effective mitigation against the induction of multiple (closer) fake dots is to electrically perturb PRTs while keeping the rotating speed constant."*
- Randomized waveforms *"can fundamentally prevent spoofing from inducing fake dots closer than the spoofer"* but *"cannot prevent all spoofing attempts, because attackers can still induce fake dots further than the spoofer location."*
- Overall, the mitigations listed *"are either technically/economically infeasible"* *"or are not definitive solutions to the presented attacks."* (A page break falls between the two in the source.)

**8. Why PyCRA does not carry over to LiDAR.** On [[shoukry-pycra-active-sensors-ccs-2015]]: *"the PyCRA cannot be applied to lidars or radars because it assumes the channel between the transmitter and receiver to be fixed, whereas lidars and radars have continuously changing channels because targets can be located anywhere."* They also cite their own earlier work (Shin et al., WOOT 2016, *Sampling Race*) as showing PyCRA can be bypassed on analog-digital systems.

## Relevance to indelible

⭐⭐ **The sensor cannot tell its own echo from a copy.** *"Because real echoes and intentionally generated attack pulses are indistinguishable, spoofing by relaying will work as long as the transmitter and receiver are suitably aligned in the same direction."* That is the active-sensor form of the problem this corpus keeps meeting: **a signal with nothing in it binding it to its origin can be replayed by anyone who can receive it.** The authors' preferred fixes, randomized timing and randomized waveforms, are ways of putting something unpredictable into the pulse. **[[sato-lidar-spoofing-new-gen-ndss-2024]] later measured both in shipping LiDARs and found them built against interference, not against an adversary.**

⭐ **Blinding is the floor no signal design removes.** Authentication can stop forged echoes; it cannot stop a receiver being saturated. The paper is plain that detection is the most a victim can do, and that the fallback (pull over) can itself be dangerous on crowded roads.

⛔ **What it is NOT evidence for.** Not an attack on a detector, a vehicle, or any LiDAR other than the VLP-16; not a moving target; and not the curved-glass spoofing, which was not shown.

**R-CON use (sources only).** *Shown:* on a VLP-16, relayed pulses created up to ten fake points, including points closer than the attacker, outdoors under sunlight; a strong 905 nm source blinded a sector. *Said:* no product the authors found randomized its pulse waveform; randomized pulse timing is the most cost-effective mitigation; PyCRA does not apply to LiDAR. *Left open:* any effect on object detection or driving, any other LiDAR, moving targets.

## Open questions

- **The appendices** (videos, packet captures, circuit diagram) are at sites.google.com/view/ches17illusionanddazzle and were not opened.
- **The Springer proceedings text** was not compared with this version. Page numbers for any quotation must come from the proceedings before external use.
- **Whether the closer-than-spoofer result holds on LiDARs with randomized timing** is answered later, in part, by [[sato-lidar-spoofing-new-gen-ndss-2024]].

## Child links to follow

- Shin, H., Son, Y., Park, Y., Kwon, Y., & Kim, Y. (2016). *Sampling race: Bypassing timing-based analog active sensor spoofing detection on analog-digital systems.* USENIX WOOT 2016. **The direct critique of PyCRA; unread.**
- Park, Y., Son, Y., Shin, H., Kim, D., & Kim, Y. (2016). *This ain't your dose: Sensor spoofing attack on medical infusion pump.* USENIX WOOT 2016. The saturation precedent the paper names.
