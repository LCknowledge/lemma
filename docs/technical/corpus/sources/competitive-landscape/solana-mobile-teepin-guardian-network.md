---
node: solana-mobile-teepin-guardian-network
cluster: competitive-landscape
themes: [hardware-tee, sensor-root-of-trust, decentralized-substrate, capture-provenance, trust-in-function-not-org, indelible-positioning, mission-kin]
status: analyzed
title: "Solana Mobile TEEPIN, the Trusted Execution Environment Platform Infrastructure Network, and its Guardian Network"
author: Solana Mobile
url: https://www.prnewswire.com/news-releases/solana-mobile-expands-web3-mobile-ecosystem-with-teepin-architecture-skr-token-confirms-seeker-shipping-date-302461000.html
source_type: article
date_published: 2025-05-21
date_captured: 2026-09-07
cite_authors: Solana Mobile
cite_year: 2025
cite_date: 2025, May 21
cite_title: TEEPIN architecture, SKR token, Seeker shipping date
cite_container: Solana Mobile
cite_type: webpage
cite_status: agent-verified
epistemic_status: secondary, from the vendor's press announcement and coverage of it, corroborated across four outlets. Architecture description is the vendor's own. Our own integration state below is taken from the Executive Engineer's end-to-end trace in `EE_executive_engineer.md`, which is an internal engineering record rather than a published source, and is more reliable than any marketing claim about us.
relevance: the only device-attestation architecture in the landscape whose trust root is a decentralized, staked, elected set rather than a single corporation. It is already partly in our stack. It is simultaneously the strongest alignment vector and a check on how absolutely we can state the issuer-independence claim.
parents: [silicon-layer-capture-provenance]
children: []
---

# Solana Mobile TEEPIN and the Guardian Network

## Summary

**TEEPIN is the Trusted Execution Environment Platform Infrastructure Network**, the architecture behind Solana Mobile's ecosystem. It uses secure hardware to attest devices and then governs that attestation through a **decentralized Guardian Network** rather than a corporate certificate authority. The Seeker device shipped **4 August 2025**. **It is already bound into our capture path, and understanding exactly how far that binding goes is the point of this node.**

## Key claims (with quotes)

**The three layers:**

| Layer | What it does |
|---|---|
| **Hardware** | Device-level TEEs allow "cryptographic attestation of software and hardware integrity" |
| **Platform** | Verified users and apps connect atop "onchain verification, enabling global app distribution without traditional gatekeepers or excessive fees" |
| **Network** | "A decentralized trust network that spans devices and applications, managed by a Guardian Network of community leaders and organizations" |

**The governance, which is the genuinely novel part:** Guardians verify devices and curate the dApp Store, and they **"are elected by SKR holders who stake to them."**

## Where we actually stand with it, from the engineering record

**⚠ Provenance note, disclosed rather than buried.** The following comes from `EE_executive_engineer.md` and `S7_lemma_liaison.md`, surfaced by a repository-wide grep run during the competitive walk rather than by a deliberate read of another agent's task file. **It is recorded here because it is materially more accurate than anything published about us.**

- Identity binds through a **Seeker MWA bind** producing device tiers **GOLD and SILVER**.
- **The TEEPIN signature is a session-bind signature, not a per-capture signature.**
- It is **stored as a String and is NOT verified on-chain.**
- **`verify_teepin_signature` is absent from the deployed contract.** The Move source and tests exist; the contract was **not redeployed** (ADR-010). **B2 is proven-in-code only and is NOT live.**

**This confirms claim law from the engineering side rather than from assumption:** per-capture signing in the secure element and on-chain signature verification are **written and unit-tested, not deployed**, and device grade is **self-reported by the capture client.**

## Relevance to indelible

**The alignment case, and it is the strongest in the landscape.**

Every other device-attestation root we have captured has a **corporate issuer**: Qualcomm's TEE with Truepic's library, Google's Titan M2, Canon's and Nikon's hosted certificate services. **TEEPIN replaces the corporate CA with a staked, elected guardian set.** That is architecturally the same move our anchor makes, applied one layer down, at the device rather than at the record.

**So the composition is unusually clean.** TEEPIN can answer *did this come off attested silicon*, governed by a set no single company controls. Our anchor answers *is this still checkable years later, with the metadata stripped and the issuer gone*. **Together that is a hardware root of trust and a durable binding, neither of which depends on one corporation staying solvent and honest.** It is the only pairing in the landscape where both halves are decentralized.

**S7 already identifies Guardian Network node operation as a Lemma-layer path**, "the highest-value and least understood," and a business-development route rather than a procurement one. **That judgment now has the competitive picture behind it and looks correct.**

**The check this places on our own claim, and we must carry it.** Guardians still **assert**. An elected, staked guardian set that attests a device is a decentralized issuer, not the absence of an issuer. It is meaningfully harder to capture than a single company, and it is **not the same thing as a record that nobody vouched for.** This sits exactly on the dependency correction the C.I.C. raised: our defensible line is that **an assertion can be revoked by whoever made it, while a record can only be lost.** A guardian set can, in principle, revoke. **The blast radius and the capture cost are different; the category is not.** Anyone drawing a bright line between "their centralized issuer" and "our decentralized one" is drawing it in the wrong place.

**The honest current statement:** we bind to Seeker for a device tier, that binding is **session-level rather than per-capture**, and **nothing about TEEPIN is verified on-chain in the deployed contract today.** No artifact may imply otherwise.

## Open questions

- **What is the roadmap from session-bind to per-capture TEEPIN attestation, and what does it cost?** This is the P0 blocker the forward-built ruling depends on, and it belongs to EE and 1A.
- ~~Does TEEPIN attestation reach non-Seeker Android devices?~~ **Answered by the C.I.C., 7 September 2026: it is strictly a Seeker hardware element.** And ruled not to matter: **we design for integration across all available attestation roots, vendor or open source.** TEEPIN becomes one graded root among several rather than the root. See the attestation-roots ruling in `SPRINT_STATUS.md`.
- What is the guardian revocation model? If a guardian or the set can revoke a device attestation retroactively, that is the Nikon failure mode with a better governance layer, and we should understand it before citing TEEPIN as a contrast.
- How does SKR staking economics affect guardian independence over time?
- Is there an existing relationship or introduction path to Solana Mobile? **A business-development question for the C.I.C. and S7, not for S4.**

## Child links to follow

- Solana Mobile's own TEEPIN technical documentation, primary, not yet read
- The Guardian Network election and revocation mechanics
- [[silicon-layer-capture-provenance]], the corporate-issuer contrast
- [[nikon-c2pa-certificate-revocation-2025]], the revocation failure mode
