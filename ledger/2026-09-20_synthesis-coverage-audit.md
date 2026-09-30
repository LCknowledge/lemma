> **Frozen record, moved to the ledger on 24 September 2026. Not maintained.** This audit ran from 20 to 24 September 2026. It derived the narrative's citation set and ratification queue, and it held the citation defect register. Its live parts, the open defects and the incorporation audit's owed list (D13), moved to [`corpus/TRACKER_competitive-landscape.md`](../corpus/TRACKER_competitive-landscape.md). Defect numbers stay valid. References below to "this register" or "the one place" for defects now mean the tracker.

# Audit: synthesis coverage of the corpus

**Run 20 September 2026 by S0 CoordinationHub, at C.I.C. direction, as step 2 of the synthesis rewrite (blocker 66).**

> **Why this exists.** **The C.I.C.'s instruction was to take the time to ensure full understanding is coalesced into the syntheses, on two tests: that every piece of captured research is properly sourced and cited, and that it is fully understood and made useful for the design and development work of the coming months.** **This audit is the mechanical half of that. It establishes what the ten existing syntheses actually reach, so the rewrite can be built on a counted base rather than an assumed one.**

> **Method, and it is the method rather than the finding that has repeatedly been worth more here.** **The check asks what is ABSENT rather than confirming what is present.** **For every one of the 261 source nodes on disk, does any synthesis link it?** **A cluster-level version of this check was run on 17 September and found four uncited clusters. This is the node-level version and it finds substantially more, because a cluster can be "covered" by one citation while forty of its nodes are untouched.**

> ⚠ **This is a working document, not canon and not a ledger entry.** **It is always-current and will be revised as the rewrite consumes it.** **It is not a synthesis and must not be cited as one.**

---

## Headline: the syntheses reach one third of the corpus

**At the audit, 84 of 261 source nodes were cited by at least one synthesis and 177 by none.**

⭐ **The headline number is not itself a defect.** A corpus should hold more than any one argument uses, and some of what is uncited is genuine background or belongs to a sibling venture. **What the audit found is that the uncited set is not mostly background.** **It contains the evidentiary base of arguments the organization is already making in binding claim law.**

### Progress, kept current and counted rather than estimated

**Updated 20 September 2026 after movements 1, 2 and 3 of [`NARRATIVE.md`](../corpus/syntheses/NARRATIVE.md).**

| | At the audit | M1 | M2 | **M3** |
|---|---|---|---|---|
| Cited by any synthesis | 84 / 261 | 90 | 97 | **112 / 261** |
| **Class A still uncited** | 137 | 131 | 124 | **109** |
| Class B still uncited | 34 | 34 | 34 | 34 |
| Class C still uncited | 6 | 6 | 6 | 6 |

**Class A owed, by cluster:** `competitive-landscape` 33 · `sensor-roots` 27 · `adversarial-analysis` 21 · `market-demand` 12 · `verification-stack` 9 · `insurance-beachhead` 3 · one each in `standards-and-policy-bodies` and `network-ecosystems`.

⭐ **Twenty-eight class A nodes have been incorporated across the three movements and every one of them was a node no prior synthesis had cited.** **The insurance gap that most threatened the worked example is closed: `insurance-beachhead` went from 1 of 12 cited to 9 of 12.** **The three remaining are `iihs-auto-insurance`, `swissre-sigma-world-insurance-2025` and `naic-annual-pc-2024`, all read and all genuinely not needed by the argument.**

⚠ **The two largest blocks are untouched and they are the next real work:** **`competitive-landscape` at 33**, which is the forensic, detection and manufacturer tiers, and **`adversarial-analysis` at 21**, which is the entire Krawetz corpus and the C2PA formal-analysis set. ⛔ **Three of the four claim-law rules identified at the top of this audit still have no cited node behind them.**

⚠ **Two different things are being tracked and they must not be collapsed.** **READ means the source has been worked and understood. INCORPORATED means a claim in the narrative rests on it and cites it.** **The defect this audit found was the second one.** ⛔ **Movement 1 incorporated 6. Sixteen more are read and cannot be incorporated until movements 2 and 3 exist, because that is where they belong.**

⭐ **The estimate this replaced was wrong and the correction is the point of enumerating.** **Class A was described as "roughly ninety" nodes from the group summaries. Counted against disk it is 131.**

---

## 🚨 The finding that matters most

**Claim law rests on evidence the syntheses do not cite.**

**Four rules were promoted into claim law on 17 September, and each states what may and may not be said.** **The corpus nodes behind three of them are uncited by any synthesis:**

| Binding rule in claim law | Evidence on disk | In a synthesis? |
|---|---|---|
| **C2PA fails every one of its own claimed security goals** | `c2pa-formal-security-analysis-2026`, `c2pa-technical-study-full-2026`, `pasawg-umbc-working-group`, `krawetz-arizona-c2pa-pilot` | ⛔ **None cited** |
| **Browser-side verification is table stakes** | `krawetz-seal-alternative-design`, `krawetz-vida-dns-attestation` | ⛔ **None cited** |
| **The ledger is not a differentiator** | `ledger-provenance-patent-landscape`, `attestiv-anchoring-to-detection`, `perceptual-hash-registry-blockchain-2026`, `datatrails-cai-showcase-2023` | ⛔ **None cited** |
| **The incumbent in an insurance room is Verisk** | **Twelve Verisk nodes** | ⛔ **None cited** |

🚨 **The whole Krawetz corpus, ten nodes, is uncited**, while Krawetz is quoted directly in claim law on the watermarking collision and on browser verification. **The `c2pa-content-credentials` node, which describes the standard itself, is uncited**, while C2PA is discussed in six of the ten syntheses.

⭐ **The generalizable shape, and it is the same one found on 17 September inside the blocker list: the rule exists, the evidence exists, and the layer that should connect them does not.** **An agent asked to defend a claim-law rule today would have to rediscover its source.** **That is the exact failure the corpus was built to prevent, one level up.**

---

## 🚨 The insurance gap, which directly threatens the worked example

**`insurance-beachhead` is 1 of 12 cited.** **The C.I.C. has confirmed that the insurance application is the worked example the whole narrative turns on, the template other industries map their own purposes onto.** **Eleven of the twelve nodes that would ground it have never appeared in a synthesis.**

**And none of them is background.** They are the NAIC Loss Adjustment Expense papers that the entire pricing model derives from (`naic-issue-paper-55-lae`, `naic-issue-paper-116-claim-adjustment`), the carrier-count denominator quoted in the sprint file (`naic-listing-of-companies-2026`), the fraud-cost base (`caif-insurance-fraud-2022`, `iii-background-insurance-fraud`), two years of industry results, the world-insurance outlook, **the core-systems vendor telling carriers what to do about synthetic media** (`guidewire-synthetic-media-four-pillars-2026`) and **the incumbent's newest platform, launched 8 September** (`verisk-fraud-discovery-2026`).

⛔ **Written today, movement 3 would have rested on one node out of twelve available.**

---

## ⚠ Seven synthesis arguments rest on sources below the corpus evidence bar

**Seven nodes carrying `cite_status: unverified` are cited as evidence in the syntheses.** ⚠ **See the defect register below: `unverified` is the ruled term for "no agent opened the source", but in this corpus it usually means the source was reached through a fetcher rather than extracted locally, or is secondary, or is ours. The concern is sharper for being stated correctly.**

| Node | Used in | Why it matters |
|---|---|---|
| `claims-handling-liability-and-deterministic-evidence` | **03 and 08** | 🚨 **The liability distinction, recorded as the most commercially useful finding in the corpus, and proposed claim law (d).** ⚠ **Its node states it is SECONDARY THROUGHOUT and flags that as mattering here more than anywhere. Load-bearing in two syntheses on secondary sourcing.** |
| `standards-ipr-policy-versus-patent-commons` | 11 | Load-bearing in the entity and form movement, which is the material owed to L1, L2, L5 and S7 |
| `steward-ownership-structures-and-openai` | 11 | Same movement, same readers |
| `schelling-coordination` | 01 | Already recorded in the corpus README as a known debt |
| `multi-agent-observation-integrity` | 06 | |
| `bt6-kinetic-prompt-injection-2026` | 09 | |
| `privacy-ledgers-monero-midnight` | 12 | |

⛔ **A synthesis argument resting on a source below the corpus evidence bar is a debt, not a design.** **The corpus README says exactly this about `schelling-coordination`, and the principle applies to the other six whatever the specific reason each sits there.** **These are the first candidates for the ratification queue, because they are both unopened and already load-bearing.**

---

## ⚠ One broken wikilink, and a correction that never propagated

**`SYNTHESIS-02` line 62 links `[[pearl-research-zkp]]`, which resolves to no file.** The node is `pearl-research-pouw`, and **that node says in its own body that it exists to correct the map's misnamed placeholder.** **The correction was recorded in the new node and never propagated to the two places pointing at the old name**: `SYNTHESIS-02:62` and `sources/ai-futures/ai-2040-verification-plan.md`, which carries it in a `children:` field and again in the body.

⚠ **Blocker 64 records that on 17 September "every wikilink verified against disk" across all ten syntheses.** **As written that claim covers this link, and the link does not resolve today.** **Recorded factually rather than as an accusation: the check may have run before `SYNTHESIS-02` was revised on 18 September.**

✅ **One thing checked and found sound, stated because a pass that reports only defects misrepresents the work.** **The week doc names Lemieux as the spine of `SYNTHESIS-06`.** There are two Lemieux nodes; the spine one, `lemieux-help-or-hype-2016`, is correctly cited in three syntheses. **The uncited sibling is `lemieux-archival-evaluation-framework-2017`, which is a genuine addition rather than a missing citation.**

---

## Coverage by cluster

| Cluster | Cited | Total | Reach | What the uncited set actually is |
|---|---|---|---|---|
| `governance` | 6 | 8 | 75% | Background. Global Digital Compact, SDG mapping |
| `standards-and-policy-bodies` | 3 | 4 | 75% | One access-and-composition node |
| `blockchain-recordkeeping` | 2 | 3 | 67% | The second Lemieux, an addition |
| `agent-integrity` | 1 | 1 | 100% | Complete |
| `embodied-agent-compromise` | 2 | 4 | 50% | **Systems and Infrastructure layer**, not Imagery |
| `network-ecosystems` | 2 | 4 | 50% | One is **threshold signing and sponsorship as deployed**, which is load-bearing for ADR-011 |
| `reconstruction-provenance` | 1 | 2 | 50% | **Infrastructure layer.** Forensic photogrammetry admissibility |
| `verification-stack` | 18 | 44 | 41% | **Split.** Our own stack (`sui-move`, `mysten-seal`, `c2pa-content-credentials`) plus the AI-control set that belongs to **Systems** |
| `ai-futures` | 15 | 37 | 41% | **Almost entirely `indelible.Systems` material** |
| `adversarial-analysis` | 12 | 33 | 36% | 🚨 **The C2PA failure base and the entire Krawetz corpus** |
| `computational-photography` | 1 | 3 | 33% | Load-bearing for the PRNU and processing-boundary argument |
| `sensor-roots` | 13 | 47 | 28% | 🚨 **The primary PUF, virtual-proof and physical-ZK literature.** Lemma's hardware foundation |
| `competitive-landscape` | 7 | 47 | 15% | 🚨 **The Verisk base, the forensic tier, the detection tier, the manufacturer tier, the patent landscape** |
| `insurance-beachhead` | 1 | 12 | 8% | 🚨 **The entire insurance evidence base** |
| `market-demand` | 0 | 12 | 0% | Gartner set plus the traced-figures node. **Routed to S3 and S4 on 17 September** |

---

## Disposition: the three classes

**Every node is classified in the enumeration at the foot of this document. The classes are these.**

### A. Load-bearing and owed to the narrative. **203 nodes, 131 still uncited**

**Evidence behind a claim the organization already makes, or that a movement will need.** **Their absence is the defect this audit found.**

⭐ **Class A is the default.** **A node is class B or C only if there is a stated reason; everything else uncited is load-bearing until somebody argues otherwise.** **Defaulting this way is deliberate, because the safe direction to be wrong in is doing the reading.**

**The concentrations that matter, and each is now a countable set rather than a description:**

*   **`insurance-beachhead`, 11 owed.** Movement 3 cannot be written without them. **All 11 are read as of 20 September.**
*   **`competitive-landscape`, 40 owed.** The Verisk base, the forensic tier, the detection tier, the manufacturer tier, the patent landscape and evidentiary standing. **None read.**
*   **`adversarial-analysis`, 21 owed.** The C2PA failure base and the whole Krawetz corpus. **None read.**
*   **`sensor-roots`, 27 owed.** The remaining PUF and physical-proof literature. **Six were read and incorporated into movement 1.**
*   **`verification-stack`, 15 owed.** Our own stack and the provenance peers. **Six read on 20 September.**
*   **`market-demand`, 12 owed.** ⚠ **Routed to S3 and S4 on 17 September and unchanged.** **Its natural home is the deck appendix and the financial model rather than a research thesis.**

### B. Spinout layer, correctly outside the Imagery worked example. **52 nodes, 34 still uncited**

⭐ **This class is the audit's most useful structural finding and it validates the template framing from the evidence side.** **The uncited set clusters by venture.**

*   **`indelible.Systems`:** `ai-futures` in full, plus the AI-control and model-supply-chain set inside `verification-stack`: `arc-mad-elk`, `elk-report`, `heuristic-arguments`, `controlarena`, `redwood-ai-control`, `traceguard-2604-03968`, `zkmlops-zero-knowledge-auditing-2025`, `anthropic-interpretability`, `arcium-mpc`, `openssf-model-signing-sigstore`, `slsa-for-models`. Plus `embodied-agent-compromise`.
*   **`indelible.Infrastructure`:** `reconstruction-provenance`.

⛔ **These must NOT be forced into the Imagery narrative to raise a coverage number.** ✅ **They are the reason movements 1 and 2 have to be written so a sibling venture can map its own domain onto them.**

### C. Background, and it stays background. **6 nodes**

`global-digital-compact` · `sdg-alignment` · `aifutures-org` · `flf-org` · `network-ecosystems-map-2026` · `camera-sensor-fundamentals-edmund`

**Orientation reading. No claim rests on them.** **Classified deliberately rather than left ambiguous, because an unclassified node is indistinguishable from a forgotten one.**

## What this changes about the rewrite

1. **Movement 3 cannot be drafted first.** **The insurance evidence base has to be read into the narrative before the worked example can carry any weight.** Eleven nodes.
2. **Movement 1, the rails, is better supplied than expected** and is where the uncited `sensor-roots` primary literature belongs. **Pappu 2002 and the Rührmair virtual-proofs line are the foundation the whole stack rests on and neither appears in any synthesis today.**
3. **The competitive material is not a movement.** **It is evidence distributed across movements 2 and 3**, which is why `SYNTHESIS-04` reads as a briefing rather than an argument and why its dated update blocks kept accumulating.
4. **The class B finding sets the register for movements 1 and 2.** They must be written at the level a Systems or Infrastructure spinout can use, not as Imagery background.
5. ⛔ **Seven load-bearing sources need opening before the claims resting on them can survive a reader**, and `claims-handling-liability-and-deterministic-evidence` is first because it carries the liability distinction.

---

## Owed, and to whom

| Who | What |
|---|---|
| **C.I.C. and 1D** | **The ratification queue now has a priority order for the first time.** Start with the seven cited-but-unverified, then the class A nodes the narrative will cite. **This is the "prioritize by what artifacts actually need to cite" rule with an actual list behind it** |
| **1G** | `SYNTHESIS-02:62` broken wikilink and the unpropagated `pearl-research-zkp` correction in `ai-2040-verification-plan.md` |
| **S3 and S4** | `market-demand`, 12 nodes, 0 cited. **Confirmed unchanged since 17 September** |

---


---

## Citation defect register, opened 20 September 2026

> ⭐ **THIS IS THE ONE PLACE. C.I.C. direction, 20 September: no further spiraling blockers scattered across documents.** **Every citation, sourcing or comprehension defect found while drafting the narrative is recorded here and nowhere else, and it is struck through when repaired.** **This document is always-current, so a repaired line is edited rather than appended to.**

### ✅ Checked and found SOUND, recorded because a register of only defects misrepresents the corpus

**`pappu-physical-one-way-functions-2002`, the ancestor of the entire PUF family.** **Its `epistemic_status` opens with a primary-source substitution flag: the *Science* 2002 paper is paywalled and was NOT read, and what was read is Pappu's MIT dissertation of the same title.** ⭐ **The substitution is stated in three places, the `cite_*` fields point at the dissertation, and `cite_identifier` names the paper that was not opened.** **This is exactly the practice the corpus exists to enforce.** ⛔ **Binding on the draft: cite Pappu (2001), the dissertation. Never cite the 2002 *Science* paper, which nobody here has read.**

**The `unverified` state is mostly the discipline working, not failing.** **All 19 unverified nodes were checked.** **Most are held there because the source was reached through a fetcher rather than obtained and extracted locally, or because the node is secondary, or because it is ours.** **`disordered-camera-question-status` carries `cite_provenance: ours` correctly and is excluded from the reference list by the generator.** ⚠ **An earlier framing in this audit and in the message delivered to 1D said `unverified` meant nobody opened the source. That is the ruled definition and it mischaracterized at least two of the seven. Both have been corrected in place.**

### ⛔ Open defects

**D1. `moran-naor-tamper-evident-seals`: `cite_status` is stale and the DOI points at the wrong version.**
**`cite_status: unverified`, while `epistemic_status` records the authors' own full journal version read from talmoran.net, 569,830 bytes, extracted locally with `pdftotext -layout` at 24,543 words.** **Local extraction of a primary is the bar `agent-verified` describes, so the field contradicts the record.**
🚨 **The second half is the more serious one and is the class of defect that failed three citations on 7 September.** **`cite_year: 2010` and `cite_container: Theoretical Computer Science (extended version of ICALP 2005)`, but `cite_doi: 10.1007/11523468_24` is the Springer DOI for the ICALP 2005 conference paper.** ⛔ **A reader following that DOI arrives at a different and shorter document than the one that was read.** **The fix is not to invent the TCS DOI. It is to correct the fields to describe the document actually read, at the URL it was read from.**
⭐ **REFINED 20 September after reading the node in full, and the refinement is in the node's favour.** **Its own open question 3 asks whether the ICALP 2005 conference version differs materially from the 2010 journal version and records that they were never diffed.** **So the version ambiguity was known and flagged; what is wrong is only that the `cite_doi` silently resolves the question in one direction while `cite_year` and `cite_container` resolve it in the other.** ⛔ **The repair is to make the fields describe the document actually read, at the URL it was read from, and to keep the open question. Do not invent the TCS DOI.**
**Owner: 1G or 1D at ratification. S0 did not edit the node.**

**D2. `valente-cardenas-visual-challenges`: `cite_status` is stale.**
**Three papers read in full from the conference archive and the author's page, extracted locally with `pdftotext -layout` at 9,906, 10,965 and 13,461 words, none blocked.** **That is `agent-verified` by the ruled definition.**
**Owner: same.**

**D5. 🚨 THE NARRATIVE'S OWN CITATION TABLES ARE INCOMPLETE BY SEVEN NODES. Found mechanically by S0, 20 September 2026.**
**The per-movement tables at the foot of `NARRATIVE.md` are what a ratifier and an external-artifact author read to know what the document rests on.** **Every wikilink in the body was diffed against every row in those tables.** ⛔ **Seven nodes are cited in the body and appear in no table:** `c2pa-formal-security-analysis-2026`, `c2pa-technical-study-full-2026`, `evidentiary-standing-hash-and-ledger`, `kisting-leung-v-cigna-pxdx-2025`, `lokken-v-unitedhealth-nh-predict-2025`, `msr-media-integrity-authentication-2026`, `pasawg-umbc-working-group`.
🚨 **Four of the seven are Tier 1 on the ratification list below**, including both court opinions captured from primaries the same day and the node carrying the strongest legal argument in the corpus. ⭐ **Nothing is missing in the other direction: no table row lacks a body citation.**
⭐ **Same shape as the two audits that preceded it and it is the fourth instance this week: check for what is ABSENT rather than confirming what is present.** **A reader scanning the tables would conclude the narrative rests on 40 nodes when it rests on 47.**
✅ **REPAIRED 20 September 2026 on C.I.C. instruction.** **All seven rows added with `cite_status` read from each node's frontmatter; all seven are `agent-verified`.** **`c2pa-formal-security-analysis-2026` is cited in both movement 1 and movement 2 and now appears in both tables.** **Re-verified by diffing body wikilinks against table rows in both directions: 47 and 47, no residue either way.**

**D6. 🚨 FOUR READ, VERIFIED NODES SAT UNPLACED FOR A DAY IN A REFERENCE APPENDIX, AND THE FILING IS THE DEFECT RATHER THAN THE DELAY. Found by the C.I.C., 21 September 2026.**
**The movement 3 citation trailer carried this sentence from the 20 September draft:** *"The last four bracket the trust-model spectrum and belong in a future revision of 2.1."* ⛔ **`numbers-protocol-architecture`, `truepic-numbers`, `starling-lab` and `project-dokaz-icc` are all `agent-verified` and were already in the corpus, so this was never a research gap.** **It was a synthesis gap recorded in a place nobody looks for work.**
🚨 **The shape is the one this very audit named on 20 September: the rule exists, the evidence exists, and the layer that should connect them does not.** **S0 wrote that sentence and produced a fresh instance of it four paragraphs later in the same document.** ⛔ **And the standing rule of 20 September says every citation, sourcing or comprehension defect found while drafting goes to THIS register and nowhere else. It went to a reference trailer instead.**
⚠ **The gap was larger than four citations.** **Section 2.1 is the trust-model spectrum and contained no capture-layer peer at all: C2PA is a format and Sigstore signs software, and neither does what we do.**
✅ **CLOSED 21 September 2026 at C.I.C. direction.** **Three placed in 2.1 as the capture-layer spectrum, one in the new 3.5c where the evidentiary standard lives, and 2.2 gained the peer comparison it lacked.** **Narrative at 730 lines, 52 cited nodes.**
⭐ **STRUCTURAL FIX ADOPTED IN THE SAME PASS, and it is the part that prevents recurrence.** **Every movement trailer now carries TWO lists rather than one: "read and deliberately not needed", which is bookkeeping and stays in the narrative, and "owed and not yet incorporated", which is a task, carries a reason, and is mirrored here.** **The single-list format made a task and a disposition look identical.**

**D9. 🚨 THE RATIFICATION QUEUE WAS THREE NODES SHORT OF THE NARRATIVE, AND D5's REPAIR DID NOT REACH IT. Found mechanically by S0, 22 September 2026.**
**D5 diffed body wikilinks against the narrative's own citation tables and repaired both directions.** ⛔ **Nobody diffed either of them against the ratification queue below**, which is the list the C.I.C. and 1D actually work from. **The same check run one surface further along returns a different answer: the tiers enumerate 52 nodes and the narrative cites 56.**
**Three were added to the narrative on 21 September and reached no tier:** `duranti-reliability-authenticity-1995`, `eastwood-what-is-archival-theory-1994` and `shipping-phone-semantic-processing-2023-2026`. **The fourth is `mysten-walrus`, cited today with the verb rule in 2.2.**
🚨 **The first two are the most consequential omission.** **Duranti (1995) is the external statement of our own honesty floor and Eastwood (1994) carries the sharpest form of the §1.1 open question, which does not favour us.** **Both were captured on 21 September after being wrongly recorded as blocked, and both are load-bearing in movement 1.** ⛔ **A ratification pass working the queue alphabetically or top-down would have ratified the narrative without ever opening either.**
⭐ **Fifth instance of one shape in eight days: the rule exists, the evidence exists, and the connecting layer does not.** **The connecting layer here is a two-way diff between the narrative and the queue, and it had never been run because the queue was derived from the narrative once, on 20 September, and then both moved.**
✅ **PLACED 22 September 2026 by S0, with the reason stated per node in the tiers below.** ⚠ **The placements are S0's and are open to the C.I.C. and 1D to move.** **Duranti and Eastwood at Tier 1 on the load-bearing test, `shipping-phone-semantic-processing-2023-2026` and `mysten-walrus` at Tier 2 on the weaken-rather-than-falsify test.**
⛔ **The standing check this adds, and it belongs to whoever next edits the narrative: a new citation in the body is not landed until it appears in BOTH the movement table and a ratification tier.** **One surface was already being checked; the queue was not.**

**D10. An uncited external claim in 4.1, with a pointer to a section that never held it. Found by S0 during the C.I.C.'s final review, 23 September 2026.**
**4.1 said "Movement 3's reading makes that concrete: three granted, active patents held by one company cover ledger-anchored media provenance in our own beachhead until 2041."** **Movement 3 never mentions those patents, and the sentence carried no citation.** **The source exists and is `agent-verified`: `ledger-provenance-patent-landscape`, which also shows the claim was compressed: it is a family of at least three granted, active US patents, and 2041 is the lead patent's anticipated expiration.**
✅ **REPAIRED 23 September. Cited, the pointer removed, the sentence made precise. Added to Tier 2 below.**

**D11. "The validators of the chain we inherit concentrate on a few cloud providers" has no node anywhere in the corpus. Found by S0 when the C.I.C. asked whether it was true, 23 September 2026.**
**It appeared twice in the narrative, in 2.2 and in the verb table, uncited.** **The same sentence is in binding claim law, under dependency language in `SPRINT_STATUS.md`, also with no source behind it.** ⛔ **An external factual claim with no node fails the sourcing rule, in the narrative and in claim law alike.**
✅ **NARRATIVE REPAIRED 23 September: the assertion is replaced by the open question it actually is, stated as not yet sourced.** ⚠ **Claim law is the C.I.C.'s to amend, and has been flagged, not edited.** **OWED: a node on the practical distribution of Sui's validator set, stake and hosting. 1G or 1B.**

**D12. The 2.2 verb table claimed Walrus prevents a single node from ALTERING what reconstructs, and the cited quotation supports only WITHHOLDING. S0's own overreach, written 22 September, found 23 September.**
**The quotation from `mysten-walrus` is that "only a fraction of fragments are needed to reconstruct the original blob". That establishes that one node withholding is routed around.** ⛔ **Whether one node can alter what reconstructs depends on how Walrus authenticates the fragments it serves, and no node in the corpus says.** **The C.I.C.'s review note on 1.6 rests on the same property.**
✅ **REPAIRED 23 September: the table now claims withholding from the source, and alteration detection from our own anchor mechanism, which needs no Walrus property at all.** **OWED: a node on Walrus fragment authentication and blob identity, which would support the stronger claim if it holds. 1C or 1G.**

**D13. THE NINE SUPERSEDED SYNTHESES ARE NOT VERIFIED AS INCORPORATED IN THE NARRATIVE. Found by S0 on 24 September 2026, while moving them to `syntheses/superseded/` at C.I.C. direction, when the C.I.C. asked whether they were.**
**The narrative replaced them as the maintained document; nobody checked that it carries what they found.** **Citation check: 64 corpus nodes cited by the nine are cited nowhere in the narrative**: `ai-futures` 15, `verification-stack` 15, `sensor-roots` 12, `competitive-landscape` 5, `adversarial-analysis` 4, seven other clusters 13. ⚠ **The count understates `SYNTHESIS-02`, which describes our stack in prose with few links.**
**Already known to be missing:**
1.  **The missing layer** across standards bodies, embodied-AI security and 3D watermarking. `SYNTHESIS-06` section 8.
2.  **The origin assumption in the derivative-proof literature**, Friedman (1993) through PhotoProof, ZK-IMG and VerITAS. `SYNTHESIS-06`. **The narrative does not cite Friedman at all, although claim law uses it as the deepest evidence that we are not first at capture.**
3.  **Evaluation is not evidence.** `SYNTHESIS-09` section 3.
4.  **"Below unclonability"**, the sensor-roots reasoning. `SYNTHESIS-09` section 4. **Most of the 12 uncarried `sensor-roots` nodes sit here.**
**Deliberately outside the narrative, and therefore NOT superseded:** the `indelible.Systems` material in `SYNTHESIS-01` and `SYNTHESIS-03`, kept out of the Imagery worked example on purpose (blocker 69). **For that domain those two are the only synthesis there is.**
**Also found, and repaired the same day:** `SYNTHESIS-05` is the working brief for the unruled escalation 20, and none of its evidence is in the narrative. It was returned to `syntheses/` as a live document.
**OWED: a section-by-section incorporation audit of all nine.** Every section gets one disposition: carried in the narrative (with the section), deliberately outside it (with the venture it belongs to), withdrawn or wrong, or owed to the narrative. **Placement of anything owed is the C.I.C.'s call.** S0.

**D7. Owed and not yet incorporated, mirrored from the narrative trailers. This list is the queue.**
✅✅ **THE QUEUE IS EMPTY AS OF 21 September 2026. Both items were closed the day after they were opened, at C.I.C. direction, and neither cost anything.**
*   ✅ **Movement 1, the naturalness question. CLOSED against the primary.** **[[eastwood-what-is-archival-theory-1994]] was obtained FREE from Archivaria and extracted locally at 5,039 words.** 🚨 **The assumption that Archivaria was closed was wrong: Duranti (1995) in volume 39 is embargoed, and Eastwood (1994) in volume 37 is open. Two sessions recorded the journal as blocked without testing the older volume.**
    ⛔ **AND THE PRIMARY REVERSED S0's HYPOTHESIS, IN OUR FAVOUR.** **S0 had recorded that a capture made because a claim is being filed would be weak on naturalness. The test is the opposite: natural means NOT collected for a purpose OUTSIDE the administrative need that generated it, the contrast being a museum object or a library collection.** **A claim photograph is generated by the administrative need it serves, so it is the paradigm case.** ⭐ **The guess was recorded as a guess and marked uncitable, which is why correcting it cost twenty minutes instead of costing a room.**
    ⭐⭐ **The same reading produced a finding nobody was looking for and it is larger than the one that was: Eastwood states that the contingencies which endow a document with authenticity are *"observable not in the document itself but rather in the procedures."*** **That is the sharpest available statement of §1.1's open question and it does not favour us. Now in §1.1 with our counter-argument labelled as ours.**
*   ✅ **Movement 2, `shipping-phone-semantic-processing-2023-2026`. CLOSED by re-reading both vendor pages at source**, through a browser returning page text rather than a summarizing fetcher. **Node upgraded `unverified` to `agent-verified`; `cite_year` corrected 2023 to 2024; one quotation, Samsung on overlaying, remains unverified, is flagged inline and is not used in the narrative.**
    ⭐⭐⭐ **And the re-read found a sentence nobody had extracted, on Samsung's own press page:** *"Samsung continues to improve Scene Optimizer to reduce any potential confusion that may occur between the act of taking a picture of the real moon and an image of the moon."* **A manufacturer conceding the analog hole about its own shipping product.** ⛔ **Usable only to show the limit is structural. "Everyone has this problem" is not an answer to "you have this problem."** **Google's page yielded a second: *"The feature balances authenticity with helpfulness."*** **Both now in §2.5.**
*   **Movement 3: none.**
*   **Movement 4: none.**

⭐ **A retrieval lesson worth keeping, because it has now paid twice in two days.** **A source recorded as blocked should be re-tested when the reason for the block is an assumption rather than an observed paywall.** **Archivaria was assumed closed and its 1994 volume is open. Two vendor pages were held at `unverified` because a fetcher summarizes, and reading the page text directly in a browser cleared both.** ⛔ **Neither required money and neither required 1G.**

**D8. ⚠ THIRTEEN QUEUED NODES HAVE NO ARCHIVAL SNAPSHOT, and this is a NEW gap rather than a newly discovered one. S0, 21 September 2026.**
**The archival-snapshot convention was adopted today and `gen_citations.py` now reports a missing snapshot as a field gap on any web-sourced entry.** **Total gaps moved from 114 to 200: eighty-six web-sourced nodes are flagged.**
⭐ **The number that matters is much smaller. THIRTEEN of the 54 nodes the narrative actually cites lack a snapshot**, and gaps block ratification, so these thirteen are now on the critical path for every external artifact:
`durable-content-credentials` · `guidewire-synthetic-media-four-pillars-2026` · `iii-background-insurance-fraud` · `mysten-seal` · `numbers-protocol-architecture` · `pasawg-umbc-working-group` · `project-dokaz-icc` · `sigstore-transparency-log` · `starling-lab` · `sui-move` · `verisk-claimsearch-network` · `verisk-digital-media-forensics` · `verisk-fraud-discovery-2026`
🚨 **Four are Tier 1**, including the strongest demand signal in the corpus and two of the four nodes supporting claim law's "not first or alone at capture" rule.
⛔ **The other seventy-three are NOT an obligation. Scope is unchanged: binding on new captures and on nodes entering the ratification queue.** **They are flagged so that nothing enters the queue silently.**
**Work required per node: save, then FETCH THE SNAPSHOT AND SEARCH IT for the text the node quotes.** ⚠ **The second half is the one that fails and it cannot be batched blindly, because each node quotes different strings.**

✅ **RUN 21 September 2026. SEVEN OF THIRTEEN PASS AND ARE RECORDED. SIX FAIL, AND THE FAILURES ARE THE POINT.**
🚨 **All thirteen had an existing snapshot returning HTTP 200. Six of them do not contain the text we quote.** ⛔ **Had the qualifying test not been run, six citations would carry a snapshot field that proves nothing, which is worse than no field at all because it looks like diligence.** **The fourth condition earned its place on its first use.**

**✅ Passed and recorded, with the snapshot predating our read in every case:** `durable-content-credentials` · `guidewire-synthetic-media-four-pillars-2026` · `iii-background-insurance-fraud` · `pasawg-umbc-working-group` · `sigstore-transparency-log` · `verisk-digital-media-forensics` · `verisk-fraud-discovery-2026`. **Queue gap falls from 13 to 6; total gaps 200 to 193.**

**⛔ The six failures, and they are THREE DIFFERENT PROBLEMS wearing one label.**

**Class A, the node cites a site root and quotes its sub-pages. NOT an archiving problem.** **`mysten-seal` and `numbers-protocol-architecture`.** **Both snapshots captured real content: the Seal docs home and the Numbers introduction page.** **Neither contains the quoted sentence, because `Committee mode is currently only available on Testnet` and `permissioned public chain` live on other pages of those documentation sites.** 🚨 **This is a citation defect the snapshot check surfaced by accident: the `url` field points at a place that does not contain the quoted material, and it would have failed the same way if a human had followed the link.** **Fix: repoint `url` at the specific page carrying each quotation, then snapshot that page. Owner: 1G or whoever ratifies.**

**Class B, the snapshot predates the text we quote.** **`verisk-claimsearch-network`, whose only capture is March 2024 while the quoted marketing line was read in 2026, and probably `project-dokaz-icc`, captured February 2026.** **Both snapshots are real pages; the pages have been rewritten since.** **Fix: a fresh capture, which will postdate our read and is the weaker kind but is honest.**

**Class C, the page does not archive usefully.** **`sui-move` is 4,445 bytes and renders to ZERO characters of text: an empty shell, not a page.** **`starling-lab` captured navigation but not the framework text, on a JavaScript-heavy site.** **Fix: a second archive, or declare `cite_archived: unavailable: <reason>`.**

⚠ **AND AN OPERATIONAL CONSTRAINT FOUND THE HARD WAY: Wayback's Save Page Now is refusing new captures for us right now.** **Every save request returns HTTP 500 and no new timestamp appears.** **One save succeeded earlier in the day for the Google page, so this is rate limiting rather than a block.** ⛔ **Classes B and C cannot be closed until saves work again, and pretending otherwise would be the failure this whole convention exists to prevent.**

🚨🚨 **THE SUI-MOVE DEFECT IS WORSE THAN FIRST STATED, and the precise version is the one that matters. Corrected 21 September 2026 after reading the generated reference.**
**It is not merely that we cited a blog. The reference RENDERED as:** *Mysten Labs. (n.d.). Sui documentation. Mysten Labs. https://chainclarity.io/sui* ⛔ **A third-party explainer ATTRIBUTED TO MYSTEN LABS and titled "Sui documentation", in the reference list, for the node describing OUR OWN SETTLEMENT LAYER.**
**That is the same failure class as the three citations that broke on 7 September: a pointer that does not resolve to the thing the reference names.** ⭐ **And it was invisible until the snapshot check forced someone to open the URL, which is the argument for the check in one sentence.**
✅ **REPAIRED. `url` repointed to `docs.sui.io/concepts/sui-architecture/consensus`, where the architecture is documented by the party the reference names. One claim re-verified there on 21 September: `Mysticeti` is present, HTTP 200, 49,295 bytes.** ⛔ **THE REST OF THE NODE HAS NOT BEEN RE-GROUNDED against Sui's documentation and still derives from the third-party explainer. Recorded in `epistemic_status` so the repointed URL is not mistaken for a full re-read.** **Full re-grounding owed to 1B or 1G.**

✅✅ **CLASS A IS CLOSED, AND ONE OF THE TWO WAS MISDIAGNOSED. 21 September 2026.**
*   ⭐ **`mysten-seal` was NOT a root-versus-sub-page problem. The host it cited, `seal-docs.wal.app`, NOW SERVES A DIFFERENT SITE**: Sui's documentation page for Seal, canonical at `docs.sui.io/sui-stack/seal/`. **The February 2026 Wayback capture shows the older, separate *Seal Documentation* site and does not contain our quoted sentence.** ⛔ **So that snapshot is not a valid referent and was not recorded as one.** ✅ **The quotation was verified present on the live canonical page, and `url` now points there.** ⭐⭐ **This is the convention's own justification arriving one day after adoption: a documentation site was reorganized under us, and without a snapshot of the page we actually read, there is no record of what it said when we read it.**
*   ✅ **`numbers-protocol-architecture` was a genuine root-versus-sub-page defect and is repaired by LOCATING the pages rather than guessing.** **The site publishes its own search index at `/search/search_index.json`, 879 documents, and both load-bearing quotations resolved in about a minute:** the permissioned-chain sentence at `introduction/faq/why-numbers-mainnet-is-permissioned/`, now the node's `url`, and the control-over-governance sentence at `introduction/faq/why-numbers-needs-its-own-blockchain/`, added as a keyed `refs` entry. ⚠ **The node's remaining quotations are still untraced and the method is recorded in the node.**

✅✅ **CLASSES B AND C RESOLVED 21 September, and the resolution CORRECTED THE NARRATIVE rather than just filling a field.**

🚨🚨 **V4. THE ICC CLAIM IN §3.5c WAS TOO STRONG, AND THE PROJECT'S OWN PAGE SAYS SO. This is the most consequential correction of the day.**
**`project-dokaz-icc` cited `starlinglab.org/journalism/`, now a case-study index carrying none of the quoted text.** **The site was restructured and Project Dokaz has its own page, read live on 21 September.** **`url` repointed; the old URL is preserved in the node.**
**Three corrections, all cutting against how the node was being used:**
*   ⛔ **What was filed are TWO ARTICLE 15 COMMUNICATIONS, concerning the destruction of schools.** **Article 15 of the Rome Statute lets any party send information to the Prosecutor inviting an investigation. It is a request to consider opening one, NOT evidence admitted in a proceeding.**
*   🚨 **THE FILINGS RESTED ON OPEN-SOURCE INTELLIGENCE, NOT CAPTURE-TIME PROVENANCE.** **Their words: *"All investigations relied on open source intelligence (social media) using decentralized storage and blockchain registration."*** **That is the deposition pattern, not the capture pattern.** ⭐ **It removes the reading that capture-time provenance has been marshaled at the ICC.**
*   **Authenticated field photography appears once, June 2022, as *"further corroborating previous ICC investigation, notably regarding munitions used."*** **A supporting role, stated as such by the project.**
✅ **§3.5c rewritten to match.** **What survives: a civil-society coalition built dossiers with decentralized storage and on-chain registration and filed them with an international court, which is further than anyone else in this corpus.** ⛔ **What does not survive: any implication that capture-time provenance reached a courtroom. It has not, anywhere we can document.**

⛔ **`starling-lab`: snapshot DECLARED UNAVAILABLE, and it is a genuine Class C failure.** **A fresh Wayback capture was obtained the same day at `20260921160308`: 355,566 bytes of HTML rendering to under 6,000 characters, framework wording absent.** ⭐ **The qualifying test caught a SAME-DAY capture that a status code would have passed.** ⚠ **Also corrected: the sentence the node quotes is not on the current site in that wording and is from an earlier version; the three-step framework was verified live and should be quoted as it now reads.**

⚠ **`verisk-claimsearch-network` remains OWED.** **Three paced save requests were accepted and produced no new timestamp; the newest capture is still March 2024, which does not contain the quoted 2026 marketing line.**
⏳ **Snapshots for the five newly repointed or discovered URLs are running on a paced job: the Dokaz page, both Sui documentation pages, and the two Numbers FAQ pages.**

**D3. `SYNTHESIS-02:62` links `[[pearl-research-zkp]]`, which resolves to no file.** **Delivered to 1G on 20 September.** **The stale slug also survives twice in `sources/ai-futures/ai-2040-verification-plan.md`.**

**D4. ✅ RESOLVED 20 September 2026 BY GOING TO THE PRIMARIES. See V1 above: the argument was verified and did NOT survive.** **The concern recorded below was correct and the outcome was worse than feared, because the node was not merely under-evidenced, its characterisation of the litigation was wrong.** **Kept in place rather than deleted, because a register that drops the entry that turned out to matter is worth less than no register.**

**D4, as originally recorded. 🚨 THE STRONGEST COMMERCIAL ARGUMENT IN THE CORPUS RESTS ON A ROUTING DOCUMENT, AND ITS OWN NODE SAYS SO IN CAPITALS.**
**`claims-handling-liability-and-deterministic-evidence` carries the liability distinction: a detection score is a "generic statistical prediction" with a "known high error rate" and an equality test over bytes is neither.** **It is proposed claim law (d) and it is load-bearing in `SYNTHESIS-03` and `SYNTHESIS-08`.**
⛔ **Its `epistemic_status`, verbatim in substance: SECONDARY THROUGHOUT. No statute was read in full, no complaint or docket was opened, no court decision was read. The nH Predict and PxDx matters are described from commentary rather than pleadings and their outcomes are not known. The node states outright that its author has no standing in insurance law and is not advising, and that it is a routing document for L0, L4, L6 and S3.**
✅ **`cite_status: unverified` is therefore exactly right and the node is a model of honest capture.** ⛔ **The consequence for the narrative is strict: this argument may appear ONLY as a question routed to counsel, never as an established finding, until the statutes, the pleadings and the decisions are obtained and read.** ⚠ **It is the most persuasive thing we have and the least evidenced, which is the most dangerous combination on the board.**
**Owner: L0, L4, L6 and S3, with the C.I.C. Not an agent's to close.**

---

## 🚨 VERIFICATION PASS, 20 September 2026: three unverified nodes taken to their primaries

**At C.I.C. direction, the three `unverified` nodes that the narrative depends on were verified against primary sources.** **All three primaries were obtained and extracted locally with `pdftotext -layout` or read from the issuing body's own page, which is the corpus's own evidence bar.** ⛔ **Two of the three verifications CHANGED THE CONCLUSION, and one of them falsifies an argument this organization has been treating as its strongest commercial finding.**

### 🚨🚨 V1. The liability argument does not say what we thought. `claims-handling-liability-and-deterministic-evidence`

**Primary obtained:** *Estate of Gene B. Lokken et al. v. UnitedHealth Group*, **D. Minn. Case No. 0:23-cv-03514-JRT-SGE, Doc. 91, filed 13 February 2025**, memorandum opinion on the motion to dismiss, 6,221 words extracted locally. **Corroborated against *Kisting-Leung v. Cigna*, E.D. Cal., order of 30 to 31 March 2025.**

**What we have been saying:** the 2026 AI-denial litigation attacks *"generic statistical prediction"* and *"a tool with a known high error rate"*, a detection score is both, an equality test over bytes is neither, and we therefore sit in a different liability class. **This is proposed claim law (d) and it is load-bearing in `SYNTHESIS-03` and `SYNTHESIS-08`.**

⛔ **The opinion does not support it.** **Only two counts survived, and they survived as a pure contract question.** The court, verbatim:

> Plaintiffs allege that UHC explicitly described claim decisions as being made by **"clinical services staff" and "physicians," without mention of any artificial intelligence**... the question would be **whether UHC complied with its statement** that claim decisions would be made by "clinical services staff" and "physicians" when it allegedly used artificial intelligence. Thus, in analyzing these claims the Court would only be required to investigate **whether UHC complied with its own written documents**. Because ruling on these two claims would require the Court to **only apply basic contract principles**...

**Count 1 (breach of contract) and Count 2 (breach of the implied covenant) proceed. Counts 3 through 7 were dismissed WITH PREJUDICE:** unjust enrichment, insurance bad faith, negligence per se, unfair and deceptive insurance practices, and unfair competition.

🚨 **The error rate appears exactly once in the opinion, in the background recital of what plaintiffs allege, and the court's analysis does not rest on it:** *"Plaintiffs allege that UHC knew of nH Predict's inaccuracies because over 90% of claim denials are reversed on appeal and over 80% of preauthorization denials are reversed."* ⚠ **UHC denies using nH Predict at all.**

**Cigna converges from the other direction.** The surviving theory there is **ERISA fiduciary breach**, and three named plaintiffs were dismissed for **lack of standing** after Cigna filed an affidavit that their claims were never processed through PxDx.

⛔⛔ **THE CONSEQUENCE, AND IT CUTS BOTH WAYS.** **The surviving legal theory is agnostic to whether the tool is statistical or deterministic. It asks whether the carrier did what its own policy documents said it does.** **A carrier that promises human review and substitutes ANY automated step, including a deterministic hash check, faces the same theory.** ⛔ **"Deterministic, therefore a different liability class" is not supported by these primaries and must not be asserted.**

⭐⭐⭐ **What replaces it is narrower, better evidenced and still useful to us.** **The exposure attaches to the gap between a carrier's disclosed process and its actual process.** **Proposed claim law (d) SURVIVES and its reasoning changes: absence of an anchor must not become a triage criterion, not because absence is statistical, but because a carrier using it that way without saying so in its policy documents is standing exactly where UnitedHealth is standing.** ⭐ **And the standing problem in Cigna is a practical warning: proving a given tool touched a given claim is itself contested.**

**Owed:** **a corpus node for each primary**, under the capture ritual. **The extracted text is at `/tmp/lokken_opinion.txt` in this session and the source PDFs are in the tool-results directory; they must be re-fetched and captured properly rather than cited from here.** **Routed to L0, L4, L6 and S3 with the C.I.C., who own the question.**

### ⭐ V2. The patent-policy either/or is not an either/or. `standards-ipr-policy-versus-patent-commons`

**Primary obtained:** *Guidelines for Implementation of the Common Patent Policy for ITU-T/ITU-R/ISO/IEC*, **edition of 16 December 2022**, 5,355 words extracted locally, plus the three declaration options confirmed verbatim on ITU's own policy page.

**What blocker 57 says:** the Common Patent Policy offers free-of-charge, RAND or exclusion, **"so BEING THE STANDARD and COLLECTING THE 5 PERCENT ROYALTY may be a genuine either/or that nobody has framed."**

⛔ **That framing is wrong.** **Option 2, paragraph 2.2, is a licence "on a worldwide, non-discriminatory basis and on reasonable terms and conditions" to "an unrestricted number of applicants."** **Reasonable terms include monetary compensation.** ⭐ **Being the standard and collecting a royalty is NOT an either/or. The binding constraint is NON-DISCRIMINATION and unrestricted availability, not zero price.**

**The Guidelines define the terms, and the definitions matter:**

> **Free of Charge:** The words "Free of Charge" **do not mean that the Patent Holder is waiving all of its rights** with respect to the Patent. Rather, "Free of Charge" refers to the issue of monetary compensation

> **Reciprocity:** the Patent Holder **shall only be required to license any prospective licensee if such prospective licensee will commit to license its Patent(s)** for implementation of the same relevant Recommendation on the same basis

⭐⭐ **And a finding directly material to a patent commons that nobody had:** **a licensing declaration is an encumbrance that runs with the patent.**

> Licensing declarations made pursuant to Clause 2.1 or 2.2 **shall be interpreted as encumbrances that bind all successors-in-interest** as to the transferred Patents.

⚠ **With two qualifications the same document states:** the interpretation **"may not apply in all jurisdictions"**, so a transferring holder must write the commitment into the transfer documents; and once it has, **"the Patent Holder has discharged in full all of its obligations"** and has no duty to compel the transferee's compliance.

⛔ **The Guidelines are SILENT on irrevocability. The word does not appear once in 5,355 words.** ✅ **The node's flagged open question is therefore answered: this document does not address it, and an answer must come from elsewhere.**

⭐ **Why this matters beyond a correction: both regimes converge on the same requirement.** **Certification-mark law says the mark must certify everyone who meets the standard, and the patent policy says the licence must reach an unrestricted number of applicants non-discriminatorily.** **Neither demands zero price. Both forbid picking who gets in.**

### ✅ Three corpus nodes created for the primaries, 20 September 2026, with C.I.C. permission

**[[lokken-v-unitedhealth-nh-predict-2025]], [[kisting-leung-v-cigna-pxdx-2025]] and [[itu-iso-iec-common-patent-policy-guidelines-2022]].** **Full capture ritual followed: cluster assigned by the walk, themes from the registered vocabulary only, substance captured in-repo, `cite_*` fields filled, and both generators run.**

**`reindex.py`: 264 nodes, all parsing as YAML and carrying every required key. `gen_citations.py`: 265 citable entries, 224 agent-verified.** ✅ **All three new nodes report ZERO field gaps: "nothing; needs C.I.C. ratification only", which is the best state a new node can be in.**

⚠ **Per the append-only rule, the two parent nodes whose framing these corrections overturn were NOT edited.** **[[claims-handling-liability-and-deterministic-evidence]] and [[standards-ipr-policy-versus-patent-commons]] stand as written; each new node records the supersession and names its parent.**

### ⚠ A vocabulary drift found while complying with the rule

**The corpus README registers 24 themes and says new ones are added there "deliberately (keeps tags from rotting into synonyms)."** **`reindex.py` reports 65 themes on disk.**

**The two parent nodes above use `liability`, `indelible-imagery`, `patent-commons`, `standards-bodies`, `lemma`, `veracity`, `organizational-form` and `governance`, none of which is registered.** ⛔ **S0 used only registered themes for the three new nodes rather than matching the siblings, which is compliant but means the new nodes tag differently from their own parents.**

⭐ **This is the exact rot the rule was written to prevent, and it is now 41 themes deep.** **Either the vocabulary is updated deliberately or the nodes are brought back to it; both are corpus decisions and neither is S0's.** **For 1G and the C.I.C.**

### ⚠ V3. `steward-ownership-structures-and-openai`. Source verified, two field defects corrected, academic treatment BLOCKED

**Run 20 September 2026 at C.I.C. direction. A verification record is appended to the node itself; the original analysis was not altered.**

✅ **The sentence the node turns on is accurate.** *"Simply legally separating voting from profit rights is not sufficient"* is verbatim, and the three contributing factors and three safeguards are correctly captured.

🚨 **Two field defects, and the second is material to how the source may be used.**

| Field | Was | Is |
|---|---|---|
| `cite_authors` | "Transformative Private Law", an organization | **van der Horst, N.**, Amsterdam Centre for Transformative Private Law |
| `cite_year` | **2026** | **2023**, published 11 December |

⛔ **This is a commentary written weeks after the November 2023 OpenAI board crisis, about that crisis.** **It is not an analysis of OpenAI's current governance, which was restructured afterwards.** **Recorded as 2026, it implied the opposite.** ⚠ **Same defect class that failed three citations on 7 September: an organization in the author field and a reading date in the year field.** **Corrected by S0 and regenerated; field gaps fell from 115 to 114.**

⛔ **The academic treatment is now located precisely and was NOT obtained.** **Manelli, Pek, Waldkirch, Hachigian, Jamal, Thomsen, Besharov, Hand, Segrestin, Levillain and Hatchuel (2025), *Beyond ownership as usual*, Journal of Management Inquiry, `10.1177/10564926251357812`, 26 pages, CC BY-NC.** ⚠ **Note: 2025, not 2026 as the node assumed.** **The publisher returned 403 to both the article and the PDF and two repositories were behind access protection.** ✅ **No abstract was substituted, per the full-text-or-nothing rule.**

⭐ **What unblocks it: Copenhagen Business School's research portal lists a CC BY-NC PDF of 424 KB.** **An open-licensed copy exists and a human can reach it.** **This is the single cheapest high-value ratification action available.**

✅ **Resolution: `cite_status` stays `unverified` and the reason is now precise rather than general.** **Not "nobody opened it", because the blog has been opened twice, but "this node's claims reach further than a dated blog commentary can carry."** ⭐ **Movement 4 does not assert from it and says so.** **And the question it produced survives independently: who funds `veracity` Cooperative and does that funder have an interest in what `veracity` certifies follows from the certification mark's control requirement, which is verified.**

---

---

## ✅ THE BLOCK IS READ. All 54 nodes, 20 September 2026

**At C.I.C. direction, the whole `adversarial-analysis` cluster (21) and the whole uncited `competitive-landscape` set (33) were read end to end before the narrative is finished, so that what is written into it is validated rather than assumed.**

⚠ **READ and CITED are still different things and the gap is now deliberate rather than unexamined.** **119 of 264 nodes are cited. The block is fully read, and much of it is tier-mapping and vendor profiling that the narrative correctly does not need to cite.** ⭐ **That judgement can now be made from having read them, which is the difference between a considered exclusion and an accidental one.**

**Three corrections to text already written came out of it, and they are in the narrative:**

1. **The terminology collision, T1 below.** Movement 1.1 now carries an explicit mapping warning.
2. **The C2PA mechanism, T2 below.** Movement 2.1 now states which layer fails, quotes the formal result, and notes that the critics want the standard to succeed.
3. ⭐⭐⭐ **A replacement for the withdrawn liability argument, and it was uncited in the corpus the whole time.** **[[evidentiary-standing-hash-and-ledger]]: hash authentication is written into the Federal Rules of Evidence and is SELF-AUTHENTICATING; ledger-recorded facts carry a statutory presumption in Vermont; and PRNU's error rate is CHOSEN rather than discovered.** **New section 3.5b.** **The withdrawn argument needed a theory and a prediction. This one needs a rule that already exists.**

🚨 **And the single most consequential finding of the whole block is not about the narrative at all.** **[[ledger-provenance-patent-landscape]] records THREE granted, active US patents held by Attestiv on anchoring media to a distributed ledger, all priority 22 June 2018, expiring 2039 to 2041, in our beachhead.** **The corpus had been treating this as a novelty question. It may be a freedom-to-operate question, and nobody here has asked it out loud.** ⛔ **Routed to L1 on 20 September. S0 has no standing in patent law and offered no view.**

**Other findings recorded and routed rather than held here:** the regulatory vacuum, in that China, the EU and California all regulate the OUTPUT of generative systems and none creates any obligation for establishing real capture; NIST AI 100-4 describing hash lookup in a *"trusted repository"*, which is our architecture with one word removed; and ledger anchoring not appearing as a category in NIST's taxonomy at all.

---

## 🚨 From the `adversarial-analysis` reading, 20 September 2026

**Two findings that bear on movements already written, recorded here as the reading proceeds.**

### 🚨🚨 T1. "Authenticity" means opposite things in our two best sources, and movement 1 adopted one of them

**Movement 1 builds its vocabulary on InterPARES** [[interpares-authenticity-reliability-duranti]]: **authenticity is trustworthiness as a RECORD, not tampered with; reliability is trustworthiness as a STATEMENT OF FACT.**

**The independent C2PA security analysis uses the words the other way round** [[c2pa-formal-security-analysis-2026]]:

> **Provenance describes the history of a file, whereas authenticity concerns, for example, whether the content truthfully represents real-world events.** C2PA provides provenance signals, not proof of authenticity.

⛔ **Map them and they cross.** **InterPARES "authenticity" ≈ UMBC "provenance". InterPARES "reliability" ≈ UMBC "authenticity".**

🚨 **An artifact that quotes the UMBC sentence alongside the InterPARES definitions contradicts itself in the same paragraph**, and both are sources we lean on heavily. ⛔ **This is precisely the conflation the whole narrative exists to prevent, sitting inside our own evidence base.**

⭐ **Proposed handling, for the C.I.C.: the narrative keeps the archival vocabulary as its spine, because it is the older and more precise scheme and because a discipline that has had these words for decades beats an ad hoc usage.** **Where the security literature is quoted, the quote is kept verbatim and a bracketed note maps its terms.** **Never silently translate another author's words into our scheme.**

### ⭐ T2. The C2PA verdict needs its mechanism attached, and claim law currently states only the headline

**Claim law says C2PA "fails every one of its own claimed and essential security goals."** **That is quoted correctly from the whitepaper.** ⚠ **The 33-page technical study is sharper** [[c2pa-technical-study-full-2026]]:

> Assuming valid public-key certificates, our formal-methods symbolic analysis **proves strong agreement on a claim signature**, but not on the signature's trusted timestamp. In practice, however, neither this tamper-evident property of claims, nor any of the security goals, holds **because conforming validators accept revoked, malicious certificates.**

**And the authors' own diagnosis:** *"Although the underlying cryptography in C2PA is battle tested, its integration in the specifications is not and has failed our tests."*

⛔ **Anyone citing this in a room must be able to name which layer fails. The cryptography is sound; the certificate handling and the conformance program are not.** ⭐ **Repeating the headline without the mechanism does to that paper exactly what this organization objects to when it is done to us.** **The node itself carries this correction, dated 8 September, and claim law has not absorbed it.**

⭐⭐ **And the five-goal framework is the most reusable thing in the block, because it assesses ANY provenance system including ours.** **C2PA claims claim integrity and WEAK file integrity, the latter explicitly "only outside the exclusion range."** **Goal 5, strong file integrity, detects if ANY bits changed including non-C2PA metadata.** 🚨 **That is a precise, sourced differentiator: an anchor over exact stored bytes meets goal 5 by construction, and the incumbent standard does not claim it.**

### ⚠ Standing constraints on the draft, carried here so they are not rediscovered

*   ⛔ **No claim in the narrative may rest on a node whose `cite_status` is `unverified`.** **Where the underlying point is essential, it is written as an open question rather than as an established finding, and named here.**
*   ⛔ **Cite by key, copy the APA string from `CITATIONS.md`, never retype it.** **`CITATIONS.md` is generated; a wrong reference is repaired in the node and regenerated.**
*   ⛔ **`cite_provenance: ours` nodes carry no external citation and must be marked as ours wherever they appear.**
*   ⚠ **`Age of Alternatives` and `Age of Intelligence` are C.I.C. framing introduced on 20 September 2026 and appear nowhere else in the repository.** **They are ours, they need no external source, and they must not be presented as established terminology of the field.**

---

## ⭐⭐⭐ THE RATIFICATION PRIORITY LIST, derived from the narrative. 20 September 2026

> **This is the deliverable the whole audit was for.** **Ratification does not require a flat read of 266 citation entries. It requires 56, because that is what the finished narrative actually cites.** ⭐ **The narrative's citation set IS the priority list, and it is ordered here by what breaks if a node turns out to be wrong rather than alphabetically or by cluster.** ⚠ **Read 54 until 22 September, when a diff of the narrative against these tiers found four nodes cited and untiered. Defect D9.**
>
> **The rule this satisfies is already in the corpus README: "Prioritize ratification by what artifacts actually need to cite, never alphabetically and never by working through the list."** ⛔ **Until today there was no list behind that rule.**
>
> **Scope note: 56 of 268 nodes. The other 212 are not abandoned.** **They are corpus: read, captured, and available to any future artifact, which is what a corpus is for.** **They enter this list if and when something cites them.**

### Tier 0. BLOCKING. Cited in the narrative and below the corpus's own evidence bar

**Two nodes, and neither may support an external claim in its current state.**

| Node | Where | What is wrong | What closes it |
|---|---|---|---|
| `claims-handling-liability-and-deterministic-evidence` | M3 §3.5 | `unverified`, secondary throughout, and **its characterisation of the litigation was falsified** by the primaries on 20 September | ✅ **Effectively closed.** **The narrative now cites it only as the thing being corrected**, and the two court opinions are captured as their own verified nodes. **Ratify the two new nodes instead of this one** |
| `moran-naor-tamper-evident-seals` | M1 §1.6 | `cite_status` stale against its own record, and **`cite_doi` points at the 2005 conference version while the year and container claim the 2010 journal extension** | **Defect D1.** Correct the fields to describe the document actually read, at the URL it was read from. **Do not invent the TCS DOI** |

### Tier 1. Ratify first: a defect here would falsify a claim-law rule or a load-bearing claim

**Twenty nodes. These are the ones where being wrong costs the most.**

| Node | Carries |
|---|---|
| `evidentiary-standing-hash-and-ledger` | 🚨 **The strongest legal argument we have and it is newly load-bearing.** Hash authentication self-authenticating under the Federal Rules of Evidence; the Vermont presumption; PRNU's error rate chosen rather than discovered |
| `lokken-v-unitedhealth-nh-predict-2025` | **The withdrawal of the old liability argument.** Captured from the primary 20 September, zero field gaps |
| `kisting-leung-v-cigna-pxdx-2025` | **The convergent case and the § 1367.01(e) statutory hook.** Captured 20 September, zero field gaps |
| `c2pa-technical-study-full-2026` | **The mechanism behind the C2PA verdict.** Claim law currently states the headline without it |
| `c2pa-formal-security-analysis-2026` | The five-goal framework and the terminology collision |
| `interpares-authenticity-reliability-duranti` | **The vocabulary the whole narrative is built on** |
| `lemieux-archival-evaluation-framework-2017` | **The same vocabulary in a peer-reviewed venue rather than on a slide, plus the archival bond.** **Added to the narrative 20 September at C.I.C. direction.** ⚠ **Its three-component reliability was SET ASIDE on 21 September against the project's own glossary, and the narrative now cites it partly as the thing being set aside** |
| `interpares2-glossary-2008` | 🚨 **The project's OWN controlled vocabulary, captured 21 September, and it is now the definitional spine of movement 1.** **Reliability at two components, not three; archival integrity as "unaltered in all essential respects", which is WEAKER than our byte equality; the archival bond defined in the language of aggregation; authentication defined as an act by a juridical person, naming a certification authority as an example.** **A defect here moves four separate claims** |
| `post-quantum-transition-anchor-durability` | The durability asymmetry and its honest half |
| `guidewire-synthetic-media-four-pillars-2026` | **The strongest demand signal in the corpus** |
| `verisk-deepfakes-white-paper-2026` | The detection concession we quote directly |
| `certification-mark-law-requirements` | TMEP 1306.01(a), which validates the veracity separation |
| `itu-iso-iec-common-patent-policy-guidelines-2022` | **The withdrawal of the patent either/or.** Captured 20 September, zero field gaps |
| `manelli-steward-ownership-management-research-2026` | 🚨 **Peer-reviewed, and it carries the finding that the COOPERATIVE FORM SUPPLIES NEITHER steward-ownership principle by default**, plus the three governance weaknesses named from inside the advocating literature. **Captured 20 September** |

> ⭐ **FOUR ADDED 21 September 2026 with the capture-layer spectrum, and they sit at TIER 1 rather than lower for a reason that is not obvious.** **`numbers-protocol-architecture`, `truepic-numbers`, `starling-lab` and `project-dokaz-icc` are the evidence behind claim law's rule that we are not first or alone at capture.** 🚨 **That rule was promoted on 17 September and blocker 69 found it had no cited node behind it anywhere in the slate. It does now.** ⛔ **A defect in these does not weaken an argument, it unsupports a binding claim-law rule, which is the Tier 1 test.** ⚠ **`project-dokaz-icc` carries a specific ratification instruction: its own node says to verify before citing as court-accepted, and §3.5c is written to that limit. Ratification must confirm the ICC submissions and must NOT upgrade them to an admissibility ruling.**

| Node | Carries |
|---|---|
| `numbers-protocol-architecture` | **The closest architectural sibling.** The permissioned-chain quotation, the priced-governance facts and the app-layer trust-root concession, all from their own documentation |
| `truepic-numbers` | The centralized-PKI end of the spectrum, and the standing honesty check against any "no one else does this" claim |
| `starling-lab` | The mission-kin antecedent and the deployments behind it |
| `project-dokaz-icc` | ⚠ **The ICC submissions.** **Ratify the fact of the submissions; do NOT let it become an admissibility ruling** |

> ⚠ **TWO ADDED 22 September 2026, and they were cited in the narrative on 21 September and reached no tier at all. Defect D9.** **Both were recorded as blocked and turned out not to be, and both are load-bearing in movement 1, which is the Tier 1 test.** 🚨 **Between them they carry the strongest external support claim law has and the sharpest form of the open question that does not favour us**, so a ratification pass that skipped them would have left movement 1's two hardest passages unchecked.

| Node | Carries |
|---|---|
| `duranti-reliability-authenticity-1995` | 🚨 **Our own honesty floor, stated in 1995 about our exact class of mechanism**: a record not procedurally controlled *"does not become reliable when electronically sealed or time stamped."* **Also her definition of what proving authenticity warrants, which is what moved the §1.1 open question.** **The 1995 article itself was obtained free and extracted locally on 21 September; it was never embargoed.** *(This note said "embargoed" until 23 September, carried from a superseded record.)* |
| `eastwood-what-is-archival-theory-1994` | 🚨 **The hardest objection in the discipline, in §1.1b, and it runs against us**: the contingencies endowing a document with authenticity are *"observable not in the document itself but rather in the procedures."* **Also the naturalness definition, which reversed S0's own hypothesis in our favour.** **A defect here moves both halves at once** |

### Tier 2. Ratify next: a defect would weaken the argument rather than falsify it

**Nineteen nodes.** `rfc-3161-timestamp-protocol` · `lemieux-help-or-hype-2016` · `brands-chaum-distance-bounding-1993` · `ruhrmair-virtual-proofs-of-reality` · `fisch-freund-naor-physical-zk-2014` · `aumann-lindell-covert-adversaries-2007` · `pappu-physical-one-way-functions-2002` · `hasinoff-hdr-plus-burst-photography-2016` · `c2pa-content-credentials` · `mysten-seal` · `light-client-privacy-and-pir-2024` · `croppable-signatures-bls-2025` · `verisk-claimsearch-network` · `verisk-published-strategy-no-provenance` · `eco-patent-commons-post-mortem-2018` · `world-privacy-forum-c2pa-review-2025` · `shipping-phone-semantic-processing-2023-2026` · `mysten-walrus` · `ledger-provenance-patent-landscape`

⚠ **`ledger-provenance-patent-landscape` added 23 September 2026 under defect D10.** **It supports the third of the four commons decisions in 4.1, so a defect would weaken a Lemma question rather than falsify a claim-law rule.** **Ratify the family's grant and status facts as the node tabulates them; the lead patent's 2041 date is an anticipated expiration, not a certainty.**

⚠ **`pappu-physical-one-way-functions-2002` carries a stated primary-source substitution: the 2002 *Science* paper is paywalled and was not read; the 2001 MIT dissertation was.** **Ratify the dissertation and keep the substitution visible.**

⚠ **THE LAST TWO WERE ADDED 22 September 2026 under defect D9 and each carries its own instruction.** **`shipping-phone-semantic-processing-2023-2026` was upgraded from `unverified` on 21 September by re-reading both vendor pages at source; one quotation inside it, Samsung on overlaying, remains unverified and is NOT used in the narrative, so ratification must not sweep it in.** **`mysten-walrus` is cited in 2.2 for the erasure-coding property behind what the storage layer prevents; it is vendor documentation about the vendor's own product, it carries three `cite_*` field gaps including no third-party archival snapshot, and its own node warns that decentralization and economic figures are vendor-sourced.** ⛔ **Ratify the erasure-coding property only. No durability, decentralization or cost figure passes on this node.**

### Tier 3. Ratify last: cited for scale, context or corroboration

**Fifteen nodes.** `naic-listing-of-companies-2026` · `naic-annual-pc-2025` · `naic-issue-paper-55-lae` · `caif-insurance-fraud-2022` · `iii-background-insurance-fraud` · `verisk-digital-media-forensics` · `verisk-fraud-discovery-2026` · `verisk-customer-facing-collateral` · `verisk-escooter-fraud-network-case` · `durable-content-credentials` · `sigstore-transparency-log` · `sui-move` · `msr-media-integrity-authentication-2026` · `pasawg-umbc-working-group` · `un-dpi-safeguards-framework`

✅ **`naic-issue-paper-116-claim-adjustment` left the queue on 23 September 2026.** **The C.I.C. removed its paragraph from 3.1 at the final review as our own research conversation written into the narrative.** **It was cited only to record a citation error, so nothing in the narrative rested on it; it now sits in movement 3's read-and-not-needed list.**

### ✅ CLOSED: the open-access paper that was blocked

✅ **Closed the same day it was raised.** **This entry recorded that one open-access paper would close the comparison movement 4 was declining to make, and that the publisher blocked automated retrieval while a human would not hit that wall.** **The C.I.C. supplied the PDF.**

**It is captured as [[manelli-steward-ownership-management-research-2026]], read in full at 20,407 words, extracted locally, ZERO field gaps, and it is now Tier 1 above.** ⭐ **The version of record is *Journal of Management Inquiry* 2026, 35(3), 227 to 252, not the 2025 the repository record showed; that was the online-first year.**

⛔ **`steward-ownership-structures-and-openai` remains uncited and `unverified`.** **It is a dated blog commentary and the peer-reviewed paper supersedes its evidentiary weight without contradicting its argument.**

⭐⭐ **The generalizable point, and it is a research-practice finding rather than a governance one: the open licence was never the obstacle.** **The bot wall was.** **A source can be simultaneously open-access and unreachable by an agent, and the corpus should record that state as "blocked, human-retrievable" rather than as unavailable.**

### ⚠ Field gaps to clear before or during ratification

**Fifteen of the 46 carry at least one `cite_*` gap**, mostly `cite_container` and `cite_year` derived from partial dates. **They are listed per node in `CITATIONS.md`'s own ratification queue and are mechanical.** ⭐ **The bibliographic field check belongs to this gate by C.I.C. ruling of 10 September, precisely because checking fifteen is cheap and checking 265 is not.**

✅ **Four of the 46 have ZERO gaps and were captured from primaries on 20 September:** the two court opinions, the ITU Guidelines and the steward-ownership paper.

### What this changes about the work

⭐ **Before: 266 entries, no order, and ratification described as a joint read of everything.** **After: 46 entries in four tiers, two of them already effectively closed, and a stated reason for each position.**

⛔ **The rule is unchanged: only a `ratified` entry may appear in an external artifact, and ratification is the working human and 1D together.** **What changed is that the queue now has a front.**
## The class enumeration, all 261 nodes

**Generated mechanically against disk on 20 September 2026. Every source node appears exactly once.** ⭐ **This replaces the group descriptions that used to stand in for class A.** **"The twelve Verisk nodes plus the forensic, detection and manufacturer tiers, roughly thirty nodes" is not a list anyone can finish, and a set nobody can finish is how owed work drifts.**

**Columns.** **Class** is the disposition. **Owed** means no synthesis cites it yet. **Read** means read in full during the rewrite. **In** means incorporated into [`NARRATIVE.md`](../corpus/syntheses/NARRATIVE.md) with a citation.

> ⚠ **Class D is gone and folded into the status column, and the reason is the more useful finding.** **The audit originally held "unopened" as a fourth class alongside load-bearing, spinout and background.** **That was wrong: a node can be load-bearing AND below the evidence bar at the same time, and that combination is the dangerous one rather than a category of its own.** **`claims-handling-liability-and-deterministic-evidence` is exactly that case and it is defect D4.** **`unverified` is therefore a flag on a node of any class, marked ⚠ in the status column.**

> ⚠ **The class calls are S0's judgement, made 20 September, and are open to override.** **The rules applied: `ai-futures`, `embodied-agent-compromise` and `reconstruction-provenance` are sibling-venture layers; the AI-control and model-supply-chain set inside `verification-stack` is `indelible.Systems`; six named nodes are background; everything else uncited is load-bearing until someone argues otherwise.** ⭐ **Defaulting to load-bearing is deliberate: the safe direction to be wrong in is doing the reading.**

| Class | Cluster | Node | Owed | Read | In | Citation status |
|---|---|---|---|---|---|---|
| A | adversarial-analysis | `c2pa-certificate-policy-v0.1` | cited | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `c2pa-formal-security-analysis-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `c2pa-soft-binding-recovery-guidance` | cited | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `c2pa-spec-revocation-validation-2.3` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `c2pa-spec-revocation-validation-2.4` | cited | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `c2pa-technical-study-full-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `collomosse-three-pillars-provenance-2024` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `editing-away-the-evidence-watermarking` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `integrity-clash-desynchronized-provenance-2026` | cited | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-arizona-c2pa-pilot` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-c2pa-court-of-law` | cited | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-c2pa-failure-corpus` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-c2pa-original-review-2023` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-c2pa-trust-model-critique` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-c2pa-untrusted-certificates` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-pixel-glitter-milk-disclosure` | cited | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-reversing-synthid-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-save-the-date-backdating` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-seal-alternative-design` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-seal-provenance-taxonomy` | cited | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-text-watermarking-eu-ai-act-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-vida-dns-attestation` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-watermark-false-positives-2026` | cited | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `krawetz-watermarking-paradox-2024` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `msr-media-integrity-authentication-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `pasawg-umbc-working-group` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `polarization-presentation-attack-detection` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `qualcomm-snapdragon-c2pa-strongbox` | cited | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `rand-overpromising-digital-provenance-2025` | **owed** | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `synthid-image-gowal-2025` | cited | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `trufo-c2pa-certificate-authority` | cited | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `vronicle-tee-video-provenance` | cited | ☐ | ☐ | agent-verified |
| A | adversarial-analysis | `zhao-2024-diffusion-watermark-removal` | **owed** | ☐ | ☐ | agent-verified |
| A | agent-integrity | `multi-agent-observation-integrity` | cited | ☐ | ☐ | unverified ⚠ |
| A | blockchain-recordkeeping | `interpares-authenticity-reliability-duranti` | cited | ✅ | ✅ | agent-verified |
| A | blockchain-recordkeeping | `lemieux-archival-evaluation-framework-2017` | **owed** | ☐ | ☐ | agent-verified |
| A | blockchain-recordkeeping | `lemieux-help-or-hype-2016` | cited | ✅ | ✅ | agent-verified |
| A | competitive-landscape | `ai-labelling-regimes-china-eu-california` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `amped-authenticate-forensics-tier` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `apple-private-cloud-compute-security` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `apple-reference-image-ari` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `attestiv-anchoring-to-detection` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `birthmark-standard-sensor-consortium` | cited | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `buchanan-c2pa-android-broken-2026` | cited | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `c2pa-capture-signing-landscape-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `c2pa-conformance-registry-2026` | cited | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `c2pa-reach-and-survival-gaps` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `camera-manufacturer-tier-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `canon-authenticity-imaging-system-2026` | cited | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `cellebrite-media-authenticity-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `china-judicial-deposition-platforms` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `datatrails-cai-showcase-2023` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `datatrails-forestrie-scitt-2025` | cited | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `detection-tier-vendors-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `durable-content-credentials` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `evidentiary-standing-hash-and-ledger` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `friss-verisk-media-check-2025` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `getreal-hesper-identity-and-claims-tier` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `ledger-provenance-patent-landscape` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `magnet-forensics-c2pa-position` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `magnet-medex-forensics-tier` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `medex-structural-signature-patent` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `nikon-c2pa-certificate-revocation-2025` | cited | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `nist-ai-100-4-final` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `nist-ai-100-4-synthetic-content-ipd` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `non-adobe-validator-tier-2026` | cited | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `openai-content-provenance-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `perceptual-hash-registry-blockchain-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `pixel-10-c2pa-titan-m2` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `rezolve-provenance-watermarking-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `silicon-layer-capture-provenance` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `solana-mobile-teepin-guardian-network` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `truepic-nist-ai-100-4-response` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `verisk-claimsearch-network` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `verisk-customer-facing-collateral` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `verisk-deepfakes-white-paper-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `verisk-digital-media-forensics` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `verisk-emerging-issues-no-evidence-program` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `verisk-escooter-fraud-network-case` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `verisk-fraud-discovery-product-page` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `verisk-identity-fraud-2025` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `verisk-metadata-forensics-method-2021` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `verisk-published-strategy-no-provenance` | **owed** | ☐ | ☐ | agent-verified |
| A | competitive-landscape | `verisk-state-of-insurance-fraud-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | computational-photography | `hasinoff-hdr-plus-burst-photography-2016` | **owed** | ☐ | ☐ | agent-verified |
| A | computational-photography | `prnu-non-unique-artifacts-2025` | cited | ☐ | ☐ | agent-verified |
| A | computational-photography | `shipping-phone-semantic-processing-2023-2026` | **owed** | ☐ | ☐ | unverified ⚠ |
| A | governance | `certification-mark-law-requirements` | cited | ☐ | ☐ | agent-verified |
| A | governance | `eco-patent-commons-post-mortem-2018` | cited | ☐ | ☐ | agent-verified |
| A | governance | `standards-ipr-policy-versus-patent-commons` | cited | ☐ | ☐ | unverified ⚠ |
| A | governance | `steward-ownership-structures-and-openai` | cited | ☐ | ☐ | unverified ⚠ |
| A | governance | `un-dpi-safeguards-framework` | cited | ☐ | ☐ | agent-verified |
| A | governance | `world-privacy-forum-c2pa-review-2025` | cited | ☐ | ☐ | agent-verified |
| A | insurance-beachhead | `caif-insurance-fraud-2022` | **owed** | ✅ | ☐ | agent-verified |
| A | insurance-beachhead | `claims-handling-liability-and-deterministic-evidence` | cited | ✅ | ☐ | unverified ⚠ |
| A | insurance-beachhead | `guidewire-synthetic-media-four-pillars-2026` | **owed** | ✅ | ☐ | agent-verified |
| A | insurance-beachhead | `iihs-auto-insurance` | **owed** | ✅ | ☐ | agent-verified |
| A | insurance-beachhead | `iii-background-insurance-fraud` | **owed** | ✅ | ☐ | agent-verified |
| A | insurance-beachhead | `naic-annual-pc-2024` | **owed** | ☐ | ☐ | agent-verified |
| A | insurance-beachhead | `naic-annual-pc-2025` | **owed** | ✅ | ☐ | agent-verified |
| A | insurance-beachhead | `naic-issue-paper-116-claim-adjustment` | **owed** | ✅ | ☐ | agent-verified |
| A | insurance-beachhead | `naic-issue-paper-55-lae` | **owed** | ✅ | ☐ | agent-verified |
| A | insurance-beachhead | `naic-listing-of-companies-2026` | **owed** | ✅ | ☐ | agent-verified |
| A | insurance-beachhead | `swissre-sigma-world-insurance-2025` | **owed** | ✅ | ☐ | agent-verified |
| A | insurance-beachhead | `verisk-fraud-discovery-2026` | **owed** | ✅ | ☐ | agent-verified |
| A | market-demand | `deepfake-detection-vendors` | **owed** | ☐ | ☐ | agent-verified |
| A | market-demand | `digital-evidence-management-market` | **owed** | ☐ | ☐ | agent-verified |
| A | market-demand | `disinformation-security-category` | **owed** | ☐ | ☐ | agent-verified |
| A | market-demand | `gartner-deepfake-cio-2025` | **owed** | ☐ | ☐ | agent-verified |
| A | market-demand | `gartner-digital-provenance-2030` | **owed** | ☐ | ☐ | unverified ⚠ |
| A | market-demand | `gartner-gov-trustops-2028` | **owed** | ☐ | ☐ | agent-verified |
| A | market-demand | `gartner-misinformation-spend-2028` | **owed** | ☐ | ☐ | agent-verified |
| A | market-demand | `gartner-trustops-2027` | **owed** | ☐ | ☐ | agent-verified |
| A | market-demand | `huggingface-breach-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | market-demand | `misinformation-cost-figures-traced` | **owed** | ☐ | ☐ | agent-verified |
| A | market-demand | `narrative-intelligence-vendors` | **owed** | ☐ | ☐ | agent-verified |
| A | market-demand | `provenance-market-sizing-2026` | **owed** | ☐ | ☐ | unverified ⚠ |
| A | network-ecosystems | `decentralized-compute-integrity-by-reputation` | cited | ☐ | ☐ | agent-verified |
| A | network-ecosystems | `privacy-ledgers-monero-midnight` | cited | ☐ | ☐ | unverified ⚠ |
| A | network-ecosystems | `threshold-signing-and-sponsorship-in-production` | **owed** | ☐ | ☐ | unverified ⚠ |
| A | sensor-roots | `all-silicon-optical-puf-cmos-2024` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `armknecht-formal-foundation-physical-functions-2011` | cited | ☐ | ☐ | agent-verified |
| A | sensor-roots | `aumann-lindell-covert-adversaries-2007` | cited | ✅ | ✅ | agent-verified |
| A | sensor-roots | `brands-chaum-distance-bounding-1993` | cited | ✅ | ✅ | agent-verified |
| A | sensor-roots | `brzuska-pufs-universal-composition-2011` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `chen-fridrich-prnu-origin-integrity-2008` | cited | ☐ | ☐ | agent-verified |
| A | sensor-roots | `cmos-image-sensor-puf` | cited | ☐ | ☐ | agent-verified |
| A | sensor-roots | `disordered-camera-question-status` | **owed** | ☐ | ☐ | unverified ⚠ |
| A | sensor-roots | `fisch-freund-naor-physical-zk-2014` | cited | ✅ | ✅ | agent-verified |
| A | sensor-roots | `friedman-trustworthy-digital-camera-1993` | cited | ☐ | ☐ | agent-verified |
| A | sensor-roots | `gao-puf-review-nature-electronics-2020` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `gao-puf-sensor-unreliability-2017` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `gao-virtual-proof-applications-2015` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `gavra-deep-learning-puf-attacks-2021` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `gennaro-algorithmic-tamper-proof-2004` | cited | ☐ | ☐ | agent-verified |
| A | sensor-roots | `glaser-barak-goldston-warhead-zk-2014` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `gloe-can-we-trust-image-forensics-2007` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `goldwasser-kalai-rothblum-one-time-programs-2008` | cited | ☐ | ☐ | agent-verified |
| A | sensor-roots | `goyal-founding-crypto-tamper-proof-tokens-2010` | cited | ☐ | ☐ | agent-verified |
| A | sensor-roots | `katz-tamper-proof-hardware-uc-2007` | cited | ☐ | ☐ | agent-verified |
| A | sensor-roots | `moran-naor-polling-physical-envelopes-2006` | cited | ☐ | ☐ | agent-verified |
| A | sensor-roots | `moran-naor-tamper-evident-seals` | cited | ✅ | ✅ | unverified ⚠ |
| A | sensor-roots | `oyama-cis-puf-optee-tampering-2024` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `pappu-physical-one-way-functions-2002` | cited | ✅ | ✅ | agent-verified |
| A | sensor-roots | `philippe-unclonable-neutron-sensor-2020` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `philippe-warhead-zk-proof-2016` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `prnu-computational-photography-status` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `prnu-copy-attack-triangle-test` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `prnu-court-error-rates-off-nominal-2024` | cited | ☐ | ☐ | agent-verified |
| A | sensor-roots | `puf-sensor-commodity-devices` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `puf-sensor-ip-landscape` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `puf-sensor-securing-physical-measurements` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `qkd-security-paradox-szymanski-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `quantum-cryptography-iot-survey-2025` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `remote-inspection-adversary-controlled-environments-2023` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `ruhrmair-secret-free-security-2022` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `ruhrmair-simpl-systems-2009` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `ruhrmair-virtual-proofs-of-reality` | cited | ✅ | ✅ | agent-verified |
| A | sensor-roots | `ruhrmair-vp-physical-implementation-2015` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `saroiu-wolman-trusted-sensors-2010` | cited | ☐ | ☐ | agent-verified |
| A | sensor-roots | `saxena-visual-channel-device-pairing-2006` | cited | ☐ | ☐ | agent-verified |
| A | sensor-roots | `sensopuf-2026` | **owed** | ☐ | ☐ | agent-verified |
| A | sensor-roots | `sensor-fabrication-industrial-reality` | **owed** | ☐ | ☐ | unverified ⚠ |
| A | sensor-roots | `sony-camera-authenticity-3d-depth` | cited | ☐ | ☐ | agent-verified |
| A | sensor-roots | `valente-cardenas-visual-challenges` | **owed** | ☐ | ☐ | unverified ⚠ |
| A | sensor-roots | `yamada-cis-puf-modeling-attacks-2021` | **owed** | ☐ | ☐ | agent-verified |
| A | standards-and-policy-bodies | `amas-collaboration-composition-and-access` | **owed** | ☐ | ☐ | agent-verified |
| A | standards-and-policy-bodies | `amas-policy-paper-multimedia-authenticity-2025` | cited | ☐ | ☐ | agent-verified |
| A | standards-and-policy-bodies | `amas-technical-report-standards-landscape-2026` | cited | ☐ | ☐ | agent-verified |
| A | standards-and-policy-bodies | `jpeg-trust-iso-21617` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `anthropic-watermark-c2pa-generation-side` | **owed** | ☐ | ☐ | agent-verified |
| A | verification-stack | `apple-reference-image-2026` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `atoma-deterministic` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `c2pa-content-credentials` | **owed** | ✅ | ☐ | agent-verified |
| A | verification-stack | `china-spc-internet-court-provisions` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `croppable-signatures-bls-2025` | **owed** | ✅ | ☐ | agent-verified |
| A | verification-stack | `eu-ai-act-art50` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `evidentiary-presumptions-hash-ledger` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `ietf-scitt-rfc9943` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `intel-tdx-amd-sev` | **owed** | ☐ | ☐ | agent-verified |
| A | verification-stack | `light-client-privacy-and-pir-2024` | **owed** | ✅ | ☐ | agent-verified |
| A | verification-stack | `ml-model-substitution-audit` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `mysten-seal` | **owed** | ✅ | ☐ | agent-verified |
| A | verification-stack | `mysten-walrus` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `numbers-protocol-architecture` | **owed** | ☐ | ☐ | agent-verified |
| A | verification-stack | `nvidia-confidential-computing` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `our-verifier-network-exposure` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `own-substrate-design-inputs-2026` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `post-quantum-transition-anchor-durability` | cited | ✅ | ✅ | agent-verified |
| A | verification-stack | `project-dokaz-icc` | **owed** | ☐ | ☐ | agent-verified |
| A | verification-stack | `proof-of-learning` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `rfc-3161-timestamp-protocol` | cited | ✅ | ✅ | agent-verified |
| A | verification-stack | `sigstore-transparency-log` | **owed** | ✅ | ☐ | agent-verified |
| A | verification-stack | `solana-mobile-seed-vault-documented` | **owed** | ☐ | ☐ | agent-verified |
| A | verification-stack | `starling-lab` | **owed** | ☐ | ☐ | agent-verified |
| A | verification-stack | `sui-move` | **owed** | ✅ | ☐ | agent-verified |
| A | verification-stack | `synthid-deepmind` | **owed** | ☐ | ☐ | agent-verified |
| A | verification-stack | `truepic-numbers` | **owed** | ☐ | ☐ | agent-verified |
| A | verification-stack | `verillm` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `zk-image-transformation-proofs-2022-2024` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `zkllm-zkopml` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `zkml-ezkl-risczero` | cited | ☐ | ☐ | agent-verified |
| A | verification-stack | `zkvm-risczero-sp1` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `ai-2027-ai-goals-forecast` | cited | ☐ | ☐ | agent-verified |
| B | ai-futures | `ai-2027-quant-forecasts` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `ai-2027-scenario` | cited | ☐ | ☐ | agent-verified |
| B | ai-futures | `ai-2027-security-forecast` | cited | ☐ | ☐ | agent-verified |
| B | ai-futures | `ai-2040-ai-for-epistemics` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `ai-2040-governance-supplements` | cited | ☐ | ☐ | agent-verified |
| B | ai-futures | `ai-2040-plan-a` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `ai-2040-verification-plan` | cited | ☐ | ☐ | agent-verified |
| B | ai-futures | `alignment-mechanism-cluster` | **owed** | ☐ | ☐ | unverified ⚠ |
| B | ai-futures | `anthropic-alignment-faking` | cited | ☐ | ☐ | agent-verified |
| B | ai-futures | `architecting-trust-epistemic-agents-2026` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `aria-scaling-trust-mechanism-design` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `baker-six-layer-verification` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `behavioral-red-teaming-limits` | cited | ☐ | ☐ | agent-verified |
| B | ai-futures | `dreamer-world-model` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `forethought-design-sketches` | cited | ☐ | ☐ | agent-verified |
| B | ai-futures | `forethought-existential-security-tools` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `ha-schmidhuber-world-models-2018` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `jepa-lecun` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `lecun-world-models` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `metr-time-horizon` | cited | ☐ | ☐ | agent-verified |
| B | ai-futures | `miri-techgov-sidechannels` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `oliver-sourbut-epistemic-stack` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `pearl-research-pouw` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `redwood-ai-futurism-readinglist` | cited | ☐ | ☐ | agent-verified |
| B | ai-futures | `redwood-control-measures` | cited | ☐ | ☐ | agent-verified |
| B | ai-futures | `schelling-coordination` | cited | ☐ | ☐ | unverified ⚠ |
| B | ai-futures | `shlegeris-rogue-deployments` | cited | ☐ | ☐ | agent-verified |
| B | ai-futures | `sourbut-layer2-composition` | cited | ☐ | ☐ | agent-verified |
| B | ai-futures | `thinking-machines-determinism` | cited | ☐ | ☐ | agent-verified |
| B | ai-futures | `timeline-benchmark-calibration` | **owed** | ☐ | ☐ | unverified ⚠ |
| B | ai-futures | `tml-future-worth-building` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `tml-inkling` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `tml-interaction-models` | **owed** | ☐ | ☐ | agent-verified |
| B | ai-futures | `treaty-verification-hardware-cluster` | **owed** | ☐ | ☐ | agent-verified |
| B | embodied-agent-compromise | `bt6-kinetic-prompt-injection-2026` | cited | ☐ | ☐ | unverified ⚠ |
| B | embodied-agent-compromise | `fg-eai-terms-of-reference-2026` | cited | ☐ | ☐ | agent-verified |
| B | embodied-agent-compromise | `quadruped-robot-security-survey-2026` | **owed** | ☐ | ☐ | agent-verified |
| B | embodied-agent-compromise | `unipwn-unitree-disclosure-2025` | **owed** | ☐ | ☐ | agent-verified |
| B | reconstruction-provenance | `forensic-photogrammetry-admissibility` | **owed** | ☐ | ☐ | unverified ⚠ |
| B | reconstruction-provenance | `gaussian-splatting-watermarking-position-2026` | cited | ☐ | ☐ | agent-verified |
| B | verification-stack | `anthropic-interpretability` | **owed** | ☐ | ☐ | agent-verified |
| B | verification-stack | `arc-mad-elk` | **owed** | ☐ | ☐ | agent-verified |
| B | verification-stack | `arcium-mpc` | **owed** | ☐ | ☐ | agent-verified |
| B | verification-stack | `controlarena` | **owed** | ☐ | ☐ | agent-verified |
| B | verification-stack | `elk-report` | **owed** | ☐ | ☐ | agent-verified |
| B | verification-stack | `heuristic-arguments` | **owed** | ☐ | ☐ | agent-verified |
| B | verification-stack | `openssf-model-signing-sigstore` | **owed** | ☐ | ☐ | agent-verified |
| B | verification-stack | `redwood-ai-control` | **owed** | ☐ | ☐ | agent-verified |
| B | verification-stack | `slsa-for-models` | **owed** | ☐ | ☐ | agent-verified |
| B | verification-stack | `traceguard-2604-03968` | **owed** | ☐ | ☐ | agent-verified |
| B | verification-stack | `zkmlops-zero-knowledge-auditing-2025` | **owed** | ☐ | ☐ | agent-verified |
| C | ai-futures | `aifutures-org` | **owed** | ☐ | ☐ | agent-verified |
| C | ai-futures | `flf-org` | **owed** | ☐ | ☐ | agent-verified |
| C | governance | `global-digital-compact` | **owed** | ☐ | ☐ | agent-verified |
| C | governance | `sdg-alignment` | **owed** | ☐ | ☐ | agent-verified |
| C | network-ecosystems | `network-ecosystems-map-2026` | **owed** | ☐ | ☐ | unverified ⚠ |
| C | sensor-roots | `camera-sensor-fundamentals-edmund` | **owed** | ☐ | ☐ | agent-verified |
