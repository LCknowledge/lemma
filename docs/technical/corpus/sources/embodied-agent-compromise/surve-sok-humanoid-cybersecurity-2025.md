---
node: surve-sok-humanoid-cybersecurity-2025
cluster: embodied-agent-compromise
themes: [threat-models, sensor-root-of-trust]
status: analyzed
title: "Surve, Shabtai and Elovici, 2025 (preprint SoK): a seven-layer security model for humanoid robots mapping 39 attacks and 35 defenses from 89 studies, and a risk score (RISK-MAP) applied to three humanoids from public documentation alone (Digit 79.5%, Unitree G1 EDU 48.9%, Pepper 39.9%); a useful catalog whose scores are expert judgment, and whose attack table overstates three results the corpus holds in primary form"
author: "Priyanka Prakash Surve, Asaf Shabtai, Yuval Elovici (Ben-Gurion University of the Negev)"
url: https://arxiv.org/abs/2508.17481
source_type: paper
date_published: 2025-09-01
date_captured: 2026-10-04
epistemic_status: "**Preprint, not peer-reviewed** (arXiv:2508.17481 v2, 1 September 2025, the version read; `date_published` is v2's date, v1 unchecked). **Read in full from the arXiv PDF, 21 pages including references and Appendix A** (15,515 words, extracted with pypdf; sha256 of the PDF begins `00be992c7a25bf75`). **Every quotation below was machine-checked against the extracted text.** ⚠ **The platform scores rest on public documentation, not testing** (Key claim 4). ⚠ **Three entries in its attack table overstate primary sources the corpus holds** (Key claim 6), checked against [[quarta-industrial-robot-controller-security-sp-2017]], [[cao-physical-removal-attack-lidar-usenix-2023]] and [[shen-drift-with-devil-gps-msf-usenix-2020]]; the other 36 attack entries and 35 defense entries were not checked against their sources."
relevance: "PC-53, a child link of [[mayoral-vilches-humanoid-cybersecurity-g1-2025]], which critiques it. The field's most structured catalog of humanoid attacks and defenses, and a direct comparison point: it scored the Unitree G1 from documentation, while Mayoral-Vilches took one apart."
parents: [mayoral-vilches-humanoid-cybersecurity-g1-2025]
children: [giaretta-adding-salt-to-pepper-ares-2018]
cite_authors: "Surve, P. P., Shabtai, A., & Elovici, Y."
cite_year: 2025
cite_title: "SoK: Cybersecurity assessment of humanoid ecosystem"
cite_container: "arXiv"
cite_identifier: "arXiv:2508.17481"
cite_doi: "10.48550/arXiv.2508.17481"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# SoK: Cybersecurity Assessment of Humanoid Ecosystem

## Summary

**A systematization of knowledge (SoK) is a paper that organizes a field's existing results rather than reporting new experiments.** This one reviewed 530 papers down to 89, sorted the attacks and defenses they describe into a seven-layer model of a humanoid robot (physical, sensing and perception, data processing, middleware, decision-making, application, social interface), and built a scoring method, RISK-MAP, that weights each attack by likelihood and impact and credits each defense by how well it is deployed. It then scored three humanoids.

## Key claims (with quotes)

**1. Cascades, not isolated attacks.** The motivating claim: *"Prior studies have mainly examined specific threats, such as LiDAR spoofing or adversarial machine learning (AML). This narrow focus overlooks how an attack targeting one component can cascade harm throughout the robot's interconnected systems."* An example from the model: *"a local compromise, such as a JTAG overwrite (P-A1), can bias state estimation (DP-A4) and manipulate high-level policies (DM-A5) without any additional network breach."*

**2. Interfaces as enforcement points.** The design principle the paper derives: *"an effective security architecture must treat interfaces as enforcement points for identity, authorization, integrity, confidentiality, and auditability"*, enforcing at each interface *"who can communicate, what can be sent, whether it is within safe bounds, and recorded for audit."* And on what integrated defense means: *"binding human-robot interaction policies to authenticated, session-verified middleware; requiring sensor validation before any planning occurs; and implementing hard limits at the control level with automated recovery capabilities."*

**3. Real-time deadlines limit what detection can do.** *"Security mechanisms that do not operate within these deadlines provide no prevention-they enable only post-incident forensic analysis."* *(Punctuation as extracted; the typeset character may be a dash.)* Control loops run in milliseconds, so a detector that is slower than the loop can only explain a fall afterward.

**4. The scores rest on documents.** *"The assessment was based on publicly available datasheets, official documentation, and a standard deployment scenario."* Results: Digit 79.5% (±3.2), G1 EDU 48.9% (±4.1), Pepper 39.9% (±2.8). The G1 EDU's listed strength is its application layer. Every input (likelihood, impact, defense effectiveness, deployment level) is an assigned score; the "Monte Carlo validation" perturbs those inputs by ±25% over 1,000 runs. **That tests how sensitive the score is to its inputs, not whether the inputs are right** (our reading). The authors caution against ranking dissimilar robots: *"a less capable platform might achieve a higher score simply by lacking certain vulnerable components."*

**5. No incidents yet.** *"While no major, publicly documented cyberattacks have targeted humanoids to date, the vulnerabilities described above are not merely theoretical."* (This is the line [[mayoral-vilches-humanoid-cybersecurity-g1-2025]] quotes.) The Unitree example in the introduction is explicitly hypothetical: ROS-based middleware *"theoretically exposes them to a well-known class of exploits"*.

**6. ⚠ Three attack-table entries overstate their sources.** Checked against primaries the corpus holds:
- **AP-A5** credits Quarta et al. with parameter changes that *"degraded accuracy and induced instability in ABB IRB140 robot"*. **Quarta measured an accuracy loss of under 2 mm; it states it was not authorized to run instability experiments.** AP-A1 also says Quarta showed RAPID code changes *"silently alters robot behavior while status displays showed normal operation"*; **Quarta's display attack falsified the robot's mode, and production-logic tampering was described as an attack class, not demonstrated** ([[quarta-industrial-robot-controller-security-sp-2017]]).
- **SP-A1** says Cao et al. *"achieved a 92.7% success rate in removing approximately 90% of target obstacles from point clouds, effectively hiding moving pedestrians from detection."* **In Cao 2023 the 92.7% figure is a car at 5 km/h approaching a traffic cone; the walking pedestrian was removed in a static-vehicle test** ([[cao-physical-removal-attack-lidar-usenix-2023]]).
- **DM-A3** says FusionRipper, *"On Baidu's Apollo, it laterally shifted the MSF output by over 10 m within minutes while reporting OK status."* **Shen 2020 ran on recorded real-world traces and in simulation; no real vehicle was attacked** ([[shen-drift-with-devil-gps-msf-usenix-2020]]). The figure itself was not re-checked here.

**7. An unexplained result.** Appendix A reports that *"Digit shows higher CRRs on DP→ DM→ AP (CRR≈ 0.113)"*, the highest cascade risk of the three robots, although Digit has the best overall score. The paper attributes cross-robot differences to *"differences in layer coverage and implementation choices"* and does not reconcile the two.

## Relevance to indelible

⭐ **Auditability is named as a property of every interface** (Key claim 2). A humanoid-security SoK independently lists "recorded for audit" alongside identity and authorization as what each layer boundary must enforce. **That is the provenance requirement, stated from the security side.**

⭐ **Detection that arrives after the loop is forensics** (Key claim 3). For a fast physical system, a trustworthy record of what happened is not a nice-to-have alongside prevention: when the detector is slower than the control loop, the record may be all there is.

⭐ **Documentation versus teardown, on the same robot.** This paper scored the G1 EDU from datasheets; [[mayoral-vilches-humanoid-cybersecurity-g1-2025]] took a G1 apart and found a static shared key and undisclosed telemetry. **A security score assembled from a vendor's own documents inherits the vendor's account of itself**, which is the trust-topology problem this corpus is built around (our reading).

⛔ **What it is NOT evidence for.** No new attack or defense result. The platform scores are judgments from documents. Do not cite its attack table for any specific number; go to the primary, and see Key claim 6.

**R-CON use.** Framing and catalog, attributed: "a 2025 SoK maps 39 attacks and 35 defenses across a seven-layer humanoid model." **Do not cite the platform scores as measurements.**

## Open questions

- **The other 36 attack and 35 defense entries** were not checked against their sources. Given three overstatements in the three checked, the rate in the rest is unknown and worth sampling before any reuse.
- **v1 versus v2.** Unchecked.

## Child links to follow

- Mayoral-Vilches et al., the ROS red-team study the SoK cites for 114 security issues across 15 platforms (its reference [57]).
- Giaretta, De Donno and Dragoni, *Adding salt to Pepper* (ARES 2018), the primary for most of its Pepper findings. **Noded 4 October 2026 as [[giaretta-adding-salt-to-pepper-ares-2018]].**
