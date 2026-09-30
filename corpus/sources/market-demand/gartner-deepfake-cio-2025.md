---
node: gartner-deepfake-cio-2025
cluster: market-demand
themes: [market-demand, threat-models]
status: analyzed
title: "Gartner, deepfake attacks on executives (the threat driver)"
author: Gartner
url: https://www.gartner.com/en/newsroom/press-releases/2025-09-02-why-cios-cannot-ignore-the-rising-tide-of-deepfake-attacks
source_type: forecast
date_published: 2025-09-02
date_captured: 2026-07-22
cite_authors: Gartner
cite_year: 2025
cite_title: GenAI attacks are on the rise
cite_container: Gartner
cite_type: webpage
cite_date: 2025, September 2
cite_status: agent-verified
cite_note: "⚠ DATE DISCREPANCY, RESOLVED 10 September 2026 and carried here from the retired hand-maintained citation registry, which was the only place it was recorded. The registry read: 'date discrepancy: appendix says 22 Sep, node says 2 Sep. Resolve before reuse.' **Resolved in favour of 2 September: Gartner's own URL slug is `2025-09-02-why-cios-cannot-ignore-the-rising-tide-of-deepfake-attacks`, and the node's `date_published` agrees.** ⚠⚠ **The consequence is downstream: the SWC deck appendix carries 22 September and is therefore WRONG. It must be corrected there, and this is the only record of that.** Flagged to S4."
epistemic_status: analyst forecast + Gartner survey (n=302 cybersecurity leaders); survey figures are self-reported; bot-gated primary, substance via secondary coverage.
relevance: the concrete THREAT that converts the abstract epistemic crisis into a budget line; the sharpest articulation of indelible's market wedge (detection loses the arms race; authentication is the durable answer).
parents: [gartner-misinformation-spend-2028]
children: [synthid-deepmind]
---

# Gartner, deepfake attacks on executives (the threat driver)

## Summary

Gartner's September 2025 analysis ("Why CIOs Can't Ignore the Rising Tide of Deepfake Attacks") quantifies the threat behind the spend: by 2028, 40% of social-engineering attacks will target executives via deepfake audio/video; a 2025 survey of 302 cybersecurity leaders found 43% already hit by an audio-call deepfake incident and 37% by video. This is the demand-side threat evidence.

## Key claims (with quotes)

- "by 2028, 40% of social engineering attacks will target executives using deepfake audio and video."
- Survey (302 cybersecurity leaders): "43% reporting at least one audio call incident and 37% experiencing deepfakes in video calls."
- Frames deepfakes as an active enterprise-security threat, not a future risk.

## Relevance to indelible

This is the concrete **threat** that converts the abstract "epistemic crisis" into a budget: executives are being impersonated in real attacks *now* (43%/37% already hit). It is the demand-side complement to the supply-side stack, the reason the $30B and TrustOps curves exist.

The read is precise and honest: the deepfake-attack threat drives spend toward **detection** (is this call/video fake?), which is reach-tier and loses the arms race as generation improves, while the durable answer is **authentication** (prove the real executive's real communication), which is anchor-tier and indelible-shaped. So this node is the sharpest articulation of indelible's market wedge: *the threat everyone is funding detection against is structurally better solved by provenance/authentication.* But the caveat holds, real-time call authentication is a hard, distinct product from media-capture provenance; indelible should claim the authentication *logic*, not imply it ships a deepfake-call-detector today.

## Open questions

- Is executive-impersonation defense (real-time comms authentication) reachable with capture-provenance primitives, or a distinct product? (Determines whether this threat is indelible's market or an adjacent one.)
- Does the detection-vs-authentication framing land with security buyers, or do they only buy detection because it's incremental to existing SOC tooling?

## Child links to follow (paused)

- SynthID, the detection/marking tier this threat funds → [[synthid-deepmind]]
- Parent Gartner $30B forecast → [[gartner-misinformation-spend-2028]]
