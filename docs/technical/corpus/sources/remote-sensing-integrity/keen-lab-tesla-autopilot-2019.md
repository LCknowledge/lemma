---
node: keen-lab-tesla-autopilot-2019
cluster: remote-sensing-integrity
themes: [perception-spoofing, sensor-root-of-trust, threat-models]
status: analyzed
title: "Tencent Keen Security Lab, Experimental Security Research of Tesla Autopilot (2019): three small stickers on the road steered a Tesla Model S on Autosteer into the oncoming lane, and an image on a screen switched on its camera-driven wipers; Tesla answered that neither was a real-world concern"
author: "Tencent Keen Security Lab"
url: https://keenlab.tencent.com/en/whitepapers/Experimental_Security_Research_of_Tesla_Autopilot.pdf
source_type: report
date_published: 2019-03-29
date_captured: 2026-10-03
epistemic_status: "**Two documents, both read in full.** **(1) The whitepaper**, 40 pages including a proof-of-concept appendix, extracted locally with pdfminer (7,151 words; sha256 of the PDF begins `0158176f0f72f725`). **(2) The lab's blog post announcing it**, 29 March 2019 (https://keenlab.tencent.com/en/2019/03/29/Tencent-Keen-Security-Lab-Experimental-Security-Research-of-Tesla-Autopilot/), which carries **Tesla's responses verbatim**, fetched as HTML and stripped to text (825 words; sha256 begins `5ad24a21382a8c3f`). **Every quotation below was machine-checked against the extracted text of its document.** ⚠ **Not peer-reviewed: an industry lab's technical report.** ⚠ **One vehicle: a Tesla Model S 75, Autopilot hardware 2.5, software 2018.6.1.** ⚠ **Tesla's responses are as the lab published them**, not a statement on Tesla's own site. **Cited live (Steward, 4 October 2026: a source whose cited URL is reachable and shows the substantiating text is kept).** Both documents were re-fetched on 4 October 2026 and are byte-identical to the 3 October captures (same sha256 prefixes); every quotation was found again in the live text. No third-party snapshot: the Wayback Machine is not a usable referent (Steward, 4 October 2026). **Corrected 4 October 2026 (FAB-016):** a shortened, recapitalized excerpt of Tesla's lane response in Relevance was set in quotation marks; it now quotes the words as published."
relevance: "PC-44's first pre-2021 camera-only primary on a production Tesla. It shows a cheap physical attack on vision-only lane recognition, the lab's own finding that the same lane recognition was robust against a different attack, and the manufacturer's position that a driver who can override makes the attack a non-issue."
parents: [nassi-phantom-of-the-adas-2020]
children: [keen-lab-tesla-black-hat-2018]
cite_authors: "Tencent Keen Security Lab"
cite_year: 2019
cite_date: "2019, March 29"
cite_title: "Experimental security research of Tesla Autopilot"
cite_container: "Tencent Keen Security Lab"
cite_publisher: "Tencent"
cite_type: report
cite_status: agent-verified
cite_provenance: external
cite_archived: "unavailable: the Wayback Machine is not a usable referent (Steward, 4 October 2026); both documents cited live, re-checked 4 October 2026"
---

# Experimental Security Research of Tesla Autopilot

## Summary

**Three findings on a Tesla Model S (Autopilot hardware 2.5, software 2018.6.1).**
1. **Lane recognition:** small stickers on the road made Autosteer follow a fake lane into the oncoming lane.
2. **Autowipers:** an adversarial image on a screen made the camera-based rain detector switch on the wipers.
3. **Steering:** after rooting the Autopilot computer through an earlier remote attack chain, the lab steered the car with a wireless gamepad.

**The first two need no access to the car**: *"the autowipers and road lane attack scenarios do NOT need to root the target Tesla vehicle first"*. Both targeted features that, in the lab's words, *"make decisions purely based on camera data"*.

## Key claims (with quotes)

**1. The fake-lane attack.** *"We proved that we can mislead the Tesla car into the reverse lane with minor changes on the road."* Stickers at an intersection read as a continuation of the car's lane, so mid-intersection it took the real opposite lane line as its own. On cost: *"This kind of attack is simple to deploy, and the materials are easy to obtain."* On why: *"we found in this attack experiment that the vehicle driving decision is only based on computer vision lane recognition results"*.

**2. The lab's boundary on its own result.** Trying to make lanes *disappear* failed with anything inconspicuous: *"After this process we conclude that the lane recognition function of the APE module has good robustness, and it is difficult for an attacker to deploy some unobtrusive markings in the physical world to disable the lane recognition function of a moving Tesla vehicle."* **The attack that worked added a lane; the one that failed removed one.**

**3. The authors' prescription, stated as behavior, not mechanism.** *"In the scene we build, if the vehicle knows that the fake lane is pointing to the reverse lane, it should ignore this fake lane and then it could avoid a traffic accident."*

**4. Wipers.** An image on a TV in front of the windshield, generated by optimizing against the car itself, *"has the same effect as sprinkling water to the windshield."* The lab notes the traditional optical rain sensor does not have this failure.

**5. The steering takeover, and its fix.** With root on the Autopilot computer, *"When the car is in the ACC (Adaptive Cruise Control) mode with a high speed, the steering system can be also controlled without limitations."* The root exploit *"works in the version 2018.6.1, and has been fixed in Tesla's 2018.24 firmware release."* In passing: *"The firmware of APE is a SquashFS image without any encryption."*

**6. The lab's conclusion.** *"This proves that with some physical environment decorations, we can interfere or to some extent control the vehicle without connecting to the vehicle physically or remotely."*

**7. 🚨 Tesla's responses, as the lab published them.**
- **Wipers:** *"This research was demonstrated by displaying an image on a TV that was placed directly in front of the windshield of a car. This is not a real-world situation that drivers would face, nor is it a safety or security issue."*
- **Lanes:** *"In this demonstration the researchers adjusted the physical environment (e.g. placing tape on the road or altering lane lines) around the vehicle to make the car behave differently when Autopilot is in use. This is not a real-world concern given that a driver can easily override Autopilot at any time by using the steering wheel or brakes and should be prepared to do so at all times."*
- **Steering:** the vulnerability was fixed in 2017 and 2018 updates, and *"In the many years that we have had cars on the road, we have never seen a single customer ever affected by any of the research in this report."*

## Relevance to indelible

⭐⭐ **Tesla's lane response locates the safety argument in the human, not the sensor.** Tesla says a driver *"can easily override Autopilot at any time by using the steering wheel or brakes and should be prepared to do so at all times."* **At Level 2 that is a coherent position. It is also a statement that the system's perception is not itself relied on to resist manipulated input.** Read beside Mobileye's "good enough, accept it and move on" in [[nassi-phantom-of-the-adas-2020]], **two manufacturers, a year apart, placed manipulated-but-plausible input outside what their systems are responsible for.** ⚠ Both are company emails relayed by researchers; neither is a published policy.

⭐ **For the Steward's question (PC-44):** both attacks hit functions the lab describes as pure computer vision with no second sensor in the decision, and the lab names that as the risk. **It is camera-only exposure on a car that was not camera-only overall**: the 2018 Model S also had radar, but lane-keeping did not use it. **The relevant variable again is whether anything checks the camera for that decision**, which matches the Phantom finding.

⚠ **The boundary is as important as the attack.** **The lab could not make lanes vanish unobtrusively and says lane recognition was robust.** An R-CON slide that shows only the success misrepresents the source.

⛔ **What it is NOT evidence for.** Not evidence about any Tesla after 2018 software, or about Tesla's later Autopilot or FSD stacks. A single vehicle, a single intersection, one research group.

**R-CON use (sources only).** *Shown:* inconspicuous stickers steered a 2018 Tesla on Autosteer into the oncoming lane; a screen image triggered camera-based wipers. *Said:* the lane decision rested on vision alone; Tesla called both not real-world concerns because the driver can override. *Left open:* whether later vision stacks resist fake-lane attacks.

## Open questions

- Has anyone repeated a fake-lane attack against a Tesla since the move to the FSD-era vision stack? (PC-44, post-2021 work)
- [[sato-dirty-road-lane-detection-usenix-2021]] attacks lane detection in OpenPilot; does it test anything production-grade? (PC-44)

## Child links to follow

- [[keen-lab-tesla-black-hat-2018]], the remote attack chain to the Autopilot computer that this report builds on (Black Hat USA 2018 whitepaper), queued under PC-44 as background only, since it is a network attack rather than a perception attack.
- *Forward reference, tracked under PC-44.*

```refs
- key: keen-lab-tesla-autopilot-blog-2019
  authors: Tencent Keen Security Lab
  title: "Tencent Keen Security Lab: Experimental security research of Tesla Autopilot"
  container: Keen Security Lab Blog
  year: 2019
  url: https://keenlab.tencent.com/en/2019/03/29/Tencent-Keen-Security-Lab-Experimental-Security-Research-of-Tesla-Autopilot/
  type: webpage
  status: agent-verified
```
