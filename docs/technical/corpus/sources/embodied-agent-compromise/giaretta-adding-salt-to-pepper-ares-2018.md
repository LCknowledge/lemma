---
node: giaretta-adding-salt-to-pepper-ares-2018
cluster: embodied-agent-compromise
themes: [threat-models, unforgeability-vs-surveillance]
status: analyzed
title: "Giaretta, De Donno and Dragoni, Adding Salt to Pepper: A Structured Security Assessment over a Humanoid Robot (ARES 2018): on two units of SoftBank's Pepper social robot, credentials crossed the network in clear text, a manual-documented default root password allowed escalation, brute force met no limit, and the control API accepted commands from anyone, giving unauthenticated access to cameras, microphones and motion; certificate validation held"
author: "Alberto Giaretta, Michele De Donno, Nicola Dragoni"
url: https://arxiv.org/abs/1805.04101
source_type: paper
date_published: 2018-08-27
date_captured: 2026-10-04
epistemic_status: "**Peer-reviewed** (ARES 2018, ACM; DOI 10.1145/3230833.3232807). **Read in full from the authors' version on arXiv** (1805.04101v2, 4 July 2018, 8 pages; pypdf, 6,678 words; sha256 of the PDF begins `21cc0459d505a642`), which states it is the author's version and points to the ACM Version of Record; the ACM copy was not fetched (dl.acm.org blocks this environment). `date_published` is the conference date printed on the paper. **Every quotation was machine-checked against the extraction**; one sentence broken by Table 4 at a page boundary is quoted in two parts and marked. Per the standing direction for this cluster, **the default password, file paths and tool settings printed in the paper are not reproduced.** A fixed arXiv version, so no web snapshot is needed."
relevance: "PC-53 follow-on: the primary for most of the Pepper findings in [[surve-sok-humanoid-cybersecurity-2025]], and the earliest structured security assessment of a humanoid robot in the corpus. It shows the same failure classes the cluster finds in 2025 humanoids, seven years earlier."
parents: [surve-sok-humanoid-cybersecurity-2025]
children: []
cite_authors: "Giaretta, A., De Donno, M., & Dragoni, N."
cite_year: 2018
cite_title: "Adding salt to Pepper: A structured security assessment over a humanoid robot"
cite_container: "Proceedings of the 13th International Conference on Availability, Reliability and Security (ARES 2018)"
cite_publisher: "ACM"
cite_doi: "10.1145/3230833.3232807"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Giaretta, De Donno and Dragoni: Adding Salt to Pepper (ARES 2018)

## Summary

**Pepper is SoftBank Robotics' human-shaped social robot, deployed in shops, an airport terminal and homes**, with cameras, microphones, a depth sensor and motorized arms. The authors ran an automated scan and a manual assessment against two research units. Their framing: *"security has been persistently neglected, yet a hacked robot can act as an insider threat in organizations, industries, public spaces, and private homes."* Read for the cluster's question: what does a robot's control interface trust, and who can command it?

## Key claims (with quotes)

**1. Scope, stated as a limit.** *"Please note that the findings of this paper are the result of experiments conducted on two samples of Pepper, provided to two different universities for research purposes. Therefore, we cannot assert that all the results are applicable to every Pepper on the market."*

**2. Credentials in clear text, then root.** The administration page: *"As soon as we opened the web page, we noticed that the communication is established over HTTP, rather than HTTPS."*, so the login was captured on the local network. The same credentials opened SSH, and the root password was a documented default: *"Besides, root password is clearly written in the manual, and even easily guessable"*, with no user-facing way to change it.

**3. No brute-force limit.** *"This experiment clearly shows that no countermeasures to brute-force attacks have been deployed with Pepper."*

**4. The control API trusts anyone.** *"As long as the messages comply to the API, by-design, Pepper accepts packets from whoever sends them."* *"In other words, we found out that anyone can write a simple script that remotely commands Pepper without providing any credential."* The API reaches *"all the sensors, cameras, and microphones included, as well as, all the moving parts"*. Consequences listed include spying, social engineering, factory reset and, as a possibility, *"Hurt people by abruptly moving towards them or grabbing them;"*. The authors call it a design choice, not a bug: *"We cannot define this a security bug, since an authentication process was not designed from the beginning, but"* ... *"rather an intrinsically insecure feature."* *(Split by Table 4 in the source.)*

**5. What held, and what was not shown.** Certificate checks resisted a man-in-the-middle attempt: *"These attempts were unsuccessful. Pepper seems to reject our fake certificates and keeps on refreshing the connection until it gets the correct certificate."* The file-upload weakness was argued, not demonstrated: *"We did not perform a proof-of-concept attack, but it is evident that a malicious attacker can easily leverage this application to attack the machine of the administrator."* Physical harm is listed as a capability of the open API, not demonstrated.

**6. Diagnosis and remedy.** *"With Pepper, it seems that the manufacturer took a device designed to be used as a research framework and made a commercial product out of it."* On incentives: *"Therefore, unless it becomes a characteristic that people ask when they purchase an IoT device, the only way to enforce security is through regulations."* The authors also *"envision a future where the user/password paradigm is abandoned in favor of smarter Access Control (AC) mechanisms, based on blockchain smart contracts."*, citing a startup; this is their suggestion, not a tested design.

## Relevance to indelible

⭐⭐ **Seven years before the Unitree findings, the same class.** A research framework sold as a product, with a control interface that authenticates nobody (Key claims 4 and 6), is what [[laflamme-unitree-go2-rce-cves-2026]], [[mayoral-vilches-humanoid-cybersecurity-g1-2025]] and the DDS work ([[maggi-dds-protocol-security-analysis-2022]]) find in 2021 to 2026. **The cluster now spans 2017 to 2026 with one recurring finding: robot command channels assume that anything able to reach them is legitimate** (our synthesis across sources; see also [[quarta-industrial-robot-controller-security-sp-2017]]).

⭐ **A robot as a sensor platform anyone can read.** Unauthenticated access to a social robot's cameras and microphones (Key claim 4) makes it a surveillance device for whoever is on the network, the `unforgeability-vs-surveillance` tension from the other side: here the problem is not too much attestation but none.

⛔ **What it is NOT evidence for.** Not evidence about current Pepper software (2018, two research units). Not a demonstration of physical harm or of the upload attack. Not evidence for the blockchain access-control suggestion, which is untested.

**R-CON use (sources only, attributed).** *Shown, by Giaretta et al. (ARES 2018), on two Pepper units:* the robot's API accepted remote commands with no authentication, reaching its cameras, microphones and motion; admin credentials crossed the network unencrypted.

## Open questions

- **Did SoftBank change the API's authentication in later NAOqi releases?** Not checked.
- **IOActive, *Hacking Robots Before Skynet* (2017)**, which the paper cites as covering Pepper among other robots. Not read.

## Child links to follow

- Cerrudo and Apa, IOActive, *Hacking Robots Before Skynet* (2017).
