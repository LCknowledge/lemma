---
node: arcium-mpc
cluster: verification-stack
themes: [decentralized-substrate, applied-stack]
status: analyzed
title: "Arcium, decentralized MPC 'encrypted supercomputer'"
author: Arcium
url: https://www.arcium.com/build
source_type: org-site
date_published: "Mainnet Alpha Feb 2026"
date_captured: 2026-07-22
epistemic_status: vendor + crypto-media coverage; promotional; capability claims (no node sees plaintext, verifiable result) are architectural, liveness/scale unproven at capture time.
relevance: the confidential-compute-without-hardware-trust comparand to Seal/TEE approaches (L2), MPC as an alternative anchor root that does not rely on a hardware vendor.
parents: [mysten-seal, applied-verification-stack]
children: [mysten-seal]
cite_authors: Arcium
cite_title: "Arcium: The encrypted supercomputer"
cite_publisher: Arcium
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# Arcium, decentralized MPC "encrypted supercomputer"

## Summary

Arcium is a decentralized confidential-computing network on Solana, an "encrypted supercomputer" built on multiparty computation (MPC). Computations run inside MXEs (Multiparty Computation eXecution Environments) across decentralized nodes on fully encrypted data; no single node ever sees plaintext, and a verified result is returned on-chain. Mainnet Alpha launched February 2026 (~$9M funding: Coinbase Ventures, Jump Crypto, others).

## Key claims (with quotes)

- "MXEs … are Arcium's virtual machines for confidential computation where developers define encrypted execution parameters … the MPC protocol, trust assumptions, and hardware requirements, and Arcium's network of decentralized nodes executes computations on fully encrypted data without any single node ever seeing the plaintext."
- "at no point in this process is the underlying data ever exposed"; "the verified result being returned on-chain."
- "launched its Mainnet Alpha in February 2026 as the first time its encrypted computation network became live production infrastructure on Solana."

## Relevance to indelible

Arcium matters as the architectural alternative to the hardware-TEE trust root. Where NVIDIA-CC / Intel-TDX / Seal ultimately trust a hardware vendor's attestation, MPC distributes trust across nodes so that confidentiality holds unless a threshold colludes, no hardware vendor in the trust base. That speaks directly to indelible's anti-concentration ethic: MPC trades a vendor root for a decentralization assumption.

The honest counterweight is cost/latency (MPC is expensive) and maturity (mainnet *alpha*, promotional sourcing). For indelible, Arcium is the node to watch when the question is "can we get confidential compute without inheriting a hardware vendor's root of trust?", a genuine design fork versus the Seal/TEE substrate indelible currently uses. Not a dependency; a road-not-taken worth understanding.

## Open questions

- MPC threshold/collusion assumptions vs. TEE vendor-trust, which is the weaker link for indelible's specific threat model?
- Real cost/latency of MXE computation in 2026 vs. TEE (<8% overhead), is MPC anywhere near viable for media/record workloads?

## Child links to follow (paused)

- Seal, the TEE/IBE comparand on indelible's own stack → [[mysten-seal]]
