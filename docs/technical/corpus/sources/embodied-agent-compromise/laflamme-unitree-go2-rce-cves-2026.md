---
node: laflamme-unitree-go2-rce-cves-2026
cluster: embodied-agent-compromise
themes: [threat-models, attested-computation]
status: analyzed
title: "Laflamme, 2026, with the NVD records for CVE-2026-27509 and CVE-2026-27510: the Unitree Go2's internal message bus accepted any participant with no authentication, and its program service ran supplied code as root, persistently, from either that bus or a tampered phone database; a community program marketplace was a mass-distribution path; disclosure was coordinated, the vendor patched one CVE, and the other is expected to stay open on the EDU model"
author: "Olivier Laflamme (boschko.ca), with Ruikai (Pwn0); CVE records by VulnCheck (CNA) and NIST NVD"
url: https://boschko.ca/unitree-go2-rce/
source_type: org-site
date_published: 2026-02-26
date_captured: 2026-10-04
epistemic_status: "**Three sources, all read in full.** (1) **The researchers' write-up**, a personal technical blog, dated 26 February 2026 in its header and 27 February in its own timeline; fetched and extracted locally with **code blocks stripped before reading** (5,543 words of prose; sha256 of the HTML begins `558657201d9c856b`). (2) and (3) **The NVD records** for CVE-2026-27509 (status 'Modified') and CVE-2026-27510 (status 'Analyzed'), both published 26 February 2026, read as JSON from the NVD API (sha256 prefixes `d9de15c456489933` and `7eb954dbb5300e5d`). **Every quotation below was machine-checked against the extracted text.** ⚠ **Not peer-reviewed; the vendor's own advisory, if any, was not found or read.** ⚠ **The researchers began from community-jailbroken firmware** and say so (Key claim 6). **Cited live (Steward, 4 October 2026: a source whose cited URL is reachable and shows the substantiating text is kept).** On 4 October 2026 the write-up was re-fetched and the two NVD records re-read through the NVD API; all 18 quotations were found in the live text. No third-party snapshot: the Wayback Machine is not a usable referent (Steward, 4 October 2026). ⚠ **Findings, consequences, disclosure and defenses only**: no topic names, function identifiers, paths, addresses, payloads or procedures are carried here, although the write-up and the NVD descriptions publish several."
relevance: "PC-53. The adjacent primary named in the tracker, and the corpus's only Go2 source with assigned CVEs and a documented vendor response. It shows the action side of an embodied system: what the robot will execute, and on whose say-so."
parents: [unipwn-unitree-disclosure-2025]
children: []
cite_authors: "Laflamme, O."
cite_year: 2026
cite_title: "From DDS packets to robot shells: Two RCEs in Unitree Go2 robot dog"
cite_container: "boschko.ca"
cite_url: "https://boschko.ca/unitree-go2-rce/"
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
cite_archived: "unavailable: the Wayback Machine is not a usable referent (Steward, 4 October 2026); cited live, re-checked 4 October 2026"
---

# From DDS Packets to Robot Shells: Two RCEs in Unitree Go2 Robot Dog (with CVE-2026-27509 and CVE-2026-27510)

## Summary

**Two security researchers bought a Unitree Go2 quadruped and, over about a week in October 2025, found two ways to make it run their own code as root**, each triggered by a button combination on the robot's physical controller and each persisting across reboots. Both run through the same on-robot service, which stores user "programs" (sequences of robot actions) and runs them on a keypress.

**A plain sentence on the middleware, since everything depends on it.** The Go2's internal components talk over DDS, a publish-and-subscribe message bus used widely in robotics (it underlies ROS 2): components publish to named topics and anything subscribed receives the messages. **DDS has an optional security specification; the Go2 did not use it.**

**Level of this node.** The write-up is a full exploit walk-through with proof-of-concept code. This node records the weakness classes, what they allowed, the disclosure history and the defenses implied, and nothing from which the attacks could be reproduced.

## Key claims (with quotes)

**1. The message bus trusts every participant (CVE-2026-27509).** *"DDS has no built-in authentication in the default configuration. The DDS Security specification (DDS-Sec) exists, but it's not implemented on the Unitree Go2."* The design assumption, in the researchers' words: *"The critical security assumption is that all participants on the DDS network are trusted."* NVD classifies it as CWE-306, missing authentication for a critical function, and describes it as exploitable by *"A network-adjacent, unauthenticated attacker"*. **Scored 8.0 (CVSS 3.1) and 8.5 (CVSS 4.0) by VulnCheck**, the CNA, with an adjacent-network attack vector.

**2. Then no authorization, no validation, root execution.** Per the write-up, the program service routes each message by a function selector *"without ever checking if the sender has permission to invoke that function"*, writes supplied code to disk *"without any validation"*, binds it to a controller button, and runs it as root with *"No restrictions, no timeouts, no resource limits."* **Four missing controls in sequence**: authentication of the sender, authorization of the request, validation of the content, and privilege separation for what runs.

**3. The phone is trusted too (CVE-2026-27510).** When the vendor's next firmware hid the bus topics, the researchers reached the same service from the other side. NVD: the robot's service *"executes the supplied Python as root without integrity verification or content validation"*, so someone who can alter the program records stored by the Android app can have their code run on the robot. NVD classifies it as CWE-345, insufficient verification of data authenticity. **VulnCheck scored it 9.6 and NVD 8.8 (CVSS 3.1)**; the two disagree on scope, not on the attack vector.

**4. The marketplace is a distribution channel.** Users can publish programs to a community hub for others to download. NVD: *"a malicious program shared through the application's community marketplace can result in arbitrary code execution on any robot that imports and runs it."* The researchers: *"There's a social and marketplace angle to this vulnerability that carries real mass compromise opportunities."* ⚠ They did not get a malicious program through the marketplace's review; a submission under review could not be downloaded by anyone, so **the mass-compromise path is argued from the design, not demonstrated.**

**5. Hiding is not authenticating.** The vendor's firmware V1.1.11 stopped advertising the bus topics, which broke the first attack on the consumer model. The researchers checked whether this was real protection: *"DDS encryption simply wasn't in the release."* **Discovery was suppressed; authentication was still absent**, and the EDU model of the same firmware remained exploitable.

**6. Caveats the researchers state.** They began from a community jailbreak to get a root shell for analysis, and *"This created uncertainty when reporting to the Unitree security team, as we couldn't definitively distinguish between vulnerabilities present in stock firmware versus those potentially introduced by patched/jailbroken binaries."* The vendor later reproduced both on stock versions (Key claim 7). On scope: *"This is not an exhaustive list & we did not have access to every firmware version or hardware model."* Their demonstration connected the robot directly to their own network; *"In the wild, the access point is the more realistic vector where the Go2 network is auth-gated only by a broadcasted password protected SSID."*

**7. Disclosure: coordinated, and the vendor engaged.** From the write-up's timeline: first contact 29 October 2025; the vendor's security team reproduced the bus attack on 10 November and the phone-database attack on 18 November; the vendor opened a disclosure program on 19 November; CVEs were reserved through VulnCheck on 20 February 2026 after an earlier CNA attempt; then *"Unitree pushed OTA patches in V1.1.13 to address CVE-2026-27510 & they've implemented strict review criteria's to vet uploaded marketplace scripts."* For the other: *"CVE-2026-27509 will likely not be addressed in EDU versions due to the nature and requirements of that offering, though this is subject to change."* The researchers credit the vendor: *"their teams always responded promptly and respected our work as security researchers."* ⚠ **The researchers did not retest the patch**, and the timeline also records their private report being redistributed outside the vendor without consent during disclosure.

**8. The two records disagree on affected versions, slightly.** NVD gives CVE-2026-27509 as V1.1.7 to V1.1.9 and V1.1.11 (EDU), matching the write-up; for CVE-2026-27510 NVD says *"versions 1.1.7 through 1.1.11"*, where the write-up lists V1.1.7, V1.1.8, V1.1.9 and V1.1.11. The difference is whether V1.1.10 is included; neither source says it was tested.

## Relevance to indelible

⭐⭐ **The action side of the same gap.** The perception nodes in this walk show sensors whose outputs carry no proof of origin. **This shows the matching failure on the action side: a robot that executes whatever reaches its bus or its phone app, with no proof of who sent the command, whether they were allowed to, or whether the code is what its author wrote.** Both CWEs name it directly: missing authentication (CWE-306) and insufficient verification of data authenticity (CWE-345).

⭐ **Logs are not a record.** The researchers observe, of the first attack, that *"the robot has logged your attack twice in different formats"*. The robot kept a log; the log could not say who sent the command, and nothing about it was protected from the root-level code that the attack then ran. **Our reading, not the source's claim:** an after-the-fact account of what an embodied system did is only as good as the binding between each action and an authenticated origin, and here there was none.

⭐ **A vendor fix that hid rather than authenticated** (Key claim 5) is a useful case for any threat model: the observable behavior changed, the trust assumption did not.

⛔ **What it is NOT evidence for.** Not peer-reviewed. Not evidence of compromise in the wild, or of a malicious marketplace program reaching users. Not evidence about Unitree's current firmware beyond V1.1.13's patch for CVE-2026-27510, which the researchers did not retest.

**R-CON use (sources only).** *Shown, on one quadruped:* two root code-execution paths, one through an unauthenticated message bus and one through unverified program data from the phone app, both reproduced by the vendor and assigned CVEs. *Argued:* the program marketplace enables mass compromise. *Cite the NVD records for the weakness classes and versions, and the write-up for the disclosure history.*

## Open questions

- **The vendor's own advisory**, if published, and whether V1.1.13 or later adds authentication to the bus or only patches the program path. Unread.
- **Ruikai's companion write-ups** on the other Go2 vulnerabilities the pair found; promised in the post, not located.
- **Relation to [[huang-ten-sins-embodied-ai-security-2025]].** Huang et al. report an unauthenticated local control relay on the same platform; this write-up's bus and program-service findings are different defects of the same class. **Separate teams, same class of weakness.**
- ~~Third-party snapshots of the write-up and both NVD pages~~ Not pursued: cited live under the Steward's ruling of 4 October 2026 (see `epistemic_status`).

## Child links to follow

- The VulnCheck advisories cited by NVD for each CVE.
- Unitree's disclosure program, security.unitree.com, for any published advisory.

```refs
- key: nvd-cve-2026-27509
  authors: National Institute of Standards and Technology
  title: CVE-2026-27509 detail
  container: National Vulnerability Database
  year: 2026
  url: https://nvd.nist.gov/vuln/detail/CVE-2026-27509
  type: webpage
  status: agent-verified
- key: nvd-cve-2026-27510
  authors: National Institute of Standards and Technology
  title: CVE-2026-27510 detail
  container: National Vulnerability Database
  year: 2026
  url: https://nvd.nist.gov/vuln/detail/CVE-2026-27510
  type: webpage
  status: agent-verified
```
