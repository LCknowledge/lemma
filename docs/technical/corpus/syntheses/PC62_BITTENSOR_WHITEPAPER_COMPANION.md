# A plain-language companion to the Bittensor whitepaper

**PC-62, step 5. Written 21 November 2026 by R1, for the Steward's own learning.** It follows the edition the Steward read aloud: the bittensor.com web edition, *"Bittensor: A Peer-to-Peer Intelligence Market"* by Yuma Rao, sections 00 to 11 ([[bittensor-whitepaper-versions-2026]]). **Each section gives three things:** what the section says, the terms the Steward flagged while reading (with the recording and timestamp), and **whether it still runs on mainnet** in November 2026 ([[bittensor-mainnet-rules-2026-11]]). The Steward's gap list is in `docs/foundation/transcriptions/2026HintonLecturesAndBittensorWhitepaperRead_listening-sessions-analysis.md`, "For J's own learning".

**How to read the explanations.** The math explanations are standard definitions, written plainly. They are a study aid, not sources: where a definition matters to a design decision, check it against a textbook.

---

## The big picture first

**The paper proposes one network** in which machine-learning models rank each other, the chain pays the highly ranked, and a mechanism makes cheating unprofitable unless a cheater controls most of the stake. **Mainnet today is a different shape.** It is 128 separate markets (subnets), each with its own scoring code run off the chain. The chain only does three things:
- combines each subnet's validator weights;
- pays out;
- decides which subnets survive, by the market price of each subnet's token.

**Keep that in mind throughout: much of the paper is history, and the parts that survive are named below.**

**Yuma Consensus itself is live, not history.** It is the chain's default reward calculation today, run every epoch on 123 of the 128 subnets read on 17 November; five owners have switched theirs to `Null` (the largest-stake validator's weights alone). **What changed is its inside:** the paper's sigmoid became a stake-weighted median with clipping, and its bonds became moving-average bonds. **The paper sets the frame; current operation is in [[bittensor-mainnet-rules-2026-11]] and [[bittensor-root-reborn-etao-governance-2026]]** (Root Reborn, Etao, and who governs).

---

## 00 Abstract and 0.1 Introduction

**What it says.** Benchmarks reward narrow specialists. A market in which models price each other could reward intelligence more broadly. Collusion is the threat, and the answer offered is a mechanism *"resistant to collusion of up to 50 percent of the network weight"*.

**Terms the Steward flagged** (part 1, about 0:00:34 to 0:02:34): **what a commodity is**, and **information-theoretic value**.
- **A commodity**, in economics, is a good whose units are interchangeable, so a market can price them without caring who made them. The paper treats intelligence as one.
- **Information-theoretic value** here means how much a model's outputs reduce other models' uncertainty about the data. The paper later makes this concrete as "the cost of removing a peer" (section 09).

**Still runs?** The aim survives. The 50 percent bound still rests on stake, not on checking the work ([[bittensor-paradigm-article]]).

## 01 Model

**What it says.** Each peer is a function trained on data, *"y = f(x)"*. Peers hold stake **S**. Each peer sets a row of weights **W**, saying how much it values every other peer. A peer's rank is the stake-weighted sum of the weights others give it: **R = Wᵀ·S**.

**Terms the Steward flagged** (part 1, about 0:15:29 to 0:21:56):
- **D = [x, y]** is the dataset: inputs x with their answers y.
- **Σ (capital sigma)** means "add up". **Σᵢ Lᵢ·Sᵢ** reads "for every peer i, multiply its loss by its stake, then add them all".
- **t + 1** means "the next time step". A formula with Sₜ₊₁ on the left says how stake changes from one step to the next.
- **The raised T (Wᵀ) is a transpose, not a power.** It flips a table so rows become columns, so **R = Wᵀ·S** collects, for each peer, the weights everyone else gave it, scaled by their stake.
- **Wᵢ,ⱼ** (part 1, about 0:37:36) is one cell of the table: the weight peer i gives peer j.

**Still runs?** **Yes, in outline.** Validators still set weights, stake still scales them, and the chain still computes ranks as stake-weighted sums. The subtensor code's comment reads `r_j = SUM(i) w_ij * s_i`.

## 02 Incentive

**What it says.** Naive ranking lets a group vote for itself, so the paper adds **trust** and **consensus**. A peer counts as trusted when peers holding more than half the stake give it a non-zero weight. A **sigmoid** turns that into a smooth score.

**Terms the Steward flagged** (part 1, about 0:37:25 and 0:40:30 to 0:41:27; part 3, about 0:17:14 to 0:17:23):
- **The trust matrix T** records who gives non-zero weight to whom.
- **The sigmoid σ** is an S-shaped curve that turns any number into one between 0 and 1. It rises slowly, then steeply around a threshold, then levels off, so it acts like a soft on-off switch.
- **ρ (rho), the "temperature", sets how steep the switch is; κ (kappa), the "shift", sets where it flips.** The paper uses ρ = 10 and κ = 0.5, so the switch flips at half the stake.
- **The Greek letter the Steward asked about in part 3** is the sigmoid σ, written in the formula **C = σ(ρ(TᵀS − κ))**.

**Still runs?** **The sigmoid: no, replaced. Yuma Consensus: yes, as the default.** Mainnet computes consensus as a **stake-weighted median** of validators' weights and **clips** any weight above it. There is no sigmoid in the consensus code read.

## 03 Bonds

**What it says.** Consensus stops crude collusion but does not reward choosing weights well. **Bonds** add a speculative reward. When you weight a peer, you accumulate a share in it, and when others later value that peer, you earn more. The paper's analogy is buying shares early.

**Terms the Steward flagged** (part 1, about 0:44:31 to 0:49:47): **the bond matrix B**, where Bᵢ,ⱼ is the share of peer j owned by peer i. The update **ΔB = W·S** says bonds grow with the weight you give, times your stake.

**Still runs?** **Yes, changed.** Mainnet keeps bonds as an exponential moving average and pays validators dividends from them. The code's comment reads `d_i = SUM(j) b_ij * inc_j`. Bonds are the part of the paper most directly alive today.

## 04 Reaching Consensus

**What it says.** If honest peers do not agree, a colluding group can still win. The chain measures a **loss term**, L = −R·(C − 0.5), which turns negative when most inflation reaches peers above half the trust. *"The chain uses the loss calculation as a peg."*

**Terms the Steward flagged** (part 1, about 0:56:21): **the peg.**
- **A peg is a target the system steers to**, as a currency is pegged to another.
- **Here, the chain raises how many weights each peer must set until the loss turns negative**, that is, until consensus is reached.

**Still runs?** **Not as written.** No loss-pegged edge count was found in the mainnet code read. Mainnet sets minimum and maximum weight counts as parameters instead.

## 05 to 08: Running the Network, Tensor Standardization, Conditional Computation, Knowledge Extraction

**What they say.** These sections describe the original single network:
- peers pass batches of data to each other;
- inputs and outputs share one tensor shape;
- peers learn which neighbors to query (conditional computation);
- a small "student" model can be distilled from the network to run offline.

**Term the Steward flagged** (part 3, about 0:05:17): **"Private data 6".** **The 6 is a footnote marker, not part of the name.** The sentence says private data can be validated over the distilled model.

**Still run?** **No.** Today each subnet defines its own task, its own data and its own validation code, off the chain. That is the paradigm article's *"separation of the chain's core functioning"* from the validation systems.

## 09 Learning Weights

**What it says.** A peer's value is defined as **the cost of removing it**: how much worse the network gets without it. Computing that exactly needs the **Hessian**, so in practice peers use cheaper estimates.

**Terms the Steward flagged** (part 3, about 0:13:48 to 0:15:24):
- **The Hessian** is the table of second derivatives of the error. It describes how the error curves, not just which way it slopes. It is accurate but very costly to compute for large models.
- **A perturbation** is a small nudge to one input or parameter, made to see how much the output changes. The Steward's image of a ripple is close: nudge one peer, and watch how far the effect travels.
- **Fisher information** (part 1, about 0:25:55) is a related measure of how much the data tells you about a parameter. It is often used as a cheaper stand-in for the Hessian.

**Still runs?** **No, as a network rule.** Each subnet's validators now decide how to score miners in their own code; the paper's pruning score is one historical idea among many.

## 10 Collusion

**What it says.** If a cabal (a colluding group) holds less stake than the honest graph, its share shrinks over time under continuous inflation. It must keep adding stake to survive. This is the 50 percent argument made dynamic.

**Terms the Steward flagged** (part 3, about 0:23:34 to 0:25:43): **the symbol beside inflation and stake** is **τ (tau), the emission rate**: how fast new stake is minted each step, as in **Sₜ₊₁ = Sₜ + τ·I**.

**Still runs?** **The assumption, yes.** Mainnet's security still rests on an honest stake majority. Clipping defends against outliers. It does not defend against a consensus that is wrong in the same way everywhere.

## 11 Conclusion

**What it says.** The paper summarizes: a market that measures intelligence by other intelligence, protected from collusion by connectivity-based rewards.

**Where the Steward went from here** (part 3, about 0:41:00 to 0:52:40): the question of who defines a positive outcome, and **C2, a subnet optimized for trust that reaches the ground.** That is recorded as the Steward's own idea in the listening-session analysis, and tested against the live network in [`PC62_BITTENSOR_TRUST_TEST.md`](PC62_BITTENSOR_TRUST_TEST.md).

---

## What mainnet added that the paper never had

- **Subnets and alpha tokens.** Each subnet has its own token, traded against TAO.
- **Pruning by price.** A full network removes the lowest-priced subnet past its immunity.
- **The emission gate.** Payout is concentrated on about 32 subnets.
- **The consensus switch.** A subnet owner may replace consensus with the largest-stake validator's weights.
- **A governing root.** A sudo key sets network parameters, and runtime upgrades need a 2-of-3 triumvirate ([[bittensor-root-reborn-etao-governance-2026]]).
- **Root Reborn and Etao.** Root validators run funds of subnet tokens, and each subnet owner sets its own emission split, with root stakers paid first.

**Sources:** [[bittensor-whitepaper-versions-2026]], [[bittensor-paradigm-article]], [[bittensor-mainnet-rules-2026-11]]. Quotations from the whitepaper are from the web edition fetched 21 November 2026 (page sha256 prefix `3625b4c5c54da22b`; the 17 November fetch's prefix differed, as web pages do).
