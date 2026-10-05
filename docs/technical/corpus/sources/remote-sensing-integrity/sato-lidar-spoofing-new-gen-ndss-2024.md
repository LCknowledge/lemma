---
node: sato-lidar-spoofing-new-gen-ndss-2024
cluster: remote-sensing-integrity
themes: [perception-spoofing, sensor-root-of-trust, threat-models]
status: analyzed
title: "Sato et al., NDSS 2024: across 9 LiDARs, newer models' timing randomization and pulse fingerprinting break the precise spoofing earlier attacks assumed, yet a new unsynchronized high-frequency attack still erased objects from most of them, made 5 real vehicles undetectable for over 10 seconds, and caused collisions in simulation; the features were built against interference, not attackers"
author: "Takami Sato, Qi Alfred Chen (University of California, Irvine); Yuki Hayakawa, Ryo Suzuki, Yohsuke Shiiki, Kentaro Yoshioka (Keio University)"
url: https://www.ndss-symposium.org/wp-content/uploads/2024-350-paper.pdf
source_type: paper
date_published: 2024-02-26
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (Network and Distributed System Security Symposium, NDSS 2024; DOI 10.14722/ndss.2024.23350). Read in full from the NDSS PDF, 18 pages including appendices**, extracted locally with pdfminer (17,461 words; sha256 of the PDF begins `00586c40ffbe67fe`). **Every quotation below was machine-checked against the extracted text.** ⚠ **Measurement study on purchasable LiDARs**: 3 first-generation and 6 newer models; it could not test 1550 nm LiDARs or private ones such as Waymo's. **Object detectors are open models; the collision results are simulated (Apollo 7.0 on LGSVL).** The 5-vehicle removal is real LiDAR data run through Apollo's detector; the paper does not say whether anything was moving. ⚠ **Attribution discrepancy found while checking:** the paper says the 2015 attack 'can inject ≥200 points', citing [[petit-remote-attacks-camera-lidar-blackhat-2015]]; **that white paper, read in full, gives no point count.** The figure may come from the 2015 talk; it is not used in this corpus."
relevance: "The PC-43 source on modern LiDARs, and the one that answers whether the countermeasure Petit proposed in 2015 was adopted and whether it works. It also corrects the earlier literature in both directions: some attacks are stronger than assumed, and some assumed capabilities only ever held for one sensor."
parents: [petit-remote-attacks-camera-lidar-blackhat-2015, cao-physical-removal-attack-lidar-usenix-2023, cao-adv-lidar-ccs-2019, sun-carlo-lidar-spoofing-usenix-2020, jin-pla-lidar-physical-laser-attacks-sp-2023]
children: []
cite_authors: "Sato, T., Hayakawa, Y., Suzuki, R., Shiiki, Y., Yoshioka, K., & Chen, Q. A."
cite_year: 2024
cite_title: "LiDAR spoofing meets the new-gen: Capability improvements, broken assumptions, and new attack strategies"
cite_container: "Network and Distributed System Security (NDSS) Symposium 2024"
cite_publisher: "Internet Society"
cite_doi: "10.14722/ndss.2024.23350"
cite_identifier: "ISBN 1-891562-93-2"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# LiDAR Spoofing Meets the New-Gen: Capability Improvements, Broken Assumptions, and New Attack Strategies

## Summary

**Every earlier LiDAR spoofing paper tested essentially one sensor, the Velodyne VLP-16, released in 2016.** This study tests nine: *"we conduct the first large-scale measurement study on LiDAR spoofing attack capabilities on object detectors with 9 popular LiDARs, covering both first- and new-generation LiDARs"*. **Newer LiDARs randomize when they fire, or give their pulses a fingerprint**, which should stop an attacker from timing fake returns. The paper measures how far that holds, and introduces an attack that does not need timing at all.

## Key claims (with quotes)

**1. On the old sensor, attacks are stronger than believed.** *"With electronic and optical setups, the LiDAR spoofing attack can inject >6,000 points ranging >80◦, which is a significantly higher number of points and wider range than in previous studies."* That is enough to draw a whole fake car without exploiting the detector, which undercuts software defenses: *"we find that this assumption does not hold since our improved spoofer can achieve the CPI attack capability with a much larger number of points that is sufficient to directly spoof the complete point cloud pattern of a near-front vehicle"*. This includes CARLO ([[sun-carlo-lidar-spoofing-usenix-2020]]) and Shadow-Catcher ([[hau-shadow-catcher-esorics-2021]]).

**2. But only on the old sensor.** *"VLP-16 is actually the only LiDAR for which the CPI attack capability is feasible, which is the key design assumption made in all prior works on object injection attack side"*. Likewise for removal: *"Due to the requirement of synchronization, the basic design assumption of the latest object removal attack is generally broken for next-gen LiDARs due to common features such as timing randomization and pulse fingerprinting."* One newer LiDAR measures down to zero distance: *"LiDARs with zero-distance sensing do exist, which directly breaks the design assumption of the latest PRA attack [13]."* ([[cao-physical-removal-attack-lidar-usenix-2023]])

**3. 🚨 And yet newer LiDARs can still be blinded to objects.** The new high-frequency removal (HFR) attack fires faster than the LiDAR and needs no timing: *"For new-gen LiDARs, although they are no longer generally vulnerable to the latest practical attacks such as PRA, they unfortunately still remain generally vulnerable to object removal attacks, with a similar level of practical attack capabilities as PRA, due to the possibility of new asynchronized removal attack designs such as HFR."* On real vehicles: *"the HFR attack is found to cause 5 front vehicles to become undetected by the Apollo model [36], with 100% success rate for over 10 seconds."* In simulation, both removal attacks *"reach 100% collision rate when D is over 18 m"*, D being how far from the target the attack begins.

**4. The defenses were not built as defenses.** *"The current pulse fingerprinting is not complex enough to perfectly prevent spoofing attacks, likely because it is currently designed only for anti-interference purposes instead of security."* Fingerprinting did stop the removal attack at the system level on the one LiDAR that has it: *"it cannot achieve any system-level attack success at all (0%)"*. Timing randomization helped against both directions, and the authors' recommendation is direct: *"Thus, we strongly recommend implementing it in future LiDARs as a highly cost-effective measure to improve their resiliency against LiDAR spoofing attacks."* For removal, *"For object removal attacks, we still do not have effective defenses since PRA [13] is discovered very recently."*

**5. Rarity as accidental protection.** One LiDAR used an uncommon wavelength for which the authors could not buy powerful attack lasers: *"this may imply that developing/using a LiDAR with a relatively rare wavelength may have a “immunization” effect against LiDAR spoofing attacks in practice"*, which they note would fade if the wavelength became common.

**6. Limits.** *"we do not discuss the deployability of LiDAR spoofing attacks against real-world applications such as AD, especially when the victim AD vehicle is moving in high speed."* *"We also cannot cover private LiDARs such as those in Waymo’s robotaxi [2] since they are not publicly available on the market."*

## Relevance to indelible

⭐⭐⭐ **This is the cleanest arc in the walk from diagnosis to remedy.** [[petit-remote-attacks-camera-lidar-blackhat-2015]] found pulses carry nothing identifying them as the sensor's own and proposed randomized timing. **Nine years later the industry ships randomization and fingerprinting, for interference reasons, and this paper measures them as security controls: they help, sometimes a great deal, and they are not designed against an adversary.** A signal that identifies its sender only well enough to avoid accidental confusion is not authenticated against deliberate forgery. **That distinction, between anti-interference and anti-forgery, is the one this corpus draws for content provenance; here it is drawn by the sensor researchers themselves.**

⭐ **For the Steward's question, LiDAR is not a fixed quantity.** A 2016 VLP-16 and a 2021 LiDAR with randomization behave very differently under attack. Any public comparison of "camera versus LiDAR" has to say which LiDAR.

⛔ **What it is NOT evidence for.** Not high-speed moving attacks; not 1550 nm or private LiDARs; collisions are simulated.

**R-CON use (sources only).** *Shown:* across 9 LiDARs, the precise spoofing earlier work assumed held only for one older model; an unsynchronized attack still removed objects on most newer ones, including 5 real vehicles from a detector's view for over 10 seconds. *Said:* today's anti-interference features were not designed for security; timing randomization is recommended. *Left open:* attacks on moving vehicles at speed, 1550 nm and private sensors, effective defenses against removal.

## Open questions

- ⚠ **Contradiction with [[cao-physical-removal-attack-lidar-usenix-2023]]** on daylight and distance; not resolved here. (PC-43)
- ⚠ **The "≥200 points" attribution to Petit et al.** is not in the white paper. [[jin-pla-lidar-physical-laser-attacks-sp-2023]] attributes a 200-point ceiling to Sun et al. 2020, whose own words are in [[sun-carlo-lidar-spoofing-usenix-2020]]; **that is consistent with a mis-citation here, which is our reading, not the paper's.** Do not use the figure as Petit's.
- PLA-LiDAR (Jin et al., IEEE S&P 2023), the concurrent work the authors mention, is now [[jin-pla-lidar-physical-laser-attacks-sp-2023]]. It found no light-condition effect on injection, a third data point on the daylight question below.
