# PC-62: does any Bittensor subnet measure trust that reaches the ground?

**Synthesis, PC-62 step 3. Written 21 November 2026 by R1, for the Steward.** It rests on ten nodes in `network-ecosystems` (all `agent-verified`; two are `partial` README-level maps) and the register of all 128 subnets, [`PC62_BITTENSOR_SUBNET_REGISTER.md`](PC62_BITTENSOR_SUBNET_REGISTER.md). None of the nodes is ratified, so nothing here may be cited outside Lemma until they are.

---

## The question

The Steward's working belief, stated in the 2026 listening sessions: **no Bittensor subnet does AI coordination or constraint, or measures trust by what reaches people and living systems.** The walk was to test that belief from the chain's own data and each subnet's own code, not assume it.

## The answer

**The belief holds, at the depth read.** Every subnet's score falls into one of four kinds. The counts are from the register at block 9,530,997; 35 subnets were read in depth, the other 93 at README depth.

| What a subnet's score rests on | Subnets |
|---|---|
| **A digital check:** recomputation, tests, proofs, planted or sealed answers, hardware attestation | 65 |
| **A judgment:** a model, an operator or a vote decides | 20 |
| **The world, through a record someone else keeps:** prices, news, a publisher's page, a platform's count, a provider's signature | 14 |
| **The physical world directly:** SN18's weather (scored against an institution's reanalysis) and SN80's robot trials (recorded by the operator) | 2 |
| **No readable code**, or no scoring (one pays all weight to a treasury) | 27 |

**No subnet authenticates an input from the physical world. No subnet constrains what an AI system may do at the point of action.**

## What the network does well

**Bittensor is a strong market for digital anchors**: answers that are fixed in advance or can be recomputed.
- Planted truths: SN107 scores genome analysis against mutations it injected itself.
- Sealed answers: SN15 grades shopping agents against an answer held back.
- Formal proofs: SN66 pays for proofs that Lean, a proof checker, accepts.
- Recomputation: SN92 and SN96 validators rerun the same model and compare.
- Hardware attestation: SN70 binds a benchmark run to Intel TDX measurements.

**These are verification by equality, inside a digital world.** They prove which model or which code produced an output ([[bittensor-verification-subnets-2026]], [[bittensor-top-emission-subnets-2026]]).

## Where it stops

**Where the physical world enters, it enters through someone else's record:**
- ERA5 reanalysis for SN18 (Copernicus, run by ECMWF);
- price feeds for SN8, SN50, SN89 and SN123;
- the news for SN6 and SN45;
- an outlet's own page for SN69;
- YouTube's count for SN93; merged pull requests for SN74;
- a quantum provider's signature for SN48.

**Each is an institutional anchor: as trustworthy as whoever keeps the record.** ([[bittensor-quantum-and-physical-world-subnets-2026]], [[bittensor-remaining-subnets-2026]].)

**The two direct physical measurements both rest on a custodian.** SN18's ground truth is an institution's model of the atmosphere. SN80's robot trials are filmed by the operator and open to public challenge, which is accountable but not proven ([[bittensor-robotics-subnets-2026]]).

## Three findings for the design

**1. The network has already proven the skeleton of C2.** SN6, SN18 and SN89 run the same loop:
- bind a claim before the truth exists (a hash or a timelock on chain);
- wait for the world;
- score the claim against what happened;
- publish, so anyone can recompute.

**What every one of them lacks is a ground truth authenticated at its source.** An `indelible.`-sealed sensor record is that missing piece. The clearest meeting point found is a forecast or field subnet scored against authenticated measurements instead of a reanalysis.

**2. Verified inference and anchored inputs are two halves.** SN92, SN96 and SN70 prove the computation; nothing proves the input. **C1 (inputs physically tethered to the measurements they represent) is the half the network lacks.** Whether `indelible.` pairs with an existing verification subnet rather than rebuilding that half is a design question for the Steward.

**3. A subnet's trust model is usually its operator's.**
- **The rules:** the chain decides only which subnets survive (by token price; [[bittensor-mainnet-rules-2026-11]]) and how agreement among validators is computed.
- **The judgment:** that happens off-chain, in the subnet's own code.
- **Who really decides:** on at least five subnets (SN23, SN46, SN53, SN77, SN100) a central server sets or signs the weights that validators relay. Five more have switched consensus off.

**For a subnet `indelible.` might operate, this is both a warning and an opening.** The warning: a trust subnet run this way would be trusted only as far as its operator. The opening: one whose verdicts anyone can recompute from authenticated records would be rare on the network.

## What this does not establish

- **The 93 subnets read at README depth are characterized by their own descriptions.** A deeper read could move some between kinds.
- **27 subnets could not be assessed.** Their code is absent or unpublished.
- **Steps 4 and 5 are still owed:**
  - weighing Bittensor against the Steward's two tests (is it trustworthy; does it reach physical well-being);
  - the stake findings;
  - the risk of a network nobody can shut down;
  - the plain-language companion to the whitepaper.

---

## Step 4: Bittensor weighed against the Steward's tests

*Added 21 November 2026. The Steward's two tests, from the listening sessions: is it trustworthy, and does it reach physical well-being, not only digital outcomes? Two risks the Steward named are weighed with them: stake-weighting and unstoppability.*

**1. Is it trustworthy?**
- **Partly, and only where a subnet makes it so.** The chain's own consensus is a stake-weighted median of validators' judgments, a reach by construction ([[bittensor-mainnet-rules-2026-11]]; the project's own paradigm article calls it *agnostic to what is being measured*, [[bittensor-paradigm-article]]).
- **Trust is real only where a subnet's code makes its score recomputable by anyone:** SN66, SN92, SN96 in full mode, SN6, SN18.
- **Elsewhere, trust is in the operator.**

**2. Does it reach physical well-being?**
- **Not yet.** No subnet's score rests on an authenticated measurement of the physical world.
- **The nearest are SN18 and SN80,** both custodial (above).
- **The economic signal points away from it.** The emission gate concentrates TAO on about 32 subnets by token price, and the top of that list is compute rental and inference.

**3. Stake-weighting, in the code at every level.**
- **On the chain:**
  - validator permits go to the largest stakeholders;
  - consensus is weighted by stake;
  - under `Null`, dividends are paid by stake.
- **Across subnets:** a subnet survives by its token's moving price.
- **Inside subnets:** SN37 multiplies a miner's pay by the alpha it holds, and SN48 dispatches work in proportion to stake.
- **The pattern:** quality earns a place; holding capital earns the reward.

**4. Unstoppability, and what limits it.**
- **No single party can switch the network off.** That is the paradigm article's virtue, and it is the Steward's risk: a system that cannot be stopped can shelter a harmful subnet as readily as a useful one.
- **The protocol is governed, though.** The code carries a root origin that sets network parameters (`ensure_root` in the admin calls read). Live values already differ from the code's defaults; network immunity, for example, is 432,000 blocks against a default of 1,296,000.
- **Subnet owners can change their own rules**, including switching consensus off.
- **Answered 24 November, as far as the documentation goes:** a sudo key sets parameters and can enable or freeze mechanisms, and runtime upgrades need a 2-of-3 "triumvirate" to approve out-of-band ([[bittensor-root-reborn-etao-governance-2026]]). **No outsider can switch Bittensor off; a few unnamed keyholders can change it.** The triumvirate's members are not named in anything read.

**Weighed together:**
- **Bittensor is a capable market for computation that can be checked, and a weak instrument for trust in the world.**
- **What it lacks is the authenticated ground truth that `indelible.` is built to supply.**
- **What it offers is a proven commit-then-score loop and an audience of verification subnets** that could consume such ground truth.
- **Whether to build there is the Steward's decision.** On the evidence, a trust subnet would be distinctive on the network only if:
  - its verdicts are recomputable by anyone, from records sealed at the sensor;
  - its rewards do not scale with stake.
