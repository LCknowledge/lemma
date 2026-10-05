---
node: maggi-dds-protocol-security-analysis-2022
cluster: embodied-agent-compromise
themes: [threat-models, sensor-root-of-trust, model-supply-chain]
status: analyzed
title: "Maggi et al. (Trend Micro, TXOne, ADLINK, Alias Robotics), A Security Analysis of the Data Distribution Service (DDS) Protocol (2022): the middleware under ROS 2, used from robots to air-traffic control, had 13 CVEs across six implementations plus a flaw in the standard; over 600 DDS services answered from the public internet in 34 countries; and the standard's discovery data is unauthenticated 'even with DDS Security'. A network-level crash left a ROS 2 robot blind to obstacles, in simulation and on a small physical robot"
author: "Federico Maggi, Rainer Vosseler, Mars Cheng, Patrick Kuo, Chizuru Toyama, Ta-Lun Yen, Erik Boasson, Víctor Mayoral Vilches"
url: https://documents.trendmicro.com/assets/white_papers/wp-a-security-analysis-of-the-data-distribution-service-dds-protocol.pdf
source_type: org-site
date_published: 2022-04-19
date_captured: 2026-10-04
epistemic_status: "**An industry research report, not peer-reviewed; published by a security vendor that also sells the intrusion-prevention rule it recommends** (Trend Micro / TXOne). Co-authored by one of DDS's core developers (ADLINK) and by the author of [[mayoral-vilches-offensive-robot-cybersecurity-thesis-2025]], which summarizes it as its reference [97]. Read: the PDF from Trend Micro's document server, 55 pages, extracted with pypdf (15,722 words; sha256 begins `326cf8fe5cbc8483`). **Read in full except Section 5 (research methodology and fuzzing internals, pp. 31-48), which was skimmed and is not quoted**, per the standing direction for this cluster. The PDF prints no date; **`date_published` is that of Trend Micro's announcing blog post (19 April 2022), which names the paper and links it**; the work was presented at Black Hat Europe in November 2021 (its reference 4). **Every quotation was machine-checked against the extraction.** No addresses, payloads or procedures are reproduced. A fixed PDF, so no web snapshot is needed."
relevance: "PC-53 follow-on: the primary behind the thesis's DDS exposure figures and the structural reason behind the Go2 bus finding in [[laflamme-unitree-go2-rce-cves-2026]]. Of direct interest to the family's thesis: the robot middleware's own security extension leaves part of the system's self-description unauthenticated."
parents: [mayoral-vilches-offensive-robot-cybersecurity-thesis-2025]
children: []
cite_authors: "Maggi, F., Vosseler, R., Cheng, M., Kuo, P., Toyama, C., Yen, T.-L., Boasson, E., & Mayoral Vilches, V."
cite_year: 2022
cite_title: "A security analysis of the Data Distribution Service (DDS) protocol"
cite_publisher: "Trend Micro Research"
cite_url: "https://documents.trendmicro.com/assets/white_papers/wp-a-security-analysis-of-the-data-distribution-service-dds-protocol.pdf"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# Maggi et al.: A Security Analysis of the Data Distribution Service (DDS) Protocol (2022)

## Summary

**DDS (Data Distribution Service) is a standard publish-and-subscribe message bus that lets sensors, controllers and actuators exchange data without central coordination.** It is the default middleware of ROS 2, the common software base for robots, and the report lists uses in air-traffic control, rail, energy, healthcare and defense. Trend Micro, TXOne, ADLINK and Alias Robotics fuzzed six DDS implementations, examined the standard, scanned the internet for exposed DDS services, and showed the effect on a robot. Read for one question: can the parts of a robot trust what they hear from each other?

## Key claims (with quotes)

**1. Vulnerabilities in the implementations and the standard.** *"13 were given new CVE IDs (in November 2021) from the six most common DDS implementations, plus one vulnerability in the standard specifications."* They are memory-safety and parsing flaws in network packet handling and in configuration (XML) file handling, plus a protocol-level traffic-amplification flaw. *"As DDS is the default middleware of ROS 2, all the vulnerabilities we discovered also affect ROS 2"*.

**2. Unauthenticated by design, even with security on.** On the discovery protocol: *"Confidentiality and authenticity for this data is not protected even with DDS Security, making it possible for an attacker to spoof the information."* And: *"discovery must be possible even if DDS Security extension is present, which makes DDS easily discoverable."* The report cites earlier work: *"In 2018, another demonstration showed that the default and most common settings of the DDS security extension do not prevent a malicious DDS entity to act as a man-in-the-middle within a DDS network."*, and of DDS Security 1.1: *"This was possible because the cryptographic parameters are exchanged in cleartext during the handshake phase"* (CVE-2019-15135).

**3. Exposed on the internet.** *"By measuring the exposure of DDS services, in one month we found over 600 distinct public-facing DDS services in 34 countries affecting 100 organizations via 89 internet service providers (ISPs)."* This matters because *"These are considered significantly dangerous because DDS is not supposed to be deployed on public-facing endpoints."* Leakage: *"Almost 63% of the publicly accessible endpoints exposed at least one private IP"*. The authors limited themselves: *"We decided to avoid any deeper scanning that could potentially show the said information for legal and ethical matters"*.

**4. Supply-chain weaknesses around DDS.** A vendor's build system: *"we found that one of the DDS developers left their custom CI/CD environment fully exposed to the internet with default credentials."* A source repository: *"we encountered an exposed source-code repository hosting a proprietary implementation of DDS."* An abandoned dependency: *"and one implementation using an XML library unmaintained since 2010 (CVE-2021-38437)."*, with the general rule *"The mere use of an unmaintained component is a weakness, especially if that component carries known vulnerabilities."*

**5. The robot consequence: blind, not hijacked.** In a simulated ROS 2 robot and then on a small physical one (TurtleBot3), a crafted network packet crashed the DDS layer: *"The Lidar sensor is still sending information about obstacles, but this is not delivered in time (if at all), causing the control loop to miss deadlines."* and *"When we exploit CVE-2021-38435, the RTI Connext DDS node crashes and causes the ROS 2 node to crash as well."*

**6. Security costs time, and some systems will not pay it.** *"We recommend never exposing a DDS endpoint unless necessary and securing it with DDS Security in those cases."* But: *"We are aware that adding a security layer like a simple VPN (not recommended) or the DDS Security extension (recommended) implies even higher overheads, which are unacceptable in certain scenarios."*, and *"Despite all the optimization, time-critical applications require stripped-down versions of DDS to meet deadlines, as confirmed by developers and technologists working in the air-traffic-control and autonomous-driving fields."*

**7. Internal inconsistencies** (our observations). (a) "13 new CVE IDs" is stated and Table 4 lists 13, but the text names a fourteenth, CVE-2021-38437. (b) *"These vulnerabilities have been patched or mitigated by the vendors since we reported them."*, while the report's own Table 6 marks two GurumDDS CVEs (CVE-2021-38423, CVE-2021-38439) "Unpatched".

## Relevance to indelible

⭐⭐ **A machine's internal bus that cannot authenticate its own members.** The standard under ROS 2 leaves discovery, the step in which participants announce who they are, unauthenticated even with its security extension enabled (Key claim 2), and in many deployments the extension is off entirely ([[laflamme-unitree-go2-rce-cves-2026]]). **A sensor reading's provenance inside a robot therefore cannot rest on the bus alone** (our reading): anything that can speak on the network can claim to be a participant. This is the internal counterpart of the external spoofing mapped in [[xu-sok-sensor-spoofing-robotic-vehicles-2023]].

⭐ **The security-versus-deadline trade is stated by practitioners, not just theorists** (Key claim 6). It qualifies the thesis node's benchmark, where DDS Security added a fraction of a millisecond on average ([[mayoral-vilches-offensive-robot-cybersecurity-thesis-2025]], Key claim 10): averages do not answer whether a hard deadline is met. **"Default-off" is partly a timing decision, not only negligence** (our synthesis of the two sources).

⭐ **Same failure classes as the rest of the cluster**: default credentials, unmaintained components and an implicitly trusted network ([[quarta-industrial-robot-controller-security-sp-2017]], [[mayoral-vilches-humanoid-cybersecurity-g1-2025]]).

⛔ **What it is NOT evidence for.** Not evidence that any real deployed robot was attacked; the physical demonstration is a small lab robot. Not evidence that the 600 exposed services were vulnerable: version data was often absent and the authors deliberately did not probe further. Not peer-reviewed; the publisher sells the mitigation it recommends.

**R-CON use (sources only, attributed).** *Said, by Maggi et al. (Trend Micro et al., 2022):* 13 CVEs across six DDS implementations plus one in the standard; over 600 public-facing DDS services in 34 countries in one month; DDS discovery data is unauthenticated "even with DDS Security". **Cite the CVE records or CISA advisory ICSA-21-315-02 for individual vulnerabilities.**

## Open questions

- **Has the OMG DDS or DDS Security specification since authenticated discovery?** Not checked.
- **CISA advisory ICSA-21-315-02** (cited by the report). Not read.
- **The 2018 man-in-the-middle demonstration** the report cites (its reference 67). Not read.

## Child links to follow

- CISA, ICS Advisory ICSA-21-315-02, *Multiple Data Distribution Service (DDS) Implementations*.
- OMG, *DDS Security* specification v1.1.
