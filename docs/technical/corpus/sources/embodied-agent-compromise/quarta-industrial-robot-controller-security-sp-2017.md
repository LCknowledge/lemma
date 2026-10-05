---
node: quarta-industrial-robot-controller-security-sp-2017
cluster: embodied-agent-compromise
themes: [threat-models, attested-computation]
status: analyzed
title: "Quarta et al., IEEE S&P 2017: the first systematic security analysis of an industrial robot controller (ABB IRB140 with IRC5) defined five robot-specific attack classes, compromised the controller remotely, shifted a robot's path by under 2 mm and made its teach pendant show 'manual, motors off' while the robot was in automatic with motors on; the vendor patched after coordinated disclosure, and the paper's defense agenda (no trusted internal network, signed code and configuration) is the same one the 2025 and 2026 consumer-robot studies arrive at"
author: "Davide Quarta, Marcello Pogliani, Mario Polino, Andrea Maria Zanchettin, Stefano Zanero (Politecnico di Milano); Federico Maggi (Politecnico di Milano and Trend Micro)"
url: https://doi.org/10.1109/SP.2017.20
source_type: paper
date_published: 2017-05-22
date_captured: 2026-10-04
epistemic_status: "**Peer-reviewed** (2017 IEEE Symposium on Security and Privacy, pp. 268-286; DOI 10.1109/SP.2017.20, title confirmed against OpenAlex). **Read in full, appendices A to C included, from the authors' copy hosted on their project site** (robosec.org; 18 pages, 15,048 words, extracted with pypdf; sha256 of the PDF begins `3c13ccd41f607c0e`). ⚠ **The copy read carries no IEEE pagination**; it is the authors' version, and wording may differ slightly from the published article. **Every quotation below was machine-checked against the extracted text** (ligature-tolerant; the PDF also splits the diaeresis of 'naïve' into a separate character, rejoined for the check). ⚠ **Findings, consequences and defenses only**: no credentials, file paths, command strings or exploit steps are carried here, although the paper publishes several. ⚠ One robot model, one vendor, 2016-era firmware, all vulnerabilities disclosed and reported patched. `date_published` is the symposium's first day, not checked against the paper."
relevance: "PC-53, a child link of [[mayoral-vilches-humanoid-cybersecurity-g1-2025]]. The peer-reviewed precedent for the whole embodied cluster: nine years before the Go2 and G1 studies it found the same classes of weakness (shared static credentials, obfuscation sold as encryption, a trusted internal network, unsigned code) in an industrial arm, and showed what they do physically. It is also the clearest case in the corpus of an attacker falsifying what the operator is shown about a machine's state."
parents: [mayoral-vilches-humanoid-cybersecurity-g1-2025]
children: [bonaci-teleoperated-surgical-robot-security-2015]
cite_authors: "Quarta, D., Pogliani, M., Polino, M., Maggi, F., Zanchettin, A. M., & Zanero, S."
cite_year: 2017
cite_title: "An experimental security analysis of an industrial robot controller"
cite_container: "2017 IEEE Symposium on Security and Privacy (SP)"
cite_publisher: "IEEE"
cite_pages: "268-286"
cite_doi: "10.1109/SP.2017.20"
cite_type: conference
cite_status: agent-verified
cite_provenance: external
---

# An Experimental Security Analysis of an Industrial Robot Controller

## Summary

**An industrial robot is a multi-axis arm driven by a controller: a cabinet of computers that runs the robot's programs and safety logic, and a hand-held "teach pendant" the operator uses to program and supervise it.** The authors asked how far an attacker who compromises those computers can reach into the physical world. They wrote an attacker model, derived five classes of attack from what a robot must do (sense accurately, run its control logic, move precisely, not harm people), then took a widely deployed ABB robot and controller, found vulnerabilities that gave full remote control of the controller, and used them to implement the attacks. **The paper's own framing:** *"The focal point of our results are not the specific instances of the vulnerabilities that we found, but, rather, their usage in complex attacks to industrial robot architectures."*

## Key claims (with quotes)

**1. Five robot-specific attack classes.** Control-loop alteration, user-perceived state alteration, true state alteration, production-logic tampering and calibration tampering, each mapped to the requirements it violates (safety, integrity, accuracy; Table II). The requirements are stated plainly: *"precision in sensing the environment, correctness in execution of control logic, and safety for human operators."*

**2. Accuracy: a path shifted by under 2 mm.** Halving one joint's controller gain through the compromised controller visibly bent a straight-line movement: *"Although the maximum difference between the position under normal conditions and under attack is small (less than 2 mm), according to the specific machining that the robot is performing, it can be enough to destroy the workpiece."* **A small, deliberate defect that an operator would not see** is the attack the authors flag as most dangerous when used stealthily.

**3. Safety: the operator is shown a false state.** By replacing the pendant's unsigned firmware, the authors made it display manual mode with motors off while the robot was in automatic with motors on, so that an operator would conclude, in the authors' words, *"and thus it is safe to get close to it."* **This is falsified state, not falsified sensor input**: the machine knew its true state; the human's only window onto it lied. On the YuMi, a collaborative robot that works without a cage, they found evidence that the manual and automatic switch is software-only, though they did not test a YuMi.

**4. Integrity: destructive calibration prepared, not run.** The authors created modified calibration files and planted them through the compromised controller but did not start the robot; a lab technician who operates it *"confirmed the destructive effects on the robot."* ⚠ **An expert's judgment, not a measured result**, which the paper says openly (Limitations).

**5. The weakness classes.** In the authors' own summary: *"static, wired-in credentials, shared among the devices of the same model"*, *"obfuscation of passwords (as opposed to hashing and salting)"*, and *"naïve “encryption” of configuration files"*, which *"create a false sense of security."* Internal components implicitly trust one another; firmware and boot images are unsigned; the main computer runs everything in kernel mode with no exploit mitigations. On the vendor's response to one finding: *"The vendor considers this behavior “by design,” and asserts that the UAS's purpose is more related to safety (assign users different roles and prevent users from making mistakes) than to security."*

**6. Exposure and awareness.** Internet search services returned 28 entries for robot-controller FTP banners across five manufacturers (Table I), and the authors chose *"For ethical reasons"* not to connect to them. A survey of 50 experts drew 20 answers; *"76% never performed a professional cyber security assessment on their infrastructure"*. ⚠ **The authors say the survey is too small to be statistically significant.**

**7. Standards ignore adversaries.** *"none of the standards explicitly account for cyber-security threats: Although some of them have mild security implications, they do not explicitly account for adversarial control during risk assessment."* (As of 2017.)

**8. The defense agenda.** Drop the trusted internal network: *"the threat model assumes the internal network to be trusted. This assumption is not realistic in scenarios where a component is compromised"*. Hard-wire the confirmation of critical state changes rather than trusting the pendant. Sign code and configuration: *"An effective system-level mitigation is the implementation of code signing mechanisms with strong authentication"*, with customers able to sign code for their own robots only, and signed configuration files for safety parameters. Plus OS hardening, privilege separation and sandboxed user programs.

**9. Disclosure.** *"Following our disclosure, the vendor (ABB) confirmed and patched (or mitigated) all the vulnerabilities described in this paper."* The authors also note that some issues *"are not easily solvable without breaking the boot process"*, and that long robot lifetimes and fear of downtime produce *"forever-day"* vulnerabilities that are never patched in the field.

## Relevance to indelible

⭐⭐ **The display is a witness too, and it can be made to lie.** Key claim 3 is the cleanest case in the corpus of an attacker falsifying not what a machine senses but what it reports to the human responsible for it. **An operator's trust in a machine's displayed state is exactly as good as the integrity of the path from the machine's true state to the screen**, and here that path ran through unsigned firmware. The authors' fix, a hard-wired acknowledgment the software cannot forge, is a root of trust placed outside the compromised layer.

⭐⭐ **Nine years, same classes.** Shared static credentials, obfuscation presented as encryption, an implicitly trusted internal network and unsigned code are the findings here (2017), in [[mayoral-vilches-humanoid-cybersecurity-g1-2025]] (2025), in [[huang-ten-sins-embodied-ai-security-2025]] (2025) and in [[laflamme-unitree-go2-rce-cves-2026]] (2026). **Our observation, from these four sources: the robotics industry, industrial and consumer, has repeated the same failure classes across a decade**, and the peer-reviewed defense agenda of 2017 (Key claim 8) is still the agenda.

⭐ **Signed code, per owner.** The authors' proposal that customers sign code for their own robots and no one else's is a concrete design for binding a machine's actions to an accountable author.

⛔ **What it is NOT evidence for.** Not current ABB products (all findings reported patched). Not a measured physical-harm result: the safety attack falsified a display, and the destructive calibration attack was judged by an expert, not run. Not a statistically significant survey.

**R-CON use (sources only).** *Shown, peer-reviewed, on one industrial robot:* remote compromise of the controller; a path shifted by under 2 mm; the pendant made to display a false, safe-looking state. *Argued:* five robot-specific attack classes; safety standards that ignore adversaries; signed code and an untrusted internal network as the fix. *Disclosure:* coordinated; vendor patched.

## Open questions

- **Whether robot safety standards now account for adversaries.** The 2017 statement (Key claim 7) needs a current check against ISO 10218 revisions. Unread.
- **The authors' follow-up work** on other vendors and on collaborative robots, which the conclusion promises. Not located.

## Child links to follow

- Bonaci et al., *To make a robot secure: An experimental analysis of cyber security threats against teleoperated surgical robots*, arXiv:1504.04339 (2015). **Noded 4 October 2026 as [[bonaci-teleoperated-surgical-robot-security-2015]].**
- ABB's security advisory for these findings (reference [38] of the paper).
