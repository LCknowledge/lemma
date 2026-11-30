---
node: lit-protocol-chipotle-tee-key-release-2026
cluster: security-architecture
themes: [hardware-tee, key-custody, consent, attested-computation]
status: analyzed
title: "Lit Protocol's Chipotle (V3) whitepaper and encryption guide: policy-gated key release moved from a threshold MPC network to keys held in one Intel TDX enclave on Phala Cloud, released by an onchain key-management contract on Base"
author: "Lit Protocol"
url: https://litprotocol.com/whitepaper
source_type: org-site
date_published: "Chipotle generally available 31 March 2026; whitepaper current at capture (cites onchain reads from October 2026)"
date_captured: 2026-11-30
epistemic_status: "**Primary: Lit Protocol's *The Chipotle Network* whitepaper, read in full as rendered HTML (sha256 prefix 65238fda41dd2163; text extracted, 5,415 words), and the developer guide *Encryption & Decryption* (migration page, Markdown, 165835c0dc232bd3).** Lit's security page rendered only 334 words and was not used. **These are the vendor's own descriptions**; no audit was read. Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 3: Lit Protocol as policy-gated key release; its maturity, who must be trusted, and how documented TEE attacks bear on it."
parents: []
children: []
cite_authors: "Lit Protocol"
cite_year: 2026
cite_title: "The Chipotle network (whitepaper)"
cite_container: "Lit Protocol"
cite_url: "https://litprotocol.com/whitepaper"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Lit Protocol: from two-thirds of independent nodes to one attested Intel TDX enclave

## Summary

**Lit gates keys on conditions: code (a "Lit Action") decides when a key may sign or decrypt.** Its earlier networks (Datil, Naga) split each key across independent operators so **two-thirds had to cooperate**. **On 31 March 2026 it replaced that with Chipotle**: keys are derived and used inside a confidential virtual machine on **Intel TDX, hosted on Phala Cloud**, and released by an onchain key-management contract to enclaves whose measured software **Lit's 2-of-4 multisig approved on Base** (Phala's 2-of-3 multisig approves the operating-system images). Lit gave up threshold cryptography for latency and cost. **The whitepaper says memory is safe even from someone with physical access to the RAM**; TEE.fail and DDRop show otherwise for exactly this hardware ([[tee-memory-interposer-attacks-2025-2026]]). Its own risk table mentions only "known classes of side-channel research".

## Key claims (with quotes)

**1. What Lit is.** Developers *"hold keys they never see, run code that decides when those keys may sign or decrypt, and prove to anyone which code made the decision."*

**2. The old threshold design.** *"Nodes ran distributed key generation and threshold signing inside TEEs, so two-thirds of the network had to cooperate to sign or decrypt."*

**3. Why it was dropped.** *"Threshold cryptography gives strong decentralization guarantees, but every operation needs multi-node coordination, which brings higher latency, higher infrastructure cost, and scaling complexity inherent to the architecture."* *"Chipotle became generally available on March 31, 2026."*

**4. The new trust root.** *"The hosted network runs as a confidential virtual machine (CVM) on Intel TDX, deployed with dstack on Phala Cloud."* Key custody: *"Root key held inside attested TEEs and released by an on-chain KMS only to approved software"*.

**5. The claim the attacks contradict.** *"Inside the CVM, memory is encrypted by the CPU, so even someone with root on the host, physical access to the RAM, or control of the hypervisor cannot read the plaintext."*

**6. How Lit states its hardware dependency.** *"Intel TDX and its firmware protect memory and sign attestation quotes. TEEs have known classes of side-channel research."* The mitigation offered: *"Check the quote’s TCB status; self-host on another dstack platform, including AMD SEV-SNP."*

**7. The condition-based encryption it had.** In the older SDK, conditions *"are evaluated at decrypt time across the Lit node network"*; *"Conditions can reference on-chain state (balances, NFTs, DAO membership) evaluated at the moment of decryption"*; *"Encryption happens client-side using BLS; decryption shares are combined by the node network"*. **In Chipotle, encryption and decryption happen inside a Lit Action running in a TEE.**

**8. Who approves releases.** *"Whitelisting a release takes a 2-of-4 Safe transaction, and deploying it is a separate step."* Phala's Safe, *"2-of-3"*, *"Whitelists dstack OS images and KMS instances"*.

**9. Price.** *"USD credits at $0.01 per second"*.

## Relevance to indelible

- **Lit is now a single-TEE design.** Who must be trusted: Intel's silicon and attestation keys, Phala's data-centre physical security, Lit's 2-of-4 release multisig, Phala's 2-of-3 image multisig, and Base. **TEE.fail extracted Intel's attestation key and DDRop forged TDX attestation** ([[tee-memory-interposer-attacks-2025-2026]]), and claim 6's mitigations (TCB status, moving to AMD) do not address either.
- **Seal is the closer fit for CoBuild**: its key servers are threshold, chosen by the encrypter, and need not be TEEs ([[seal-sui-access-policy-encryption-2026]]). Lit's documented change shows the pressure on threshold designs: latency and cost.
- **Neither is post-quantum**: Lit's old scheme used BLS (claim 7), a pairing-based scheme a quantum computer would break, and Seal uses BLS12-381 ([[seal-sui-access-policy-encryption-2026]], claim 7).

## Open questions

- Any third-party audit of Chipotle.
- Whether Lit responded to TEE.fail or DDRop.
