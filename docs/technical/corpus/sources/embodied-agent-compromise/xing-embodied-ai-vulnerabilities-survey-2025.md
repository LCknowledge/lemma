---
node: xing-embodied-ai-vulnerabilities-survey-2025
cluster: embodied-agent-compromise
themes: [threat-models, perception-spoofing]
status: analyzed
title: "Xing, Li, Li and Han, 2025 (preprint survey): a taxonomy of embodied-AI vulnerabilities as exogenous, endogenous and inter-dimensional, a sensor-by-sensor catalog of spoofing attacks, and a long section on language-model jailbreaks; useful as a map of the field, thin as evidence, and its conclusion claims strategies its body never discusses"
author: "Wenpeng Xing, Minghao Li, Mohan Li, Meng Han"
url: https://arxiv.org/abs/2502.13175
source_type: paper
date_published: 2025-02-25
date_captured: 2026-10-04
epistemic_status: "**Preprint survey, not peer-reviewed** (arXiv:2502.13175 v2, 25 February 2025, the version read; v1's date not checked). **Read in full from the arXiv PDF, 38 pages including about 9 of references** (22,237 words, extracted with pypdf; sha256 of the PDF begins `5f29d9766cdd1ee9`). **Every quotation below was machine-checked against the extracted text.** ⚠ **A secondary source throughout**: it reports others' attacks, mostly in a sentence each, and runs no experiments. **Cite the primaries it points to, never this survey, for any specific result.** ⚠ Its 'real-world risk cases' cite news articles and Wikipedia (Key claim 5). ⚠ **Its conclusion describes mitigation strategies that do not appear in its body** (Key claim 6)."
relevance: "PC-53. The survey [[huang-ten-sins-embodied-ai-security-2025]] builds on, read to see how the field frames embodied-AI security. It confirms the framing Huang et al. argue against: the field's attention sits on perception attacks and model jailbreaks, with the system stack beneath them covered in generic paragraphs."
parents: [huang-ten-sins-embodied-ai-security-2025]
children: [xu-sok-sensor-spoofing-robotic-vehicles-2023]
cite_authors: "Xing, W., Li, M., Li, M., & Han, M."
cite_year: 2025
cite_title: "Towards robust and secure embodied AI: A survey on vulnerabilities and attacks"
cite_container: "arXiv"
cite_identifier: "arXiv:2502.13175"
cite_doi: "10.48550/arXiv.2502.13175"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Towards Robust and Secure Embodied AI: A Survey on Vulnerabilities and Attacks

## Summary

**A survey of what can go wrong with robots and autonomous vehicles that combine sensing, AI models and physical action.** It sorts vulnerabilities into three groups, catalogs sensor spoofing sensor by sensor, and spends its largest section on attacks against the language and vision-language models now used as robots' planners. **It is a map of the field, not evidence**: it reports others' results in brief and runs nothing itself.

## Key claims (with quotes)

**1. The taxonomy.** Vulnerabilities are *"Exogenous Vulnerability (Section 2.1), which originates from external factors such as dynamic environments or adversarial attacks, and Endogenous Vulnerability (Section 2.2), which arise from internal system failures, including hardware malfunctions and software vulnerabilities"*, plus *"Inter-Dimensional vulnerability (Section 2.3), where interactions between external and internal factors exacerbate system fragility."* The worked example of the third kind is the one the Go2 and G1 nodes in this cluster document: *"a cyber attack (exogenous) that exploits a software vulnerability (endogenous) could lead to unauthorized control of a robot or vehicle"*.

**2. Sensors, one by one.** Section 3.5 and Figure 4 list spoofing against tactile, vision, proximity (LiDAR, ultrasonic, radar), inertial, GPS and microphone sensors, drawing Figure 4 from a 2023 systematization (Xu et al., EuroS&P 2023). **For the walk this is a checklist of sensor types, not new evidence**: the LiDAR, camera and GPS entries rest on primaries already noded in `remote-sensing-integrity`. On GPS, the survey states the diagnosis the corpus has from [[kerns-uav-capture-gps-spoofing-jfr-2014]]: *"the lack of robust signal authentication exacerbates these vulnerabilities"*.

**3. From text to action.** The survey's most useful point for embodied systems: *"Traditional jailbreak attacks, which are designed to bypass LLM safety mechanisms, may not be fully applicable to embodied systems. Embodied LLMs must not only generate text but also plan and execute actions in the physical world."* And: *"embodied LLMs often generate structured outputs, such as JSON or YAML, which are then used by downstream control modules to execute actions"*, which attackers *"could exploit"*. **Stated as a possibility, with no demonstration in the survey.**

**4. System-level threats get generic treatment.** Man-in-the-middle, firmware, side-channel, ransomware and supply-chain attacks each receive a paragraph of general description and a standard mitigation (TLS, secure boot, attestation). On firmware: defenses include *"secure boot processes, which ensure that only authenticated firmware is loaded during system startup, and runtime firmware verification techniques"*. **No robot-specific case is examined at this layer**, which is the gap [[huang-ten-sins-embodied-ai-security-2025]] and [[mayoral-vilches-humanoid-cybersecurity-g1-2025]] fill.

**5. ⚠ Real-world cases rest on secondary sources.** The survey's examples of harm cite news articles (BBC, 2012, 2015, 2016) and a Wikipedia list of Tesla Autopilot crashes. One describes a drone case as *"a civilian drone was hijacked via GPS spoofing, leading to illegal use"*, citing the BBC (2012). **The 2012 GPS-spoofing capture the corpus holds is a government exercise at White Sands** ([[kerns-uav-capture-gps-spoofing-jfr-2014]]). The BBC article is unread, so whether the survey means that event, and mischaracterizes it, is unestablished.

**6. ⚠ The conclusion overstates the body.** The conclusion says *"we have proposed targeted strategies to enhance the safety and reliability of Embodied AI systems. These strategies include improving world grounding through voxel-based representations and neural radiance fields"*, and that it emphasized *"formal verification, Sim2Real testing, and redundant safety mechanisms."* **None of these terms appears anywhere in the body** (a search of the full text finds them only in the conclusion). The abstract's fifth contribution, *"proposing targeted strategies"*, is therefore not delivered in the version read beyond the per-attack mitigation paragraphs.

## Relevance to indelible

⭐ **Evidence of where the field's attention sits.** Most of the survey's depth is perception attacks and model jailbreaks; the provisioning, transport, ownership and firmware layers where the Go2 and G1 studies found most of the exposure get a generic paragraph each. **That supports, from the field's own literature, the argument in [[huang-ten-sins-embodied-ai-security-2025]] that embodied-AI security has been framed too narrowly** (our reading of the survey's balance, not a claim it makes).

⭐ **The text-to-action point** (Key claim 3) is the hinge between this cluster and the perception walk: a model's output becomes a command, so the question of whether a command can be trusted applies to model output as much as to radio traffic.

⛔ **What it is NOT evidence for.** No specific attack result; no real-world incident (its cases rest on news and Wikipedia); no mitigation strategy beyond what its paragraphs state.

**R-CON use.** Framing only, and attributed: "a 2025 survey organizes embodied-AI vulnerabilities as..." **Do not cite it for any result; go to the primary.**

## Open questions

- **v1 versus v2.** Whether the strategies the conclusion describes were in v1 and cut from v2. Unchecked.
- **The BBC 2012 drone case** (Key claim 5). Unread.

## Child links to follow

- Xu, Y., Han, X., Deng, G., Li, J., Liu, Y., & Zhang, T. *SoK: Rethinking sensor spoofing attacks against robotic vehicles from a systematic view.* 2023 IEEE EuroS&P, pp. 1082-1100. The systematization behind the survey's sensor catalog, and a likely better source for the walk than this survey. **Noded 4 October 2026 as [[xu-sok-sensor-spoofing-robotic-vehicles-2023]]** (from arXiv v2; the venue above is this survey's citation, not confirmed from a primary).
