---
node: miri-techgov-sidechannels
cluster: ai-futures
themes: [verification-rnd, hardware-tee, threat-models, unforgeability-vs-surveillance]
status: analyzed
title: "Suppressing Side-Channels in an Untrusted Data Center via Retrofitted Defenses, MIRI Technical Governance"
author: MIRI Technical Governance Team
url: https://techgov.intelligence.org/blog/suppressing-side-channels-in-an-untrusted-data-center-via-retrofitted-defenses
source_type: article
date_published: 2025/2026
date_captured: 2026-07-11
epistemic_status: preliminary technical proposal; authors recommend building and red-teaming prototypes before deployment.
relevance: the deep technical version of AI-2040's inference-only verification; the purest "verify without trusting the hardware" node; sharpens the treaty-vs-creator boundary and the physics-not-trust idea
parents: [ai-2040-verification-plan]
children: []
cite_authors: MIRI Technical Governance Team
cite_status: agent-verified
cite_title: Suppressing side-channels in an untrusted data center via retrofitted defenses
cite_publisher: Machine Intelligence Research Institute
cite_type: webpage
cite_provenance: external
---

# Suppressing Side-Channels in an Untrusted Data Center

## Summary

How to make network-tap-based verification of a compute agreement robust when the datacenter hardware is **untrusted** and an adversary will exfiltrate data through any physical side-channel (electromagnetic, acoustic, power-line). Proposes four retrofitted defensive layers (inspections, attenuation, noise injection, active sensing) at ~0.1-0.5% of cluster cost, grounded in the **"defense-dominant"** inversion: the adversary fails if caught even once.

## Key claims (with quotes)

- The inversion that makes it tractable: "the adversary fails if caught even once (defense-dominant)," vs the offense-dominant assumption of eliminating all leakage.
- **Verification by physics, not trust:** the Shannon-Hartley theorem gives hard bounds, "forcing SNR ≤ -62dB limits 1GHz bandwidth to ~1 kb/s." EM shielding, TEMPEST-grade filters, ultrasonic defenses are established physics.
- **Hardware treated as untrusted:** "rejecting custom trusted accelerators," it secures the communication *links* (OEO conversion at the perimeter, passive optical taps) rather than trusting the chips.
- "Tolerating single-digit kilobits per second of physically possible covert bandwidth substantially reduces cost."

## Relevance to indelible

This is the **purest "verify without trusting the hardware" node in the corpus**, and it crystallizes the boundary that matters for indelible's honest scope. The entire design exists because in the treaty setting **you cannot trust the device owner's hardware at all**, so it reaches for physics (Shannon-Hartley bounds, shielding) and rejects "custom trusted accelerators" outright. That is the exact inverse of indelible's model, where the device owner *wants* to prove authenticity, so a hardware root of trust is appropriate. Reading them side by side is the clearest statement of the two-threat-model boundary: **trust-the-cooperating-owner (indelible) vs trust-no-adversary-hardware (this).** indelible must not claim the latter; this node is the reference for why.

Two transferable ideas, though: (1) the **"defense-dominant / fails if caught once"** framing is exactly indelible's Security Axiom (a single false verified is catastrophic; bias hard to the safe error) applied to exfiltration, worth citing as a shared principle. (2) **verification grounded in physics/math rather than trust** is the same instinct as indelible's cryptographic anchor, unforgeability, not a trusted party, is the through-line even across the threat-model divide.

## Open questions

- Is there any hybrid where indelible-style attestation covers the cooperating layers and physics-based link-monitoring covers the adversarial layers, a layered stack across trust models (the open question from [[ai-2040-verification-plan]])?
- The "defense-dominant" framing is powerful; does indelible articulate its own axiom in those terms explicitly? (Possible canon addition.)

## Child links to follow

- (Technical references: Shannon-Hartley; NSA TEMPEST 94-106; SL5 supply-chain controls. No direct indelible child.)
