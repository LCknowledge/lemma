---
node: bonaci-teleoperated-surgical-robot-security-2015
cluster: embodied-agent-compromise
themes: [threat-models, sensor-root-of-trust, capture-provenance]
status: analyzed
title: "Bonaci et al., To Make a Robot Secure: An Experimental Analysis of Cyber Security Threats Against Teleoperated Surgical Robots (2015): the Raven II research surgical robot accepted valid command packets from any source, so an attacker on the network could modify a surgeon's commands or take over the robot, and could trip its emergency stop with a single packet; falsifying the video and haptic feedback the surgeon relies on is defined as the subtlest attack but was not tested"
author: "Tamara Bonaci, Jeffrey Herron, Tariq Yusuf, Junjie Yan, Tadayoshi Kohno, Howard Jay Chizeck"
url: https://arxiv.org/abs/1504.04339
source_type: paper
date_published: 2015-05-12
date_captured: 2026-10-04
epistemic_status: "**Preprint (arXiv), not peer-reviewed in this form; the arXiv record lists no venue.** University of Washington; NSF-funded; human-subjects work under IRB approval. Read in full: arXiv:1504.04339v2 (12 May 2015; the PDF prints 13 May 2015), 11 pages, extracted with pypdf (7,638 words; sha256 of the PDF begins `a6e7d20dfde59e80`). **Every quotation was machine-checked against the extraction.** Per the standing direction for this cluster, the takeover is described as a weakness class (sequence-number handling without authentication) and no packet-level procedure is reproduced. A fixed arXiv version, so no web snapshot is needed."
relevance: "PC-53 follow-on (a child link of [[quarta-industrial-robot-controller-security-sp-2017]]). The earliest experimental robot-hijacking study in the corpus, and the one that names the attack most relevant to the family's thesis: falsifying the feedback an operator sees."
parents: [quarta-industrial-robot-controller-security-sp-2017]
children: []
cite_authors: "Bonaci, T., Herron, J., Yusuf, T., Yan, J., Kohno, T., & Chizeck, H. J."
cite_year: 2015
cite_title: "To make a robot secure: An experimental analysis of cyber security threats against teleoperated surgical robots"
cite_container: "arXiv"
cite_identifier: "arXiv:1504.04339v2"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Bonaci et al.: cyber threats against a teleoperated surgical robot (2015)

## Summary

**The Raven II is an open research platform for robotic surgery, used at a dozen universities and designed for remote operation, including over the internet and wireless links in field trials.** University of Washington researchers attacked the network link between the surgeon's console and the robot, with 20 student participants performing a simplified surgical training task. Read for the corpus's question: when a machine acts on remote instructions and reports back, what lets either end trust the other?

## Key claims (with quotes)

**1. Three attack classes, defined by their effect on the surgeon.** Intention modification (changing the surgeon's commands in flight), hijacking (the robot ignores the surgeon), and intention manipulation: *"Intention manipulation attacks occur when an attacker only modifies feedback messages (e.g., video feed, haptic feedback), originating from a robot."* The authors judge the last the hardest to catch: *"but if executed correctly, these attacks may be harder to detect and prevent, since they are quite subtle. As the feedback is assumed to be valid, a surgeon's (valid) actions may unintentionally end up becoming harmful to a patient."* ⚠ **Intention manipulation is defined and discussed but not experimentally tested**; Section 4 tests only modification and hijacking (our reading of the paper's structure).

**2. The root cause: no authentication of commands.** *"The injection attacks we demonstrated were successful due to the fact that valid packets were accepted by the robot from any source."* The authors call this *"For the Raven II, this was almost certainly a development oversight and is easy to fix."* The headline: *"We demonstrate the ability to maliciously control a wide range of robots functions, and even to completely ignore or override command inputs from the surgeon."*

**3. Safety features become attack surface.** *"We further find that it is possible to abuse the robot's existing emergency stop (E-stop) mechanism to execute efficient (single packet) attacks."* And: *"Our experiments have shown, however, that the existence of E-stop may actually lead to decreased safety and security of a robot and people in the case of a compromised system."*

**4. Humans adapt, sometimes without noticing.** Under command modification, participants mostly noticed and *"Moreover, they were able to adjust to the attacks within 1-1.5 seconds time period (even in the case of complete inversions of robot's arms)."*; one did not: *"The case of Subject 3 is quite peculiar, since it seems that subject did not notice the attack."* Participants were students: *"We acknowledge that an engineering student's behavior may differ from a surgeon's behavior"*.

**5. Authentication is cheap; full encryption of video may not be.** On a separate machine, AES added no noticeable CPU load and about 3 MB of memory: *"Thus the use of encryption and authentication has low cost and high benefits to telerobotic surgery, mitigating many analyzed attacks."* But *"For example, encrypting and authenticating video feedback will likely cause an unacceptable decrease in packet throughput rate."* Their floor: *"we propose that authenticating all packets should be the minimum required feature for any teleoperated robotic system operating over a public network, so as to assure that packets from any other sources are never accepted as real."* ⚠ The cost test measured CPU and memory at an intermediary, not end-to-end latency (the paper says so).

**6. Liability.** *"For surgeons, the possibility of surgery systems being compromised complicates the issue of legal responsibility for their actions during procedures."* *"In a compromised system, for example, haptic feedback may be modified to cause a surgeon to harm a patient."*

**7. Threat-model choice.** Network attacks only: *"Endpoint compromises are less interesting since physical access to either side will likely be strictly monitored."*

## Relevance to indelible

⭐⭐ **The operator's view of the machine is itself an attack target.** Bonaci et al. name the case where commands are honest but the feedback is false (Key claim 1) and argue it is the subtlest; [[quarta-industrial-robot-controller-security-sp-2017]] later demonstrated the industrial version, a pendant showing a safe state while the robot was live. **Authenticated feedback, not only authenticated commands, is what lets a human or a court rely on what the machine reported** (our reading). The authors' own floor (Key claim 5) is authenticating every packet.

⭐ **Who is responsible when the record is untrustworthy** (Key claim 6) is the legal half of the same problem: without a verifiable record of what the surgeon saw and commanded, responsibility cannot be assigned.

⭐ **A cost tension recorded early.** Authenticating commands is cheap; authenticating high-rate video was expected not to be (Key claim 5), the same deadline tension practitioners report for DDS a decade later ([[maggi-dds-protocol-security-analysis-2022]]).

⛔ **What it is NOT evidence for.** Not evidence about commercial surgical robots (Raven II is a research platform). Not a demonstration of feedback falsification. Not peer-reviewed in the version read.

**R-CON use (sources only, attributed).** *Shown, by Bonaci et al. (2015, preprint) on the Raven II research robot:* command packets were accepted from any source, allowing takeover and single-packet emergency stops. *Argued by them:* altering the video or haptic feedback a surgeon sees would be harder to detect; authenticating every packet should be the minimum.

## Open questions

- **Was a peer-reviewed version published?** Not found in the arXiv record; not searched further.
- **Has the Interoperable Telesurgery Protocol added authentication since?** Not checked.

## Child links to follow

- King et al., *Preliminary Protocol for Interoperable Telesurgery* (ICAR 2009), the protocol attacked.
- Lee and Thuraisingham, *Cyberphysical Systems Security Applied to Telesurgical Robotics* (2012), which proposed TLS for it.
