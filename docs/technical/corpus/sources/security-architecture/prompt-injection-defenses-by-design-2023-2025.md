---
node: prompt-injection-defenses-by-design-2023-2025
cluster: security-architecture
themes: [ai-control, threat-models]
status: analyzed
title: "Defending AI agents against prompt injection by design: Willison's dual LLM pattern (2023), Google's CaMeL (2025) and Beurer-Kellner et al.'s six design patterns (2025): separate trusted instructions from untrusted data, so untrusted text cannot choose actions"
author: "Willison, S.; Debenedetti, E. et al. (Google, Google DeepMind, ETH Zurich); Beurer-Kellner, L. et al. (Invariant Labs, IBM, EPFL, ETH Zurich, Google, Microsoft and others)"
url: https://arxiv.org/abs/2503.18813
source_type: paper
date_published: "Willison 25 April 2023 (updated 11 April 2025); CaMeL arXiv v2 24 June 2025; design patterns arXiv v3 27 June 2025"
date_captured: 2026-11-30
epistemic_status: "**Primary:** Debenedetti et al., *Defeating Prompt Injections by Design* (arXiv 2503.18813v2, 125 pages, sha256 prefix c3719f6ce73eecf4; read at the abstract, the threat model and explicit non-goals, the user-confirmation passages and the side-channel section); Beurer-Kellner et al., *Design Patterns for Securing LLM Agents against Prompt Injections* (arXiv 2506.08837v3, 32 pages, c202a240f8f03c93; abstract, guiding principle, the six patterns); Willison, *The Dual LLM pattern for building AI assistants that can resist prompt injection* (simonwillison.net, 0459be0e2623af69; read in full). **CaMeL's extracted text runs some words together** (\"proposeCaMeL\"); quotations were chosen from spans without that defect, and its headline figures are given in R1's words. **Case studies and appendices were not read.** Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 5: designs that separate trusted instructions from untrusted input (the dual-model pattern and CaMeL), human approval, and records of every input's source."
parents: [owasp-llm-excessive-agency-prompt-injection-2025]
children: []
cite_authors: "Debenedetti, E., Shumailov, I., Fan, T., Hayes, J., Carlini, N., Fabian, D., Kern, C., Shi, C., Terzis, A., & Tramèr, F."
cite_year: 2025
cite_title: "Defeating prompt injections by design"
cite_container: "arXiv"
cite_identifier: "arXiv:2503.18813"
cite_url: "https://arxiv.org/abs/2503.18813"
cite_type: preprint
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Prompt injection is defended by architecture, not by a better model

## Summary

**Prompt injection is text in an email, web page or document that redirects an AI agent.** The designs read here stop it by structure. **Willison's dual LLM pattern (2023)**: a privileged model takes instructions only from the user and holds the tools; a quarantined model reads untrusted content and has no tools; the quarantined model's output never reaches the privileged one unfiltered. **CaMeL (Google, 2025)** goes further: the trusted query is turned into a program, so **untrusted data can never change what the program does**; each value carries a **capability** recording where it came from and who may see it, and a tool call that would send data where its capability forbids **is stopped for the user to confirm**. It solved 77% of benchmark tasks with provable security against 84% undefended (AgentDojo). **Its own limits**: it does not stop attacks that only change text the user reads, and it is open to side channels. **Beurer-Kellner et al. (2025)** give six patterns under one principle: once an agent has read untrusted input, that input must be unable to trigger any consequential action. **The cost is generality**: each pattern restricts what the agent can do.

## Key claims (with quotes)

**1. The dual LLM pattern.** *"The Privileged LLM is the core of the AI assistant. It accepts input from trusted sources—primarily the user themselves—and acts on that input in various ways."* *"it is absolutely crucial that unfiltered content output by the Quarantined LLM is never forwarded on to the Privileged LLM!"* Willison's own verdict heading: *"This solution is pretty bad"*, updated 11 April 2025: *"CaMeL addresses flaws in this proposal"*.

**2. CaMeL's design.** It *"explicitly extracts the control and data flows from the (trusted) query; therefore, the untrusted data retrieved by the LLM can never impact the program flow."* It uses capabilities *"to prevent the exfiltration of private data over unauthorized data flows by enforcing security policies when tools are called."*

**3. Human approval as the fallback.** *"In a real-world application, executions that violate security policies will not be blocked, but they will require user confirmation."* The user is asked even without an attacker when, for example, a recipient *"does not already have read access to the document."*

**4. CaMeL's stated limits.** *"CaMeL has limitations, some of which are explicitly outside of scope."* It cannot defend against *"text-to-text attacks which have no consequ"*ences for data or control flow (the sentence continues past the quotation). *"We find that CaMeL is vulnerable to side-channel attacks, where an attacker can infer sensitive information by observing the system’s behavior with shared resources"*.

**5. The patterns' principle.** *"once an LLM agent has ingested untrusted input, it must be constrained so that it is impossible for that input to trigger any consequential actions—that is, actions with negative side effects on the system or its environment."* The six: Action-Selector, Plan-Then-Execute, LLM Map-Reduce, Dual LLM, Code-Then-Execute, Context-Minimization. *"These design patterns constrain the actions of agents to explicitly prevent them from solving arbitrary tasks."*

**6. Two of the patterns.** Action-Selector: *"prevent any feedback from these actions back into the agent."* Plan-Then-Execute: *"allow feedback from tool outputs back to the agent, but to prevent the tool outputs from influencing the choice of actions taken by the agent."*

## Relevance to indelible

- **For CoBuild's assistant, the right question is which pattern each task fits**, not which model resists injection (claim 5). Reading a member's message and filing it fits Plan-Then-Execute; sending anything outside fits CaMeL-style capabilities with confirmation.
- **Records of every input's source are CaMeL's capabilities** (claim 2): data tagged with its origin and readers, checked at each tool call. This is the same idea as the Hub's consent records, applied inside the agent.
- **Human approval is the backstop, and it can be overused** (claim 3); a design that asks too often trains people to click yes (R1's reading; no source read measures it).
- **No pattern stops an agent from telling the user something false** (claim 4): output shown to people still needs its sources shown.

## Open questions

- CaMeL's cost in tokens and latency, and whether any production assistant uses it.
- How often users approve requests without reading them.
