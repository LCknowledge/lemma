---
node: f3-compute-substrates-icp-akash-render-2026
cluster: network-ecosystems
themes: [decentralized-substrate, verifiable-computation, hardware-tee]
status: analyzed
title: "Proposal F3: the Internet Computer, Akash and Render on their own documentation (November 2026), what each provides that Walrus does not, and at what trust cost"
author: "DFINITY Foundation (Internet Computer documentation); Akash Network (website documentation); Render Network Foundation (Render Network Proposals)"
url: https://github.com/dfinity/portal
source_type: org-site
date_published: 2026-11-23
date_captured: 2026-11-23
epistemic_status: "**Primary: each project's own documentation source, fetched 23 November 2026.** (1) **Internet Computer:** `dfinity/portal` at `ed742236de`; read in full: *Network architecture*, *Security best practices: Decentralization*, *Data integrity and authenticity* (certified variables; the code examples skimmed), *Data storage* (searched). The rendered docs site serves a script shell, so the Markdown source was read. (2) **Akash:** `akash-network/website` at `bbac802689`; read in full: *Confidential Compute (TEE)*, *Providers and Leases*, and the Provider Audit Working Group page. (3) **Render:** `rendernetwork/RNPs` at `b41415146e`, all 26 proposals fetched; read: RNP-019 (Render Compute Network, created 31 March 2025, status Implemented) and RNP-021 (enterprise compute), searched for verification and results; the rest by title. **These are each project's statements about itself; no network was tested.** The September map's gaps are closed here: Render from its own proposals, not explainer sites; Akash's provider and trust model; the Internet Computer for the first time. Quotations machine-checked against the extracted texts."
relevance: "Proposal F3: what each provides that Walrus (`mysten-walrus`, the ventures' storage layer) does not, and what it costs in trust. Bears on where computation on records (reconstruction, inference) could run, and on what a computed result can be shown to be."
parents: [network-ecosystems-map-2026, decentralized-compute-integrity-by-reputation]
children: []
cite_authors: "DFINITY Foundation"
cite_year: 2026
cite_title: "Internet Computer developer documentation"
cite_container: "GitHub"
cite_url: "https://github.com/dfinity/portal"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); repository commits fix the versions read"
cite_status: agent-verified
cite_provenance: external
---

# Proposal F3: three compute substrates against Walrus

## Summary

**Walrus stores data and shows that it is available. None of these three is a storage layer in that sense. Each offers computation, and each asks a different thing to be trusted.**

| | What it adds to Walrus | Integrity of a result rests on | Confidentiality | Trust cost |
|---|---|---|---|---|
| **Internet Computer** | Replicated execution; results threshold-signed by a subnet | Every node of a subnet (13 to 40) computing the same thing, and a signature any client can check against one public key | **None by default**: nodes can read canister data | Governance-approved, identified node providers; the NNS DAO can change the protocol; one-replica queries carry no integrity guarantee |
| **Akash** | A marketplace for container compute, with experimental hardware enclaves | Provider reputation and optional "audited" status; **nothing read verifies a workload's output** | Experimental TEEs (AMD SEV-SNP, Intel TDX, NVIDIA GPU CC) with hardware-signed attestation | The chip makers' attestation roots and Akash's attestation sidecar; for non-TEE work, the provider |
| **Render** | GPU compute for rendering and AI | A "proof-of-compute" that validates the **hardware** (availability, VRAM, bandwidth, thermals), not the job's result | Not addressed in what was read | Foundation-run onboarding, benchmarks by the Render team, earnings held as implicit stake |

## Key claims (with quotes)

**Internet Computer.**
- *"Currently, subnets contain between 13 and 40 geographically distributed nodes."* *"When a canister is deployed to the network, it gets deployed to a subnet and replicated across all nodes of that subnet."*
- *"Update calls are slow and expensive but provide integrity guarantees as their responses include a threshold signature signed by the"* subnet. Query calls are fast, but *"there is no integrity guarantee, since the response can be manipulated by a single replica or"* boundary node.
- *"By default, canisters provide integrity but not confidentiality. Data stored on canisters can be read by nodes/replicas."*
- *"Node providers on ICP must be voted on by the network’s governance."* *"Each node provider must sign a declaration of good intent and may be liable if the node misbehaves."*

**Akash.**
- Confidential compute is *"experimental and under active development."* Its claim: *"Standard cloud deployments require trusting the infrastructure operator. Confidential Compute eliminates that requirement."* Attestation shows *"that the workload is running in a genuine TEE with the expected configuration"*.
- *"You can restrict your deployments to only audited providers using the `signedBy` field in your SDL for enhanced security and compliance requirements."*

**Render (RNP-019, RNP-021).**
- *"A proof-of-compute mechanism ensures reliability through periodic cryptographic validation of GPU availability, VRAM, PCIe bandwidth, RAM, thermals, and software integrity, refined via real-world testing."*
- *"The Render Network Team will verify cohort compute power using standardized benchmarks."* And *"Earnings up to $100 are held as an implicit stake"*.

## Relevance to indelible

- **Only the Internet Computer offers integrity of a computed result, and it does so by replication, not proof.** An update call's answer is signed by a subnet whose every node ran the same code. That is the strongest of the three for "this result was computed as claimed". It costs confidentiality (nodes read the data) and rests on governance-approved, identified operators. R1's reading: **it suits public computation on sealed records, such as verifying signatures and hashes, and not processing of personal data** (PC-64's consent model).
- **Akash's enclaves protect what is computed from the operator, not whether the output is right.** Attestation shows the expected code is running in genuine hardware. That is a claim about the platform, which is the Bittensor trust test's finding about verified-inference subnets: **integrity of which code ran is not truth of inputs** (`corpus/syntheses/PC62_BITTENSOR_TRUST_TEST.md`; `bittensor-inference-chutes-targon-2026`). It is experimental, on Akash's own page.
- **Render validates hardware capacity, not work.** By Duranti's distinction it attests the instrument's capability, not the record's content ([[duranti-diplomatics-part-3-1990]]). The September finding stands, now from Render's own proposals: **for an evidentiary artifact, a rendering computed on Render carries the operator's word** ([[decentralized-compute-integrity-by-reputation]]).
- **Against Walrus:** none replaces it. **The Internet Computer could sit beside it** for checkable computation; Akash and Render for capacity, with results checked elsewhere. R1's reading, no recommendation to any venture.

## Open questions

- The Internet Computer's consensus fault threshold and its node-provider liability terms, stated in documents not read.
- Akash's attestation verification flow end to end, and which roots a tenant must trust; the hardware compatibility and provider setup pages, not read.
- Render's job-result checks for rendering frames, if any, in documentation other than the proposals.
- Proposal F6 (Near), not walked.

## Child links to follow

- `dfinity/portal`: `docs/references/t-sigs-how-it-works.mdx`; `docs/references/subnets/subnet-types.mdx` (fetched, not read).
- Akash: `/docs/providers/operations/confidential-compute-hardware`; `/docs/providers/operations/provider-attributes`.
- Render Network Proposals RNP-000 to RNP-025 (fetched, titles only beyond RNP-019 and RNP-021).
