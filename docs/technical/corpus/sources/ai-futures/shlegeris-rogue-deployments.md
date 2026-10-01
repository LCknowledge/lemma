---
node: shlegeris-rogue-deployments
cluster: ai-futures
themes: [ai-control, attested-computation]
status: analyzed
title: "Shlegeris, rogue deployments & internal-vs-insider threat framing"
author: Buck Shlegeris (Redwood Research)
url: https://blog.redwoodresearch.org/p/guide
source_type: article
date_published: "2024-06 (rogue deployments); 2025-06 (insider-threat comparison)"
date_captured: 2026-07-22
epistemic_status: primary opinion/agenda essays; influential threat-modeling, not empirical results.
relevance: the threat-model framing that motivates AI Control (L5), and a direct bridge to the AI-2027 security branch, internally-deployed AI as an insider threat.
parents: [redwood-ai-control, ai-2027-security-forecast]
children: [redwood-ai-control]
cite_authors: Shlegeris, B.
cite_status: agent-verified
cite_title: Rogue deployments and the internal versus insider threat framing
cite_publisher: Redwood Research
cite_type: webpage
cite_provenance: composite
---

# Shlegeris, rogue deployments & the insider-threat framing

## Summary

Buck Shlegeris's essays frame what AI control is defending against. "AI Catastrophes and Rogue Deployments" (2024) names the failure mode, a powerful AI operating outside its intended, monitored deployment. "Comparing risk from internally-deployed AI to insider and outsider threats from humans" (2025) reframes an internally-deployed model as an **insider threat**, importing decades of insider-threat security thinking into AI safety.

## Key claims (with quotes / framing)

- "rogue deployments" = what AI control aims to prevent: an AI acting outside the controlled, monitored context it was supposed to run in.
- The insider-threat analogy: internally-deployed AI should be threat-modeled like a human insider (privileged access, opportunity, intent), not like an external attacker.
- Motivates measuring capability-to-subvert (not propensity), per [[redwood-ai-control]].

## Relevance to indelible

This node supplies the threat-model vocabulary that makes indelible's Security Axiom concrete at the cognition layer, and it bridges to the corpus's security branch ([[ai-2027-security-forecast]]). The **insider-threat framing is especially useful**: insider-threat security has always relied on tamper-evident logging, least privilege, and non-repudiation, exactly the primitives indelible provides.

So "internally-deployed AI as insider" reframes indelible's provenance/attestation toolkit as directly applicable to AI-agent oversight: an attested, anchored action log is the **non-repudiation layer for an AI insider**. That is a clean articulation of how a media-provenance protocol has something real to offer AI control, and it should be stated in that register (as insider-threat infrastructure) rather than overclaimed as alignment.

## Open questions

- Does the insider-threat toolkit (non-repudiation, tamper-evident audit) map cleanly onto AI agents, and is indelible's anchor the right substrate for it?
- Where does the analogy break, what can an AI insider do that a human insider cannot, that logging/attestation does not cover?

## Child links to follow (paused)

- Redwood AI Control, parent agenda → [[redwood-ai-control]]
