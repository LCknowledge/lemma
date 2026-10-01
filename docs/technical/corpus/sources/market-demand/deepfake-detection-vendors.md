---
node: deepfake-detection-vendors
cluster: market-demand
themes: [market-demand, anchor-vs-reach, indelible-positioning]
status: analyzed
title: "Deepfake detection, the category, its vendors, and its unreliable sizing"
author: "multiple market-research firms; vendors incl. Reality Defender"
url: https://www.gartner.com/reviews/market/deepfake-detection
source_type: forecast
date_published: "2024–2026"
date_captured: 2026-07-22
epistemic_status: a real named category (Gartner Peer Insights market) but sizing estimates diverge by ~100x across firms due to inconsistent definitions; treat ALL figures as unreliable without naming the source and its definition.
relevance: the category indelible is adjacent to but deliberately NOT in, the reach tier; the direct competitive set named in the July 22 positioning workshop.
parents: [disinformation-security-category]
children: [synthid-deepmind, gartner-deepfake-cio-2025]
cite_title: "Deepfake detection: The category and its vendors"
cite_type: report
cite_status: agent-verified
cite_provenance: composite
---

# Deepfake detection, category, vendors, and sizing

## Summary

Deepfake detection is an established named category (it has a Gartner Peer Insights review market) whose products analyze media at or after delivery to estimate whether it is synthetic. **Reality Defender** is the vendor most directly benchmarked against in indelible's own positioning work. The category's market sizing is, however, wildly unreliable, estimates for 2026 alone span roughly two orders of magnitude.

## Key claims (with quotes / figures)

- The category is formalized enough to have a **Gartner Peer Insights "Deepfake Detection" market** and an emerging-market framing as of mid-2026.
- **Sizing estimates for 2026 diverge drastically:** "USD 168.7 million in 2026" (one estimate); "USD 712.3 million in 2026" (AI deepfake detection specifically); "$15.7 billion by 2026" (attributed to Deloitte). Broader "deepfake technology" market (not detection): "USD 11.18 billion in 2026" and "USD 7.44 billion in 2026."
- Cause of the spread, stated plainly by the aggregators: "significant variance in these forecasts reflects different market definitions (detection-only vs. broader deepfake technology markets) and different analyst methodologies."
- No IDC or Forrester category equivalent surfaced.

## Relevance to indelible

This is the category indelible is **adjacent to and deliberately outside of**, and the one its go-to-market narrative is defined against. Detection is reach-tier by construction: it runs a probabilistic model over an artifact *after* creation and returns a likelihood. As generation improves, the detector's job gets structurally harder, the arms race favors the forger. indelible's counter-position, arrived at independently in the July 22 positioning workshop, is **prevention/authentication**: verify at the moment of capture so the question never has to be asked downstream.

Two operational notes:

1. **Use the category name, refuse the category logic.** "Deepfake" is the word buyers know and the emerging-quadrant label, so it is worth speaking. But indelible should consistently pair it with *prevention*, not *detection*, being in the conversation without being in the arms race.
2. **Do not cite a market size without its definition.** A ~100x spread across 2026 estimates means any single number is indefensible. Citing "$15.7B" or "$168.7M" as fact in a deck is a credibility risk; cite Gartner's spend/adoption forecasts ([[gartner-misinformation-spend-2028]]) or the disinformation-security sizing instead, each attributed to its source.

Honest competitive note: Reality Defender and peers are the *named* competitors, but per [[truepic-numbers]] and [[starling-lab]], indelible's true adjacency is the capture-provenance set, not the detection set. Benchmarking only against detection understates who is actually building nearby.

## Open questions

- Which sizing definition, if any, isolates *authentication/prevention* spend from *detection* spend? That number is the real TAM signal and does not appear to exist yet.
- Does Reality Defender (or a peer) have a capture-side/provenance roadmap? If so, the detection-vs-prevention distinction narrows and needs a sharper differentiator.
- Is "deepfake" durable category language, or does it get absorbed into "content authenticity" as the pillar taxonomy matures?

## Child links to follow (queued)

- SynthID, the watermark/reach tier detection leans on → [[synthid-deepmind]]
- Gartner deepfake threat data driving this spend → [[gartner-deepfake-cio-2025]]
