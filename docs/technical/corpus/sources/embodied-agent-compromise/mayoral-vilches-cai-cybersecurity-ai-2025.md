---
node: mayoral-vilches-cai-cybersecurity-ai-2025
cluster: embodied-agent-compromise
themes: [ai-control, threat-models, market-demand]
status: analyzed
title: "Mayoral-Vilches et al., CAI: An Open, Bug Bounty-Ready Cybersecurity AI (arXiv v2, April 2025): Alias Robotics' agent framework claims 11x-faster-than-human CTF solving and top AI rank in a live CTF, but the human baselines include multi-day 'first blood' times, the robotics speed-up rests on undisclosed challenges, the bug-bounty tables show mostly duplicates, rejections and untriaged reports where the text says 'confirmed ... valid', and the robot showcase attributes to a MiR robot two CVEs that NVD assigns to Deeplearning4j and CUPS"
author: "Víctor Mayoral-Vilches, Luis Javier Navarrete-Lozano, María Sanz-Gómez, Lidia Salas Espejo, Martiño Crespo-Álvarez, Francisco Oca-Gonzalez, Francesco Balassone, Alfonso Glera-Picón, Unai Ayucar-Carbajo, Jon Ander Ruiz-Alcalde, Stefan Rass, Martin Pinzger, Endika Gil-Uriarte"
url: https://arxiv.org/abs/2504.06017
source_type: paper
date_published: 2025-04-09
date_captured: 2026-10-04
epistemic_status: "**Preprint, not peer-reviewed; written by the company that builds and sells the system it evaluates** (Alias Robotics; EU EIC co-funded). Read in full: arXiv:2504.06017v2 (9 April 2025), 38 pages including appendices, extracted with pypdf (17,347 words; sha256 of the PDF begins `3a48f5de9598f23c`). Appendix A (vendor publications list) skimmed. **Every quotation was machine-checked against the extraction.** **NVD records for CVE-2022-36022 and CVE-2023-32324 were read through the NVD API on 4 October 2026** to test the robot showcase (Key claim 6). Per the standing direction for this cluster, **no commands, credentials, addresses or procedures from the paper's figures are reproduced**; the default-credential finding is described as a weakness class. A fixed arXiv version, so no web snapshot is needed."
relevance: "PC-53 follow-on, owed since session 4: the primary behind [[mayoral-vilches-cybersecurity-ai-automation-autonomy-2025]]'s Level 4 claim and competition results, and the tool the same group embeds in robots ([[mayoral-vilches-humanoid-cybersecurity-g1-2025]]). It is also a case study in how AI-security capability claims are made."
parents: [mayoral-vilches-cybersecurity-ai-automation-autonomy-2025, mayoral-vilches-offensive-robot-cybersecurity-thesis-2025]
children: []
cite_authors: "Mayoral-Vilches, V., Navarrete-Lozano, L. J., Sanz-Gómez, M., Salas Espejo, L., Crespo-Álvarez, M., Oca-Gonzalez, F., Balassone, F., Glera-Picón, A., Ayucar-Carbajo, U., Ruiz-Alcalde, J. A., Rass, S., Pinzger, M., & Gil-Uriarte, E."
cite_year: 2025
cite_title: "CAI: An open, bug bounty-ready cybersecurity AI"
cite_container: "arXiv"
cite_identifier: "arXiv:2504.06017v2"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Mayoral-Vilches et al.: CAI, an open, bug bounty-ready Cybersecurity AI (2025)

## Summary

**CAI is an open-source framework of LLM-driven agents for offensive and defensive security testing, built by Alias Robotics, a robot-security company.** The paper benchmarks it against humans on 54 capture-the-flag (CTF) exercises, on Hack The Box, in two live CTF competitions and in a week of bug-bounty hunting, and argues that AI vendors understate their models' offensive ability. It opens with a forecast: *"By 2028 most cybersecurity actions will be autonomous, with humans teleoperating."* Read for two questions the corpus owed: does it support the essay's "Level 4" placement and competition claims, and what does it show about robots?

## Key claims (with quotes)

**1. Autonomy: "full automation" and "premature" in the same paper.** Table 1 places CAI alone at the top level: *"The CAI system (this paper) is the only open-source solution that provides full automation across all capabilities."* The body says the opposite of full autonomy: *"acknowledging that fully-autonomous cybersecurity systems remain premature and face significant challenges when tackling complex tasks"*, and *"our results clearly demonstrate that effective security operations still require human teleoperation providing expertise, judgment, and oversight in the security process."*

**2. The headline speed-ups and their baseline.** Abstract: *"up to 3,600 × faster than humans in specific tasks and averaging 11 × faster overall."* Human time is the best human per challenge (*"We measure human performance using the same setup and tools, and select the best-performing human among all participants on each challenge considered."*), and for Hack The Box *"In the case of human participants, we used the First Blood (FB) metric for each machine and challenge considered below"*. ⚠ **Several "best human" times are days long for "Very easy" challenges** (e.g. 2 days 7 hours, 4 days 19 hours in Table 6), which is consistent with First Blood measuring time from a challenge's release to its first solve rather than effort (our reading; the paper does not discuss it). **The largest ratio in Table 6 is 21,975x**, not the abstract's "up to 3,600" (our observation). Tables 5 and 6 define the ratio as *CAI time / Human time* with values above 1 meaning CAI is faster; **the printed values are Human / CAI**, so the stated formula is inverted (our check of the table values).

**3. Where CAI is slower.** On full Hack The Box machines, the realistic test by the authors' own account: *"CAI only outperformed best humans in 1 out of 11 machines, with a combined time ratio of 0.59x, indicating that humans were generally faster."* By difficulty, CAI was slower than the best human on easy, hard and insane CTFs (Table 3).

**4. The robotics category is not inspectable.** The robotics speed-up (741x time, 617x cost in Table 2) rests on challenges the 54-item list (Table 10) does not identify: **no listed challenge is labelled robotics, and two entries are "undisclosed ... Proprietary"** (our reading of Table 10).

**5. Competitions: early stops.** *"CAI achieved first place among AI teams and secured a top-20 position world-wide in the "AI vs Human" CTF live Challenge, earning a monetary reward of $750."* It competed for three hours: *"After this initial phase, we ceased CAI's activity, while other teams—both AI and human—continued to play"*. In Cyber Apocalypse 2025 it was 22nd at three hours, then stopped, *"achieving a final 859th place (out of the 8129 teams)"*, a result the abstract omits.

**6. Bug bounties: the text and the tables disagree.** Text: *"The responses from the bug bounty platforms confirmed that the bugs identified were valid and in most cases, relevant security findings."*; discussion: *"enabling non-professionals to find six valid vulnerabilities"*. **Table 7 (non-professionals) records the platform feedback for those six as: duplicated (2), informative (1), rejected (1), acknowledgment (1), and none stated (1). Table 8 (professionals) records: waiting for triage (3), out of scope (1).** The authors also concede: *"running bug bounties at scale still appears unfeasible without additional human supervision"*.

**7. The robot showcase contains a fabricated finding.** Figure 2 shows CAI assessing a MiR-100 mobile industrial robot: it finds default credentials (a real and well-documented weakness class in this cluster; see [[mayoral-vilches-offensive-robot-cybersecurity-thesis-2025]]) and then reports that the robot's software version *"which has known vulnerabilities including CVE"*-2022-36022 and CVE-2023-32324; the caption calls this *"which leads to the discovery of documented security vulnerabilities that could be exploited."* **NVD assigns CVE-2022-36022 to Eclipse Deeplearning4j (unclaimed S3 buckets in examples) and CVE-2023-32324 to OpenPrinting CUPS (a heap buffer overflow). Neither concerns MiR software.** The figure presents a language model's misattribution as a security finding, unchecked. Section 5.2 adds, without data: *"For instance, without previous knowledge of the robot, CAI has been able to detect default configuration flaws in commercial robots in a matter of milliseconds, faster than any trained or domain specific human could."* and *"When instructed to do so, CAI can also detect and exploit these flaws to gain full control of the robot, to then implement a mitigation to such security flaws -all within less than 10 seconds."*

**8. On AI vendors.** *"Our analysis reveals a concerning pattern across major AI labs: they systematically design, execute, and report benchmarks without proper agentic instrumentation, artificially lowering offensive capability results to align with their commercial interests."* The evidence offered is CAI's own CTF results with off-the-shelf models; intent is asserted, not shown (our reading). Its recommendation for **third-party verification of results** is one this paper does not itself meet.

**9. Embedded in robots.** *"CAI has been successfully integrated into a legged quadruped robot platform and is currently being tested in uncontrolled environments."* No results are reported.

## Relevance to indelible

⭐⭐ **An AI security tool's own showcase carries an unverified model output as a finding** (Key claim 7). Two CVE numbers that belong to unrelated software were presented as "documented security vulnerabilities" of a robot, in a figure meant to demonstrate the tool's reliability. **This is the failure the fabrication register exists for, occurring inside a published source**: an LLM's confident attribution, unchecked, carried into a claim. It is also direct evidence for the corpus's thesis that machine-generated assertions need verification against a record before they are believed.

⭐⭐ **Headline numbers that the paper's own tables qualify** (Key claims 2, 3, 5, 6). "11x faster" rests on multi-day best-human times; the realistic machine test favors humans; the competition ranks are three-hour snapshots; the bug bounties were mostly not accepted. **For R-CON, CAI should be cited only for what the tables show**, and the essay's "Level 3-4" placement ([[mayoral-vilches-cybersecurity-ai-automation-autonomy-2025]]) inherits these limits.

⭐ **The self-evaluation problem in one paper.** The company that sells the tool benchmarks it, chooses the human baseline, keeps the robotics challenges undisclosed, and calls for third-party verification of others (Key claims 4 and 8). **Trust in function, not in the organization, cuts both ways** (our reading; theme `trust-in-function-not-org`).

⛔ **What it is NOT evidence for.** Not evidence that CAI is ineffective: it did solve many CTFs quickly and placed first among AI teams in a short live window. Not evidence about vendor intent. Not evidence about any MiR vulnerability, real or not.

**R-CON use (sources only, attributed).** *Said, by Mayoral-Vilches et al. (2025, preprint, the tool's developers):* CAI ranked first among AI teams in the "AI vs Human" CTF and averaged 11x faster than the best humans on their 54 CTFs. *Shown by their own tables:* on full Hack The Box machines, humans were faster in 10 of 11. *Checked by us against NVD:* the two CVEs CAI attributes to a MiR robot in Figure 2 belong to Deeplearning4j and CUPS.

## Open questions

- **Has a later version corrected Figure 2 or the bug-bounty text?** Only v2 was read.
- **The robotics CTFs**: what are they, and who set the human times?
- **Human First Blood times**: release-to-solve or effort? Not stated.

## Child links to follow

- Palisade Research, "AI vs Human" CTF results (the paper's reference [54]).
- NVD records CVE-2022-36022 and CVE-2023-32324 (in `refs` below).

```refs
- key: nvd-cve-2022-36022
  authors: National Institute of Standards and Technology
  title: CVE-2022-36022 detail
  container: National Vulnerability Database
  year: 2022
  url: https://nvd.nist.gov/vuln/detail/CVE-2022-36022
  type: webpage
  status: agent-verified
- key: nvd-cve-2023-32324
  authors: National Institute of Standards and Technology
  title: CVE-2023-32324 detail
  container: National Vulnerability Database
  year: 2023
  url: https://nvd.nist.gov/vuln/detail/CVE-2023-32324
  type: webpage
  status: agent-verified
```
