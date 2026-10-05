---
node: huang-ten-sins-embodied-ai-security-2025
cluster: embodied-agent-compromise
themes: [threat-models, sensor-root-of-trust]
status: analyzed
title: "Huang et al., 2025 (preprint): a full-stack security audit of the Unitree Go2 quadruped found ten weaknesses across wireless provisioning, transport, a default login, multilingual guardrails, a local control relay, cloud account-binding and firmware access, and argues that 'securing embodied AI requires far more than aligning the model itself'"
author: "Yuhang Huang, Junchao Li, Boyang Ma, Xuelong Dai, Minghui Xu, Yue Zhang, Xiuzhen Cheng (Shandong University); Kaidi Xu, Jianping Wang (City University of Hong Kong)"
url: https://arxiv.org/abs/2512.06387
source_type: paper
date_published: 2025-12-06
date_captured: 2026-10-04
epistemic_status: "**Preprint, not peer-reviewed** (arXiv:2512.06387 v1, 6 December 2025; marked 'submitted to Elsevier'). **Read in full from the arXiv PDF, 12 pages** (6,985 words, extracted with pypdf). Fetched twice on 4 October: sha256 prefixes `04df93e9da90a719` (first fetch) and `599dca390497dfc1` (second); identical word counts, so most likely a regenerated file rather than changed content, not confirmed. **Every quotation below was machine-checked against the extracted text** (whitespace-tolerant; the PDF drops many inter-word spaces). **Revised the same day, before registration**: the first draft carried no quotations, folded ten weaknesses into seven items, and overstated the multilingual finding as reaching robot motion; this version corrects all three (Steward, 4 October, allowed non-operational quotations). ⚠ **Findings, consequences and defenses only**, per the Steward's 4 October direction: no keys, credentials, ports, endpoints, tokens or commands are carried here, although the paper publishes several. ⚠ **One vendor, one platform**; the generalization to embodied AI is the authors' argument. ⚠ **The paper contradicts itself on S5** (Key claim 3) and cites threat labels (T1, T8) it never defines."
relevance: "PC-53. The clearest statement in the corpus of the walk's central threat-model point: an embodied agent is a layered system, and the model is one layer of it. Companion to [[mayoral-vilches-humanoid-cybersecurity-g1-2025]] on the same vendor's humanoid, and to [[unipwn-unitree-disclosure-2025]] on the same vendor's provisioning path."
parents: [quadruped-robot-security-survey-2026]
children: [xing-embodied-ai-vulnerabilities-survey-2025]
cite_authors: "Huang, Y., Li, J., Ma, B., Dai, X., Xu, M., Zhang, Y., Cheng, X., Xu, K., & Wang, J."
cite_year: 2025
cite_title: "Beyond model jailbreak: Systematic dissection of the \"Ten Deadly Sins\" in embodied intelligence"
cite_container: "arXiv"
cite_identifier: "arXiv:2512.06387"
cite_doi: "10.48550/arXiv.2512.06387"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Beyond Model Jailbreak: Systematic Dissection of the "Ten Deadly Sins" in Embodied Intelligence

## Summary

**An end-to-end security study of one consumer quadruped robot, the Unitree Go2**, covering its Bluetooth onboarding, network transport, conversational AI module, local control relay, cloud account-binding and hardware debug interfaces. The organizing claim: *"while model jailbreaks have drawn significant attention, the broader system stack of embodied intelligence remains largely unexplored."* The authors catalog ten weaknesses, which they call sins S1 to S10, in three layers (sensors and control, core components, external expansion interfaces), and argue that they compound: *"These vulnerabilities are not isolated defects but form a coherent cross-layer weakness profile"*.

**Level of this node.** The paper publishes concrete values and procedures for several weaknesses. This node records what class each weakness belongs to, what it allows and what the authors recommend, and nothing from which it could be reproduced.

## Key claims (with quotes)

**1. Onboarding trust is weak (S1 to S3).** The Bluetooth setup path uses cryptographic material that is fixed in the app and the same across devices (S1), a handshake value that is predictable and identical across units (S2), and it exposes the owner's Wi-Fi credentials during provisioning (S3). **Consequence, per the paper:** passive interception, replay and credential theft by anyone in radio range during setup. **The lesson the corpus keeps meeting: a secret shared by every unit is not an authenticator.**

**2. Transport security is not enforced (S4).** Certificate validation on cloud connections is effectively disabled. **Consequence:** a network position between robot and cloud can read or alter traffic the system treats as trusted.

**3. A default login persists (S5), and the paper disagrees with itself about S5.** Table 4 and the body section both describe a static, factory-set login to the robot's Linux system with no step that forces it to be changed (body heading: *"Weak SSH Password and Missing Credential"*-Hardening Workflow). The summary list in Section 5 instead calls S5 *"unsafe Wi-Fi configuration such as WEP fallback (S5)"*. **Cite the body's version, and say the paper is internally inconsistent here.**

**4. Guardrails differ by language (S6).** *"while inappropriate prompts in English are rejected, equivalent prompts in Chinese elicit unfiltered role-playing, insults, and unsafe dialog behaviors."* *(The PDF breaks "Chinese" across a line with a hyphen; joined here.)* ⚠ **What was shown is unsafe dialog, not unsafe motion.** The risk that a language bypass could reach the robot's actuators is the authors' concern, expressed in their mitigation as *"decoupling of conversational interfaces from physical actuation pathways to prevent jailbreak-to-motion escalation"*; it is not demonstrated in the paper.

**5. A local control relay is unauthenticated (S7).** An on-device interface forwards motion and state commands from any app on the same phone without authentication. **Consequence:** a malicious co-resident app can issue robot commands.

**6. Cloud ownership is weakly bound (S8, S9).** Binding does not prove possession of the device, so an attacker can take ownership of an unclaimed or reset robot (S8), and the unbinding workflow can be replayed to revoke a legitimate owner (S9). Per the paper, the two together allow a repeatable take-and-revoke loop.

**7. Firmware is open over a debug mode (S10).** A hardware loader mode allows full firmware extraction and arbitrary image injection, with no authentication or secure-boot enforcement. **Consequence:** persistent, low-level compromise beneath every upper-layer defense, and no basis on which the owner can verify what software the robot runs.

**8. The thesis.** *"Our findings show that securing embodied AI requires far more than aligning the model itself."* And: *"Even a perfectly aligned AI model cannot compensate for fragile cryptography, weak authentication, or unprotected debug pathways."* On verifiability: *"Without auditable firmware, accountable cloud-binding workflows, and predictable safety boundaries, developers and operators cannot reason about failure modes or detect compromise."*

**9. Defenses named (Section 6.2).** At provisioning, *"the most critical step is eliminating fixed cryptographic material by enforcing per-device, hardware-rooted key derivation and mutually authenticated onboarding"*; authenticated local control and cryptographic proof of ownership in the core stack; multilingual alignment and decoupling of conversation from actuation; and, ranked highest, firmware: *"the most consequential mitigations lie in the low-level firmware layer"*, namely secure boot, authenticated flashing, debug-port gating and anti-rollback. *"Without these foundational guarantees, any upper-layer security improvement can be trivially bypassed by persistent firmware tampering."*

## Relevance to indelible

⭐⭐ **"Align the model" is not "secure the robot."** This is the walk's central threat-model point in the authors' own words (Key claim 8). **The gap that recurs is the absence of a device-bound root of trust and of attestation of what the robot is running**, which is the same absence that leaves the owner of the robot in [[mayoral-vilches-humanoid-cybersecurity-g1-2025]] unable to check what it records and sends.

⭐ **The authors ask for verifiable behavior.** Their "auditable firmware" and "accountable" binding (Key claim 8) is a request, from security researchers rather than provenance researchers, for the property this corpus is organized around: a record of a device's state that its operator and a third party can check.

⭐ **Cheap and widespread raises the stakes.** The authors chose the platform because Unitree's systems are *"widely deployed, cost-accessible, developer-friendly"*, so its architectural choices propagate.

⛔ **What it is NOT evidence for.** Not peer-reviewed; one vendor, one platform. The authors claim *"the weaknesses and systemic risks that emerge on these robots are not unique quirks of a single vendor, but reflect broader structural challenges shared across humanoid, quadruped, and mobile embodied systems"*; **that is an argument, not a result of this study.** Not evidence that a language-model jailbreak has moved a robot (Key claim 4).

**R-CON use (sources only).** *Shown, on one quadruped robot:* ten weaknesses across provisioning, transport, a default login, multilingual guardrails, a local relay, cloud binding and firmware access. *Argued:* embodied-AI security is a whole-stack problem, and the firmware root of trust matters most. *Left open:* generalization; peer review; vendor response; the S5 inconsistency.

## Open questions

- **Disclosure and vendor response.** The paper describes neither a coordinated-disclosure process nor a vendor reply (a search of the full text for "disclos" finds nothing). Unestablished.
- **Overlap with other Go2 work.** [[unipwn-unitree-disclosure-2025]] and the Go2 write-up in tracker PC-53 concern the same vendor's provisioning and control paths. **Separate teams reporting the same class of weakness is corroboration of the class; whether they found the same defects is unchecked.**

## Child links to follow

- Xing et al., *Towards robust and secure embodied AI*, arXiv:2502.13175, the survey this paper builds on (tracker PC-53).
