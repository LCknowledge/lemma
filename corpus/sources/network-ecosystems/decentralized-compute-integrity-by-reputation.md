---
node: decentralized-compute-integrity-by-reputation
cluster: network-ecosystems
themes: [network-ecosystems, indelible-systems, indelible-infrastructure, adversary-models, verifiable-computation]
status: analyzed
title: "Akash, Render, Bittensor and the ASI Alliance: four decentralized compute and AI networks whose integrity model is REPUTATION AND STAKE rather than verification of computation, and an empirical paper showing Bittensor's rewards track stake rather than quality"
author: "Elizabeth Lui and Jiahao Sun (Bittensor analysis); Artificial Superintelligence Alliance; Render Network; Akash Network"
url: https://arxiv.org/pdf/2507.02951
source_type: academic
date_published: "Bittensor analysis 8 July 2025; network documentation as read 16 September 2026"
date_captured: 2026-09-16
epistemic_status: "**Mixed depth and it is stated per source because it varies sharply.** ✅ **The Bittensor critical paper was downloaded and extracted locally with `pdftotext`, 590 lines, and its abstract is quoted verbatim and verified.** ⚠ **The ASI Alliance was read from its own front page through a fetcher.** 🚨 **RENDER IS THE WEAKEST AND IS FLAGGED ACCORDINGLY: its own documentation did not answer how work is verified, and what is recorded below comes from CRYPTO EXPLAINER SITES (CoinMarketCap, KuCoin, Messari and similar), which are exactly the class of secondary source this corpus refuses elsewhere.** ⛔ **The phrase \"trustless validation system\" appears in those secondaries and is NOT repeated here as a finding, because it was not seen at source.** **UNBLOCKER: Render's own technical documentation on Proof of Render.** ⚠ **Written 16 September after the C.I.C. correctly asked why ASI and the Bittensor paper had been skipped. There was no good reason; they were reachable and the walk stopped short.**"
relevance: "Proposal F's F3 and F5 groups, completed rather than abandoned. The C.I.C. asked what these networks offer that could impact design. What they offer, consistently, is an integrity model our architecture is built to reject, which makes the contrast a design input for `indelible.Systems` and `indelible.Infrastructure`."
parents: [network-ecosystems-map-2026]
children: []
cite_authors: "Lui, E., & Sun, J."
cite_year: 2025
cite_title: "Bittensor protocol: The Bitcoin in decentralized artificial intelligence? A critical and empirical analysis"
cite_container: "arXiv"
cite_identifier: "arXiv:2507.02951"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Decentralized compute and AI: integrity by reputation and stake

> ⭐ **BUCKET: `indelible.Systems` for the AI networks, `indelible.Infrastructure` for the compute marketplaces. Not `indelible.Imagery`.**

## 1. 🚨🚨 The empirical paper on Bittensor, and it is worse than the mechanism suggested

**Lui and Sun, July 2025, using on-chain data from all 64 active subnets. Verbatim:**

> we first document **considerable concentration in both stake and rewards**. We further show that **rewards are overwhelmingly driven by stake, highlighting a clear misalignment between quality and compensation.**

**Their proposed remedy includes *"stake cap at the 88nd percentile, which elevates the median coalition size required for a 51% attack and remains robust across daily, weekly, and monthly snapshots."***

⭐⭐⭐ **This sharpens the observation recorded on 15 September rather than repeating it.** **The earlier finding was that Yuma resolves quality by stake-weighted median, so truth is what the stake majority says.** **The measurement says the scoring does not even govern the outcome: rewards track STAKE, not quality.** ⛔ **An evaluation mechanism whose results are overwhelmed by stake is not an evaluation mechanism in any operative sense.**

⚠ **And the coalition finding matters on its own: the remedy is framed as ELEVATING the coalition size needed for a 51 percent attack, which means the current size is low enough to be worth capping.**

⭐⭐ **Read against Proposal D: a system can perform well on every evaluation and be untrustworthy once the evaluation ends. Here, a system can perform well on every evaluation and be paid on stake regardless.** **Two independent failure modes of evaluation-as-governance, stacked.**

---

## 2. The same shape in the compute marketplaces

**Akash:** a reverse auction with bids in escrow and per-block settlement. **"Audited attributes" let a tenant prefer certain providers.** ⛔ **Nothing read says Akash verifies that a workload ran correctly.** **Audit is reputation.**

**Render:** ⚠ **Read from crypto explainer sites, NOT from Render's own documentation, and treated accordingly.** **Those secondaries describe a "Proof of Render" consensus in which jobs are allocated by tier, hardware, time on network, user reputation, node reputation score and OctaneBench score, and in which node operators can stake tokens to raise reputation and access more jobs.** ⛔ **Whether anything verifies that the rendering was performed as specified is NOT established, and a phrase in those secondaries claiming trustless validation is not repeated as a finding.**

⭐⭐ **So across three marketplaces the integrity model is the same: who to trust is decided by reputation, stake and audit, not by checking the work.**

---

## 3. The ASI Alliance, and the absence is the third of its kind

**Fetch.ai, SingularityNET and CUDOS.** **Its own stated mission:** *"Our mission is to decentralize AI. We provide a robust, open-source innovation stack that empowers developers, enterprises, and researchers worldwide to build ethical, scalable, and groundbreaking AI solutions, ensuring that advanced intelligence remains a shared, accessible resource."*

**The stack as described: ASI:Chain, a Layer-1 for AI coordination; ASI-1 Mini, a Web3-native LLM for autonomous agents; ASI:Cloud for GPU and inference; Agentverse for multi-agent applications; OpenCog Hyperon for AGI research.**

🚨 **The front page contains no statement about data provenance, integrity, authenticity, or verification of what agents ingest or produce.** ⚠ **One page, read through a fetcher, and an absence from one page is weak evidence. It is recorded because of what it joins.**

⭐⭐⭐ **This is the THIRD instance of the same absence in the same space.** **The ITU-T embodied AI charter uses the word security zero times. The systematic quadruped security survey names eight open defense gaps and not one is authenticating the sensor reading. And a decentralized AI stack's own mission statement does not mention the integrity of what its agents consume.** ⛔ **The layer that asks where the bytes came from is missing from the field, consistently, across standards, academia and industry.**

---

## 4. ⭐⭐ What this gives the sprint

**A contrast, and it is the useful kind because it is about what we would refuse to build.**

**Every network here answers "can I trust this participant" with reputation, stake, audit or a majority vote.** **Our architecture answers a narrower question, "are these the same bytes", with an equality test that anyone can re-run with no account and no permission.** ⭐ **That is not better at their problem. It is a different problem, and conflating the two would be the anchor-versus-reach collapse our ladder exists to prevent.**

🚨 **And the design input for `indelible.Infrastructure` is concrete: if a reconstruction is ever computed on rented GPUs, reputation is what those markets offer and it is not enough for an evidentiary artifact.** ⭐⭐ **The answer shape is verifiable computation, filed as cluster candidate G, and [[zk-image-transformation-proofs-2022-2024]] shows it is at practical scale for images.** ⛔ **Whether it reaches rendering or reconstruction workloads is unknown and is a real question for that venture.**

## Connections

- **[[network-ecosystems-map-2026]]**, the first-pass map this completes.
- **[[bt6-kinetic-prompt-injection-2026]]** and **[[fg-eai-terms-of-reference-2026]]**, the other two instances of the missing integrity layer.
- **[[zk-image-transformation-proofs-2022-2024]]** and cluster candidate G, the answer shape.
- ⛔ **Still owed: Render's own technical documentation; the ASI Alliance beyond its front page; Akash's provider architecture.**
