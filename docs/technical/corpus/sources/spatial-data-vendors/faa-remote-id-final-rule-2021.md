---
node: faa-remote-id-final-rule-2021
cluster: spatial-data-vendors
themes: [regulatory, threat-models]
status: analyzed
title: "FAA, Remote Identification of Unmanned Aircraft, final rule, 2021: U.S. drones must broadcast their identity, position and their operator's position in the open, once a second, on consumer radio bands; the FAA forbids encrypting the broadcast, dropped its proposed cybersecurity requirement on the ground that broadcasting 'does not raise cybersecurity concerns', and adopted no requirement that a receiver can verify who sent a message"
author: "Federal Aviation Administration, U.S. Department of Transportation"
url: https://www.govinfo.gov/content/pkg/FR-2021-01-15/pdf/2020-28948.pdf
source_type: article
date_published: 2021-01-15
date_captured: 2026-10-04
epistemic_status: "**Primary: a final rule of a U.S. federal agency** (86 FR 4390-4513, 15 January 2021; FR Doc. 2020-28948; Docket FAA-2019-1100; RIN 2120-AL31; effective 16 March 2021, operator compliance 16 September 2023). **Read from the official govinfo PDF, 124 pages** (133,101 words extracted with pypdf; sha256 of the PDF begins `1c462ab1eb452902`). ⚠ **A scoped read, stated exactly**: R1 read in full the executive summary and table of contents; Section VII.A (elimination of the network requirement) with its comments and responses; Section VIII.A.2 (control station location, including encryption); Sections VIII.B.4 to VIII.B.12 (self-test, tamper resistance, connectivity, error correction, interference, message broadcast, interoperability, cybersecurity, other performance requirements); the law-enforcement-access comments in Section XI.B; and the regulatory text of §§ 89.305 to 89.320 and the opening of subpart E. **Not read**: registration, FAA-recognized identification areas, design and production, ADS-B, environmental and economic analyses, and most of the privacy discussion. Sections were located by searching the full text for spoofing, encryption, authentication, tamper, integrity and cybersecurity. **Every quotation below was machine-checked against the extracted text, and each carries a pinpoint (86 FR page and preamble section, or the CFR section) so a reader can go straight to it.** ⚠ **The rule as published in 2021; later amendments, accepted means of compliance (such as ASTM F3411) and litigation were not read.**"
relevance: "PC-49 (drone identification rules). The clearest public statement in the corpus of a regulator deliberately choosing an unauthenticated, unencrypted broadcast for an identity-and-location signal, and saying why. Every drone in U.S. airspace now announces who and where it is in a form any receiver can read, and nothing in the rule lets a receiver confirm the announcement is true."
parents: []
children: []
cite_authors: "Federal Aviation Administration"
cite_year: 2021
cite_title: "Remote identification of unmanned aircraft"
cite_container: "Federal Register"
cite_volume: "86"
cite_issue: "10"
cite_pages: "4390-4513"
cite_identifier: "FR Doc. 2020-28948; Docket No. FAA-2019-1100; 14 CFR part 89"
cite_type: legal
cite_status: agent-verified
cite_provenance: external
---

# Remote Identification of Unmanned Aircraft (Final Rule)

## Summary

**Remote ID is a "digital license plate" for drones.** The rule calls it *"the capability of an unmanned aircraft in flight to provide certain identification, location, and performance information that people on the ground and other airspace users can receive."* (86 FR 4391, § I) From September 2023, almost every drone flying in U.S. airspace must broadcast a unique identifier, its own position, altitude and velocity, its operator's position (or, for add-on modules, its take-off point), a time mark and an emergency status, at least once a second, on unlicensed radio bands that ordinary phones can receive.

**The rule began as broadcast plus internet reporting and ended as broadcast only.** The FAA dropped the proposed requirement to report through internet service providers after public comment, and with it the cybersecurity requirement attached to that path.

## Key claims (with quotes)

**1. Open by design; encryption forbidden.** On control-station location: *"The FAA does not intend to limit who can receive the broadcast messages, and allowing encryption of certain message elements would limit who can receive the broadcast messages only to those with the capability to decrypt the messages."* (86 FR 4419, § VIII.A.2) And: *"Allowing encryption is inconsistent with the FAA’s policy that the remote identification message elements should be publicly available information."* (86 FR 4419, § VIII.A.2) Then flatly: *"the FAA clarifies that encryption of the required message elements is not permitted."* (86 FR 4428, § VIII.B.10) The FAA also cites cost: *"encryption key management could require standard remote identification unmanned aircraft, broadcast modules, and authorized receivers to have internet connectivity and specialized software, increasing the cost of this rule and potentially creating cybersecurity vulnerabilities."* (86 FR 4419, § VIII.A.2)

**2. The cybersecurity requirement was removed.** *"the FAA believes that with the removal of the internet connectivity requirement, cybersecurity requirements for the broadcast functionality are no longer warranted."* (86 FR 4429, § VIII.B.11) And: *"the FAA agrees with the FPFVC that broadcasting the message elements does not raise cybersecurity concerns."* (86 FR 4429, § VIII.B.11) (The rule spells the commenter's acronym two ways, FPVFC and FPFVC; quoted as printed.)

**3. Authenticity was proposed by commenters and not adopted.** Among suggested requirements, *"Airbus UTM suggested minimum performance requirements for the remote identification broadcast to include range, reliability, and authenticity."* (86 FR 4429, § VIII.B.12) Another commenter proposed a protocol *"intended to satisfy several requirements including, but not limited to, verifying that messages are from the stated sender"* (86 FR 4429, § VIII.B.12). The FAA's answer to the suggested additions: *"the performance requirements as finalized meet the needs of remote identification while remaining sufficiently performance-based to allow for technological innovation."* (86 FR 4429, § VIII.B.12) **The regulatory text (§ 89.310) contains no authentication requirement**; its integrity-related requirements are self-test, tamper resistance, error correction and non-interference.

**4. Spoofing was raised in comment.** *"Other commenters expressed concerns about someone hacking a Remote ID USS or spoofing broadcast remote identification to make it appear erroneously as if there are UAS in flight."* (86 FR 4406, § VII.A.2) Wireless-industry commenters favoured the network path for *"greater security than broadcast on unlicensed frequencies, encryption"* (86 FR 4408, § VII.A.2) and *"device authentication to support positive identification"* (86 FR 4408, § VII.A.2). **No response in the sections read addresses broadcast spoofing directly.**

**5. Tamper resistance is a design duty, loosely defined.** The rule requires the aircraft be *"designed and produced in a way that reduces the ability of a person to tamper with the remote identification functionality."* (14 CFR 89.310(d), 86 FR 4507) The FAA's example of compliance: *"The FAA envisions industry will find ways to comply without increasing the weight or cost significantly (for example, anti-tamper stickers)"* (86 FR 4426, § VIII.B.5).

**6. What the broadcast must achieve.** Position within 100 feet with 95% probability, at least one message per second, no more than one second from measurement to broadcast, using *"a non-proprietary broadcast specification and using radio frequency spectrum compatible with personal wireless devices in accordance with 47 CFR part 15"* (14 CFR 89.310(g), 86 FR 4507). The FAA accepts the trade: *"the use of part 15 devices for remote identification broadcasts may result in reduced distance and reliability as compared to solutions leveraging licensed spectrum."* (86 FR 4428, § VIII.B.9)

**7. Why broadcast, in the FAA's words.** *"Broadcast remote identification does not rely on internet availability, and is a secure method that is less susceptible to widespread failure caused by malicious actors or systems outages."* (86 FR 4409, § VII.A.2)

## Relevance to indelible

⭐⭐ **A regulator chose readability over verifiability, on the record.** The FAA wanted any phone to be able to read a drone's identity and location, and it judged that encryption would defeat that. **But openness and authenticity are different properties**: a message can be readable by everyone and still carry proof of who sent it. The rule does not ask for that proof. Commenters asked for authenticity, and the rule did not adopt it. **What the FAA built is a public assertion channel**: every drone states who and where it is, and receivers have to take the statement on trust.

⭐ **The FAA's security reasoning is about availability, not integrity.** Its stated reason that broadcast is "secure" is that it is *"less susceptible to widespread failure"* (86 FR 4409, § VII.A.2), a statement about outages. The question of a false broadcast, raised in comments, is not answered in the sections read. **That gap is a finding about the rule, not a claim that Remote ID has been spoofed in practice; no source read here shows that.**

⛔ **What it is NOT evidence for.** Not the technical content of the broadcast standard (ASTM F3411 and other accepted means of compliance were not read); not EU or other jurisdictions' rules; not any demonstrated attack.

**R-CON use (sources only).** *Said, by the FAA:* encryption of Remote ID messages is not permitted; cybersecurity requirements for the broadcast are not warranted; broadcast is secure in being resistant to widespread failure. *Not adopted:* commenters' proposals for authenticity and sender verification. *Left open:* how a receiver should treat a false broadcast.

## Open questions

- **ASTM F3411** (the consensus standard the FAA later accepted as a means of compliance, per the Federal Register notices of 2022 and 2023) is the technical layer; whether it offers optional authentication is unread here. Paywalled; a Steward unblock if needed.
- **The EU's regime** (EASA notes in the rule that broadcast is mandatory in the EU) for comparison.
- **Litigation over the rule** was not read and is not characterized here.
- **The remaining sections of the rule**, particularly privacy (Section X), were not read; nothing here should be cited as the rule's full position on privacy.

## Child links to follow

- Accepted Means of Compliance notices: 87 FR 49520 (11 August 2022) and 88 FR 77895 (14 November 2023).
- Notice of proposed rulemaking: 84 FR 72438 (31 December 2019), for the proposed cybersecurity requirement as originally written.
