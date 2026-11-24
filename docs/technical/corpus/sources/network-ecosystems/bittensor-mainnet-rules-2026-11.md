---
node: bittensor-mainnet-rules-2026-11
cluster: network-ecosystems
themes: [decentralized-substrate, anchor-vs-reach, coordination-theory, threat-models]
status: analyzed
title: "Bittensor mainnet as it runs in November 2026: 128 subnet slots, all occupied; a new subnet replaces the non-immune one with the lowest moving price; emission is gated toward the top 32 by price; consensus is a stake-weighted median, and a subnet owner may switch it off for 'the largest-stake validator's weights'"
author: "Rao Foundation (subtensor); Bittensor mainnet (Finney) chain state"
url: https://github.com/RaoFoundation/subtensor
source_type: org-site
date_published: "subtensor main at be3a11b1a5, committed 16 November 2026; chain state read 17 November 2026 at blocks 9,530,955 to 9,531,003"
date_captured: 2026-11-17
epistemic_status: "**Two primaries: the protocol's source code and the chain's own state.** **Code:** `RaoFoundation/subtensor` (github.com/opentensor/subtensor now redirects there), `main` at `be3a11b1a5` (16 November 2026), files fetched through the GitHub API; sha256 prefixes `lib.rs` `362274d2f476547e`, `coinbase/root.rs` `879df2dd9b340bde`, `coinbase/subnet_emissions.rs` `d48ffc7e65312eb3`, `epoch/run_epoch.rs` `9bca5c03ebbbcab3`, `subnets/subnet.rs` `7da9a16653673272`, `admin-utils/src/lib.rs` `ae1ba37b8bf4527c`, `runtime/src/lib.rs` `b754a5952be0ec63`. **That code is what runs:** the runtime's `spec_version: 491` matches the chain's reported specVersion 491 on 17 November. **Read in part, not in full:** registration and pruning, the emission share and gate, the epoch's consensus and clipping, the consensus switch. Bonds, liquid alpha, commit-reveal, childkeys, collateral, leasing and the root network are unread. **Chain state:** read through the public endpoint `entrypoint-finney.opentensor.ai` with the project's Python SDK, `bittensor` 11.3.2 from PyPI; values decoded by R1 from the code's fixed-point types (I96F32, U64F64). **Emission and owner-held figures are one block's snapshot** and move every block. Code quotations machine-checked against the fetched files."
relevance: "PC-62, step 1 (current rules) and the frame for step 2 (the subnets). **Settles the Steward's 'top 128' frame from the chain itself**, and shows what 'holding a place' rests on: market price, not what a subnet measures. Sets up the anchor-versus-reach reading of every subnet."
parents: [bittensor-whitepaper-versions-2026, bittensor-paradigm-article]
children: []
cite_authors: "Rao Foundation"
cite_year: 2026
cite_title: "subtensor [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/RaoFoundation/subtensor"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); commit be3a11b1a5 cited"
cite_status: agent-verified
cite_provenance: external
---

# Bittensor mainnet, November 2026: the rules that decide which subnets live and what they earn

## Summary

**The whitepaper's mechanism is history; this is what runs.** As of 17 November 2026, Bittensor has **128 subnet slots and every one is taken**. A newcomer can still register, at a lock cost of about τ171, but **only by removing an incumbent: the non-immune subnet whose moving price is lowest.** Price also sets emission, and **an emission gate centers TAO emission on about 32 subnets.** Inside each subnet, **consensus is a stake-weighted median of validators' weights**, and **a subnet's owner may switch consensus off altogether.**

## Key claims (with quotes)

**1. The limit is 128, set in code and confirmed on chain.** `lib.rs`: *"Default value for subnet limit."* returning 128; the chain's `SubnetLimit` read 128. Chain state held netuids 1 to 128 plus root (netuid 0): 126 started, 2 registered and not yet started.

**2. A full network removes the lowest-priced subnet that is past its immunity.** Registration checks the limit and, when it is reached, calls `get_network_to_prune` (`subnet.rs`). That function (`coinbase/root.rs`): *"// Skip immune networks."*, then picks the lowest `get_moving_alpha_price`; *"// If tie on price, earliest registration wins."* Network immunity on chain: **432,000 blocks** (governance has set this below the runtime default of 1,296,000); at 12-second blocks, about 60 days. **Fifteen subnets were immune** on 17 November.

**3. The moving price is a market price.** `SubnetMovingPrice` is documented *"The subnet moving price."*; it is an exponential moving average of the subnet's alpha-token pool price in TAO, capped at 1.0 (`staking/stake_utils.rs`, `update_moving_price`). **Nothing in the pruning rule reads what a subnet measures or how well.** On 17 November the lowest non-immune moving price was SN109 (Finsight), about 0.0015, then SN84 and SN57 (no identity set), SN55 (NIOME), SN40 (Ralph).

**4. Emission across subnets follows price, then passes a gate.** `get_shares` takes EMA-price shares, scales each by one minus `MinerBurned`, then applies the gate. The gate's own documentation: *"Rank mode (`EmissionBarRank` N > 0): theta is the Nth-largest demand"* share. It is a Hill function; its comment, split at a line break: *"passes exactly 1/2 at the bar, ~1 well above it, and ~0 well"* … *"below it."* The code's comment on the default, split at a line break: *"Near the pre-upgrade q=0.75 crossing (~rank 28 on current demand) so the"* … *"upgrade does not shift the emission curve; rank mode then tracks N=32."* On chain: `EmissionBarRank` 32, gate exponent 3. **At block 9,530,997, ninety-nine subnets received TAO-side emission; the top 10 took 49.4% and the top 32 took 89.5%.**

**5. Miner emission is withheld when the subnet's owner holds the receiving key.** `MinerBurned`: *"Proportion (0..1) of this tempo's miner"* emission *"that was withheld from miners during emission distribution"* because the recipient hotkey *"is owned by the subnet owner (immune key)."* **At that block, 25 subnets had all their miner emission withheld this way, and 47 at least half.** **It is one period's figure:** one tempo (a single payout period of roughly 20 to 72 minutes, depending on the subnet's tempo setting) ending before block 9,530,997, read on 17 November 2026. It shows where that period's miner emission went, not whether outside miners take part or have been paid at other times; a claim about a subnet's history needs readings across many tempos.

**6. Consensus inside a subnet is a stake-weighted median, with clipping.** `run_epoch.rs`: *"// Calculate consensus as stake-weighted median of weights."* then *"// Clip weights at majority consensus."* Validator permits go to the top stakeholders up to the subnet's maximum. This matches the corpus's 16 September reading ([[network-ecosystems-map-2026]]) and replaces the whitepaper's sigmoid ([[bittensor-whitepaper-versions-2026]]).

**7. A subnet's owner may turn consensus off.** The type: *"Use the largest-stake validator's weights and stake-proportional dividends."* (the `Null` mode, beside `Yuma`). The call, `sudo_set_epoch_consensus`: *"Selects Yuma or Null reward calculation while preserving epoch scheduling."*, callable by the subnet owner or root. **On 17 November five subnets ran `Null`: SN24 (ms.computer), SN37 (Aurelius), SN42 (CADmind), SN116 (Carbon), SN120 (Affine).** Affine was fifth by TAO-side emission.

## Relevance to indelible

**"Holding a place" is a price, not a verdict on the work.** The 128 slots are not a ranking of quality; they are every slot there is, and the one that goes is the one the market has priced lowest after immunity. **Emission concentrates further, on about 32.** For a subnet that `indelible.` might build, survival and income depend on holders buying its alpha token, whatever it measures.

**Two levels of reach-tier verdict.** Across subnets, price decides; within a subnet, a stake-weighted median of validators decides, or, under `Null`, the single largest-stake validator. **Neither level anchors a score to the physical world; a subnet can only do that inside its own validator code**, which is where PC-62's step 2 must look.

**The Steward's stake concern is in the code at every level**: validator permits by stake, consensus weighted by stake, and dividends proportional to stake under `Null`.

**Five subnets, including one that describes itself as decentralized alignment, run with consensus off.** That bears directly on the Steward's question of whether any subnet does constraint or trust measurement: **a subnet's description is not its mechanism**, and both must be read.

## Open questions

1. **Bonds, liquid alpha and commit-reveal as implemented**: unread; they govern how validators are paid for agreeing early.
2. **The root network and the alpha-to-TAO conversion**: unread.
3. **Whether the 432,000-block immunity, the rank-32 gate and the `Null` mode were adopted by on-chain governance or set by root**, and who holds root: unread.
4. **The total block emission and the share not captured by `SubnetTaoInEmission`**: the per-block sum read, about 0.142 TAO, is TAO injected into subnet pools only, and is not the whole issuance.

## Sources read, with links

*Every file this node quotes or relies on, pinned to the commit or page as read, so a reader can return to it.*

**Protocol source, `RaoFoundation/subtensor` at `be3a11b1a5`:**
*   https://github.com/RaoFoundation/subtensor/blob/be3a11b1a5/pallets/subtensor/src/lib.rs
*   https://github.com/RaoFoundation/subtensor/blob/be3a11b1a5/pallets/subtensor/src/coinbase/root.rs
*   https://github.com/RaoFoundation/subtensor/blob/be3a11b1a5/pallets/subtensor/src/coinbase/subnet_emissions.rs
*   https://github.com/RaoFoundation/subtensor/blob/be3a11b1a5/pallets/subtensor/src/coinbase/block_step.rs
*   https://github.com/RaoFoundation/subtensor/blob/be3a11b1a5/pallets/subtensor/src/epoch/run_epoch.rs
*   https://github.com/RaoFoundation/subtensor/blob/be3a11b1a5/pallets/subtensor/src/subnets/subnet.rs
*   https://github.com/RaoFoundation/subtensor/blob/be3a11b1a5/pallets/subtensor/src/subnets/dissolution.rs
*   https://github.com/RaoFoundation/subtensor/blob/be3a11b1a5/pallets/subtensor/src/staking/stake_utils.rs
*   https://github.com/RaoFoundation/subtensor/blob/be3a11b1a5/pallets/subtensor/src/utils/misc.rs
*   https://github.com/RaoFoundation/subtensor/blob/be3a11b1a5/pallets/subtensor/src/macros/config.rs
*   https://github.com/RaoFoundation/subtensor/blob/be3a11b1a5/pallets/admin-utils/src/lib.rs
*   https://github.com/RaoFoundation/subtensor/blob/be3a11b1a5/runtime/src/lib.rs
**Chain state:** the public endpoint https://entrypoint-finney.opentensor.ai, read with the `bittensor` SDK 11.3.2 (https://pypi.org/project/bittensor/11.3.2/).

```refs
- key: subtensor-be3a11b1a5
  authors: "Rao Foundation"
  title: "subtensor, commit be3a11b1a5 [Computer software]"
  year: 2026
  type: webpage
  status: agent-verified
  url: https://github.com/RaoFoundation/subtensor/tree/be3a11b1a5
  note: "main at 16 November 2026; runtime spec_version 491, matching mainnet on 17 November 2026"
- key: finney-chain-state-2026-11-17
  authors: "Bittensor network"
  title: "Finney mainnet chain state, blocks 9,530,955 to 9,531,003 [Data set]"
  year: 2026
  type: webpage
  status: agent-verified
  url: https://entrypoint-finney.opentensor.ai
  note: "public RPC endpoint; read with bittensor 11.3.2 (PyPI) at blocks 9,530,955 to 9,531,003"
```
