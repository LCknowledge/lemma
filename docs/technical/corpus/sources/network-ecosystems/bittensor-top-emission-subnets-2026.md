---
node: bittensor-top-emission-subnets-2026
cluster: network-ecosystems
themes: [decentralized-substrate, anchor-vs-reach, verifiable-computation]
status: partial
title: "The rest of Bittensor's top 32 subnets by emission, read at the README level: compute rental, inference, training and agent markets whose scores are checks of hardware, recomputation, test suites or market outcomes; the physical world appears only through platform metrics (SN93's YouTube analytics) and simulation (SN124's drone pilots)"
author: "Subnet owners of SN3, 4, 5, 8, 9, 14, 15, 24, 28, 34, 36, 51, 56, 64, 68, 75, 83, 93, 97, 107, 110, 114, 120 and 124"
url: https://github.com/Datura-ai/lium-io
source_type: org-site
date_published: "each repository's main branch as fetched 21 November 2026; commits in the table"
date_captured: 2026-11-21
epistemic_status: "**`partial` on purpose: a README-level map, not a code reading.** Each subnet's declared repository was fetched through the GitHub API on 21 November 2026 and its README read for its opening description and the lines on scoring, validation and rewards; nothing deeper. **What each scores is as its own README states it.** SN64's repository is its CLI; its validator lives in `rayonlabs/chutes-api`, not read. SN110 declares no repository. Emission ranks are from block 9,530,997 ([[bittensor-mainnet-rules-2026-11]]). Quotations machine-checked against the fetched READMEs."
relevance: "PC-62 step 2, sixth batch: the subnets that receive most of the network's emission. The question for each: what is scored, and is the score an anchor or a reach."
parents: [bittensor-mainnet-rules-2026-11]
children: []
cite_authors: "Bittensor subnet owners"
cite_year: 2026
cite_title: "Bittensor top-emission subnet repositories [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/Datura-ai/lium-io"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); commits cited in the table"
cite_status: agent-verified
cite_provenance: external
---

# The rest of Bittensor's top 32: what the money pays for

## Summary

**Most of Bittensor's emission pays for compute and model markets.** That means GPU rental, inference gateways, model training and agent competitions. **Their scores are checks of hardware, recomputation, test suites or market outcomes.** Several are digital anchors in the narrow sense: the right answer is fixed or recomputable. **The physical world appears twice:** SN93 scores creators by YouTube's reported engagement, and SN124 trains drone pilots in simulated worlds.

## The table

| SN | Name, rank | What its README says it scores | Anchor or reach | Commit |
|---|---|---|---|---|
| 51 | lium.io, 1 | GPU rental; nodes checked every 15 minutes for hardware, GPU, network and ports | digital (hardware checks) | 58ddd81b8a |
| 64 | Chutes, 2 | Serverless AI compute; GraVal checks that GPUs are what miners claim | digital (hardware checks) | 08d7987285 (CLI only) |
| 107 | Minos, 3 | Genomic variant calling against hidden synthetic mutations | digital anchor (planted truth) | 745e33be2c |
| 4 | Targon, 4 | Confidential compute with remote attestation | digital, hardware-rooted | 5752bfa50e |
| 120 | Affine, 5 | Training batches kept only if they improve a model on a private held-out set; consensus `Null` | digital (private test) | e1e787a8a5 |
| 110 | Green Compute, 6 | No repository declared | unknown | none |
| 8 | Vanta, 9 | Trading signals scored by portfolio returns | market outcome | 055b1f2087 |
| 36 | Weir, 10 | GPU rental; validators check the cards are real and fast | digital (hardware checks) | b3823a1bdf |
| 15 | ORO, 11 | Shopping agents graded against a sealed answer, 1 or 0 | digital anchor (sealed answer) | 9eba92661e |
| 114 | SOMA, 12 | Context compression for agents, on agent workloads | digital (measured cost) | 611a7b2908 |
| 28 | SayGM, 14 | Resold model API capacity through a TDX gateway | digital, hardware-rooted | f8b35dbe4a |
| 97 | Ingot, 17 | Quantized copies scored by closeness to a fixed teacher | digital anchor (recomputable) | 28e16f3b3d |
| 9 | iota, 18 | Distributed pretraining; validators spot-check work | digital (spot checks) | 7c33c02e65 |
| 75 | Hippius, 20 | Decentralized storage and compute | digital (service checks) | 2eb6561163 |
| 3 | Teutonic, 21 | Pretraining checkpoints, king of the hill by paired loss | digital anchor (recomputable) | 31924e3fd2 |
| 68 | NOVA, 22 | Drug candidates screened by ML models | reach (model-scored) | 888e7e4618 |
| 93 | Bitcast, 23 | Creators' videos scored in USD by YouTube Analytics, with LLM brief matching | platform metric | b8af43566a |
| 56 | Gradients, 24 | Training recipes compared on the same tasks and hardware | digital (benchmarks) | 5bf3ea0289 |
| 34 | Yugos, 26 | Routing decision models scored on value and cost | digital (benchmarks) | 1644773cc7 |
| 5 | Hone, 27 | Software tasks graded by a verifier in isolated workspaces | digital anchor (tests) | db5b106c53 |
| 24 | ms.computer, 28 | Customer workloads in a sandbox; validators check the published agent runs; consensus `Null` | digital (attested build) | eb1b8631d1 |
| 124 | Swarm, 29 | Drone-pilot AI in fresh simulated worlds every 14 days | digital (simulation) | b0cc5dd3ff |
| 83 | CliqueAI, 31 | Maximum-clique solutions to graph problems | digital anchor (checkable) | 0d3488ab80 |
| 14 | Cacheon, 32 | Inference-speed contributions measured end to end | digital (measured speed) | 9d44335075 |

## Key claims (with quotes)

**1. SN107 plants the truth it scores against.** *"Every 72 minutes, the platform generates a fresh challenge genome (BAM file) containing hidden synthetic mutations injected using HelixForge at read level."*

**2. SN15 grades against a sealed answer.** *"Scoring** grades each finish against the task's sealed answer: 1 if it is fully correct and within the world's stated budgets, otherwise 0"*.

**3. SN93 scores real-world attention in money, through a platform.** Creators publish YouTube videos and validators *"verify engagement via the YouTube"* Analytics API and *"score videos in USD terms"*.

**4. SN124 trains drone pilots in worlds built for the test.** *"None of these worlds exist until the benchmark builds them."*

## Relevance to indelible

**The money flows to markets with digital anchors, and that is a fair description of what Bittensor does well.** Planted truths (SN107), sealed answers (SN15), recomputation (SN3, SN97) and checkable solutions (SN83) are all verification by equality inside a digital world.

**The pattern from the earlier batches holds:**
- **no top-32 subnet authenticates an input from the physical world;**
- **the nearest are platform-reported metrics (SN93) and simulation (SN124).**

**Two have direct design interest:**
- **SN93 is a live creator-payment market.** Its value signal is YouTube's own count, not a record anyone can verify. That is the gap `indelible.`'s "provenance to payment" line and CoBuild's PC-64 (link 5, return) address.
- **SN124 trains the drone pilots of the kind `indelible.Infrastructure`'s drone path would carry.** In simulation, the worlds are known. Over real land they are not, and authenticated capture becomes the only ground truth.

## Open questions

1. **SN64's validator (`rayonlabs/chutes-api`) and SN4's attestation flow**: read if a compute partner is ever chosen.
2. **Who holds SN107's and SN15's sealed answers**, and whether they are published after each round.

## Sources read, with links

*Every file this node quotes or relies on, pinned to the commit or page as read, so a reader can return to it.*

*   **SN51 lium.io:** repository https://github.com/Datura-ai/lium-io · README as read: https://github.com/Datura-ai/lium-io/blob/58ddd81b8a/README.md
*   **SN64 Chutes:** repository https://github.com/chutesai/chutes · README as read: https://github.com/chutesai/chutes/blob/08d7987285/README.md
*   **SN107 Minos:** repository https://github.com/minos-protocol/minos_subnet · README as read: https://github.com/minos-protocol/minos_subnet/blob/745e33be2c/README.md
*   **SN4 Targon:** repository https://github.com/manifold-inc/targon · README as read: https://github.com/manifold-inc/targon/blob/5752bfa50e/README.md
*   **SN120 Affine:** repository https://github.com/AffineFoundation/affine · README as read: https://github.com/AffineFoundation/affine/blob/e1e787a8a5/README.md
*   **SN110 Green Compute:** no repository declared in its on-chain identity; nothing to link.
*   **SN8 Vanta:** repository https://github.com/taoshidev/vanta-network · README as read: https://github.com/taoshidev/vanta-network/blob/055b1f2087/README.md
*   **SN36 Weir:** repository https://github.com/weircompute/weir-subnet · README as read: https://github.com/weircompute/weir-subnet/blob/b3823a1bdf/README.md
*   **SN15 ORO:** repository https://github.com/ORO-AI/oro · README as read: https://github.com/ORO-AI/oro/blob/9eba92661e/README.md
*   **SN114 SOMA:** repository https://github.com/DendriteHQ/SOMA · README as read: https://github.com/DendriteHQ/SOMA/blob/611a7b2908/README.md
*   **SN28 SayGM:** repository https://github.com/taostat/gm-miner · README as read: https://github.com/taostat/gm-miner/blob/f8b35dbe4a/README.md
*   **SN97 Ingot:** repository https://github.com/DendriteLabs/ingot · README as read: https://github.com/DendriteLabs/ingot/blob/28e16f3b3d/README.md
*   **SN9 iota:** repository https://github.com/macrocosm-os/iota · README as read: https://github.com/macrocosm-os/iota/blob/7c33c02e65/README.md
*   **SN75 Hippius:** repository https://github.com/thenervelab/thebrain · README as read: https://github.com/thenervelab/thebrain/blob/2eb6561163/README.md
*   **SN3 Teutonic:** repository https://github.com/unarbos/teutonic · README as read: https://github.com/unarbos/teutonic/blob/31924e3fd2/README.md
*   **SN68 NOVA:** repository https://github.com/metanova-labs/nova · README as read: https://github.com/metanova-labs/nova/blob/888e7e4618/README.md
*   **SN93 Bitcast:** repository https://github.com/bitcast-network/bitcast · README as read: https://github.com/bitcast-network/bitcast/blob/b8af43566a/README.md
*   **SN56 Gradients:** repository https://github.com/gradients-ai/G.O.D · README as read: https://github.com/gradients-ai/G.O.D/blob/5bf3ea0289/README.md
*   **SN34 Yugos:** repository https://github.com/BitMind-AI/yugos · README as read: https://github.com/BitMind-AI/yugos/blob/1644773cc7/README.md
*   **SN5 Hone:** repository https://github.com/hone-subnet-org/hone-subnet · README as read: https://github.com/hone-subnet-org/hone-subnet/blob/db5b106c53/README.md
*   **SN24 ms.computer:** repository https://github.com/misscomputer/mscomputer-miner · README as read: https://github.com/misscomputer/mscomputer-miner/blob/eb1b8631d1/README.md
*   **SN124 Swarm:** repository https://github.com/swarm-subnet/swarm · README as read: https://github.com/swarm-subnet/swarm/blob/b0cc5dd3ff/README.md
*   **SN83 CliqueAI:** repository https://github.com/toptensor/CliqueAI · README as read: https://github.com/toptensor/CliqueAI/blob/0d3488ab80/README.md
*   **SN14 Cacheon:** repository https://github.com/latent-to/cacheon · README as read: https://github.com/latent-to/cacheon/blob/9d44335075/README.md

```refs
- key: bittensor-top-emission-subnet-repos-2026-11-21
  authors: "Bittensor subnet owners"
  title: "Repositories of Bittensor subnets 3, 4, 5, 8, 9, 14, 15, 24, 28, 34, 36, 51, 56, 64, 68, 75, 83, 93, 97, 107, 114, 120 and 124, as fetched 21 November 2026 [Computer software]"
  year: 2026
  url: https://github.com/Datura-ai/lium-io
  type: webpage
  status: agent-verified
```
