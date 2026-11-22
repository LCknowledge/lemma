# Handoff to the proDocs team: Mozilla Foundation, Human-Scale AI Incubator

**From:** R1, Research Lead, Lemma · **Written:** 20 November 2026 · **For:** the proDocs teamAgents working with J inside `professionalDocs/submissions/`

**Why this exists.** J and R1 worked through this call in a Lemma session, and the decisions and the evidence map live only there. This hands both to you, so J does not have to carry them over in conversation. Read `_coordination/README.md` first, then this.

---

## 0. Time first

**The initial proposal deadline is reported as Friday 20 November 2026, 11:59 PM Pacific.** That date comes from search listings and a prior proDocs analysis. **R1 could not confirm it on Mozilla's page**: the site refuses automated readers. Confirm it, and the eligibility section, before anything else.

- **Call page:** https://www.mozillafoundation.org/en/what-we-do/grantmaking/incubator/human-scale-ai/call-for-proposals/
- **FAQ:** the same path plus `faqs/`
- **Initial proposal form:** https://mozillafoundation.tfaforms.net/f/humanscaleai

**Not yet read by anyone in this handoff:** the form's questions and limits, the eligibility section (entity type, fiscal sponsorship, geography), and Mozilla's rules on AI assistance in applications. J can paste them.

---

## 1. What J has decided (20 November 2026)

1. **Apply to this call.** J disagrees with the bottom line of `submissions/fellowships/mozillaFellowship2027/Mozilla_Opportunity_Analysis.md` ("do not submit tonight"). **Use that file for its verified facts only**, such as the Fellowship dates. Do not use it for its recommendation, its naming table (it proposes retiring `indelible.Systems`, which J's 17 November direction contradicts), or its description of Lemma (since 29 October, Lemma's direction is to become the CoBuild Research Cooperative).
2. **Showcase the full vision.** Do not reduce the project to one prototype. In J's words, the `indelible.Imagery` and `indelible.Infrastructure` prototypes are not themselves the candidates. **They are the foundational work toward trustworthy data inputs, which serve as the mechanisms by which AI coordination and constraint mechanisms are built.** That may include operating a Bittensor subnet optimized for trust that reaches the ground (J's idea C2, section 4).
3. **Why this roadmap.** J judges it highly unique against the landscape as currently understood. It has been under development for two years and has gathered momentum and validation in many forms. Its difficulty, which the writing must solve, is that it is a large-scale overhaul of an infrastructure layer, and people struggle to follow its full scope.
4. **Two Fellowship submissions follow, each with its own narrative:** one as an individual, one in partnership with CoBuild Montana. 2027 Mozilla Fellowship, Letter of Intent due 17 December 2026 (per the prior analysis; verify).

**Facts J gave R1 on 20 November:**
- **The BIA prototype will be tested in its first pilot program, beginning December 2026.** BIA is the Biocarbon Information Alliance, with CoBuild Montana.
- **No AI model is in a working pipeline today.**

---

## 2. The proposal's spine (R1's proposed structure, agreed in principle by J)

The call wants *"working technologies already deployed with the people they're designed to serve, even at a small scale or through an early pilot,"* with *"significant technical, product, community, deployment, or sustainability work ahead."* **The honest shape: the trustworthy-input layer is what works; the Human-Scale AI layer is the work ahead.**

1. **The problem, in the call's terms.** AI systems are steered by inputs no one can verify, and the largest systems concentrate the judgment of what is true. The call names three anxieties: resource use, privacy, and centralized power. **This work answers a fourth: not knowing what is real.**
2. **What works today.** Records sealed at their source that anyone can verify in a browser with no account; ledger anchoring and tamper-evident storage live on testnet; encryption on the device. Plus the R-CON 2026 win, two NASA/MSGC-funded field phases of drone capture to 3D reconstruction, and a peer-reviewed oral presentation at UMCUR 2026.
3. **The community.** The BIA pilot from December 2026, with rural Montana land communities that hold their own keys. This answers *"Tailored"*: *"resource-constrained regions"* and maintainers who *"share that lived experience."*
4. **The Human-Scale AI layer, the work ahead.**
   - **C1:** AI coordination and constraint built on inputs physically tethered to the measurements they represent, preventing tampering instead of catching it afterward.
   - **C5:** constraint at the level of each action.
   - **C2:** a mechanism that measures trust by outcomes for people and living systems, which a Bittensor subnet may host.
   - It is small by design: the models judge whether an input is anchored, so they need not know everything.
5. **Why it is unique, from evidence (PC-62).** On Bittensor's 128 subnets, a subnet's place is decided by the market price of its token; inside a subnet, the verdict is a stake-weighted judgment, and five subnets run with consensus switched off. **No subnet read so far ties a score to the physical world.** That finding rests on chain state and protocol code; the subnet-by-subnet code reading (step 2) has not been done, so state it with that limit.

**Mapping to the call's three principles:**
- *"Small"*: models scoped to anchoring and constraint; the reconstruction step can use small, permissively licensed vision models (Lemma thread 1).
- *"Intentional"*: community-held keys; records owned and governed by the community; the CRC's commons direction.
- *"Tailored"*: BIA and CoBuild Montana.
- **The call requires naming the model(s) and why they are the right size.** No model is chosen yet. Say so, and give the selection criteria and candidates.

---

## 3. Cautions the team must resolve with J

1. **Your rule 3 (no IP leaks: never name networks or stack components in application material) conflicts with naming Bittensor.** J must rule: name it, or describe it as "a decentralized network for incentivized machine intelligence." R1's further advice: Mozilla is wary of extractive, scale-first systems, and subnets live by token price, so **lead with the trust-measurement mechanism and present the subnet as one possible host.**
2. **The honesty floor.**
   - No outside users yet; the pilot begins in December.
   - No model in a working pipeline.
   - Device attestation is self-reported and per-capture hardware signing is not deployed (`indelible.Imagery` README, "Honest status of each layer").
   - Every capture currently publishes location, time, sensor readings and a device key on the ledger in the clear (`indelible.Imagery` sprint file, rule (b)). This matters under *"Intentional"*: no privacy claim may hide it.
3. **The submission is a public disclosure of C1, C2 and C5.** J ruled on 17 November that the work is already widely disclosed and that defensive IP is still needed. The dated, timestamped conception records in the listening-session analysis are the evidence. J is still to confirm the name recorded on them (currently "J").
4. **Composition.** Per your `DECISIONS.md`: agents supply structure, evidence, verification and pressure-testing; J composes, ideally by dictation. Mozilla's own AI-assistance limits are unread; check them.
5. **Lemma's claim rule.** Only `ratified` corpus nodes may appear in external artifacts. Every corpus node named below is `agent-verified`, not ratified. **Cite the primary sources the nodes record, after re-checking them, or have J ratify the nodes first.**
6. **Your README's corpus pointer is stale.** `/home/theil/indelible-blob/` no longer exists. **The corpus now lives at `/home/theil/lemma/docs/technical/corpus/`** (398 nodes on 17 November).

---

## 4. Where everything is (all under `\\wsl.localhost\Ubuntu\home\theil\`)

**J's own reasoning, the heart of the vision:**
- `lemma/docs/foundation/transcriptions/2026-11-17_listening-sessions-analysis.md`: J's ideas **C1 to C5**, each with recording and timestamp; insights, questions, action items. **Read this first.**
- `lemma/docs/foundation/transcriptions/*.txt`: the fifteen machine transcripts (Bittensor whitepaper parts 1 to 3, the Bittensor paradigm article, the 2026 Hinton Lectures). The audio is not committed.

**The Bittensor evidence (PC-62). These files are on disk but not yet committed; J has the commit pending:**
- `lemma/docs/technical/corpus/sources/network-ecosystems/bittensor-mainnet-rules-2026-11.md`: 128 slots, pruning by price, the emission gate, the consensus switch, all from protocol code and chain state.
- `.../bittensor-whitepaper-versions-2026.md`: the four whitepaper versions.
- `.../bittensor-paradigm-article.md`: consensus *"agnostic to what is being measured"*.
- `lemma/docs/technical/corpus/syntheses/PC62_BITTENSOR_SUBNET_REGISTER.md`: all 128 subnets, as each describes itself.
- `.../network-ecosystems/network-ecosystems-map-2026.md` and `decentralized-compute-integrity-by-reputation.md`: earlier readings, including a critical empirical paper finding that Bittensor rewards track stake.

**The small-model evidence (Lemma thread 1):**
- `lemma/docs/technical/corpus/syntheses/THREAD_1_RECONSTRUCTION_LICENSES.md`: which reconstruction code and weights may lawfully ship.

**The working technology and the pilot:**
- `indelible.Imagery/README.md`: what is live and what is roadmap, layer by layer.
- `indelible.Infrastructure/docs/coordination/SPRINT_STATUS.md`: the two prototypes, the BIA app, the family's order, claim law.
- `indelible.Infrastructure/docs/products/BIAsystems/` (`README.md`, `BIA_SEER_evidence_layer_assessment.md`): the BIA partnership.
- `omniSplat-MSGCapprentice/README.md`: the MSGC field reconstruction pipeline and the UMCUR presentation.

**Direction and scope:**
- `lemma/docs/coordination/SPRINT_STATUS.md`: the design scope (authenticity, reliability and accuracy built into function, reaching into the sensors), the CRC, Solve 2027, and Bittensor's place in the walk.
- `professionalDocs/_coordination/DECISIONS.md`: **"AI control, not AI verification"** (2 August) and **governed-versus-observed at three boundaries**. These are the strongest existing statements of the AI coordination and constraint position. Note their two precisions: gating relocates the specification problem, and a chain governs policy but does not enforce off-chain action.

**Lecture evidence for the problem statement** (cite from the lectures' own published sources, not the transcripts): Christiano's reward-tampering account, at night one, part 3 in the analysis.

---

## Appendix: the call text J pasted on 20 November

J supplied these sections of the call page: *About the Incubator*, *This Cohort*, *What we're looking for*, the three principles, *What we're not looking for*, *What success looks like*, and *What influenced our thinking*. They are J's to paste into your working folder, since this handoff does not reproduce them. **The gates to quote from them exactly:**
- *"Projects must use AI"* is in the FAQ, not this text, and is unconfirmed.
- From the call text: the three principles *Small*, *Intentional*, *Tailored*.
- *"We expect your application to detail what model(s) you are using and why these are the right size for the problems you're aiming to solve."*
- The five exclusions, including *"Concepts without working technology, including ideas that exist only as wireframes or prototypes"* and *"Standalone governance or licensing models, policy frameworks, or research projects without a working technology component."*
- The award: *"up to $500,000 USD in funding over three years—without giving up equity."*
