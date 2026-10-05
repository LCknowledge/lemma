---
node: mayoral-vilches-humanoid-cybersecurity-g1-2025
cluster: embodied-agent-compromise
themes: [threat-models, sensor-root-of-trust, capture-provenance]
status: analyzed
title: "Mayoral-Vilches, 2025 (preprint): a security teardown of the Unitree G1 humanoid found a layered config encryption whose outer layer falls to a static key while its hardware-bound inner layer held, and persistent telemetry of robot state to vendor servers with no consent, notice, indicator or opt-out; the captured payload is state data only, and the report's claim that audio, video and spatial data are transmitted rests on internal data streams and a streaming capability, not on captured transmissions"
author: "Víctor Mayoral-Vilches (Alias Robotics)"
url: https://arxiv.org/abs/2509.14096
source_type: paper
date_published: 2025-09-17
date_captured: 2026-10-04
epistemic_status: "**Preprint / technical report, not peer-reviewed** (arXiv:2509.14096 v1, 17 September 2025; the title page dates it 18 September). **Read in full from the arXiv PDF, 100 pages**: chapters 1 to 5 read closely; the appendices (reconstructed source, decryption tools, company table) skimmed for substance and deliberately not mined for operational detail. Extracted with pypdf (19,224 words; sha256 of the PDF begins `d6c88295aea63478`, the same on two fetches). **Every quotation below was machine-checked against the extracted text** (whitespace-tolerant). **Revised the same day, before registration** (Steward, 4 October, allowed non-operational quotations): the first draft carried no quotations, repeated the abstract's claim that audio and video are transmitted, and missed three internal inconsistencies (Key claims 1, 2 and 6). ⚠ **Single author, from Alias Robotics, whose own Cybersecurity AI (CAI) framework the report promotes**; its 'only Cybersecurity AIs can defend' conclusion is an interested argument. ⚠ **The report withholds its initial-access method and the static key**, so parts of its chain cannot be checked from the text. ⚠ **Findings, consequences and defenses only**: no keys, addresses, endpoints, paths or commands are carried here, although the report prints some (including server addresses its own footnotes say are redacted)."
relevance: "PC-53. The corpus's fullest single study of a shipping humanoid robot's security, and the one that states the embodied-provenance problem most bluntly: a robot is a mobile, always-connected sensor array whose owner cannot see, verify or stop what it records and sends. Read with [[huang-ten-sins-embodied-ai-security-2025]] on the same vendor's quadruped."
parents: [quadruped-robot-security-survey-2026]
children: [quarta-industrial-robot-controller-security-sp-2017, surve-sok-humanoid-cybersecurity-2025, mayoral-vilches-cybersecurity-ai-automation-autonomy-2025, mayoral-vilches-offensive-robot-cybersecurity-thesis-2025]
cite_authors: "Mayoral-Vilches, V."
cite_year: 2025
cite_title: "The cybersecurity of a humanoid robot: An early study on the cybersecurity of humanoid robots via the Unitree G1"
cite_container: "arXiv"
cite_identifier: "arXiv:2509.14096"
cite_doi: "10.48550/arXiv.2509.14096"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# The Cybersecurity of a Humanoid Robot (Unitree G1)

## Summary

**A hands-on security assessment of one production humanoid robot**, built from a physical teardown, static analysis of its filesystem and binaries, runtime observation of its network traffic, and analysis of its proprietary configuration encryption. Its two headline findings are a configuration-protection scheme that is careful in design but partly undone by a key shared across units, and continuous telemetry to the vendor's servers that the owner is not told about and cannot turn off.

**It is explicitly an interested document.** The author's company sells a robot-security product, and the report argues that defending such robots requires that class of product. **It is also internally inconsistent in three places that matter** (Key claims 1, 2 and 6), so cite its body sections, not its abstract.

**Access.** *"Details regarding initial access methods to the Unitree G1 robot system are intentionally withheld from this report for safety and security reasons."* The analysis is of the author's own robot.

## Key claims (with quotes)

**1. Encryption: outer layer broken, inner layer held, and the report says both.** Configuration files are protected by a three-layer scheme: an inner device-bound stream transform, an outer standard block cipher with a static key, and a container format. The body is specific: the outer layer is marked *"FULLY BROKEN- reproducible offline decrypt"*, the inner *"PARTIALLY BROKEN- algorithm known, seed unknown"*, and *"Layer 1's hardware-bound stream cipher with its unknown transform function f(i) remained unbreakable through static analysis"*. Its conclusion: *"This hardware binding effectively prevents complete offline decryption, validating Unitree's security design goals."* ⚠ **The abstract says the opposite**, that the static keys *"enable offline configuration decryption"*, and the final chapter repeats it. **Cite the body: the static key breaks one layer; the hardware-bound layer resisted full offline decryption.**

**2. Telemetry: what was captured is state data.** Connections to the vendor's servers *"begin within seconds of boot and continue uninterrupted throughout the robot's operation"*. The payload the author captured (Listing 4.1) holds battery, IMU, motor, service-status and CPU and memory data, *"transmitted every 300 seconds according to the ReportInterval configuration"*. ⚠ **The abstract claims more**: telemetry *"transmitting detailed robot state information—including audio, visual, spatial, and actuator data—to external servers"*. The body supports a weaker claim: audio, video, LiDAR, mapping and positioning flow on the robot's internal data streams, *"40+ active data streams being aggregated for potential transmission"*, and a cloud video-streaming library is present (*"enables cloud streaming capability"*). **No captured transmission of audio, video or point clouds is shown in the sections read.** *(Em dashes in this quotation are the source's, kept verbatim.)*

**3. No consent, notice or opt-out.** *"Our investigation found no evidence of privacy policies, data collection disclosures, user consent mechanisms, or opt-out options that would allow local-only operation."* And: *"The robot provides no visual or auditory indicators when recording or transmitting data"*. The endpoints are pinned in the encrypted configuration, which per the author prevents owners *"from modifying or disabling these connections."* ⚠ The report's legal conclusions (GDPR Articles 6 and 13, CCPA, HIPAA in clinical settings) and its data-sovereignty concerns are the author's.

**4. The robot as an attack position.** The author ran an AI security agent on the robot to *"map and prepare exploitation of its manufacturer's cloud infrastructure"*, *"through a live ethical deployment wherein no systems were tampered with."* The openings cited are the robot's own trusted configuration and transport weaknesses. **The structural point is sound and does not depend on the AI framing: a networked robot holds trusted credentials and knowledge of its vendor's infrastructure, so compromising it is a foothold inside that trust boundary.** ⚠ The conclusion, *"only Cybersecurity AIs can defend against Cybersecurity AIs"*, is the author's and aligns with the author's product.

**5. Inherited security debt.** The robot runs middleware past end of life (*"ROS 2 Foxy, CycloneDDS 0.10.2, EOL May 2023"*) and a system-on-chip with published vulnerabilities, so it inherits the debt of its components. The report's own summary list adds world-readable configuration, weak process isolation and *"Lack of runtime attestation for service integrity"*.

**6. The grade is inconsistent too.** Chapter 3 gives *"Overall Security Rating: B+ (Professional Implementation with Minor Weaknesses)"*; Chapter 5 says *"Grade B"*. Either is a subjective rating.

**7. The field has no incident record.** Quoting Surve et al., the report notes that *"no major, publicly documented cyberattacks have targeted humanoids to date."* The author's own view: *"we are attempting to categorize and defend against threats that remain largely hypothetical."*

## Relevance to indelible

⭐⭐ **A robot is a witness that keeps no account its owner can trust.** The strongest and least rhetorical finding is Key claim 3: the operator of a sensor-dense, always-connected machine cannot observe, verify or constrain what it records and sends. **An embodied device needs what a captured image needs: a record of what it sensed and sent, bound to the device, that the operator and a third party can check.** The report lists the missing piece in its own words, *"Lack of runtime attestation for service integrity"*.

⭐ **Device binding is what held.** The static-key layer fell; the hardware-bound layer did not (Key claim 1). This is the same lesson as [[huang-ten-sins-embodied-ai-security-2025]] and the active-sensor work in [[shin-illusion-dazzle-lidar-ches-2017]]: protection not bound to the individual device is not protection, and protection that is bound to it is where a root of trust has to live.

⛔ **What it is NOT evidence for.** Not peer-reviewed; not disinterested; one robot. **Not evidence that the G1 transmits audio or video to its vendor**: the capability and the internal streams are shown, the transmission is not (Key claim 2). Not a live attack on third-party systems. The legal conclusions and the grade are the author's judgments.

**R-CON use (sources only, and with care).** *Shown, on one robot:* a static key breaking one layer of a config cipher while a hardware-bound layer held; persistent state telemetry to vendor servers with no consent, indicator or opt-out; audio, video and spatial data present on internal streams with a cloud-streaming capability. *Argued:* humanoids are insider adversaries by their trust position; defending them needs autonomous tooling (the author's product). *Do not cite* the abstract's transmission or decryption claims without the body's qualification.

## Open questions

- **Is audio or video ever sent off the robot?** The report shows capability, not transmission. A capture of such traffic would settle it; none is in the sections read.
- **Vendor response or coordinated disclosure.** The report withholds material "for safety" but describes no disclosure process or vendor reply. Unestablished.
- **Independent corroboration.** One author, one company, one robot. [[huang-ten-sins-embodied-ai-security-2025]] reports the same vendor's quadruped carrying the same classes of weakness (static keys, unverified transport), which corroborates the classes, not this robot's specifics.

## Child links to follow

- Mayoral-Vilches, V. *Offensive robot cybersecurity.* arXiv:2506.15343 (2025).
- Mayoral-Vilches, V. *Cybersecurity AI: The dangerous gap between automation and autonomy.* arXiv:2506.23592 (2025).
- Quarta, D., Pogliani, M., Polino, M., Maggi, F., Zanchettin, A. M., & Zanero, S. *An experimental security analysis of an industrial robot controller.* 2017 IEEE Symposium on Security and Privacy, pp. 268-286.
- Surve, P. P., Shabtai, A., & Elovici, Y. *SoK: Cybersecurity assessment of humanoid ecosystem.* arXiv:2508.17481.
