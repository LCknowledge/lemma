# Research tracker: the corpus work register

> **Always current. Live work only.** This file holds what is owed, blocked or open in the corpus, and nothing else. Finished work is recorded in the week documents, `ledger/FABRICATIONS.md` and git history, never here.
>
> **Rebuilt 24 September 2026 at C.I.C. direction**, when the research phase closed and the numbered syntheses were replaced by [`syntheses/NARRATIVE.md`](syntheses/NARRATIVE.md). The live parts of the synthesis-coverage audit moved in at the same time; the finished audit is now a record at [`../ledger/2026-09-20_synthesis-coverage-audit.md`](../ledger/2026-09-20_synthesis-coverage-audit.md). What was removed from this file, and why, is listed in the 24 September entry of the week document.

---

## How to use this file

**Four terminal states.** ● done · ⛔ blocked, with the unblocker named · ◐ partial · ✖ killed, with the reason recorded. An item that reaches ● or ✖ leaves this file, and the week document records it.

**One home per kind of item.** Coordination items (blockers, escalations, rulings owed, legal routing) live in [`SPRINT_STATUS.md`](../../coordination/SPRINT_STATUS.md), never here. Corpus work lives here: what is owed to the narrative, citation and sourcing defects, and research.

**IDs are permanent.** Existing IDs (`PC-`, `PTM-`, `FP-`, numbered items, `D`, proposal letters) stay valid because corpus nodes and task files cite them. **New research items take the next `PC-` number. New citation or sourcing defects take the next `D` number.** No other scheme is started.

**Anything that changes a claim goes into the narrative, and if it binds, into claim law in `SPRINT_STATUS.md`.** This file is where work is queued, not where conclusions live.

---

## 1. Owed to the narrative, from the incorporation audit (D13)

**The nine syntheses in [`syntheses/superseded/`](syntheses/superseded/README.md) were checked section by section against the narrative on 24 September 2026.** Everything they establish is either carried by the narrative, deliberately outside it, withdrawn, held elsewhere, or listed below as owed. **Where each owed finding goes, and whether it goes in at all, is the C.I.C.'s call.** Owner for drafting once placed: S0.

| # | Finding the narrative does not carry | Where it is |
|---|---|---|
| 1 | **The missing layer.** Standards bodies, embodied-AI security and 3D watermarking all lack a layer asking where the bytes came from | `SYNTHESIS-06` section 8 |
| 2 | **The origin assumption in the derivative-proof line**, Friedman (1993) through PhotoProof, ZK-IMG and VerITAS. The narrative does not cite Friedman, which claim law uses as its deepest evidence that we are not first at capture | `SYNTHESIS-06` section 3 |
| 3 | **Evaluation is not evidence**, across four unrelated fields | `SYNTHESIS-09` section 3 |
| 4 | **Below unclonability**, the sensor-roots reasoning behind the hardware direction | `SYNTHESIS-09` section 4 |
| 5 | **Verification by admission**: whether you can check a provenance claim depends on who you are | `SYNTHESIS-09` section 2, `SYNTHESIS-04` C |
| 6 | **The ledger is not a differentiator**: six independent ledger-anchored systems, and the difference being what is anchored. Claim law's first promoted rule has no support in the narrative | `SYNTHESIS-04` section 1 |
| 7 | **Apple's capture authenticity (ARI)**, with both halves | `SYNTHESIS-04` A |
| 8 | **Sony concedes the analog hole in its own copy** and sells a depth check against it | `SYNTHESIS-04` B |
| 9 | **Hardware capture signing is widespread**: about 17 camera bodies and the Pixel 10 at C2PA Assurance Level 2 | `SYNTHESIS-04`, "not unique" |
| 10 | **Composition with the silicon layer**: hardware roots of trust without durable binding, against our durable binding without a hardware root | `SYNTHESIS-04`, "alignment" |
| 11 | **The verifier can be the adversary**: evidence only the carrier can validate is attackable, a hash anyone can re-run is not | `SYNTHESIS-04` section 2 |
| 12 | **The law presumes integrity and time, and rewards having an issuer**: eIDAS Article 41's presumption, China's time-bounded presumption | `SYNTHESIS-08` sections 1 and 2 |
| 13 | **Regulation is not a tailwind** | `SYNTHESIS-08` section 5 |
| 14 | **Two durability directions**: C2PA claims expiring at 30 years, and privacy failures on permanent records being retroactive (Monero) | `SYNTHESIS-12` section 1 |
| 15 | **DataTrails, the closest peer without a ledger**: authority solved, availability kept, and offline verification with no privacy problem | `SYNTHESIS-04` D |

**Everything else in the nine, by disposition:**

| Disposition | Sections |
|---|---|
| Carried by the narrative | 06 sections 0, 1, 2, 5, 6 · 08 sections 3, 6 · 09 sections 1, 5 · 11 sections 1, 2, 4, 5, 6 · 12 sections 2, 3, 4 · 02 layer 2, our substrate (corrected in 2.2 to 2.4) · 04 the four surviving differentiators other than those listed above |
| Deliberately outside: `indelible.Systems` material, kept out of the Imagery worked example (blocker 69) | 01 in full · 02 layers 3 to 5 and "the synthesis nobody owns" · 03 sections 1 to 8 |
| Withdrawn or wrong | 03 section 9 and 08 section 4 (the liability argument, withdrawn 20 September) · 11 section 3 (the patent either/or, withdrawn 20 September) · 04 E's sovereign-disclosure line (withdrawn 20 September) · the three errors listed in the superseded README |
| Held elsewhere | 02 layer 1 and 04's attestation material: [`SYNTHESIS-05`](syntheses/SYNTHESIS-05-escalation-20-attestation.md), the live escalation 20 brief · 06 section 7 and 04's deck guidance: claim law and the Translation Lexicon · 08 section 7: legal routing in `SPRINT_STATUS.md` · 04's intake experiment and Verisk roadmap question: items 2 and 53 below · design-consequence sections: the narrative's "what to decide before building" closes |
| No longer applicable | 01 "strategic implications" and 02 "priority study order", internal plans from July |

---

## 2. Citation and sourcing defects

| ID | Defect | Owner |
|---|---|---|
| **D2** | `valente-cardenas-visual-challenges`: `cite_status` stale against its own record, which meets the `agent-verified` bar | 1G |
| **D11** | "The validators of the chain we inherit concentrate on a few cloud providers" has no node. The narrative states it as an open question; **claim law still asserts it** and the amendment is the C.I.C.'s. Owed: a node on Sui's validator set in practice, stake and hosting | 1B or 1G |
| **D12** | No node covers how Walrus authenticates the fragments a storage node serves. The narrative claims only that a node cannot withhold. Owed: a node that would support the stronger claim, that a node cannot alter what reassembles, if it holds | 1C or 1G |
| **D14** | **Seventeen narrative nodes were ratified by the C.I.C. on 24 September and are held at `agent-verified` by the generator for field gaps**, which block ratification by rule: `c2pa-content-credentials`, `c2pa-formal-security-analysis-2026`, `caif-insurance-fraud-2022`, `durable-content-credentials`, `guidewire-synthetic-media-four-pillars-2026`, `iii-background-insurance-fraud`, `msr-media-integrity-authentication-2026`, `mysten-seal`, `mysten-walrus`, `numbers-protocol-architecture`, `project-dokaz-icc`, `shipping-phone-semantic-processing-2023-2026`, `sigstore-transparency-log`, `starling-lab`, `sui-move`, `verisk-claimsearch-network`, `verisk-fraud-discovery-2026`. **Gaps: `cite_container` 14, `cite_year` 8, `cite_archived` 3, `cite_title` 2.** Per-node detail is in `CITATIONS.md`. Two of the three archive gaps (`verisk-claimsearch-network`, `project-dokaz-icc`) were blocked on Wayback rate limiting on 21 September | S0 or 1G |
| **D15** | **Three narrative citations are composite nodes**, which nothing external may cite until each is split into one node per source or given a `cite_*` block for the one source used: `truepic-numbers`, `verisk-customer-facing-collateral`, `verisk-published-strategy-no-provenance` | 1G |
| **D16** | `claims-handling-liability-and-deterministic-evidence` was **held back from the C.I.C.'s 24 September ratification by S0**: the court opinions showed its account of the litigation was wrong, and the narrative cites it only as the argument that does not survive. The C.I.C. may overrule | C.I.C. |
| **D17** | `sui-move` is only partly re-grounded. Its URL points at Sui's own documentation and one claim, the consensus protocol's name, was re-verified there; the rest derives from a third-party explainer, as its `epistemic_status` says | 1B or 1G |
| **D18** | One Translation Lexicon receipt has no node: the thirty-second conformance-registry check. Unusable externally until it has one, and it is a live-registry observation that needs re-checking anyway | 1G |

---

## 3. Research queue

### 3a. Blocked, with the unblocker named

| ID | What | Unblocker |
|---|---|---|
| **PC-7** | What sensor technology produces Sony's 3D depth check, and has anyone tested it against a high-quality replay? The most RF-4-relevant open question in the corpus | A Sony technical paper or teardown, and an Alpha body plus a high-resolution display to test |
| **PC-8** | Does a C2PA validator show a credential **recovered** by watermark or fingerprint match with the same confidence as an intact one? If so, the standard collapses the difference our verdict ladder keeps | A validator, a durable-credential asset, and someone to strip and re-check it |
| **PC-14** | Blocked at a domain returning 403. **Kill recommended since 13 September**: completing it would change nothing we are permitted to say | A C.I.C. decision to kill or keep |
| **PC-30** | The unread tables in [[sensopuf-2026]] | A PDF rasterizer, or a rendered copy of page 3536 |
| **PTM-2** | The attack on RF-4(a)'s method, cited by Valente et al. as Zhang et al. (2017). Its shape is already known from [[saxena-visual-channel-device-pairing-2006]]: a violation of the out-of-band channel's integrity assumption, not a cryptographic break. The citation itself is unread | The reference list of Valente et al. (TCPS 2019) via ACM DL, or the DTIC report AD1210544 (403) |
| **PTM-3** | Gilbert, Cox, Jung and Wetherall, *Toward Trustworthy Mobile Sensing* (HotMobile 2010), the companion to Saroiu and Wolman | ACM DL access |
| **PTM-10** | Chatterjee et al., DATE 2018 and TODAES 2020, the gap in the PUF-sensor lineage | ACM or IEEE access; no open copies exist |
| **PTM-12** | *Malicious Attacks on Physical Unclonable Function Sensors of Internet of Things* (IEEE NATW 2019), the only PUF-sensor attack paper the corpus cannot reach | An IEEE Xplore lookup |
| **PTM-13** | What is inside the iPhone 18 Pro sensor, and can anyone but Apple verify a reference image? | Apple's platform security guide for iOS 27, when published |
| **Item 2** | Do C2PA manifests survive a carrier intake portal and the named platforms? Converts the central claim from secondary reporting into our own evidence | A Pixel 10. The C.I.C. runs it when hardware is available |
| **Item 7** | Four of Verisk's nine collateral assets, form-delivered | C.I.C. account access or a vendor reprint |
| **Items 28, 29** | Solana Mobile TEEPIN technical documentation, and the Guardian Network's election and revocation mechanics | The SKR White Paper PDF, which 404s at every path |
| **Item 32** | Test OpenAI's public verification tool against a genuine non-AI photograph | A real camera photograph and a person willing to upload it |
| **Item 53** | Does Verisk have a capture-side roadmap? The largest unanswered competitive risk | A business-development conversation. C.I.C. |
| **Item 66** | Is Attestiv's fingerprint cryptographic or perceptual? Public sources exhausted; four leans toward cryptographic | Attestiv documentation not yet public, or a direct question |
| **Item 69** | Gartner's 2026 Emerging Market Quadrant for Deepfake Detection | Gartner access; the site's bot check may not be bypassed |
| **Item 77** | Does the iPhone Photo Library still strip C2PA metadata? | A device test on current iOS |
| **Items 87, 91** | Krawetz's 2026 stripping rates and certificate-chain census, which exist only in his traffic data | One outreach conversation. C.I.C. call |
| **FP-1** | Three of the six computational-photography NUA papers | IEEE and ACM access |
| **Sources** | JPEG Trust Part 1 (ISO/IEC 21617-1) and Part 3 · the AMAS policy paper of July 2026 and its member list · SWGDE's digital-video authentication guidelines · Annex B of the ISO-IEC-ITU technical report, read as rendered · the original ibreakphotos moon demonstration · Pixel 10 Auto Best Take, and Apple's Deep Fusion and Photonic Engine, at source · the CAC filing rules and the Beijing Internet Court portal · InterPARES Trust and Blockchain@UBC outputs · Lemieux, *Searching for Trust* (2022) · the Data Foundation (403; the C.I.C. opens it) · the 2010 *Journal of Cryptology* version of Aumann and Lindell, to check whether the deterrence language changed from the 2007 ePrint we read · Marc Levoy's computational-photography lectures | As named |
| **Item 40** | Japan, South Korea and India: evidentiary treatment of hash and ledger evidence, and vendors. China is done | Local-language sources or a regional analyst |
| **Systems sources** | For `indelible.Systems`: the Black Hat USA 2026 abstract and schedule · BT6's published work · Gemini Robotics-ER documentation · FG-EAI working documents and deliverables · Bittensor's scoring and anti-gaming documentation | As named |

### 3b. Partial, and who closes them

| ID | Where it stands | Closes it |
|---|---|---|
| **PC-39** | Whether the covert-adversary model fits an insurance claimant. The narrative (1.7) carries the drafting answer: willingness to be caught is a parameter, and a threat model must name which paper's version it rests on | 1D, in the threat models |
| **PTM-11** | Whether PUF-sensor robustness and stageability are the same property from two sides. Trending to yes, for a stated structural reason; needs a cryptographer | 1D |
| **FP-11** | Sensor fabrication reality, the weakest-sourced node in the corpus: prototyping a modified pixel is a five-figure problem, production seven to eight figures, and one vendor holds over 4,200 image-sensor patents | 1G |

### 3c. Proposals, each awaiting the C.I.C.

| Proposal | What | Venture | State |
|---|---|---|---|
| **C** | `reconstruction-provenance`: the landscape is walked; the first-principles turn, what reconstruction-to-capture provenance would have to be, is owed and is a joint decision. Includes the photogrammetry provenance literature (FP-6, surveyed) | `indelible.Infrastructure` | ◐ |
| **F** | `network-ecosystems`, remaining: F3 (Akash, ICP, Render: what each provides that Walrus does not, and at what trust cost), F4 (The Graph, the Data Foundation), F6 (Near) | All | ◐ |
| **G** | Post-quantum durability of the anchor, and which ledgers build on the NIST post-quantum standards. Queued by the C.I.C. 20 September | All; 1G with 1B and 1C | ☐ |
| **H** | `verifiable-computation` (was "Candidate G"; relettered 24 September because two items carried the letter G). Zero-knowledge edit proofs close the derivative problem, and an anchored hash can replace the camera signature they assume. Open: whether any of it survives a multi-frame pipeline | `indelible.Imagery` and all; 1G, then EE and 1B | ☐ |

### 3d. From the C.I.C.'s 23 September review file

| What | Owner |
|---|---|
| **PUF multidimensionality** from Gao et al.: definitions, where it applies across Lemma and `indelible.`, and a forward design analysis | 1G |
| **Reading lists of the primary papers behind the thread 1 (PRNU) and thread 2 (C2PA optionality) conclusions**, for the C.I.C.'s own reading | S0 |
| **Public technical writing (a blog)**: what it is for needs deciding before anything is drafted from the superseded seeds | S4 with the C.I.C. |
| **Lexicon candidates**: Saroiu and Wolman's "the attester will still sign"; the ISO paper's "cynical of everything, including the truth"; Google's "balances authenticity with helpfulness", from `shipping-phone-semantic-processing-2023-2026`, which the C.I.C. ratified and which is held by a field gap (D14) | Lexicon owner, S4 |
| **Merkle batching; Midnight as a privacy ledger; process provenance for creative work; Pappu's information-theory and complexity reading** | The C.I.C.'s own study |

### 3e. Open questions

*   **China.** Does an authenticity framework whose four factors all describe a deposition platform reach an architecture with no platform in it? Is there any Chinese judgment applying Articles 16 or 17 to capture-time anchoring? Does the roughly 600-to-1 deposit-to-verify ratio of 天平链's first months hold? (L0, L1, S3)
*   **Standards.** Is a sector-specific implementation profile a route for insurance? What changes in our positioning as C2PA becomes ISO/CD 22144? Does JPEG Trust relate to C2PA at all? Has anyone audited C2PA's phrase "captured by a camera"? (C.I.C., L0, S3, S4, 1G)
*   **Method.** PUF security models, embodied-AI standards and 3D watermarking each advance without explicit threat models, and insiders say so. Worth stating carefully or not at all. (1D, C.I.C.)
*   **Systems.** Does our anchor offer anything to a real-time control loop, or is the overlap only conceptual? (EE, 1B)
*   **Governance precedent.** Interledger's standards are "stewarded by a foundation with no commercial stake in either", the `veracity`-separate-from-Lemma argument already operating. (S7, L0)
*   **Leads not to use until traced.** Sopra Steria's $417 billion disinformation cost (2024); the reported FCC action on certain humanoid robots (July 2026).

---

## 4. Working method

**One item at a time, and each one ends in a terminal state.** A node filed in its cluster, an answer recorded, a named blocker, or a killed row with its reason.

**No stone of relevance left unturned (C.I.C., 9 September 2026).** An item is not closed because it looked unpromising, and "we did not get to it" is not a reason.

**A contradiction is not resolved by picking.** If two sources disagree and no primary settles it, the item stays open and the node records the contradiction.

**Rules earned the hard way:**

*   **Count the rows after every batch edit.** It has caught every tracker defect so far.
*   **Build lines directly; do not generate batch edits from regex templates.** Twice, a template wrote control characters or misplaced quotes into many files.
*   **Check attribution against the paper, not the search result that found it**, and check the version.
*   **Two failed searches are not evidence of absence.**
*   **A live item must never live in prose.** Give it a row here, or it disappears.
