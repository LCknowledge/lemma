---
node: mayoral-vilches-cybersecurity-ai-automation-autonomy-2025
cluster: embodied-agent-compromise
themes: [ai-control, threat-models]
status: analyzed
title: "Mayoral-Vilches, 2025 (preprint essay): borrowing the robotics distinction between automation and autonomy, proposes six levels of autonomy for AI security tools, places the best current systems (including the author's own CAI) at Levels 3 to 4, says human oversight remains essential, and warns against 'marketing hyperbole'; three months later the same author's humanoid report concluded that 'only Cybersecurity AIs can defend against Cybersecurity AIs'"
author: "Víctor Mayoral-Vilches (Alias Robotics)"
url: https://arxiv.org/abs/2506.23592
source_type: paper
date_published: 2025-06-30
date_captured: 2026-10-04
epistemic_status: "**Preprint, not peer-reviewed; a position essay** (arXiv:2506.23592 v1, 30 June 2025). **Read in full from the arXiv PDF, 8 pages** (4,189 words, extracted with pypdf; sha256 of the PDF begins `456e58a84eca6163`). **Every quotation below was machine-checked against the extracted text.** ⚠ **Single author, whose company builds the CAI framework the essay places at Level 4**; it argues by definition and example, with no experiment. Its account of XBOW rests on XBOW's blog and press coverage, which were not read. ⚠ Minor internal slips: Section 5 cites the levels as 'Table 2' when they are Table 1, and Level 2's example is cited as [6] in the table and [11] in the text."
relevance: "PC-53, a child link of [[mayoral-vilches-humanoid-cybersecurity-g1-2025]]. Read to weigh that report's framing: the same author, three months earlier, argues for human oversight and against overclaiming autonomy, which bears directly on the humanoid report's 'only AI can defend' conclusion. It also states an auditability requirement for AI agents that matches this corpus's concerns."
parents: [mayoral-vilches-humanoid-cybersecurity-g1-2025]
children: [mayoral-vilches-cai-cybersecurity-ai-2025]
cite_authors: "Mayoral-Vilches, V."
cite_year: 2025
cite_title: "Cybersecurity AI: The dangerous gap between automation and autonomy"
cite_container: "arXiv"
cite_identifier: "arXiv:2506.23592"
cite_doi: "10.48550/arXiv.2506.23592"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Cybersecurity AI: The Dangerous Gap Between Automation and Autonomy

## Summary

**A short essay by a roboticist who builds AI security tools**, arguing that the security industry blurs "automated" and "autonomous". Adapting the six driving-automation levels (SAE J3016), it proposes Levels 0 to 5 for AI in security testing and places today's most capable systems at Levels 3 to 4: they plan, scan and exploit, but humans still review, decide and take responsibility. **No system is at Level 5.**

## Key claims (with quotes)

**1. The distinction.** *"Automation extends human capability through programmed rules, while autonomy requires the system to exhibit agency – to make choices based on understanding, not just pattern matching."* And the risk of blurring it: *"When organizations deploy “autonomous” tools that are actually automated, they may reduce human oversight precisely when it’s most needed."*

**2. The levels, and where the author's own tool sits.** *"Current “autonomous” pentesters operate at Level 3-4"*; of CAI, the author's own framework: *"Yet even we describe it as “semi-autonomous” in practice, because strategic human insight is still required in complex scenarios."* Level 5 *"may remain theoretical – a north star for research rather than a practical goal."*

**3. Human oversight is the conclusion.** *"The path forward requires precise terminology, transparent capabilities disclosure, and human-AI partnership—not replacement."* And: *"I also believe we owe the community clarity, not marketing hyperbole."*

**4. Transparency means logs.** In the essay's table of challenges to autonomy claims: *"True transparency requires complete and reproducible logs, agent thought processes, and validator outputs"*. **An auditability requirement for AI agents, stated by a builder of them.**

## Relevance to indelible

⭐ **A check on the humanoid report's framing.** Three months after this essay, [[mayoral-vilches-humanoid-cybersecurity-g1-2025]] concluded that *only* AI security agents can defend against AI-driven attacks, that human teams cannot match their speed, and described its agent as operating autonomously from inside the robot. **This essay, by the same author, argues the opposite emphasis**: human oversight remains essential, the best tools are semi-autonomous, and overclaiming autonomy is dangerous. **The two are not formally contradictory** (one is about current capability, the other about an arms race), **but the humanoid report's strongest conclusion should be read against the author's own earlier caution** (our reading).

⭐ **Reproducible logs as the standard for trusting an agent** (Key claim 4) is the corpus's own position applied to AI agents: an agent's claimed result is checkable only through a complete record of what it did. The essay asks for that record; it does not say how to make one tamper-evident.

⛔ **What it is NOT evidence for.** No measurement of any tool's capability. Not about robots, except by analogy. Its characterization of XBOW rests on sources not read here.

**R-CON use.** Not needed for the perception or embodied findings. **Useful only as context when citing the G1 report's "only AI can defend" framing.**

## Open questions

- ~~**The CAI paper itself**~~ **Read 4 October 2026: see [[mayoral-vilches-cai-cybersecurity-ai-2025]].** Its tables qualify the claims this essay relies on: humans were faster on 10 of 11 full Hack The Box machines, the competition ranks are three-hour snapshots, and the bug bounties were mostly not accepted.

## Child links to follow

- Mayoral-Vilches et al., *CAI: An open, bug bounty-ready cybersecurity AI*, arXiv:2504.06017 (2025).
