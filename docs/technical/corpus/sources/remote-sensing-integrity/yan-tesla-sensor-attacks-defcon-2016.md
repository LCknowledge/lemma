---
node: yan-tesla-sensor-attacks-defcon-2016
cluster: remote-sensing-integrity
themes: [perception-spoofing, sensor-root-of-trust, threat-models]
status: analyzed
title: "Yan, Xu and Liu, Can You Trust Autonomous Vehicles (DEF CON 24, 2016): radar jamming made a car vanish from a Tesla Model S on Autopilot with no alarm and Autopilot left on, a $23 Arduino jammed its parking sensors, and a laser pointer can permanently damage a car camera"
author: "Chen Yan (Zhejiang University), Wenyuan Xu (Zhejiang University and University of South Carolina), Jianhao Liu (Qihoo 360)"
url: "https://media.defcon.org/DEF%20CON%2024/DEF%20CON%2024%20presentations/DEF%20CON%2024%20-%20Liu-Yan-Xu-Can-You-Trust-Autonomous-Vehicles-WP.pdf"
source_type: paper
date_published: 2016-08
date_captured: 2026-10-03
epistemic_status: "**Read in full**: the DEF CON 24 whitepaper, 13 pages, from DEF CON's own media archive, extracted locally with pdfminer (10,071 words; sha256 of the PDF begins `6e297c30f953d932`). **Every quotation below was machine-checked against the extracted text.** ⚠ **The PDF's font renders the \"ff\" ligature as a different glyph, so four quotations containing \"ff\" were checked with that glyph mapped back to \"ff\".** ⚠ **NOT PEER-REVIEWED, and visibly unfinished**: its section 3.1 reads in full *\"Autonomous vehicles, saved for later.\"*, and it carries a placeholder ACM ISBN and DOI from a template. **Do not cite the DOI it prints.** ⚠ **Tesla Model S, 2016; stationary or parking-speed tests; radar tests at a fixed short range** (the authors could not test distance or angle)."
relevance: "PC-44's earliest Tesla primary, and the one that answers 'did the other sensors help?' from the other side: it attacks the radar and ultrasonics directly, and records that the car raised no alarm. Its threat model also names the cost and expertise each sensor attack needs, which is the substance of the camera-versus-radar-versus-LiDAR comparison."
parents: [cao-adv-lidar-ccs-2019, nassi-phantom-of-the-adas-2020]
children: [petit-remote-attacks-camera-lidar-2015]
cite_authors: "Yan, C., Xu, W., & Liu, J."
cite_year: 2016
cite_title: "Can you trust autonomous vehicles: Contactless attacks against sensors of self-driving vehicle"
cite_container: "DEF CON 24"
cite_publisher: "DEF CON"
cite_type: conference
cite_status: agent-verified
cite_provenance: external
---

# Can You Trust Autonomous Vehicles: Contactless Attacks against Sensors of Self-driving Vehicle

## Summary

**Jamming and spoofing attacks on three sensor types of a 2016 Tesla Model S**, all without touching the car: ultrasonic parking sensors (with sound), millimeter-wave radar (with radio), and the forward camera (with light). **The headline results:** radar jamming made a detected car disappear from the Autopilot display; ultrasonic jamming hid obstacles from four makes of car; a laser pointer blinded a camera for seconds and could damage it permanently. **No attack produced an alarm.**

## Key claims (with quotes)

**1. Why sensor attacks matter.** *"Since sensors are categorized as the lower layers of a control system and are normally trusted, falsified readings could lead to unexpected consequences of a system."*

**2. Radar.** Jamming at the Tesla radar's 76.65 GHz band: *"At first a car is detected by the Radar system and shown, when the RF output (jamming) is turned on, the car disappears at once."* Spoofing was much weaker: *"Nevertheless, by tuning ramp slope back and forth in a higher value range on the signal generator, we happened to observe periodic distance change displayed in the Tesla."* **And the equipment:** *"However, for MMW Radar, there is no off-the-shelf tools. General equipments like the ones we used cost more than the Tesla Model S."*

**3. Ultrasonics.** *"For ultrasonic sensors, an Arduino and transducer cost $23, and even cheaper if one makes his own."* *"Jammer-sensor distance for effective attack have been measured to be as long as 10 meters for Tesla."* One finding cut the other way: in self-parking, *"Tesla seems to have switched to another algorithm for handling sensor readings at automatic parking, and it would stop at once as soon as we launched jamming."*

**4. Camera.** Blinding only; the authors did not attempt spoofing. *"Automotive cameras do not provide enough noise reduction or protection, and thus can be blinded or permanently damaged by strong light, which will further lead to failure of camera-based functionalities."* Future work: *"For cameras we hope to research more on the feasibility of spoofing attacks."*

**5. 🚨 No alarm, anywhere.** *"For all of our attacks described in this paper, no alarm of \"malicious attack\" or \"system failure\" from the system is given."* And specifically: *"Under radar attack the detected object disappears, but no alarm of radar system error or of any kind is given, and the Autopilot mode is not forced off."*

**6. The cost structure of sensor attacks, in the authors' threat model.** *"Comparing with cyber attacks, sensor attacks have the disadvantages of close attack range, extra hardware requirement, long exploitation cycle, and high knowledge threshold."* Their stated outcome: an attacker *"may have a chance in disturbing safety-critical sensors, but the attack is likely impractical when the vehicle is fast moving."*

**7. On Tesla and LiDAR, in 2016.** *"Cost-performance trade-off is perhaps the reason that car manufacturers (e.g., Tesla) abandon LiDAR [8]"*. ⚠ That is the authors' speculation, citing a news report.

**8. Limits they state.** *"for most of the attacks we were only able to observe the results from the vehicle display rather than from sensors themselves"*. *"Many sensor applications have been implemented with noise rejection, but are not designed with the security concern of malicious jamming, as well as spoofing."*

## Relevance to indelible

⭐⭐ **For the Steward's question (PC-44), this is the other half of Phantom.** [[nassi-phantom-of-the-adas-2020]] showed a Tesla trusting its camera when the radar disagreed. **This shows the radar itself could be made to drop a car, with no alarm and Autopilot still engaged.** **Each sensor type has its own attack; none of them, in 2016, told the car it was being attacked.** ⚠ Different years, different hardware: the two papers are complementary, not a single experiment.

⭐ **The cost ladder is the useful comparison, and it comes from the attackers.** **Ultrasonics: about $23. Camera: a laser pointer, for blinding. Radar: equipment costing more than the car, and spoofing barely achieved.** **LiDAR spoofing needs timed laser hardware** ([[cao-adv-lidar-ccs-2019]]). **Camera *spoofing*, which this paper did not attempt, later took a few-hundred-dollar projector** ([[nassi-phantom-of-the-adas-2020]]). **On this evidence, the cheapest convincing fake is aimed at the camera**, which is the sense in which a camera-only design is more exposed. ⚠ **That is a synthesis across sources, ours, and it is stated as a reading of the evidence, not as a measurement.**

⭐ **"Normally trusted" is the sensor-layer assumption the whole walk keeps finding**, stated in 2016.

⛔ **What it is NOT evidence for.** Not peer-reviewed, visibly unfinished, one car, mostly stationary. Not evidence about any Tesla after 2016.

**R-CON use (sources only).** *Shown:* radar jamming erased a detected car from a Tesla's Autopilot with no alarm; a $23 device jammed parking sensors on four makes; laser light blinded and damaged a car camera. *Said:* sensors are normally trusted; sensor attacks need proximity, hardware and expertise. *Left open:* camera spoofing (later done by others), and attacks on a moving car.

## Open questions

- Has any production vehicle since added an alarm for sensor jamming or spoofing? (PC-44)

## Child links to follow

- [[petit-remote-attacks-camera-lidar-2015]], the camera and LiDAR attack paper this one calls complementary (reference 19), tracked under PC-43.
