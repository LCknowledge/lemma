---
node: sui-move
cluster: verification-stack
themes: [decentralized-substrate, applied-stack]
status: analyzed
title: "Sui + Move, object-centric L1 (indelible's settlement layer)"
author: Mysten Labs
url: https://docs.sui.io/concepts/sui-architecture/consensus
source_type: org-site
date_published: "mainnet May 2023; ongoing"
date_captured: 2026-07-22
epistemic_status: "🚨 **SOURCING DEFECT FOUND AND PARTLY REPAIRED, 21 September 2026 by S0. Read this before citing anything here.** **Until today the `url` was `https://chainclarity.io/sui`, a third-party explainer site, while `cite_authors`, `cite_publisher` and `cite_title` said `Mysten Labs` and `Sui documentation`.** ⛔ **The generated reference therefore read *Mysten Labs. (n.d.). Sui documentation. Mysten Labs. https://chainclarity.io/sui*, which ATTRIBUTES A THIRD-PARTY PAGE TO MYSTEN LABS.** **That is the same failure class as the three citations that broke on 7 September 2026: a pointer that does not resolve to the thing the reference names.** ⚠ **It matters more here than it would elsewhere, because this node describes OUR OWN SETTLEMENT LAYER.** ✅ **`url` repointed to Sui's own documentation, where the architecture is documented by the party the reference names.** ✅ **ONE claim was re-verified at the new URL on 21 September: `Mysticeti` is present on Sui's own consensus page, HTTP 200, 49,295 bytes.** ⛔ **THE REST OF THIS NODE HAS NOT BEEN RE-READ AGAINST SUI'S DOCUMENTATION and its remaining content still derives from the third-party explainer and vendor material.** **Do not treat the repointed URL as evidence that the whole node was sourced from it.** **A full re-grounding is owed and belongs to 1B or 1G.** ✅ **SNAPSHOT SECURED at `web.archive.org/web/20260303012745/`, a capture that PREDATES our reading, and the qualifying test was RUN: `Mysticeti` is present in the captured text, in context.** **Original note follows. Well-documented L1 + third-party guides; architecture claims established, performance figures partly vendor-sourced.**"
relevance: the settlement + policy-execution layer beneath Walrus and Seal, indelible's on-chain anchor for availability certs and access policies (L2 substrate).
parents: [mysten-walrus, mysten-seal]
children: [mysten-walrus, mysten-seal]
cite_authors: Mysten Labs
cite_title: Sui documentation
cite_publisher: Mysten Labs
cite_type: webpage
cite_status: ratified
cite_archived: "https://web.archive.org/web/20260303012745/https://docs.sui.io/concepts/sui-architecture/consensus"
cite_archived_date: 2026-03-03
cite_provenance: external
---

# Sui + Move, object-centric L1 (indelible's settlement layer)

## Summary

Sui is Mysten Labs' Layer-1 blockchain (mainnet May 2023), built by ex-Meta Diem/Novi engineers around the Move language, an object-centric data model, and the Mysticeti consensus. Every asset is an owned object with a unique ID/owner/type; transactions touching unrelated objects execute in parallel, with full consensus reserved for shared-object transactions, targeting sub-second finality. It is the chain under Walrus (storage certs) and Seal (access policies), and therefore under indelible.

## Key claims (with quotes)

- "Sui is a Layer-1 blockchain from Mysten Labs that uses an object-centric model to enable fast, parallel execution."
- "Every coin, NFT, and contract resource is its own object with a unique ID, owner, and type. When two transactions modify unrelated objects, Sui can process them in parallel … Only transactions touching shared objects need full consensus."
- Move + object model + "a brand-new consensus protocol called Mysticeti"; team are "ex-Meta engineers who built the Diem and Novi wallets."

## Relevance to indelible

Sui is indelible's trust-settlement layer, the honest bottom of the "what is borrowed" stack. Walrus availability certification and Seal access policies (Move contracts) both execute here, so indelible's integrity and access guarantees inherit Sui's liveness, decentralization, and consensus assumptions.

The object-centric model is a genuine fit: a provenance record is naturally an owned object with a producer-controlled policy, which is why creator-directed governance maps cleanly onto Move ownership semantics. The honesty note is the same as for Walrus/Seal, an indelible claim about tamper-evidence or availability is, at bottom, a claim about Sui + Move + the validator set, and should be sourced there rather than asserted as protocol-native.

## Open questions

- Sui validator decentralization and liveness track record through 2026, the real basis of indelible's "always available/verifiable" claim.
- Does Move's object-ownership model let indelible express the anti-concentration invariant (GV1) directly as a contract, or only by convention?

## Child links to follow (paused)

- Walrus, storage on Sui → [[mysten-walrus]]
- Seal, access policies in Move → [[mysten-seal]]
