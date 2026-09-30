---
node: mysten-walrus
cluster: verification-stack
themes: [decentralized-substrate, applied-stack, indelible-positioning]
status: analyzed
title: "Walrus (Mysten Labs), decentralized blob storage on Sui"
author: Mysten Labs
url: https://docs.sui.io/sui-stack/walrus/sui-stack-walrus
source_type: org-site
date_published: "mainnet 2025; ongoing 2026"
date_captured: 2026-07-22
epistemic_status: primary docs + vendor blog + third-party (Triton, Altcoin Buzz); design is well-documented, but decentralization/economic-sustainability figures are vendor-sourced, confirm independently before canon.
relevance: indelible's OWN storage layer (L2). This node's job is honest self-accounting, what indelible builds on, and where that dependency's edges and trust assumptions are.
parents: [applied-verification-stack]
children: [sui-move, mysten-seal, starling-lab]
cite_authors: Mysten Labs
cite_title: Walrus documentation
cite_publisher: Mysten Labs
cite_type: webpage
cite_status: ratified
cite_provenance: external
---

# Walrus (Mysten Labs), decentralized blob storage on Sui

## Summary

Walrus is Mysten Labs' decentralized blob-storage network on Sui, **indelible's storage layer (Layer 2).** It stores large binary media (and AI training data) by erasure-coding each blob across many nodes so only a fraction of fragments are needed to reconstruct it, giving durability at a low replication factor instead of the cost of naive full replication. Blob availability is certified on-chain (Sui). It is the newest-generation answer to the same problem Starling solved a generation earlier with IPFS/Filecoin.

## Key claims (with quotes)

- "Walrus is Mysten Labs' decentralized storage layer for large binary data on Sui."
- "It splits data across storage nodes, so only a fraction of fragments are needed to reconstruct the original blob. This makes storage cheaper and more resilient than full-replication alternatives." (Erasure coding, ~4–5× replication cost per prior synthesis capture, verify against current docs.)
- Explicitly scoped for rich media **and AI training data.**
- "Walrus, Seal, Nautilus, Sui itself, Deepbook for DeFi, and a couple other projects make up the Sui Stack. Walrus and Seal, with their specialty in storage and access controls, are key pieces to this stack."

## Relevance to indelible

This is not a source to evaluate at arm's length, it is indelible's own permanence layer, so the node's job is honest self-accounting: state plainly what indelible builds on and where the dependency's edges are.

Walrus's erasure-coding design is the specific reason indelible can promise durable provenance at a viable cost: keep the record available and integrity-checkable without trusting a single custodian, which is exactly indelible's own thesis realized at the storage tier. It is the modern counterpart to Starling's Filecoin/IPFS bet ([[starling-lab]]), same architectural conviction, newer substrate.

**The honesty-floor dependencies indelible must name:**
1. indelible's permanence guarantee is *downstream of* Walrus's economic and decentralization guarantees. A claim about indelible's durability is really a claim about Walrus, and should be sourced as such, not overstated into an indelible-native property.
2. Availability is certified on-chain (Sui), so indelible inherits Sui's liveness and trust assumptions too. The trust boundary of indelible's storage is the trust boundary of Walrus + Sui, and application copy should not imply otherwise.

This node is where "what is ours vs. what is borrowed" gets written down honestly.

## Open questions

- What are Walrus's actual decentralization and economic-sustainability numbers in 2026, independent of Mysten marketing? (Capture a neutral secondary before any claim graduates to canon.)
- Erasure-coding parameters and the real recovery threshold, how many node losses before a blob is unrecoverable?
- Does "blob on Walrus + hash anchored on Sui" fully satisfy indelible's L0→L2 chain, or is there a gap at the capture→store handoff that needs its own primitive?

## Child links to follow (paused, not yet captured)

- Sui / Move, the settlement + availability layer beneath Walrus → [[sui-move]]
- Seal, the paired access-control layer on the same stack → [[mysten-seal]]
- Starling's Filecoin/IPFS, the prior-generation comparand → [[starling-lab]]
