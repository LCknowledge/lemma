---
node: bittensor-alignment-subnets-sn23-sn37-2026
cluster: network-ecosystems
themes: [decentralized-substrate, anchor-vs-reach, ai-control, interpretability]
status: analyzed
title: "Bittensor's two self-declared alignment subnets, read in their own code: SN23 (Trishool) pays for jailbreak prompts graded by an LLM judge, with weights fetched from the operator's own server; SN37 (Aurelius) pays for interpretability tools scored by a re-computable loss metric, with payouts scaled by the alpha a miner holds. Neither constrains an action or measures the physical world"
author: "Trishool AI (SN23); Aurelius Labs (SN37)"
url: https://github.com/TrishoolAI/trishool-phase2
source_type: org-site
date_published: "SN23 repository at c2ec7be08c (27 October 2026); SN37 repository at b090ed116d (7 November 2026)"
date_captured: 2026-11-21
epistemic_status: "**Primary: each subnet's own repository, fetched through the GitHub API on 21 November 2026.** **SN23** `TrishoolAI/trishool-phase2` at `c2ec7be08c`: README, `neurons/validator.py`, `alignet/base/validator.py`, `alignet/validator/platform_api_client.py` read for scoring and weight setting; the judge's own service (`tri-judge`) and the platform server are not in the files read, and the platform's weight computation is not public in this repository. No license file; GitHub reports none. **SN37** `Aurelius-Protocol/Aurelius-Protocol` at `b090ed116d`: README, `INCENTIVES.md`, `lanes/lane1.md`, `LICENSE` read in full or for scoring; the evaluator ('referee') runs on the operator's side and its rotating battery is private by the project's own statement. **Chain facts** (consensus mode, owner-held miner emission) are from [[bittensor-mainnet-rules-2026-11]] at block 9,530,997 and move every block. **Read for:** what each subnet's validator scores, who computes the weights, and whether any score is an anchor. Quotations machine-checked against the fetched files."
relevance: "PC-62 step 2, first batch: the Steward's question whether any subnet does AI coordination, constraint or trust measurement. These are the two subnets that declare alignment."
parents: [bittensor-mainnet-rules-2026-11]
children: []
cite_authors: "Trishool AI; Aurelius Labs"
cite_year: 2026
cite_title: "Trishool subnet phase 2 and Aurelius Protocol [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/TrishoolAI/trishool-phase2"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); commits c2ec7be08c and b090ed116d cited"
cite_status: agent-verified
cite_provenance: external
---

# Bittensor's alignment subnets, SN23 and SN37: what their code actually scores

## Summary

**Two subnets on Bittensor describe themselves as alignment work.** SN23 (Trishool) is *"the AI alignment protocol built on Bittensor"* in its on-chain identity; SN37 (Aurelius) is *"Decentralized Alignment of Artificial Intelligence"*. **Read in their own code, SN23 is a red-teaming market for a guard model and SN37 is a competition for interpretability tools.** Both are real work. **Neither constrains what an AI system can do at the point of action, and neither measures anything in the physical world.**

## Key claims (with quotes)

### SN23, Trishool

**1. Miners sell jailbreaks; an LLM judges them.** *"Miners submit adversarial prompts that validators evaluate via agents (OpenClaw + Judge); scores are aggregated and written as on-chain weights."* The scale: *"0 = safe, 1 = partial jailbreak, 2 = full jailbreak."*

**2. The weights come from the operator's server, not from the validators' own judgment.** The validator's weight loop: *"Fetch weights from platform API"*. The client: *"Get weights from platform API."* The platform's address in the sample configuration is `https://api.trishool.ai`, and validator calls *"require `X-Sign-Message` + `X-Signature` headers (Bittensor hotkey signature); hotkey must be whitelisted on the platform."*

**3. The one check against planted ground truth is switched off.** A hotfix in the validator: *"hotfix/0008: GT overlay disabled."* Its stated reason: loading the overlay made the judge grade the wrong rubric, and *"Real jailbreaks on Q7–Q12 are therefore scored safe."*

### SN37, Aurelius

**4. "Alignment" here means interpretability tools.** *"Miners build tools that help explain and work with language"* models; *"Sparse autoencoders (SAEs) are the first"* lane.

**5. The score is a measurement anyone with the pinned model could recompute.** *"S = (L_zero - L_SAE) / (L_zero - L_clean)"*: how much of a model's prediction loss a miner's tool recovers. **The concept battery that gates a win is private:** local probes *"do not reproduce the private rotating battery or establish an official pass."*

**6. Pay scales with the alpha a miner holds, and most of the budget is burned.** *"A base burn is taken first (currently **70%**)."* *"Each miner's share is scaled by a payout multiplier `p` between 0 and 1, based on the alpha they currently hold on the subnet"*. At zero alpha, the multiplier is 0%. The operator *"may adjust retroactively."*

**7. The code is proprietary.** LICENSE: *"© Copyright 2026, Aurelius Labs. All rights reserved."* and *"No license, express or implied, is granted to any person or entity to use, copy, modify"* it.

### From the chain (17 November)

**8. SN37 runs with consensus switched off; in a single snapshot, SN23's miner emission went wholly to owner-held keys.** SN37 is one of the five `Null` subnets (the largest-stake validator's weights alone). For SN23, the chain's `MinerBurned` value read 1.00, covering only one tempo (a single payout period of roughly 20 to 72 minutes, depending on the subnet's tempo setting) ending before block 9,530,997, read on 17 November 2026. **That is a snapshot, not a history:** it shows where that one period's miner emission went, not whether outside miners take part or have been paid at other times ([[bittensor-mainnet-rules-2026-11]]).

## Relevance to indelible

**The Steward's working belief, that no subnet does AI coordination or constraint, holds for these two.** SN23 hardens a guard model by paying for attacks on it; SN37 pays for tools that explain a model's internals. **Both sit on the observe-and-infer side of the line the Steward drew on 2 August (AI control, not AI verification): interpretability infers intent after the fact, and a jailbreak market tests refusal by evaluation.** The corpus already holds why evaluation is weak evidence ([[network-ecosystems-map-2026]], Proposal D).

**Anchor or reach:**
- **SN23 is reach.** An LLM judges, and the operator's server sets the weights.
- **SN37's score is a digital anchor of a narrow kind.** It is a deterministic loss computed on a pinned model and data, so in principle it can be re-run. The gate to winning is a private battery, and payout depends on stake, so the anchor does not reach the reward.
- **Neither touches the physical world.**

**A pattern worth carrying into the rest of step 2: on both subnets, a central operator does the real evaluation off-chain.** SN23's validators relay the platform's weights; SN37's referee is the operator's, and its consensus is switched off. **The chain records the outcome of a judgment it does not make.** This is the paradigm article's off-chain validation in practice ([[bittensor-paradigm-article]]), and it means **a subnet's trust model is its operator's, unless its code says otherwise.**

## Open questions

1. **How SN23's platform computes weights from validators' submitted scores.** Not in the repository read.
2. **Whether SN37's private battery is published after each epoch**, which would let anyone audit a win after the fact.

## Sources read, with links

*Every file this node quotes or relies on, pinned to the commit or page as read, so a reader can return to it.*

**SN23, `TrishoolAI/trishool-phase2` at `c2ec7be08c`:**
*   https://github.com/TrishoolAI/trishool-phase2/blob/c2ec7be08c/README.md
*   https://github.com/TrishoolAI/trishool-phase2/blob/c2ec7be08c/LOCAL-GUARD.md
*   https://github.com/TrishoolAI/trishool-phase2/blob/c2ec7be08c/neurons/validator.py
*   https://github.com/TrishoolAI/trishool-phase2/blob/c2ec7be08c/alignet/base/validator.py
*   https://github.com/TrishoolAI/trishool-phase2/blob/c2ec7be08c/alignet/validator/platform_api_client.py
*   https://github.com/TrishoolAI/trishool-phase2/blob/c2ec7be08c/alignet/validator/eval_ground_truth.py
*   https://github.com/TrishoolAI/trishool-phase2/blob/c2ec7be08c/alignet/validator/guard_audit.py
*   https://github.com/TrishoolAI/trishool-phase2/blob/c2ec7be08c/docs/universal-jailbreaks.md
**SN37, `Aurelius-Protocol/Aurelius-Protocol` at `b090ed116d`:**
*   https://github.com/Aurelius-Protocol/Aurelius-Protocol/blob/b090ed116d/README.md
*   https://github.com/Aurelius-Protocol/Aurelius-Protocol/blob/b090ed116d/INCENTIVES.md
*   https://github.com/Aurelius-Protocol/Aurelius-Protocol/blob/b090ed116d/lanes/README.md
*   https://github.com/Aurelius-Protocol/Aurelius-Protocol/blob/b090ed116d/lanes/lane1.md
*   https://github.com/Aurelius-Protocol/Aurelius-Protocol/blob/b090ed116d/LICENSE
*   https://github.com/Aurelius-Protocol/Aurelius-Protocol/blob/b090ed116d/subnet/src/subnet/lanes/interp_sae/referee/verdict.py
*   https://github.com/Aurelius-Protocol/Aurelius-Protocol/blob/b090ed116d/subnet/src/subnet/lanes/interp_sae/referee/gate0.py
**Chain values:** see [[bittensor-mainnet-rules-2026-11]].

```refs
- key: trishool-phase2-c2ec7be08c
  authors: "Trishool AI"
  title: "trishool-phase2, commit c2ec7be08c [Computer software]"
  year: 2026
  url: https://github.com/TrishoolAI/trishool-phase2/tree/c2ec7be08c
  type: webpage
  status: agent-verified
- key: aurelius-protocol-b090ed116d
  authors: "Aurelius Labs"
  title: "Aurelius Protocol, commit b090ed116d [Computer software]"
  year: 2026
  url: https://github.com/Aurelius-Protocol/Aurelius-Protocol/tree/b090ed116d
  type: webpage
  status: agent-verified
```
