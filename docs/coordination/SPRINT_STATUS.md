# SPRINT STATUS, Lemma Cooperative

> **The single source of truth for this repository's current state.** Every agent reads this at Step 3 of the sync system. If it contradicts your memory of the project, this file wins.
>
> **This file is always current, like `technical/canon/`: it says what is happening, what is blocked and what is next, and it is revised in place.** The week documents are the append-only record of what happened. **History does not accumulate here.** A closed item leaves this file and is recorded in the week document of the day it closed.

**Last updated:** 23 November 2026 by **S0 CoordinationHub**; R1's edits of 23 and 24 November (session 17) await S0's review: the roll of `WEEK_OF_NOVEMBER_16.md`, one day late, between R1's sessions; R1's edits since the 17 November stamp (sessions 13 to 15: the queue, the Research register, the blocked-sources table, the surfaced list) reviewed and adopted. ✅ **STAMPED CURRENT.**

**Active week:** [`WEEK_OF_NOVEMBER_23.md`](WEEK_OF_NOVEMBER_23.md).

---

## ▶ Read this first

**What this repository is, and what it is not.** The "is not" column is the load-bearing half: every recurring error in this family has been a conflation rather than a gap.

| Thing | What it is | What it is not |
|---|---|---|
| **Lemma Cooperative** (this repository) | **To become the CoBuild Research Cooperative (CRC)** (Steward, 29 October): guiding principles, the community & capital pool, the patent commons, the research corpus. Forming, not formed; individuals and organizations as members | **Not a venture of `indelible.`**, not the root organization, **not CoBuild Montana**, and **does not hold the `veracity` mark** |
| **CoBuild Montana** | A Missoula nonprofit; the MIT Solve applicant, jointly with `indelible.` | **Not the CRC.** Independent of it, and mutually supportive |
| **`veracity` Cooperative** | Its own cooperative: the standards council and the certification mark. **On hold** (Steward, 29 October) | **Not held by Lemma. There is no arrow between them** |
| **The `indelible.` ventures** | Separate legal entities that license from the commons on identical terms | **Nothing written here speaks for a venture, and no venture speaks for Lemma** |

---

## Claim law

**Claim law lives in [`../foundation/CLAIM_LAW.md`](../foundation/CLAIM_LAW.md)**, moved there on 1 October 2026. Read it in full at step 1 of every sync. **Proposed rules awaiting the Steward are listed here until ruled**, then move there.

*None proposed.*

---

## Priorities

1.  ▶ **The trustworthy-record walk** (Steward, 17 November; reshaped 21 November). **This block is the planning queue. Every research request lands here before work starts.**
    *   ⭐ **The one purpose.** **Trust that reaches the ground:** records, and the decisions and value built on them, that can be shown to be authentic, reliable and accurate, and whose worth is measured by what changes for people and living systems, not by digital scores. Every strand below is one link of that chain:
        *   **capture** (sensors to sealed records; threads 1 to 6);
        *   **consent and contribution** (who owns the data, under what terms; CoBuild request, PC-64);
        *   **judgment** (how networks and models reach verdicts and act; Bittensor, PC-62; AI governance, PC-63; CoBuild's small, consent-bounded assistant, PC-64 area K);
        *   **value and return** (outcomes on the ground, shared back by contribution; PC-64, and the CRC's own design).
        *   **Design scope, binding:** authenticity, reliability and accuracy built into function, reaching into the sensors themselves. Never "authenticity only" or "we don't do sensors". Design scope is not a claim.
    *   **The queue, in order** (proposed by R1, 21 November; ⚠ **the Steward confirms**):

        | # | Strand | Serves which link | State |
        |---|---|---|---|
        | a | Thread 1: which reconstruction code and weights may lawfully ship (PC-61) | capture | ✅ Done 17 November |
        | b | Bittensor in full (PC-62) | judgment | ✅ **Steps 1 to 5 done, 17 and 21 November**: ten nodes; the register of all 128 subnets; `corpus/syntheses/PC62_BITTENSOR_TRUST_TEST.md` (the belief holds); `corpus/syntheses/PC62_BITTENSOR_WHITEPAPER_COMPANION.md`. **Closed 24 November** with Root Reborn, Etao and governance read (`bittensor-root-reborn-etao-governance-2026`: a sudo key and a 2-of-3 triumvirate can change the network). **Owed only if a Bittensor build is chosen:** the triumvirate's members; bonds, liquid alpha and commit-reveal in code |
        | c | **CoBuild's request (PC-64): consent, contribution and shared value, with its CRM addendum.** Areas A to K, nine deliverables; filed in `docs/technical/ledger/2026-11-21_cobuild-research-request_consent-contribution-value.md`. Merged with the CRC case-study walk (priority 2), which shares its sources | consent, value, return; **K is judgment** | ✅ **All nine deliverables written, 22 and 23 November**, in one document: **`corpus/syntheses/PC64_RESPONSE_TO_COBUILD.md`** (cover note, response in brief, each deliverable as its own part, generated references; deliverables are revised there only). 67 nodes in `consent-and-contribution`, including Montana, county and reservation baselines. **Owed to CoBuild:** ratification of the nodes it would cite (none is ratified); the questions for counsel at the end of deliverables 1, 4 and 5. **Gaps left, walked only if CoBuild asks:** county 30% housing burden (Census API key, the Steward's call); Montana DPHHS BRFSS; Apertus's card (gated); Targon's attestation flow; time-bank software; community land trusts; a neutral survey of what small nonprofits use; independent tool-calling scores for the November 2026 models |
        | d | Foundations: archival science and diplomatics; measurement and uncertainty; the law of evidence; **AI-governance primaries (PC-63)** | all links | ✅ **Walked and synthesized, 23 November**; begun 23 November in the new cluster `trustworthy-record-foundations`. **Archival science is already held** (`blockchain-recordkeeping`, six of seven ratified) and evidence law partly, so the walk starts where the corpus is empty: **measurement and uncertainty: two nodes** (the VIM and the GUM; **C2PA 2.4 and W3C SSN carry no per-result uncertainty or calibration**, a gap no standard read fills). **The law of evidence: one node** (FRE 901 and Montana Rules 901 and 902; **Montana has no counterpart to FRE 902(13) and (14)**; its 902(10) is the opening a state statute could use). **Diplomatics: all six parts of Duranti's series, six nodes** (Part I, 1989: three independent authenticities; authentic is not genuine. Part II, 1989: bureaucracies trusted writers and complete forms instead of checking records against the world; a sensor reading is probative. Part III, 1990: a signer or countersigner answers for formation, not content; software is an instrument, not an author. Part IV, 1990: six phases of every procedure; records show what was done, manuals only what should have been. Part V, 1991: the elements of form and the method of criticism; some records are validated by their process of creation. Part VI, 1991: transmission technology proves conformity, not genuineness). **PC-63: four nodes** (OSFI E-23; Hadfield and Clark's regulatory markets; **OpenAI's Model Spec in all eight versions and Claude's constitution in both, 23 November**: neither requires a stated uncertainty on each output; ARC's work was already held). **PC-63's named items walked, 23 November:** also **the reward-tampering findings** (OpenAI's report and METR's investigation: agents tampered with their own transcripts to fool the scorer; erasure failed because the record the scorer used was held beyond their reach; spoofing at capture got through) and **the pacing letter** (*Pacing the Frontier*; tools to pace AI need checkable records of compute and capability). **The lectures' other named primaries walked, 23 November:** Canada's proposed Technology Stability Board (explore only, unfunded) and the experiment Hinton described (closest primary: training on answers a model believes false induces broad misalignment; identification not certain). **Also walked, 23 November:** **digital diplomatics** (Duranti 2009: trustworthy = accurate, reliable, authentic; for computer-generated records the question is whether the machine worked properly, judged by known error rate); **Casey (2002)**: a certainty scale on which sealing moves a record from C2 to C4, and tamper-proof (C6) does not exist; **F3 and F4 walked** (below, Research register item 1). **The walk of strand (d) is done, and its synthesis is written (23 November, session 17): `corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`**, on the cluster's 19 nodes and four held ones. Its findings: the three properties are independent; a seal answers for formation, not content; machine records are judged by whether the machine worked, by known error rate; **no record form or capture standard read carries a result's uncertainty or calibration**; sealing reaches Casey's C4, never C6; the record out of the agents' reach held and spoofing at capture got through; model documents state intent, and every governance source read depends on records of known accuracy without saying how they are made. Then: ISO 19156, SensorML, EMVA 1288 and EPA's low-cost sensor targets when threads 2 to 6 need them |
        | e | Threads 2, 3, 5, 4 and 6 of Proposal I, with sensors throughout and post-quantum durability (Proposal G) | capture | ✅ **Walked and synthesized, 23 and 24 November: `corpus/syntheses/TRUSTWORTHY_SPATIAL_RECONSTRUCTION.md`** (27 nodes; non-public under Blocker 9). Detail by batch: **Thread 2, batch 1: three nodes** in `reconstruction-provenance`: exact GPU training replication across hardware by logged rounding (Srivastava, Arora and Boneh 2024); Proof-of-Training-Data, a seed derived from the hashed dataset plus memorization tests, blind to small additions (Choi, Shavit and Duvenaud 2023); **the code: COLMAP's global pipeline is deterministic with a fixed seed (default seeds from the clock), while 3DGS and gsplat accumulate gradients with floating-point atomic adds**, so splat training as shipped is not reproducible by seed alone (not run). Held view bounded: a reconstruction is not checkable byte for byte *as usually run*, not by nature. **Batch 2: two nodes**: GaussTrace (2026) infers which splat model was edited from which, by statistics and an LLM, about 89% of edges on its authors' 44 models (a reach, built because no edit records are kept); Taming 3DGS (2024) restructures the splat backward pass for speed, and its "deterministic" means a fixed Gaussian count; VkSplat (Eurographics 2026) reduces atomic contention only. **No published splat trainer read claims bit-identical training.** **Thread 2's non-GPU follow-ups done:** Taming 3DGS's code still combines per-splat gradients with atomic adds; COLMAP's CUDA SiftGPU gives slightly different results from its OpenGL version, by its own header; attested training rests on held nodes. **Thread 2 awaits only a GPU run test (the Steward's call) and its synthesis.** **Thread 3 (observed or filled?), batch 1: two nodes**: DPGS-SLAM (2026) labels each Gaussian OBSERVED or GENERATED and keeps generated ones out of tracking, **but "observed" Gaussians take color from real pixels and depth from a learned predictor**, and the label is unsealed; PRIMU (2025) records per-Gaussian training-view coverage and projected error after training, and warns that splats can look right with wrong geometry. **Thread 3, batch 2: four nodes**: HAD (2026) and ConFixGS (2026) detect diffusion-invented content, HAD by a learned judge, **ConFixGS by reprojecting each generated pixel onto the captured images (recomputable)**; GTLR-GS (2026) uses LiDAR as a weighted constraint and states LiDAR's own error; Stochastic Gaussian Splatting (2024) scores uncertainty by ranking (AUSE), never by calibration. **Finding: every method read uses a reliability signal during training and keeps none of it in the finished model; no splat uncertainty read is calibrated**. **Thread 5 (toward the whole trustworthy record), batch 1: one node**, the ASPRS Positional Accuracy Standards, Edition 2, Version 2 (2024; read from CNIG's copy, ASPRS's link returned 403): accuracy as RMSE against at least 30 independent checkpoints twice as accurate as the product and held out of processing; **"tested to meet" (independent checkpoints) against "produced to meet" (documented process)**, the foundations' accuracy-by-test and reliability-by-process, in the profession's own wording; blunders never discarded without a record; low-confidence polygons in the metadata; no total propagated uncertainty. **Thread 5, batch 2: three nodes**: LAS 1.5 (August 2025) has a per-point Synthetic flag (not directly observed) and **no standard per-point uncertainty, proposed since 2017 (issue 37, open)**; the ratified glTF splat format, KHR_gaussian_splatting (Khronos, 2026), carries geometry and color only, extensible by design; **OpenDroneMap's report already computes residuals, RMSE, CE90 and LE90 at checkpoints separately from control, unbound to the model it describes**. **Thread 5, batch 3, walked: two nodes**: Sanz-Ablanedo et al. (2018): accuracy at control points overstates real accuracy by 3 to 8 times; EXT_structural_metadata (draft) can carry per-splat metadata, with no shared meaning defined; ODM's code confirmed to exclude checkpoints from alignment and bundle adjustment. **Thread 4 (checkable rendered views), walked: four nodes**: IPTC's digital source types (which C2PA 2.4 requires) have **no term for a view rendered from a reconstruction of real captures**; C2PA 2.4's depthmap assertion requires depth captured optically, never inferred by a model, and allows a per-pixel confidence image (**the foundations synthesis's C2PA row revised accordingly**); the reference splat renderer's forward pass has no atomic operations, so a view recorded with model hash, pose, renderer and GPU could be re-rendered and compared (untested); Abstract Rendering (2025) gives sound per-pixel bounds over a range of poses. No cryptographic proof of a splat render found. **Thread 6 (a signer on a drone), walked: two nodes** (DJI's security white paper, Skydio and Remote ID already held): MAVLink 2 signing authenticates the autopilot-to-ground link with a shared key and strips signatures from logs; on PX4 1.18 it is off until a key is put on the SD card; DJI's Payload SDK lets third-party payloads carry their own sensors (the only DJI path to sealing at the sensor) or download and delete DJI camera files after capture. **Sensors throughout, walked: three nodes**: EMVA 1288 (camera characterization; the datasheet must say whether data are typical, individual or guaranteed; self-certified); **ISO 19156:2023 has optional per-observation resultQuality and calibration parameters** (the foundations synthesis's uncertainty finding narrowed accordingly); EPA's PM2.5 sensor targets (collocation with reference monitors; not certification). **Proposal G: one node**, Sui's quantum-ready plan (ML-DSA-65 accounts, SLH-DSA vaults, address-preserving migration), **silent on the validator signatures behind the chain's history**; Mysten's ePrint 2025/1368 blocked (403). Strand (e) is to be written as one synthesis if it holds together (Steward, 23 November) |

    *   **Where the pieces go when done:**
        *   source nodes → `corpus/sources/<cluster>/`;
        *   each strand's answer → one synthesis in `corpus/syntheses/`;
        *   progress → this file (the queue above and the Research register below) and the week log.
        *   Deliverables go to whoever asked: `indelible.Infrastructure` (thread 1), the Steward (PC-62, PC-63), CoBuild (PC-64). **Only ratified nodes may be cited outside Lemma.**
    *   **Rules that hold across the queue:**
        *   **The walk comes first** (Steward, 17 November): no threat modeling, hardening or prototyping before it; this reaches the ventures through the Steward, since Lemma does not edit sibling repositories.
        *   NeRF and superseded methods are not walked.
        *   **Ideas are conceived with the Steward, off the corpus,** recorded under a named person; a license reading is not freedom to operate.
        *   Commit and push once per work session; wind down by about 75% of context, asking the Steward for the meter (Steward, 21 November: chats are exported whole as part of the archive, so none may compact).
    *   ⚠ **Open for the Steward:**
        *   the queue order above;
        *   whether to apply for Meta's gated VGGT-1B-Commercial checkpoint;
        *   the name on the conception records;
        *   the questions for counsel in `corpus/syntheses/THREAD_1_RECONSTRUCTION_LICENSES.md`.
2.  **Lemma becomes the CoBuild Research Cooperative (CRC)** (Steward, 29 October; full direction in the archived week of 26 October). At least four founding individuals; three to five organizations hoped for, such as University of Montana labs and `indelible.`; all 16 MUS campuses to be approached; no university partnership is official yet. `indelible.`'s patentable work is to go to the CRC's patent commons on identical terms. **The foundation redesign starts from a case-study walk** (leads in the archived week of 26 October). **Its order against priority 1 is the Steward's to set; one research seat cannot run both at once.** ⚠ **Legal questions for counsel before any IP transfer or offering:** prior public disclosure (R-CON was public), nonprofit private benefit, securities rules for membership offerings, including fractional ownership of revenue as drafted for Solve.
3.  **MIT Solve 2027 Global Climate Challenge: submitted, awaiting the response.** CoBuild Montana and `indelible.`, jointly, in the climate resilience track (Steward, recorded 17 November; the date and the as-submitted text are not held here). ⚠ **Seven nodes the drafts cited are unratified** (R1's task file; **SRC-010** against one): **ratify them before the Solution Profile can go public** at the semifinal stage.
4.  **Part 2 of the technical narrative awaits the Steward's review**; G9 to G14 and the R-CON walk's nodes are unratified, and none may appear in an external artifact until ratified. **Standing rulings (Steward, 3 and 4 October):** spoofing material as findings, limits and implications; unreachable sources dropped; the Wayback rule and the live-URL refinement (corpus README); inside-source misinformation in the SRC series; **narratives carry findings and sources only**.
5.  **Lemma's own agent organization: S0 and R1.** Further seats are the Steward's to decide. **The research queue and register** live in this file (priority 1 and the Research register); the corpus tracker was retired 21 November 2026.

---

## Research register

**Every piece of held research work, by ID, in one place.** Full detail for each ID is in the retired tracker, `docs/archive/TRACKER_competitive-landscape_retired-2026-11-21.md`. ⭐ **Every item is walked, in full and with the Steward, until none is left** (Steward, 21 November): this is the last research push before prototype development across the stakeholder groups. **An item closes as ● done (filed in the corpus) or ✖ dismissed (with the reason); its row is then deleted from the retired tracker and from this register, and the week log records it. When the tracker is empty, it is deleted.** ⛔ blocked and ◐ partial are states along the way, never endings. IDs are permanent. Method: `docs/technical/method/INTERNAL_research-protocol.md`, last section.

**1. Active: the queue under priority 1.** PC-64 (deliverables written 23 November; ratification and counsel's questions owed), PC-63 (walked and folded into strand (d)'s synthesis, 23 November; its open leads are listed there). (PC-61 and PC-62 closed 17 and 21 November; their rows are deleted from the retired tracker.) **Proposals folded into it:**
*   **F**: its Bittensor part closed with PC-62; **F3** (Akash, ICP, Render) and **F4** (The Graph, the Data Foundation) walked 23 November (`f3-compute-substrates-icp-akash-render-2026`, `f4-the-graph-and-data-foundation-2026`); **F6** (Near) remains.
*   **I** (trustworthy spatial reconstruction) → (a) and (e).
*   **CoBuild's request** (filed 21 November as Proposal J; now called PC-64 only, since its areas run A to K and include an area J) → (c).
*   **C** (the first-principles turn on reconstruction provenance), **G** (post-quantum durability of the anchor) and **H** (verifiable computation; zero-knowledge edit proofs) → (e).

**2. Partial, from the R-CON walk** (◐; reopened when a queue strand needs them):
*   `remote-sensing-integrity`: PC-43 (LiDAR spoofing), PC-44 (camera and photogrammetric attacks), PC-45 (GNSS spoofing), PC-46 (adversarial patches), PC-47 (fabricated satellite imagery).
*   PC-48 (environmental MRV); PC-49 (vendor claims); PC-50 (BT6); PC-51 (forensic photogrammetry).
*   `wildfire-resilience`: PC-54 to PC-56, PC-58.
*   `mineral-resources`: PC-57, PC-59, PC-60.
*   PC-52 and PC-53 are done.

**3. Partial, owed by a seat:** PC-39 (covert adversary for an insurance claimant); PTM-11 (PUF robustness and stageability); FP-11 (sensor fabrication).

**4. Blocked** (⛔), by what unblocks them:
*   **journal access:** PTM-2, PTM-3, PTM-10, PTM-12, FP-1.
*   **a device or field test:** PC-7 (Sony depth check), PC-8 (recovered C2PA credentials), Items 2, 32, 77, PTM-13.
*   **business or vendor access:** Items 7, 53 (Verisk), 66 (Attestiv), 69 (Gartner), 87 and 91 (Krawetz).
*   **documentation:** Items 28 and 29 (Solana TEEPIN, Guardian Network), Item 40 (evidence law in Japan, South Korea and India), the standards sources (JPEG Trust, AMAS, SWGDE), the Systems sources (Black Hat 2026, BT6, Gemini Robotics-ER).
*   **tooling:** PC-30 (unread SensoPUF tables).
*   **PC-14:** kill recommended since 13 September; the Steward decides.

**5. Ideas held from the 23 September review:**
*   PUF multidimensionality (Gao et al.).
*   Reading lists for the Phase 1 PRNU and C2PA-optionality conclusions.
*   What a public blog is for.
*   Lexicon candidates.
*   Merkle batching; Midnight as a privacy ledger; process provenance for creative work; Pappu.

**6. Open questions:**
*   China's authenticity framework.
*   A sector-specific standards profile for insurance.
*   The method gap across PUF, embodied-AI and 3D watermarking.
*   Whether the anchor serves a real-time control loop (`indelible.Systems`).
*   Governance precedent from Interledger's foundation (**bears on PC-64**).
*   Leads not to use until traced.

**7. Owed to the narrative:** fifteen findings from the D13 incorporation audit, not yet carried by `corpus/syntheses/NARRATIVE.md` (rows 1 to 15 in the retired tracker, section 1).

**8. Citation and sourcing defects:** D2, D11, D12, D14 to D20, D23. **D14** (seventeen nodes ratified but held at `agent-verified`) and **D19** (FAB-012 re-checks) gate ratification.

**9. Blocked sources for the Steward to pick up** (Steward, 21 November: list each with its URL, so it can be supplied before it is let go). **When the Steward supplies a copy, R1 reads it and extends the named node; when the Steward lets one go, its line is deleted.**

| Source | URL | Why blocked | Node it would extend |
|---|---|---|---|
| FNIGC, OCAP® training and principles pages | https://fnigc.ca/ocap-training/ | fnigc.ca refuses automated fetches (HTTP 403); FNIGC's 2014 paper read from a copy elsewhere | `fnigc-ocap-path-to-first-nations-information-governance-2014` |
| Kantara Initiative, Consent Receipt Specification v1.1.0 (2018) | https://kantarainitiative.org/file-downloads/consent-receipt-specification-v1-1-0/ | download page returns 404 | `pandit-iso-27560-consent-records-dpv-2024` |
| ISO/IEC TS 27560:2023, consent record information structure | https://www.iso.org/standard/80392.html | paywalled; known here only through Pandit et al. | `pandit-iso-27560-consent-records-dpv-2024` |
| Seal whitepaper (v2, with MPC committees) | https://docs.sui.io/sui-stack/seal/design (links the current version) | the copy found by search returned 404 | `seal-sui-access-policy-encryption-2026` |
| Emery & Flora (2006), "Spiraling-Up: Mapping Community Transformation with Community Capitals Framework", *Community Development* 37(1), 19 to 35 | https://vtechworks.lib.vt.edu/signposting/describedby/2156e6f3-7770-4138-9d91-c16379172718 (metadata record) | no open full text found (an uploader's Scribd copy was not used). **The framework itself is now read from its originators' 2006 CD Practice issue** (23 November); this paper would add the spiraling-up case | `emery-fey-flora-community-capitals-2006` |
| Gemma 3 and Llama 3.2 model cards and licenses (gated) | https://huggingface.co/google/gemma-3-4b-it ; https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct | reading requires logging in and accepting the publisher's terms, which is the Steward's call | `small-open-weights-models-licenses-2026` |
| Nielsen and Landauer (1993), *A mathematical model of the finding of usability problems*, INTERCHI '93 | https://dl.acm.org/doi/10.1145/169059.169166 | 403 at the ACM Digital Library | `nielsen-test-with-five-users-2000` |
| Brynjolfsson, Li and Raymond (2025), *Generative AI at Work*, Quarterly Journal of Economics 140(2) | https://academic.oup.com/qje/article/140/2/889/7990658 | 403 at Oxford Academic; the NBER working paper was read instead | `brynjolfsson-li-raymond-generative-ai-at-work-2023` |
| Hager and Brudney (2004), *Volunteer Management Practices and Retention of Volunteers*, Urban Institute | https://www.urban.org/research/publication/volunteer-management-practices-and-retention-volunteers | 403 at urban.org; the UNT archive copy returned HTML, not the PDF | area F (no node yet) |
| U.S. Census Bureau API (ACS table B25070, gross rent as a percentage of income, by county and tribal area) | https://api.census.gov/data/key_signup.html | the API now requires a registered key, which means registering an email: the Steward's call | `montana-wellbeing-baselines-2026` (county 30% housing cost burden) |
| National Network of Fiscal Sponsors, *Guidelines for Comprehensive Fiscal Sponsorship* (2010) | https://core.ac.uk/download/141922967.pdf (also linked from fiscalsponsors.squarespace.com/nnfs-guidelines) | 403 at core.ac.uk | `fiscal-sponsorship-and-charitable-class-2026` |
| Arrieta Ibarra et al. (2018), *Should We Treat Data as Labor? Moving Beyond "Free"*, AEA Papers and Proceedings 108, 38 to 42 | https://www.aeaweb.org/doi/10.1257/pandp.20181003 | no open copy found; the authors' Brookings summary was read instead | `arrieta-ibarra-data-as-labor-2018` |
| USGS, Lidar Base Specification revision history (2025 rev. A: checkpoint survey accuracy included in product accuracy; checkpoint caps) | https://www.usgs.gov/ngp-standards-and-specifications/lidar-base-specification-revision-history | usgs.gov returned HTTP 403 (CloudFront) to automated fetches | `asprs-positional-accuracy-standards-ed2-v2-2024` (no node yet for the specification) |
| Mysten Labs, *Post-Quantum Readiness in EdDSA Chains* (Baldimtsi, Chalkias, Roy, Sedaghat), IACR ePrint 2025/1368 | https://eprint.iacr.org/2025/1368 (also https://fc26.ifca.ai/preproceedings/190.pdf) | eprint.iacr.org returned HTTP 403; the FC 2026 link returned an HTML page, not the paper | `sui-quantum-ready-post-quantum-accounts-2026` |
| May First, email deliverability wiki | https://support.mayfirst.org/wiki/email-deliverability | anti-bot challenge (Anubis); not bypassed | `gmail-sender-guidelines-shared-reputation-2026` |

---

## Live blockers

> **Only what is live.** Numbers are permanent identifiers and are never reissued; a gap means the item closed and is recorded in a week document. **New items continue from 10.**

**2. The organizational form is uncosted** (`indelible.Imagery` blocker 57). A commons, a mark and a mission lock each require funded, continuous administration, and **Lemma has no financial model.**

**3. Paths inside the corpus were written for its old home.** On 30 September the corpus moved under `docs/technical/`, as it sat in `indelible-blob`, so its relative links to `canon/` and `ledger/` resolve again. **Links that name other repositories' files, such as `coordination/` or a venture's canon, do not.** The §4b review of 17 November found **the same in Lemma's own canon** (S0's task file). The content pass repairs them; corpus nodes themselves stay immutable.

**4. FAB-012: a ratified node quoted text its source does not contain** (3 October). Repaired and lowered to `agent-verified`; **re-ratification is the Steward's**, and the other 24 September ratifications should be re-checked by searching each source for each quotation before any external use (tracker D19). **Whether any re-check was done for R-CON is not recorded here.**

**5. `indelible.Media` carries a stale copy of the corpus** (tracker D20), which still holds the FAB-012 error. **The corpus is held by Lemma alone; the Steward decides what happens to the copy.**

**7. FAB-014** (R1, 3 October): a second corpus quotation found to be a search summary's paraphrase rather than the source's words (`forensic-photogrammetry-admissibility`, now re-grounded). Together with FAB-012 it supports tracker D19: **check every quotation of any node an external artifact will cite against its source before use.**

**9. Disclosure has no decider** (R1, 17 November). The corpus routes disclosure of candidate mechanisms to L1 and L0, which Lemma has not opened, and public disclosure can bar a patent (most jurisdictions outside the United States apply absolute novelty). **Until the Steward names a decider, nothing from Proposal I's threads 2 to 6 goes into any public artifact.**

---

## Git state

*   **Remote: `origin` is `git@github.com:LCknowledge/lemma.git`**, Lemma's own account. **Branch:** `main`. **Last pushed: `2ecc9aa`** (22 November); `main` matches `origin/main`.
*   ⚠ **Uncommitted work in the tree (R1, 22 and 23 November, sessions 15 to 17; S0's roll of 23 November):** PC-64's response document, 18 new nodes, the new cluster `trustworthy-record-foundations`, the generated index and citations, **session 16's 15 nodes** (thirteen in `trustworthy-record-foundations`, two in `network-ecosystems`; corrected 23 November in session 17 from 18, a miscount; the generator went from 478 to 493 nodes), **session 17's two syntheses (`TRUSTWORTHY_RECORD_FOUNDATIONS.md`, revised twice; `TRUSTWORTHY_SPATIAL_RECONSTRUCTION.md`) and strand (e)'s 27 nodes**, and updates to this file, the week log, the corpus README and R1's task file; **the roll** (`WEEK_OF_NOVEMBER_16.md` closed and moved to `archive/weekly/`, `WEEK_OF_NOVEMBER_23.md` opened, S0's task file). **Last commit `2ecc9aa`.** **Held uncommitted on the Steward's direction (23 November): the work session continues in a fresh context and is committed once, when complete, on approval.**
*   **Standing rule:** agents propose diffs, the Steward reviews, commits happen on approval.
*   ⚠ **Git runs from Windows or WSL** (Steward, 1 October 2026, template 1.1). `.gitattributes` is committed and no text is stored with CRLF. **Pushing from Windows needs an `LCknowledge` key and host alias there; today only WSL has them.**

---

## Archival state and cadence

*   **October is consolidated** (17 November, sixteen days late): `archive/monthly/MONTH_OF_OCTOBER_2026.md`, and its three weeklies filed in `archive/weekly/2026-10/` with a provenance README. `archive/weekly/` holds no loose weeks. **No week documents exist for 12 to 25 October or 2 to 15 November**: no Lemma work is recorded in them, and none is written after the fact.
*   **`WEEK_OF_NOVEMBER_16.md` rolled 23 November, one day late**, and sits loose in `archive/weekly/` until November's consolidation.
*   **November closes with the week of 23 November.** The week of 30 November holds one November day and six December days, so it is December's. **The November consolidation therefore runs at the end of Sunday 29 November.**

| Due | What |
|---|---|
| **End of Sunday 29 November 2026** | Weekly roll of `WEEK_OF_NOVEMBER_23.md`; November's consolidation (`archive/monthly/MONTH_OF_NOVEMBER_2026.md`, weeklies into `archive/weekly/2026-11/` with a provenance README) and the §4b review |
| **End of each week and month thereafter** | Weekly roll; month-end consolidation and the §4b review |

⚠ **A roll needs a session.** Twice in two months a roll was missed because no Lemma session ran on its day. **When the Steward next opens a session after a missed roll, the roll comes first.**

---

## Surfaced for the next research proposal

*Not queued. One line each; added as the walk turns them up.*

*   **Mozilla's Human-Scale AI reading list** (Hooker, "On the Slow Death of Scaling"; Gebru, "Frugal AI"; the Small AI papers): the case for small, fit-for-purpose models (20 November).
*   **Subnets that declare alignment, verified execution or physical sensing** (SN23, SN37, SN53, SN72, SN87 and others): if PC-62 step 2 finds real mechanisms, which could `indelible.` build with or on (17 November).
*   **Anchored inputs plus verified inference:** every "verified" subnet proves which model or code ran, none proves its inputs true of the world (C1). Whether `indelible.` pairs with SN92, SN96 or SN70 rather than rebuilding that half (21 November).
*   **A forecast subnet scored against authenticated field measurements:** SN18 scores against ERA5, an institutional reanalysis; `indelible.`-sealed sensor records could replace or audit that ground truth. The clearest meeting point found for C2 (21 November).
*   **Robot trial video sealed at the camera:** SN80 publishes every scored real-robot trial on video and lets anyone challenge a reward; capture sealed at the sensor would make that challenge rest on proof. Physical robot data is now bought on SN58 and SN80 with no provenance or consent shown, which joins capture to PC-64 (21 November).
