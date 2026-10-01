---
node: disinformation-security-category
cluster: market-demand
themes: [market-demand, indelible-positioning, anchor-vs-reach]
status: analyzed
title: "'Disinformation security' as a market category, origin, three pillars, and independent corroboration"
author: Gartner (origin) + independent market-research firms and vendors
url: https://www.gartner.com/en/documents/7122230
source_type: forecast
date_published: "2024–2026 (Gartner Top Strategic Tech Trends 2025 onward)"
date_captured: 2026-07-22
epistemic_status: Gartner-originated category now independently echoed by market-research firms and adopted by vendors; sizing figures vary by definition and are analyst estimates, not measurements. Gartner primary pages are bot-gated; substance via secondary coverage.
relevance: answers whether the category vocabulary is durable or proprietary, and supplies a category ARCHITECTURE (three pillars) in which indelible natively occupies two of three.
parents: [gartner-misinformation-spend-2028]
children: [narrative-intelligence-vendors, deepfake-detection-vendors, eu-ai-act-art50]
cite_title: Disinformation security as a market category
cite_type: report
cite_status: agent-verified
cite_provenance: composite
---

# "Disinformation security" as a market category

## Summary

Gartner originated "disinformation security" (Top Strategic Technology Trends for 2025) and the companion term **TrustOps** (from its book *World Without Truth: How Business Must Confront the AI-Powered Disinformation Supply Chain*, by Aron, Frank and Hunter). The question this node answers: are these one-off Gartner coinages, or durable industry categories? **Answer: mostly durable, with one important exception.** Independent market-research firms now size the category, vendors self-identify with it, and Gartner has published a structural decomposition of it. TrustOps, by contrast, is semantically contested.

## Key claims (with quotes)

- **The three-pillar architecture (the load-bearing finding):** "Product leaders should include the three pillars of disinformation security within a modular platform: **content authenticity, impersonation prevention, and narrative intelligence** technologies."
- **Independent sizing exists:** the disinformation security market "is valued at USD 7.8 billion in 2026 with a 14.5% CAGR projected to reach USD 26.5 billion by 2035" (Dimension Market Research), a *different* definition and figure from Gartner's "$30B by 2028," which is why the two do not reconcile.
- **Vendor self-identification:** named players include "Microsoft, IBM, Google, Factmata, and Blackbird.AI"; Allure Security publicly frames the trend as expanding its market.
- **Regulatory drivers cited independently:** "New regulations like the EU Digital Services Act and US platform accountability proposals are increasing demand for compliant, explainable, and transparent detection solutions."
- **TrustOps, the contested exception.** Gartner defines it as "a systematic, enterprise-wide approach to defending truth itself, similar to how DevOps transformed software and SecOps redefined cybersecurity." But at least five other vendors use "TrustOps" for materially different things: TrustCloud (compliance/audit readiness for ISO 27001, SOC 2, HIPAA, GDPR), Strike Graph (trust assets/certifications), Syrenis (AI governance/ethics), Netarx ("digital identity verification is the operational core of TrustOps"), and trustops.one (decentralized enterprise ops). Cyabra alone uses it in Gartner's sense.

## Relevance to indelible

**The three pillars are the most directly useful market fact in the corpus.** Gartner's own decomposition of the category is *content authenticity + impersonation prevention + narrative intelligence*. indelible occupies **pillars one and two natively**, content authenticity *is* capture provenance; impersonation prevention *is* the executive-deepfake use case ([[gartner-deepfake-cio-2025]]). It does **not** do narrative intelligence, and should never claim to. That gives a ready-made, analyst-sanctioned category architecture in which indelible's position is precise and honest: two of three pillars, by construction, with the third explicitly disclaimed.

**On vocabulary durability, three tiers:**
1. **Safe to adopt**, "disinformation security" and "narrative intelligence" have independent sizing, vendor landscapes, and Gartner Peer Insights markets. Using them locates indelible in a category buyers recognize.
2. **Use with care**, "deepfake detection" is a real named category but its sizing is wildly inconsistent ([[deepfake-detection-vendors]]), and it names the *reach* tier indelible deliberately is not.
3. **Avoid as a self-descriptor**, **TrustOps is a collision term.** Five-plus vendors mean five-plus things by it (compliance, identity, AI ethics, ops platform). Adopting it inherits ambiguity and invites a buyer to think indelible is a SOC-2 compliance tool. Cite Gartner's TrustOps as *evidence of demand*; do not wear it as a label.

The independent corroboration also strengthens the demand-side thesis of [[gartner-misinformation-spend-2028]]: this is not one analyst house talking to itself. But note the sizing figures do **not** reconcile ($7.8B in 2026 vs. Gartner's $30B by 2028), because the definitions differ, so cite one source per claim and never blend them.

## Open questions

- Which independent sizing definition is closest to indelible's actual addressable slice (content authenticity + impersonation prevention, excluding narrative intelligence)?
- Does Gartner's "content authenticity" pillar mean provenance/C2PA, or detection-of-inauthenticity? The distinction decides whether indelible is *in* the pillar or *redefining* it.
- Is there a Forrester/IDC equivalent category? (Neither surfaced; their absence would suggest the vocabulary is still Gartner-led.)

## Child links to follow (queued)

- Narrative intelligence vendor landscape → [[narrative-intelligence-vendors]]
- Deepfake detection vendors + sizing variance → [[deepfake-detection-vendors]]
- EU AI Act Art. 50, a named regulatory driver → [[eu-ai-act-art50]]
