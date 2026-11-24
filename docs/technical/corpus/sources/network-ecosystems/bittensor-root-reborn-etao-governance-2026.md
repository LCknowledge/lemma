---
node: bittensor-root-reborn-etao-governance-2026
cluster: network-ecosystems
themes: [decentralized-substrate, public-goods-governance, coordination-theory]
status: analyzed
title: "Bittensor as governed in November 2026: Root Reborn turns the 64 root validators into fund managers holding baskets of subnet tokens; Etao lets each subnet owner set how emission splits between owner, validators and miners, with root stakers paid first; and the chain's sudo key, behind a 2-of-3 triumvirate for runtime upgrades, can enable, freeze and tune all of it"
author: "Rao Foundation (Bittensor documentation)"
url: https://www.bittensor.com/docs/guides/root-reborn
source_type: org-site
date_published: "documentation as read 24 November 2026; Root Reborn shipped in runtime v441, Etao in v480 and v481; mainnet reported spec_version 494 on 24 November 2026"
date_captured: 2026-11-24
epistemic_status: "**Primary: the project's own documentation, fetched 24 November 2026 as Markdown from bittensor.com's `llms.mdx` mirror**, sha256 prefixes: Root Reborn guide `7c5356cc4a9e0248`; Basket trading for governance `74e13940c22066cc`; Etao `7660beec9dfa4f43`; Release process `8db6aa6cdff78cdc`. The Root Reborn guide was read in full; the others for governance, the emission split and the upgrade path. **Not read:** the code implementing these (the guides are the project's description of it), press coverage, and the critique by the validator Yuma reported in the press. **The triumvirate's members are not named in anything read.** **One inconsistency is recorded, not resolved:** the Root Reborn guide says basket trading's SDK release is 'live on testnet and not on mainnet yet', while mainnet reported spec_version 494, above the v461 that introduced it. Quotations machine-checked against the fetched files."
relevance: "Closes PC-62 (Steward, 24 November): what the network is and how it is governed now, beyond the 17 November rules node. Answers the trust test's open question, who holds root, as far as the documentation does."
parents: [bittensor-mainnet-rules-2026-11]
children: []
cite_authors: "Rao Foundation"
cite_year: 2026
cite_title: "Root Reborn; Etao; Basket trading for governance; Release process [Documentation]"
cite_container: "Bittensor"
cite_url: "https://www.bittensor.com/docs/guides/root-reborn"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live pages cited"
cite_status: agent-verified
cite_provenance: external
---

# Bittensor's root, its emission split, and who can change the rules

## Summary

**Three things shape Bittensor now that the 17 November reading did not cover:**
- **Root Reborn**: the root network's yield is no longer sold off; 64 root validators each run a fund of subnet tokens.
- **Etao**: each subnet owner sets how its emission is divided, with root stakers paid first.
- **Governance**: a sudo key can switch, freeze and tune these mechanisms, and runtime upgrades need a 2-of-3 "triumvirate".

**"Root" names two different things, and they must not be confused.**
- **The root network** (netuid 0): where TAO is staked, and what Root Reborn changes.
- **The root (sudo) key**: the governance authority over the protocol's parameters.

## Key claims (with quotes)

### Root Reborn: the root network becomes a set of funds

**1. Yield is held, not sold.** Root Reborn *"turns the root network from a passive dividend pipe into a competitive allocation layer."* Yield now accumulates in *"**baskets** — per-validator, escrowed index funds of subnet alpha"*. The reason given: before, *"Every subnet token absorbed a mechanical, price-insensitive sell stream, distorting price discovery."*

**2. Root validators are fund managers, with limited seats.** *"Root validators are transparent fund managers: holdings and trades are public"*. *"Root seats are limited (64): when the network is full, each new registration prunes the **lowest-staked non-immune** member"*. Admission is by burning TAO: *"Admission is **burn-based**"*.

**3. A new root validator is linked to every subnet owner by default.** On registration, *"The hotkey is also auto-childkeyed to every existing subnet owner (100% of stake weight on that subnet), unless you opted out"*.

**4. A concentration cap limits each fund.** No holding may exceed *"the `BasketConcentrationCap` share of fund NAV (1/16 at launch)"*.

**5. Root weights came and went.** The guide records that a weights call was reintroduced in June 2026 and then removed: *"Runtime v461 removed it again."* Validators now change their fund only by trading.

### Etao: the subnet owner sets the split

**6. The split is now each owner's dial.** *"For five years every subnet paid the same split — 18% to the owner, 41% to validators, 41% to miners."* Now an owner may set it within rules: *"`burn + recycle ≤ 33%`; `0 ≤ owner ≤ 33%`"*, *"`validator ≤ 50%`"*, *"`miner ≥ 33%`"*.

**7. Root stakers are paid first, whatever the owner chooses.** They are paid their baseline share *"**off the top of the validator slot**"*. *"Nothing the owner sets, and no later drift in stake or issuance, moves root's payout away from the baseline."*

### Governance: the sudo key and the triumvirate

**8. The sudo key controls these mechanisms.** The governance guide is written *"for whoever holds the chain's root (sudo) key or sits on its"* multisig. *"All of these calls are root-only."* They include enabling basket trading network-wide and freezing a single validator's trading.

**9. Runtime upgrades need a human 2-of-3.** *"CI never upgrades mainnet directly."* The CI key is *"one half of a"* *"2-of-2 deployment multisig that holds a `SudoUncheckedSetCode` proxy on the"* sudo key. *"The triumvirate then approves the proposal 2-of-3 **out-of-band** —"* *"no GitHub credential can unilaterally change the mainnet runtime."*

## Relevance to indelible

**This settles how stoppable Bittensor is.**
- **No outsider can switch it off.**
- **A small group can change it**: a sudo key and a 2-of-3 triumvirate can change the runtime and every parameter, including the mechanisms read here.
- **That is the opposite of unstoppable at the protocol level.** It is governed by a few keyholders, whose names are not in the documentation read. For the Steward's risk (a network that shelters harm because no one can stop it), the answer is that someone can, and who that is matters.

**Capital, not contribution, gains ground again.**
- **Root Reborn gives 64 stake-ranked validators portfolios across every subnet.** It links each new one, by default, to every subnet owner.
- **Etao guarantees root stakers their share first.**
- **Both make TAO stake a claim on the whole network's output.** That is the pattern the trust test found ("quality earns a place; holding capital earns the reward"), now at the top of the system.

**One design opening.** Etao lets a subnet owner raise miners' share well above the old 41% (the guide's own example pays them 62%) and set the owner's cut to zero. **A trust subnet `indelible.` might operate could set its split to reward contributors of authenticated records over capital**, within the limits the root share imposes.

## Open questions

1. **Who the triumvirate members are**, and whether the sudo key itself is a multisig and of whom.
2. **Whether basket trading is live on mainnet**, given the guide's own inconsistency.
3. **The validator Yuma's published critique of Root Reborn**, reported in the press; read at its primary if Bittensor is chosen.

## Sources read, with links

*   Root Reborn guide: https://www.bittensor.com/docs/guides/root-reborn (Markdown as read: https://www.bittensor.com/llms.mdx/docs/guides/root-reborn/content.md)
*   Etao: https://www.bittensor.com/docs/guides/etao (https://www.bittensor.com/llms.mdx/docs/guides/etao/content.md)
*   Basket trading for governance: https://www.bittensor.com/docs/guides/basket-trading-governance (https://www.bittensor.com/llms.mdx/docs/guides/basket-trading-governance/content.md)
*   Release process: https://www.bittensor.com/docs/internals/release-process (https://www.bittensor.com/llms.mdx/docs/internals/release-process/content.md)
*   The documentation index: https://www.bittensor.com/llms.txt
*   Chain version: the public endpoint https://entrypoint-finney.opentensor.ai (`state_getRuntimeVersion`, 24 November 2026)
