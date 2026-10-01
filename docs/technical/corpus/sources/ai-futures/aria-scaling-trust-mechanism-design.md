---
node: aria-scaling-trust-mechanism-design
cluster: ai-futures
themes: [coordination-theory, ai-control, verification-rnd]
status: analyzed
title: "ARIA Scaling Trust, Benchmarking Automated Mechanism Design"
author: Samuele Marro, Angelo Huang, Emanuele La Malfa (ARIA-funded)
url: https://aria.org.uk/insights/benchmarking-automated-mechanism-design
source_type: article
date_published: "2026 (ARIA insight)"
date_captured: 2026-07-24
epistemic_status: primary ARIA-published insight on funded exploratory work; capability claims are demonstration-level (proof-of-concept), not benchmarked at scale.
relevance: the adjacent ARIA programme (Scaling Trust) that is the explicitly OUT-OF-SCOPE neighbour of the Trust (Everything, Everywhere) seed indelible is applying to; a boundary marker, plus signal on ARIA's demonstration-first aesthetic and on automated mechanism design as a verification-adjacent field.
parents: [redwood-ai-control]
children: [redwood-ai-control]
cite_authors: Marro, S., Huang, A., & La Malfa, E.
cite_status: agent-verified
cite_year: 2026
cite_title: "Scaling trust: Benchmarking automated mechanism design"
cite_publisher: Advanced Research and Invention Agency
cite_type: webpage
cite_provenance: external
---

# ARIA Scaling Trust, Benchmarking Automated Mechanism Design

## Summary

An ARIA "insight" describing funded exploratory work on **automated mechanism design**: LLM agents that autonomously negotiate, draft, and enforce binding agreements, translating contracts into smart contracts deployable on blockchains and setting up enforcement without human intervention. It belongs to ARIA's **Scaling Trust** programme, whose goal is securing multi-agent co-ordination. Captured here because it is the *adjacent, out-of-scope* programme to the Trust (Everything, Everywhere) opportunity seed indelible is pursuing.

## Key claims (with quotes)

- Framing: "To help us shape the development of our Scaling Trust programme, we funded a series of short, exploratory research projects."
- Capability demonstrated: "agents can enforce agreements by implementing them as smart contracts. By writing agreements in a programming language and deploying them on blockchains, they can set" [enforcement]; "agentic negotiation is now surprisingly feasible."
- Research questions: can agents negotiate contracts autonomously; can agreements be enforced via smart contracts; can mechanisms scale "beyond two agents to 10, 100, 1000 agents"; can "entire collaboration protocols" be designed automatically.
- Led by Samuele Marro with Angelo Huang and Emanuele La Malfa.

## Relevance to indelible

**Primary use: a boundary marker.** The Trust (Everything, Everywhere) call lists as out of scope "ideas that target Scaling Trust's goal of securing multi-agent co-ordination… automated negotiation engines… automated protocol designers or cryptography solvers." This piece is the poster child of that adjacent programme. indelible's ARIA seed (physical anchors for authentic capture) is correctly in Trust (Everything, Everywhere) and must stay clear of this multi-agent / mechanism-design / smart-contract territory. The physical-anchors reframe is well-insulated: its trust root is physical, with no digital-coordination layer, which is the opposite of Scaling Trust's blockchain-enforcement direction. (This matters because indelible's *real* stack is blockchain-based Sui/Move, so a reviewer aware of that might otherwise associate it with Scaling Trust; the reframe resolves the ambiguity.)

**Secondary use: signal on ARIA's aesthetic.** The insight rewards *demonstration-first* exploratory work, show a concrete capability (agents actually deploying enforceable contracts), and ARIA "doubles down" on promising bets. indelible's milestone structure (demonstrate a physical primitive, red-team it, does it compel a larger bet) matches this register, which is worth preserving in the application.

**Tertiary: landscape.** Automated mechanism design is verification-adjacent, it is the multi-agent-coordination cousin of the AI-control cluster ([[redwood-ai-control]]): where AI Control asks how to bound an untrusted agent, this asks how untrusted agents can construct enforceable agreements among themselves. Both are downstream of the coordination-theory spine the corpus already tracks. indelible's anchor primitive is orthogonal but composable, an unforgeable record of what an agent actually did could underwrite the enforcement layer these agents lack.

## Open questions

- Does ARIA's separation of "physical/cyber-physical trust" (Trust Everything Everywhere) from "multi-agent digital coordination" (Scaling Trust) map onto the corpus's own anchor-tier layering, and where does indelible sit across both?
- Is there a future where a physical-origin anchor (Trust Everywhere) is the ground truth that a multi-agent enforcement mechanism (Scaling Trust) settles disputes against, uniting the two programmes?
- Demonstration-level vs. adversarial: do these agent-negotiated smart contracts hold under an adversary, or only in cooperative demos? (The same anchor-vs-reach question the corpus asks everywhere.)

## Child links to follow

- Redwood AI Control, the multi-agent-safety cousin → [[redwood-ai-control]]
