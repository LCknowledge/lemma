# Superseded syntheses

These are nine of the ten numbered syntheses written between July and September 2026. **[`NARRATIVE.md`](../NARRATIVE.md) replaced them**, following the C.I.C.'s rulings of 19 and 20 September 2026 that the corpus becomes one cohesive narrative rather than ten documents. They were moved here, unchanged, on 24 September 2026.

The tenth, [`SYNTHESIS-05-escalation-20-attestation.md`](../SYNTHESIS-05-escalation-20-attestation.md), stays in `syntheses/`. It is the working brief for escalation 20, which is unruled, and the narrative does not carry its evidence. It moves here when escalation 20 is ruled.

**Frozen.** These files are not revised or maintained. **Every section of the nine was checked against the narrative on 24 September 2026.** Each is carried by the narrative, deliberately outside it, withdrawn, held in another document, or listed as owed. **The fifteen findings the narrative does not yet carry are in the [tracker](../../TRACKER_competitive-landscape.md), section 1, for the C.I.C. to place.** Until they are placed, those findings are unmaintained, not superseded.

Part of what is here is deliberately outside the narrative. `SYNTHESIS-01` and `SYNTHESIS-03` are mostly `indelible.Systems` material, which the narrative keeps out of the Imagery worked example on purpose, so for that domain they are the only synthesis there is.

They also stay because two corpus nodes link to them by name (`architecting-trust-epistemic-agents-2026` and `pixel-10-c2pa-titan-m2`), and corpus nodes are never edited.

| File | What it was |
|---|---|
| `SYNTHESIS-01-indelible-as-layer-1.md` | The AI-futures arc, and indelible as the ingestion layer |
| `SYNTHESIS-02-applied-verification-stack.md` | Our deployed stack, layer by layer |
| `SYNTHESIS-03-determinism-as-verification-substrate.md` | Batch invariance as a precondition for recomputation |
| `SYNTHESIS-04-competitive-landscape.md` | The competitive and collaborative landscape (a survey) |
| `SYNTHESIS-06-what-is-actually-being-attested.md` | Thesis 1 |
| `SYNTHESIS-08-the-regulated-context.md` | Thesis 4 |
| `SYNTHESIS-09-trust-relocated-not-removed.md` | Thesis 2 |
| `SYNTHESIS-11-the-form-is-the-product.md` | Thesis 5 |
| `SYNTHESIS-12-durability.md` | Thesis 3 |

## Known to be wrong in them

Read none of these as current. These are known and were never repaired in the files:

*   `SYNTHESIS-02` calls C2PA "now ISO/IEC 22144". It is ISO/CD 22144, a committee draft.
*   `SYNTHESIS-01` states that trusting the producer's device is appropriate, which inverts the insurance threat model, where the claimant owns the phone. It also calls us "trustless" and scopes us beyond insurance.
*   `SYNTHESIS-01` and `SYNTHESIS-02` number the stack's layers incompatibly.
*   `SYNTHESIS-04` section E says sovereign mode publishes materially less on chain. That was withdrawn on 20 September: the deployed client publishes the same fields for every capture.
*   `SYNTHESIS-03` section 9 and `SYNTHESIS-08` section 4 carry the liability argument, and `SYNTHESIS-11` section 3 the patent either/or. Both were withdrawn on 20 September against their primary sources.

Every file also carries correction blocks and dated patches, which is the reason the class was retired.

---

## The numbered slate's own record

*Moved word for word from the corpus README's synthesis registry on 24 September 2026. Only link paths were changed, so they resolve from this folder. It is a record and is not updated.*

Numbered topical lenses that cut across clusters. Each records scope, member clusters/nodes, and ★ status.

| # | file | scope | member clusters | status |
|---|---|---|---|---|
| 01 | `SYNTHESIS-01-indelible-as-layer-1.md` | The AI-futures arc: threat (AI 2027) + architecture (Sourbut/FLF) → indelible is Layer 1 (Ingestion) anchor; the anchor-is-load-bearing critique | ai-futures | ★ |
| 02 | `SYNTHESIS-02-applied-verification-stack.md` | The deployed verification stack, Layers 0–5 (capture → hardware → substrate → compute → supply-chain → cognition); "the synthesis nobody owns" | verification-stack | ★ |
| 03 | `SYNTHESIS-03-determinism-as-verification-substrate.md` | Batch invariance as the precondition for anchor-grade recomputation verification; "you cannot cheaply prove what you cannot exactly reproduce" | verification-stack, ai-futures | ★ |
| 04 | `SYNTHESIS-04-competitive-landscape.md` | The competitive and collaborative landscape, and where our claim actually survives. **What is anchored, not that a ledger is used** | competitive-landscape, adversarial-analysis, verification-stack, market-demand | ★ **updated 12 Sep** |
| 05 | `SYNTHESIS-05-escalation-20-attestation.md` | What device attestation can and cannot carry. Grounding for a ruling owned by EE, 1A and 1D | adversarial-analysis, sensor-roots, verification-stack | ★ **updated 12 Sep** |

> 🚨 **Registry defect found and repaired 12 September 2026.** **Syntheses 04 and 05 had existed on disk since 7 and 9 September and were never registered here.** **This registry is hand-maintained, which is the whole reason it can fall behind, and it did.** ⭐ **The lesson generalises to every hand-maintained index in this repository: the file existing is not the file being findable.**

### ⭐ THE SLATE WAS CONSOLIDATED ON 17 SEPTEMBER 2026, and this table is how the numbers map

> **The C.I.C. challenged the slate on 16 September:** thirteen proposed syntheses would be *"redundant and fluffy"*, the breadth should resolve into **no more than five to seven documents total**, and **"I do not want to just hit targets."**
>
> ⭐⭐⭐ **1G's diagnosis, and it was not about the count.** **THREE DIFFERENT DOCUMENT TYPES ARE ALL NUMBERED `SYNTHESIS-NN`.** **04 is a SURVEY you look things up in. 05 is a DECISION BRIEF with a pending owner. 02 is a REFERENCE about our own stack that probably belongs in canon. 01, 03 and the seeds are THESES.** **Every new kind of output gets a synthesis number because there is no other slot, which is why the count grows.** **It is the same discipline the technical registry already applies one tier up: class tells you whether to trust it.**
>
> **CONSOLIDATED SHAPE: 5 theses + 1 survey + 1 brief = seven documents.** ⛔ **The C.I.C. has NOT ruled on whether the document-type split is the right fix or an over-engineering of something that just needed fewer files.** **Writing began on 17 September at C.I.C. direction with the consolidated shape as the working assumption.**
>
> ⛔ **NUMBERS ARE NOT REISSUED.** **A reserved number keeps its number.** **Where a seed folds into a thesis, the row below says so.**

> ✅ **THE SLATE IS COMPLETE AS OF 17 SEPTEMBER 2026. All five theses are written.** **Ten documents exist: five theses, one survey, one brief, and the three earlier documents (01, 02, 03) which the consolidation did not retire.**

| thesis | number | state | which seeds folded in |
|---|---|---|---|
| **1. What is actually being attested** | **[06](SYNTHESIS-06-what-is-actually-being-attested.md)** | ✅ **WRITTEN, then REVISED the same day** | **New. Had no seed and the largest body of hanging questions in the corpus.** **Absorbs what-a-photograph-is, authenticity versus reliability, and the derivative problem.** ⚠ **Number 06 was reserved for "Verification by admission", which folded into thesis 2** |
| **2. Trust relocated, not removed** | **[09](SYNTHESIS-09-trust-relocated-not-removed.md)** | ✅ **WRITTEN** | **Absorbs seed 06 (verification by admission), seed 07 (below unclonability) and proposed 13 (evaluation is not evidence).** **01's "alignment is anchorless" folds in** |
| **3. Durability, time as the axis** | **[12](SYNTHESIS-12-durability.md)** | ✅ **WRITTEN** | stands as seeded |
| **4. The regulated context**, for L0 and a carrier's counsel | **[08](SYNTHESIS-08-the-regulated-context.md)** | ✅ **WRITTEN, expanded substantially** | **China, Ontario, the liability finding and the regulatory-friction finding all added beyond the seed** |
| **5. The form is the product**, organizational | **[11](SYNTHESIS-11-the-form-is-the-product.md)** | ✅ **WRITTEN** | **The only document on the slate covering all five entities** |
| *survey* | [04](SYNTHESIS-04-competitive-landscape.md) | ✅ written | competitive landscape |
| *brief* | [05](../SYNTHESIS-05-escalation-20-attestation.md) | ✅ written | escalation 20 |

### ⚰️ TOMBSTONE: why 07, 10 and 13 do not exist and never will

**A reader listing `syntheses/` sees 01, 02, 03, 04, 05, 06, 08, 09, 11, 12 and will ask where 07 and 10 went.** ⭐ **The C.I.C. asked exactly that on 17 September, which is the proof that recording a retirement in prose halfway down a README is not recording it.** **Numbers are never reissued, so a gap is permanent and needs a marker a browser of the directory can find.**

| number | working title | where it went |
|---|---|---|
| **07** | *Below unclonability* | ✅ **Folded into thesis 2, [`SYNTHESIS-09`](SYNTHESIS-09-trust-relocated-not-removed.md) section 4.** **It is the constructive section of that document and the intellectual payload of the sensor-roots dive.** **Number 07 is retired and stays empty.** |
| **10** | *Our own exposures, stated first* | ✅ **Distributed rather than folded.** **`SYNTHESIS-09` section 5 carries the four reintroductions; `SYNTHESIS-12` carries the blob expiry; `SYNTHESIS-08` carries the on-chain disclosure.** ⚠ **1G flagged when SEEDING it that it probably belonged in threat-model grounding rather than as a synthesis, and that judgement held.** **Number 10 retired.** |
| **13** | *Evaluation is not evidence* | ✅ **Folded into `SYNTHESIS-09` section 3.** **It is the only thread connecting the 37-node `ai-futures` cluster to the last two weeks of work.** **Number 13 retired.** |

⛔ **Do not reuse 07, 10 or 13 for anything.** **A future synthesis takes the next unused number, which is 14.**

**⭐ Each thesis ends with a DESIGN CONSEQUENCES section separated into code, hardware and entity level.** **That is what the corpus exists to produce: the README's own purpose line says the point is that design is "grounded in the frontier rather than in assertion", and a synthesis that stops at the argument has not discharged it.**

### 🚨 NODE-LEVEL coverage audit, 20 September 2026. Read this before the cluster audit below it.

**[`AUDIT_synthesis-coverage.md`](../../../ledger/2026-09-20_synthesis-coverage-audit.md), run by S0 at C.I.C. direction as step 2 of the synthesis rewrite.** **Same method as the cluster check below, one level finer: for every one of the 261 source nodes, does ANY synthesis link it?**

⭐ **The finer check was worth running, because a cluster passes the cluster check on one citation while forty of its nodes go untouched.** **84 of 261 nodes are cited. 177 are cited by none.**

🚨 **The finding that matters: claim law rests on evidence the syntheses do not cite.** **Three of the four rules promoted into claim law on 17 September have no cited node behind them anywhere in the slate**, including the entire twelve-node Verisk base and the entire ten-node Krawetz corpus. ⛔ **`insurance-beachhead` is 1 of 12 cited, and insurance is the worked example the whole narrative turns on.**

⚠ **Seven synthesis arguments cite nodes still marked `unverified`**, meaning nobody has opened the source. **`claims-handling-liability-and-deterministic-evidence` is one of them and it carries the liability distinction.** **These are the head of the ratification queue.**

⭐⭐ **And the structural finding, which validates the template framing: the uncited set clusters BY VENTURE.** **`ai-futures` and the AI-control half of `verification-stack` are `indelible.Systems` material; `reconstruction-provenance` is `indelible.Infrastructure`.** ⛔ **They must not be forced into the Imagery narrative to raise a coverage number.** ✅ **They are the reason the rails and infrastructure movements have to be written so a sibling venture can map its own domain onto them.**

### ✅ Cluster coverage audit, 17 September 2026

**Run at the close of the synthesis phase, mechanically: for each of the 15 clusters, does any synthesis cite at least one of its nodes by `[[slug]]`?** ⭐ **This is the cohesion check, and it is worth more than re-reading the syntheses, because it finds what is ABSENT rather than confirming what is present.**

🚨 **It found four uncited clusters, and one of them held the largest unsynthesized finding in the corpus.**

*   ✅ **`standards-and-policy-bodies`, `reconstruction-provenance` and `agent-integrity` are now cited**, in `SYNTHESIS-06` section 8. **They turned out to be one finding rather than three: four independent documents, in four unrelated fields, in which the layer asking WHERE THE BYTES CAME FROM is absent.** **The official IEC/ISO/ITU standards map, JPEG Trust, the 3D splatting position paper and the robotics security survey.** ⛔ **It had been recorded in the 16 September review as connection 1 and had reached no synthesis.**
*   🚨 **`market-demand` remains uncited by any synthesis, and this is a REAL GAP rather than an oversight to paper over.** **Twelve nodes: the Gartner sizing set, the category definitions, the provenance market sizing, and [[misinformation-cost-figures-traced]], which amended the Constitution.** **`SYNTHESIS-04` names the cluster in its header and draws on it once.**

⭐ **The recommendation, and 1G is deliberately NOT writing an eighth document to close it.** **The C.I.C.'s instruction was five to seven documents and the slate is at seven.** **Market sizing and category definition are S3 and S4 material whose natural home is the deck appendix and the financial model, not a research thesis.** ⛔ **What IS owed from that cluster to claim law is already extracted and lives in `SPRINT_STATUS.md`: the do-not-repeat figures, the supported $30B Gartner figure, and the traced $78B misattribution.** **For S3 and the C.I.C. to place.**

### ✅ Deep review of all ten syntheses, 18 September 2026

**Run at C.I.C. request. Every document read in full rather than recalled, all quotations spot-checked against their nodes, and a claim-law scan across the whole slate.**

**What it found, and none of it was visible from a table of contents:**

*   **🚨 `SYNTHESIS-02` contains a factual error at its own highest confidence rating.** It states C2PA is *"now ISO/IEC 22144"* and marks it ●●●. **It is ISO/CD 22144, a Committee Draft**, and our own [[jpeg-trust-iso-21617]] node says directly that JPEG Trust *"is a published ISO/IEC standard, which C2PA is not yet."* ⭐ **It is also the one synthesis that declares in its own header that it was assembled from web search ahead of node capture. That is not a coincidence, and it is the strongest internal evidence for the full-text rule.**
*   **🚨 `SYNTHESIS-01` carries a threat model that is the inverse of our vertical's.** *"Trusting the producer's device is appropriate."* **In insurance the claimant owns the phone.** It also **asserts "trustless" about us**, which `SYNTHESIS-09` forbids, and scopes us to *"creator, consumer, enterprise"*, which the Constitution narrowed to insurance permanently.
*   **⚠ 01 and 02 use incompatible layer numbering and both are live.** **01: indelible IS Layer 1** of a five-layer stack. **02: indelible occupies Layer 0 and Layer 2** of a six-layer stack. **A reader citing "Layer 1" gets two answers.**
*   ✅ **The five new theses passed:** every spot-checked quotation verified present in its node, and every hit on the forbidden-phrase scan was a prohibition rather than an assertion.

**What was done, and what deliberately was not.** ✅ **Correction and integrity blocks added to 01, 02 and 03; the `SYNTHESIS-03` liability amendment below is discharged.** ⛔ **02 was NOT rewritten or relocated, and the layer-numbering collision was NOT resolved.** **Both are C.I.C. calls: one is a registry-class decision, the other is positioning.**

⭐ **The method note worth keeping: the review found nothing by re-reading summaries.** **It found the ISO error by opening the node, the threat-model inversion by reading a July document nobody had reopened, and the collision by holding two files side by side.** **Every finding came from going to the thing.**

**🚨 Amendments still owed to the three earlier documents, from the 16 September review:**

| # | what has outrun it |
|---|---|
| **01** Layer 1 | ✅ **FLAGGED 18 Sep, not revised.** Second integrity flag: the threat-model inversion, "trustless", and the retired scope line. `SYNTHESIS-09` §3 also supplies the bridge to the embodied-agent and network clusters it lacked |
| **02** Applied verification stack | 🚨 **MOST STALE AND MOST AFFECTED, and it is about OUR OWN STACK.** Assembled July 15 breadth-first from web search ahead of node capture. **Walrus blobs expire; Seal's threshold is key derivation and NOT transaction signing; an upgradeable Move package can change who may decrypt; Sui's docs name the sponsor's power to withhold.** ⛔ **Amend heavily or rewrite.** **1G's standing proposal: it is a REFERENCE rather than a thesis and probably belongs in `canon/`** |
| **03** Determinism as substrate | ✅ **AMENDED 18 Sep.** Section 9 added: determinism is a LIABILITY property, not only an epistemic one. ⚠ **Its open question 1, has batch invariance shipped, is STILL unanswered since July and the whole argument rests on it** |

**Retired as standalone documents:** ☐ 07 and ☐ 13 fold into thesis 2. ☐ 10 (our own exposures) **belongs in the threat-model grounding rather than as a synthesis**, which 1G flagged when seeding it. **02 is a REFERENCE and is proposed for relocation to canon; it is also the most stale document on the slate.**

---

### ☐ The original seeds, kept for the record. Read the consolidation table above first.

**These are seeds, not documents.** **Each is a thesis the corpus now supports across multiple clusters, which is the test for deserving its own synthesis rather than a section inside an existing one.** **Numbers are reserved so the registry stays stable when they are written.**

| # | working title | the thesis in one line | member clusters | why it is its own synthesis |
|---|---|---|---|---|
| ☐ 06 | **Verification by admission** | **In 2026, whether you can check a provenance claim generally depends on WHO YOU ARE**, and our anchor is checkable by anyone with no account and no permission | competitive-landscape, verification-stack | **Cuts across Anthropic, Apple, Sony, every camera maker and the C2PA trust list.** **It is the differentiator a carrier can test in the room, and it is about ACCESS rather than cryptography** |
| ☐ 07 | **Below unclonability** | **The formal literature does not get its results from unclonability. Its minimum physical assumption is one monotonic bit** | sensor-roots, adversarial-analysis | **The intellectual payload of the entire sensor-roots dive.** **It reframes what the direction should ask for, and it contradicts the premise the cluster was opened on** |
| ☐ 08 | **What the law already presumes** | **Vermont and eIDAS Article 41 independently legislated our honesty floor: integrity and time are presumable, truth of contents is not** | governance, verification-stack, insurance-beachhead | **A different audience from every other synthesis: L0, and a carrier's counsel.** **It also carries the admissibility rubric, where we score strong on everything intrinsic and zero on everything institutional** |
| ☐ 09 | **Trust relocated, not removed** | **Every failure in the walk is the same failure: cryptography replaced institutional trust and then quietly reintroduced a single institution underneath it** | all | **Already seeded as the synthesis seed in the tracker, at C.I.C. observation of 9 September, and it now has far more evidence than when it was recorded.** **Promote and write** |
| ☐ 10 | **Our own exposures, stated first** | **The verifier discloses to two observers, and what we publish on chain is permanent** | verification-stack | ⚠ **Possibly belongs in the threat-model grounding rather than as a synthesis. Flagged for the C.I.C. rather than assumed** |

---

## 🔍 FINAL CORPUS REVIEW, 16 September 2026. Unseen connections, and what they do to the synthesis slate.

> **Run at C.I.C. direction to close the Phase 2 research push.** **The corpus went from 223 to 261 nodes and from 9 clusters to 15 between 12 and 16 September.** **The synthesis slate was seeded on 12 September and has been outrun.**

### A. Six connections that cut across clusters and appear in NO synthesis

**1. 🚨🚨 THE MISSING LAYER, and it is now measured in five independent places rather than argued.**
**The ISO-IEC-ITU landscape map: hardware 0, attestation 0, sensor 0, device 0, capture time 0.** **The ITU-T embodied AI charter: security 0, attack 0, adversary 0.** **The systematic quadruped security survey: eight named open defense gaps, not one of them authenticating the sensor reading, and "unsigned" appears 0 times in 2,613 lines.** **The ASI Alliance's own mission statement: nothing about the integrity of what its agents ingest or produce.** **The 3D watermarking field across three primaries: authenticity 0.**
⭐⭐⭐ **This is not "we have a differentiator". It is that the layer which asks WHERE THE BYTES CAME FROM is structurally absent from how these fields are constituted, in standards, in academia and in industry simultaneously.**

**2. 🚨 NON-DISCRIMINATION IS THE PRICE OF THE INSTRUMENT, from two unrelated legal regimes.**
**Certification mark law requires the owner to certify everyone who meets the standard, and to not use the mark itself.** **The ITU-T/ISO/IEC Common Patent Policy requires licensing on a non-discriminatory basis, free or RAND, or the standard routes around you.**
⭐⭐ **Our architecture already chose open access on identical terms. Two legal regimes say that is not generosity, it is the condition of the instrument functioning at all.** **That is a far better argument than the one we have been making.**

**3. 🚨 THE FUNDED-OBLIGATION CONVERGENCE.**
**A patent commons, a certification mark and a steward-ownership lock each create an obligation somebody must be FUNDED AND STAFFED to discharge continuously.** **The Eco-Patent Commons failed partly for want of it; a certification mark is cancellable for want of it; steward ownership fails when informal power fills the vacuum.** ⛔ **Lemma has no financial model and veracity has no operating model. One finding, not three.**

**4. ⭐⭐⭐ DETERMINISM IS A LIABILITY PROPERTY, not only an epistemic one.**
**The 2026 AI-denial litigation attacks "generic statistical prediction" and "a tool with a known high error rate."** **An equality test over bytes is neither. A detection score is both.** 🚨 **And the line: the presence of a matching anchor is a fact; the ABSENCE of one is a statistical inference and lands in the liability zone.**

**5. 🚨 THE ORIGIN ASSUMPTION RUNS THE WHOLE LENGTH OF THE DERIVATIVE LITERATURE.**
**Friedman 1993 to PhotoProof 2016 to ZK-IMG 2022 to VerITAS 2024, each more capable than the last, every one anchored to a trustworthy camera signature.** **PhotoProof cites Friedman explicitly, so the oldest precedent in our record is the acknowledged root of the modern ZK line.** ⭐⭐ **Thirty-three years of increasingly excellent cryptography resting on the one assumption escalation 20 falsified, and a public anchor performs the same commitment function without an issuer.**

**6. ⭐⭐ EVALUATION IS NOT EVIDENCE, across four unrelated fields.**
**BT6: a system "can refuse in every evaluation we run and still be untrustworthy the moment the evaluation ends."** **Bittensor: rewards are "overwhelmingly driven by stake, highlighting a clear misalignment between quality and compensation", so the scoring does not even govern the outcome.** **FG-EAI is chartered to set safety benchmarks and has no adversary in its mandate.** **And our own admissibility rubric scores us zero on every institutional criterion, all of which are earned through evaluation.**
⭐ **This is also the only thread that connects the 37-node `ai-futures` cluster to the last two weeks of work, and that disconnection is itself a finding.**

### B. Amendments owed to the five written syntheses

| # | state | what has outrun it |
|---|---|---|
| **01** Layer 1 | July 11, reviewed 10 Sep | ⭐ **Least affected. Connection 6 gives it a live bridge to the embodied-agent and network clusters it did not have** |
| **02** Applied verification stack | 🚨 **MOST STALE AND MOST AFFECTED. July 15, assembled breadth-first from WEB SEARCH ahead of node capture, and it is about OUR OWN STACK** | **Walrus blobs EXPIRE; Seal's threshold is key derivation and NOT transaction signing; an upgradeable Move package can change who may decrypt; Sui's own docs name the sponsor's power to withhold; threshold signing runs in production elsewhere; PIR has numbers; ZK edit proofs exist at 30 megapixels.** ⛔ **Amend heavily or rewrite** |
| **03** Determinism as substrate | July 23 | 🚨 **Connection 4. It was written as an epistemic argument and now has a legal and commercial dimension** |
| **04** Competitive landscape | updated 12 Sep | **C2PA is being accelerated into ISO/CD 22144; Apple shipped ARI; the standards bodies have no capture layer; the accredited-party pattern is at five instances** |
| **05** Escalation 20 | updated 12 Sep | **Connection 5: the assumption it documents is inherited by the ENTIRE derivative-proof literature, which the brief does not yet say** |

### C. The seeded slate, amended

~~**☐ 06 Verification by admission, ☐ 07 Below unclonability, ☐ 09 Trust relocated not removed, ☐ 10 Our own exposures: all stand.**~~ ⛔ **SUPERSEDED 17 September 2026 by the consolidation table above, and struck rather than deleted because this line is the 16 September review's own record.** **Three of those four did NOT stand as separate documents.** **See the tombstone in the consolidation section for where each went.**
**☐ 08 What the law already presumes: EXPAND SUBSTANTIALLY.** **It names Vermont and eIDAS. It must now carry China's `上链后` time-bounded presumption, Ontario's lawyer certifying reliability, the accredited-party pattern at five instances, and connection 4's liability finding.**

### D. ☐ Three NEW syntheses proposed, on the standing test that a thesis must span clusters

| # | working title | thesis | clusters | why its own |
|---|---|---|---|---|
| ☐ **11** | **The form is the product** | **A patent commons, a certification mark and a steward-ownership lock each create an obligation that must be funded and staffed, and two legal regimes impose non-discriminatory access as the price of holding them** | governance, and it bears on ALL FIVE ENTITIES | 🚨 **There is NO synthesis covering organizational form at all. Five entities are being formed and the slate is entirely technical and evidentiary** |
| ☐ **12** | **Durability: what it takes for a record to still mean something later** | **Our claim is strongest on the axis where the infrastructure is weakest** | verification-stack, blockchain-recordkeeping, network-ecosystems, adversarial-analysis | **Six independent directions: Walrus blobs expire while the anchor is permanent; NIST says hashes outlive signatures; C2PA claims expire at 30 years; Nikon revoked every certificate; Monero shows privacy failures are RETROACTIVE on permanent records; archival science says preservation is the maintained ability to RE-PRODUCE** |
| ☐ **13** | **Evaluation is not evidence** | **Four unrelated fields resolve trustworthiness by measurement, and the measurement does not survive the thing it measures knowing it is measured** | embodied-agent-compromise, network-ecosystems, ai-futures, standards-and-policy-bodies | ⭐ **The only thesis that connects the 37-node `ai-futures` cluster to the last two weeks.** **It also lands on our own admissibility rubric, where every institutional criterion is earned through evaluation** |

⛔ **PROPOSED, NOT WRITTEN. Opening a synthesis is the C.I.C.'s call, and 0 of 262 citations are ratified, so nothing here may reach an artifact regardless.**

