---
node: owasp-llm-excessive-agency-prompt-injection-2025
cluster: consent-and-contribution
themes: [ai-control, threat-models]
status: analyzed
title: "OWASP Top 10 for LLM Applications 2025: LLM06 Excessive Agency and LLM01 Prompt Injection"
author: OWASP Gen AI Security Project
url: https://genai.owasp.org/llmrisk/llm062025-excessive-agency/
source_type: org-site
date_published: "2025 list (announced November 2024)"
date_captured: 2026-11-22
epistemic_status: "**Primary: OWASP's own entries, fetched 22 November 2026.** LLM06:2025 Excessive Agency (sha256 prefix a796f1fcd06e24cf): read from its opening through mitigation 7 (complete mediation) and the start of 8. LLM01:2025 Prompt Injection (e1bb89452516d6d4): read from its opening through the mitigation strategies and attack scenarios 1 to 4. **The remaining scenarios and reference lists were not read.** A community security guidance list, not research. Quotations machine-checked against the extracted texts."
relevance: "PC-64 area K (guardrails that stop costly mistakes: confirming before anything is sent, changed or deleted, plus logs; keeping the assistant inside each person's consent settings)."
parents: [model-context-protocol-spec-2026]
children: []
cite_authors: "OWASP Gen AI Security Project"
cite_year: 2025
cite_title: "LLM06:2025 Excessive agency"
cite_container: "OWASP Top 10 for LLM Applications 2025"
cite_publisher: "OWASP Foundation"
cite_url: "https://genai.owasp.org/llmrisk/llm062025-excessive-agency/"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# OWASP on assistants that act: excessive agency and prompt injection

## Summary

**OWASP's 2025 list names the two risks that matter most for CoBuild's conversational CRM.** **Excessive agency**: an assistant given more functions, permissions or autonomy than it needs can do damage whenever the model misbehaves, for whatever reason. **Prompt injection**: text in a message, a web page, a form submission or a document can redirect the model, and OWASP says it is unclear whether any method fully prevents it. **The mitigations are architectural**: least privilege, acting in the user's own context, human approval for high-impact actions, and authorization enforced outside the model.

## Key claims (with quotes)

**1. Excessive agency, defined.** *"Excessive Agency is the vulnerability that enables damaging actions to be performed in response to unexpected, ambiguous or manipulated outputs from an LLM, regardless of what is causing the LLM to malfunction."* *"The root cause of Excessive Agency is typically one or more of: excessive functionality; excessive permissions; excessive autonomy."*

**2. Act in the user's context.** *"Track user authorization and security scope to ensure actions taken on behalf of a user are executed on downstream systems in the context of that specific user, and with the minimum privileges necessary."* A risk example: an extension *"designed to perform operations in the context of an individual user accesses downstream systems with a generic high-privileged identity."*

**3. Human approval for high-impact actions.** *"Utilise human-in-the-loop control to require a human to approve high-impact actions before they are taken."* A risk example: *"an extension that allows a user’s documents to be deleted performs deletions without any confirmation from the user."*

**4. Authorization outside the model.** *"Implement authorization in downstream systems rather than relying on an LLM to decide if an action is allowed or not."*

**5. Narrow tools.** *"Avoid the use of open-ended extensions where possible (e.g., run a shell command, fetch a URL, etc.) and use extensions with more granular functionality."*

**6. Prompt injection, including through outside content.** *"Indirect prompt injections occur when an LLM accepts input from external sources, such as websites or files."* Injections *"do not need to be human-visible/readable, as long as the content is parsed by the model."*

**7. No known complete prevention.** *"Given the stochastic influence at the heart of the way models work, it is unclear if there are fool-proof methods of prevention for prompt injection."*

**8. Mitigations named.** Among them: *"Enforce privilege control and least privilege access"*, *"Require human approval for high-risk actions"*, and *"Segregate and identify external content"*.

## Relevance to indelible

- **For the Hub's assistant, CoBuild's own guardrails (confirm before sending, changing or deleting; logs; undo) are OWASP's mitigation 6 (claim 3), and they are necessary but not sufficient.** The sources add: **act with the requesting person's permissions, never a general admin identity (claim 2); and enforce consent and authorization in the Hub itself, never by asking the model (claim 4).** That is the same conclusion the MCP specification reaches ([[model-context-protocol-spec-2026]], claim 6).
- **Claim 6 is a live threat in a CRM**: the assistant will read form submissions, emails and notes written by anyone. **Any of them could carry instructions.** A contact's note instructing the assistant to export every contact and mail the list out (R1's illustration, not a source's) must not be able to act. **Hence narrow tools (claim 5) and data access released only by consent policy** ([[seal-sui-access-policy-encryption-2026]]): even an injected model cannot read what the person's consent does not release.
- **Claim 7 means the honest design assumption is that the model will sometimes be manipulated.** **The guarantees must come from the system around it**, which is the walk's thesis (trust in function, not in the component's good behavior) applied to the assistant.
- **This also bears on the Steward's C5** (constraining an AI system's actions per transaction; the Steward's reasoning, not a source: `docs/foundation/transcriptions/2026HintonLecturesAndBittensorWhitepaperRead_listening-sessions-analysis.md`): **OWASP's complete mediation (claim 4) is the industry's current form of a per-action constraint**, enforced outside the model. A Hub built this way would be a small, real instance of that idea.

## Open questions

- OWASP's remaining LLM entries relevant to the Hub (sensitive information disclosure, LLM02; system prompt leakage; vector and embedding weaknesses), unread.
- Published evaluations of how often small open-weights models follow injected instructions in tool use.

## Child links to follow

- OWASP Top 10 for LLM Applications 2025, full list.
- OWASP Gen AI exploit round-up, Q1 2026 (incidents mapped to LLM06 and LLM01).

```refs
- key: owasp-llm01-2025-prompt-injection
  authors: OWASP Gen AI Security Project
  title: LLM01:2025 Prompt injection
  year: 2025
  publisher: OWASP Foundation
  url: https://genai.owasp.org/llmrisk/llm01-prompt-injection/
  type: webpage
  status: agent-verified
```
