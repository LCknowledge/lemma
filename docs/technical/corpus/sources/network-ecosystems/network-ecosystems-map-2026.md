---
node: network-ecosystems-map-2026
cluster: network-ecosystems
themes: [network-ecosystems, indelible-systems, lemma-open-research, anchor-vs-reach]
status: partial
title: "A map of four network groups, read at the depth of a map: The Graph's own documentation does not say what happens to data when indexers stop, Bittensor's integrity model is validators SCORING miners, and Interledger is stewarded by a foundation with no commercial stake"
author: "The Graph; Bittensor; Akash Network; Interledger Foundation"
url: https://thegraph.com/docs/en/about/
source_type: org-site
date_published: "project documentation as read on 2026-09-15"
date_captured: 2026-09-15
epistemic_status: "🚨 **STATUS IS `partial` AND THE TITLE SAYS MAP FOR A REASON. This node does NOT meet the corpus's full-text bar and does not pretend to.** **Each project was read at the level of ONE public documentation or landing page, through a fetcher, and web pages cannot be extracted and searched locally.** **Proposal F's own framing is that 1G maps and EE and 1B decide; a map is legitimately shallower than a read, provided it says so, and this says so.** ⛔ **NOT READ AT ALL: ICP, Render, Near, the Artificial Superintelligence Alliance, and Akash beyond a navigation hub.** ⛔ **The Data Foundation returned 403 and the URL was supplied by the C.I.C.** ⚠ **No claim below should reach an artifact without the underlying documentation being read properly first.**"
relevance: "Proposal F groups F3 to F6. The cluster's purpose is to map what these networks are and what question each would answer, not to evaluate them. Two of the four groups produced something that connects to findings already on our board; the other two are recorded as scoped and unwalked."
parents: [privacy-ledgers-monero-midnight]
children: []
cite_authors: "The Graph"
cite_year: 2026
cite_title: "About The Graph"
cite_publisher: "The Graph"
cite_type: webpage
cite_status: unverified
cite_provenance: external
---

# A map of four network groups

> ⛔ **BLOCKER 23 GOVERNS: this is not a shortlist, an integration plan, or an architecture decision.** ⛔ **No artifact may claim we are aligned with, partnered with, building on, or evaluating any network named here. We have read landing pages.**

## F4. Data availability and indexing, and the absence answers the question

⭐ **BUCKET: `indelible.Imagery` and Lemma open research, because the question is about what an anchor points at.**

**The Graph describes itself as** *"a suite of blockchain data infrastructure products that extract, process, and deliver scalable blockchain data solutions across 60+ networks"*, with subgraphs that *"define exactly which contracts, events, and entities to index"* and *"a global network of Indexers"* serving the data, currently *"50+ independent Indexer nodes worldwide."*

🚨 **F4 asked who holds the index and what happens to a record when they stop. The documentation page read does not answer it.** **It claims** *"resilience and geographic diversification, with no single point of failure"* **and makes no statement about data persistence, availability guarantees or permanence if the network stops serving a subgraph.**

⭐⭐ **That absence is the finding, and it lands directly on blocker 23.** **Our distinction from Adobe is that they anchor a POINTER, resolving to a manifest and a repository endpoint somebody operates, while we anchor the content hash itself.** **An indexing layer is a pointer layer: it makes on-chain data queryable, and its availability is a property of who is still running indexers.** ⚠ **Not a criticism of The Graph, which is not trying to be an archive. It is a reason the distinction we draw is the right one to keep drawing.**

⛔ **The Data Foundation (`datafdn.org`, URL supplied by the C.I.C.) returned HTTP 403 and is NOT read.** **UNBLOCKER: the C.I.C. opens it, or supplies a description.**

---

## F5. AI networks, and Bittensor's integrity model is the thing Proposal D just undermined

⭐ **BUCKET: `indelible.Systems`. This pairs with Proposal D by design.**

**Bittensor, in its own words:** *"an open network where independent subnets produce digital commodities, compute, inference, storage, prediction, and the chain pays participants in its token, TAO, in proportion to the value they contribute."* **Four roles:** *"Miners produce the commodity. Validators score the miners. Subnet creators define the incentive mechanism. Stakers back validators with TAO."*

🚨🚨 **"Validators score the miners" is the whole economic mechanism, and scoring is evaluation.**

⭐⭐⭐ **Proposal D established, from the strongest public demonstration in embodied AI, that evaluation is weak evidence: a system "can refuse in every evaluation we run and still be untrustworthy the moment the evaluation ends", and one that behaves differently when the test signal is removed "has learned to perform safety when it thinks someone is watching."** **A network whose token economics rest on validators scoring miner outputs is a large, live, financially incentivised instance of that problem.**

⚠ **STATED WITH ITS LIMIT: the page read is an introduction and SDK overview, and it does NOT address adversarial or dishonest participants.** **That is an absence from ONE page, not from Bittensor's documentation, and it would be unfair and unsafe to treat it as one.** ⛔ **The consensus mechanism, the scoring design and whatever anti-gaming work exists are unread.** **UNBLOCKER: Bittensor's concepts and consensus documentation.**

### 🚩 Second pass on Bittensor, 16 September: the mechanism is a stake-weighted opinion poll

**Yuma Consensus, from the project's documentation and its own subtensor repository as surfaced in search:** validators *"periodically submit a vector of weights ranking the value of the work of each miner"*, normalized to sum to 1. **A stake-weighted median serves as the benchmark; weights above it are CLIPPED, so neither miner nor validator earns emissions for them; validator rewards accrue through exponentially smoothed bonds that penalise deviation from consensus.** **Reported to resist collusion up to 50 percent of validator stake.**

⚠ **Read from documentation and search summaries, NOT from a locally extracted primary.** ⛔ **The critical empirical paper, arXiv 2507.02951, *Bittensor Protocol: The Bitcoin in Decentralized Artificial Intelligence? A Critical and Empirical Analysis*, is NAMED AND UNREAD, and it is the one that would matter.**

🚨🚨 **THE CONTRAST IS THE FINDING AND IT IS SHARP.** **Bittensor resolves disagreement about quality by STAKE-WEIGHTED MEDIAN. Truth in that system is what the stake majority says it is.** ⭐⭐⭐ **Our model resolves disagreement by an equality test anyone can re-run with no account and no permission.** **Those are opposite epistemologies, and this corpus already holds the argument for ours: [[interpares-authenticity-reliability-duranti]] on authenticity as a property rather than a declaration, and the whole VERIFICATION BY ADMISSION line.**

⚠ **And it compounds Proposal D's measurement finding rather than answering it.** **A stake-weighted median of evaluations inherits every weakness of the evaluations and adds a stake-majority assumption on top.** **Clipping punishes deviation from consensus, which is a defence against outlier collusion and NOT a defence against a consensus that is uniformly wrong because every validator's evaluation is gameable in the same way.**

⛔ **The Artificial Superintelligence Alliance is NOT read.**

---

## F6. Payments and interop, and one governance observation worth more than the technical answer

⭐ **BUCKET: `indelible.Imagery` for the sponsorship-proxy question, Lemma open research for the governance observation.**

**The Interledger Foundation's mission, as read:** *"Rewriting the rules that move money"*, building *"open infrastructure"*, funding implementers, and collaborating *"with regulators and institutions to make open financial systems work in the real world."* **The protocol is a payments interoperability layer:** *"Money should move the same way: reliably, across systems, using one set of rules"*, so that systems *"connect once, and integrate with many."*

⚠ **F6 asked whether anything here bears on the sponsorship proxy, which claim law requires us to concede is a service we run. On what was read, nothing does.** **Interoperability between payment systems is a different problem from who pays gas on a user's behalf.** ⛔ **Recorded as a NEGATIVE result at map depth, which is weaker than a negative result at read depth.**

⭐⭐ **The governance observation is the more interesting output and it is not about payments.** **The protocol and its Open Payments standards are** *"stewarded by a foundation with no commercial stake in either."* **That is structurally the argument for `veracity` Cooperative being separate from Lemma: a standard held by a body with no commercial interest in the things it standardises.** ⭐ **An existing, operating instance of the separation this organization has reasoned its way to independently.** **Worth S7's and L0's attention.**

⛔ **Near is NOT read.**

---

## F3. Compute and storage substrate, scoped and not walked

⭐ **BUCKET: `indelible.Infrastructure` primarily, since Akash is our own history through the spatial implementation.**

**RENDER, second pass 16 September:** described as *"a high-performance distributed GPU rendering network"* that *"allows GPU owners to loan out their GPU power to creators in need of additional power."* ⛔ **The page read does NOT describe how jobs are distributed, whether work is verified or proofed, or what a client trusts an operator for.** ⭐ **That is the same unanswered question as Akash, and it is the question that matters for `indelible.Infrastructure`: if a reconstruction is computed on rented GPUs, what establishes that the computation was performed as specified?** 🚨 **[[zk-image-transformation-proofs-2022-2024]] is the answer shape to that question, and it is a much bigger idea than either marketplace.**

⛔ **Akash's documentation landing page is a navigation hub and the deeper page attempted returned 404. What it is, how its marketplace works, what a tenant assumes about a provider, and whether it addresses verifying that a workload ran correctly are all UNANSWERED.** ⛔ **ICP and Render are NOT read.**

⚠ **The question F3 poses is worth keeping exactly as written: what does each provide that Walrus does not, and what does it cost in trust assumptions?** ⭐ **And for Akash specifically there is a second question only the C.I.C. can answer: what we actually ran on it, because that is our own history and is not in public documentation.**

⚠ **Akash work, whenever it happens, is written under `indelible.Infrastructure`. `omniSplat` is retired.**

---

## F2, recorded so it is not lost

**Our own substrate, Sui, Walrus, Seal and Solana, does NOT belong in this cluster.** **It goes to `verification-stack` as a refresh of [[mysten-walrus]], [[mysten-seal]], [[sui-move]] and the two Solana Mobile nodes, whose capture dates are 22 July 2026.** ⛔ **Not done, and filed as an owed row.**

## Connections

- **[[privacy-ledgers-monero-midnight]]**, the F1 group, which is the only part of this cluster read to any depth.
- **[[bt6-kinetic-prompt-injection-2026]]**, whose measurement finding lands on Bittensor's scoring mechanism.
- **Blocker 23's pointer-versus-hash distinction**, which F4 supports from the indexing side.
