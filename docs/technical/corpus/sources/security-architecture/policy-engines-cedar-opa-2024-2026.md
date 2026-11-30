---
node: policy-engines-cedar-opa-2024-2026
cluster: security-architecture
themes: [ai-control, formal-models]
status: analyzed
title: "Policy checks outside the application: Cedar (Amazon Web Services, OOPSLA 2024), an authorization language proved in Lean and implemented in Rust, and Open Policy Agent (CNCF), a general-purpose policy engine with the Rego language"
author: "Cutler, J. W. et al. (Amazon Web Services); Open Policy Agent project"
url: https://arxiv.org/abs/2403.04651
source_type: paper
date_published: "Cedar paper arXiv 2403.04651 (OOPSLA 2024); OPA documentation current at capture"
date_captured: 2026-11-30
epistemic_status: "**Primary:** *Cedar: A New Language for Expressive, Fast, Safe, and Analyzable Authorization* (arXiv 2403.04651, 39 pages, sha256 prefix cea61af2106da613; read at the abstract); Open Policy Agent's documentation overview (73cb2146ca5ae558; read at its introduction). **Neither was evaluated for use with AI agents by its source**; applying them to agents is R1's reading. Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 5: policy checks outside the model (Cedar and OPA), and permissions per agent."
parents: []
children: []
cite_authors: "Cutler, J. W., Disselkoen, C., Eline, A., He, S., Headley, K., Hicks, M., Hietala, K., Ioannidis, E., Kastner, J., Mamat, A., McAdams, D., McCutchen, M., Rungta, N., Torlak, E., & Wells, A. M."
cite_year: 2024
cite_title: "Cedar: A new language for expressive, fast, safe, and analyzable authorization"
cite_container: "arXiv"
cite_identifier: "arXiv:2403.04651"
cite_url: "https://arxiv.org/abs/2403.04651"
cite_type: preprint
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Cedar and OPA: write who may do what as policy, and let an engine outside the application decide

## Summary

**Both engines take authorization out of application code.** The application, or an AI agent's tool layer, asks the engine "may this principal take this action on this resource?" and enforces the answer. **Cedar** (AWS) is narrow and analyzable: its design allows a sound and complete logical encoding, its properties are proved in the Lean proof assistant, and it is implemented in Rust and open source. **OPA** (a graduated CNCF project) is general: its Rego language can express almost any rule over structured input, across services, Kubernetes and more. **For agents, the point is that the model never holds the decision**: an agent's permissions are a policy the engine checks at every tool call.

## Key claims (with quotes)

**1. Cedar's purpose.** *"Rather than embed authorization logic in an application’s code, developers can write that logic as Cedar policies and delegate access decisions to Cedar’s evaluation engine."*

**2. Cedar is analyzable and proved.** Its design *"enables precise policy analysis, e.g., to ensure that when refactoring a set of policies, the authorized permissions do not change."* *"We have modeled Cedar in the Lean programming language, and used Lean’s proof assistant to prove important properties of Cedar’s design. We have implemented Cedar in Rust, and released it open-source."*

**3. OPA's purpose.** *"OPA decouples policy decision-making from policy enforcement. When your software needs to make policy decisions it queries OPA and supplies structured data (e.g., JSON) as input."*

**4. OPA is general.** *"OPA and Rego are domain-agnostic so you can describe almost any kind of rule in your policies."*

## Relevance to indelible

- **Permissions per agent, enforced outside the model** (claims 1, 3): each agent (a member's assistant, an intake agent, a reporting agent) gets an identity and a policy; the tool layer asks the engine before each call. This is OWASP's "authorization enforced outside the model" made concrete ([[owasp-llm-excessive-agency-prompt-injection-2025]]).
- **Cedar fits the Hub's consent rules better than OPA** (R1's reading): a narrow language whose policies can be analysed ("does this change let anyone new read member data?") suits rules that must be explained to members; OPA suits infrastructure rules.
- **Spending and rate limits are expressible as policy** in either engine when the request carries the amount and count (R1's reading; neither source shows it).

## Open questions

- Cedar's and OPA's use as guards for AI agent tool calls in production (not read).
