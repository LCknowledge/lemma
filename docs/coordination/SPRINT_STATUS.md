# SPRINT STATUS, Lemma Cooperative

> **The single source of truth for this repository's current state.** Every agent reads this at Step 3 of the sync system. If it contradicts your memory of the project, this file wins.
>
> **This file is always current, like `technical/canon/`: it says what is happening, what is blocked and what is next, and it is revised in place.** The week documents are the append-only record of what happened. **History does not accumulate here.** A closed item leaves this file and is recorded in the week document of the day it closed.

**Last updated:** 30 November 2026 by **R1 Research Lead** (session 19 wind-down): PC-65 answered in full; the sources table brought into the research register, item 9 (9a to 9e); the git state brought current. **Not stamped: awaits S0's review.** ⚠ **The roll due at the end of 29 November has not run.**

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

1.  ▶ **The trustworthy-record walk** (Steward, 17 November; reshaped 21 November). **This block is the planning queue. Every research request lands here before work starts.** Strands (a) to (e) are walked and synthesized; their day-by-day record is in the week documents, and each strand's answer is its synthesis. **This block keeps only what is active and what is still owed.**
    *   ⭐ **The one purpose.** **Trust that reaches the ground:** records, and the decisions and value built on them, that can be shown to be authentic, reliable and accurate, and whose worth is measured by what changes for people and living systems, not by digital scores. Its links: **capture** (sensors to sealed records); **consent and contribution** (who owns the data, under what terms); **judgment** (how networks and models reach verdicts and act); **value and return** (outcomes on the ground, shared back by contribution).
        *   **Design scope, binding:** authenticity, reliability and accuracy built into function, reaching into the sensors themselves. Never "authenticity only" or "we don't do sensors". Design scope is not a claim.
    *   **Active:**

        | # | Strand | Serves which link | State |
        |---|---|---|---|
        | f | **PC-65: CoBuild's security architecture request, round 2** (received 27 November, filed 28 November in `docs/technical/ledger/2026-11-28_cobuild-research-request_security-architecture.md`). Seven questions: payments without a percentage (Q1), keys that can be lost (Q2), data unusable except by contract (Q3), building the back end (Q4), constraining AI agents (Q5), the field of cybersecurity and threat modeling (Q6), a standing watch (Q7) | consent, value, return; judgment (Q5) | ▶ **Opened 28 November (R1, session 19), on the Steward's approval.** Walked in CoBuild's order of urgency: **Q1, Q2, Q6**, then Q3, Q4, Q5, Q7; answered in one response document, `corpus/syntheses/SECURITY_ARCHITECTURE_RESPONSE_TO_COBUILD.md`. ✅ **Q1 walked and written, 28 November**: five nodes in `consent-and-contribution` (FIN-2019-G001 read in full at its relevant sections; Montana's SB 265 in full; Open Payments' wallet list and the Interledger Foundation's fee statement; FedNow's 2026 and 2027 fees and its participant list; two fiscal sponsors' payment rules); **findings**: the safe shape holds (own revenue in, own funds out); a contract or Hub that receives and routes a licensee's payment is likely transmission; Montana's 2025 Act does not touch transmission; GateHub is still the only listed Open Payments provider and Fynbos is not one; FedNow costs the institution 4.5 cents an item, with 12 Montana participants including Clearwater FCU in Missoula; neither sponsor read uses digital assets. ✅ **Q2 walked and written, 28 November**: the new cluster `security-architecture`, six nodes (RFC 9591 FROST; Shamir 1979 and SLIP-0039; Buterin on social recovery; Sui's multisig, zkLogin and passkey docs; NIST IR 8214C, the ML-DSA WebAuthn draft and 1Password's ML-DSA passkeys; the Parity and Bybit primaries, captured only); **findings**: multisig and threshold signatures split authority while signing, Shamir while stored, recovery decides who replaces a key; FROST is not post-quantum by its own statement; Shamir needs no post-quantum version; threshold ML-DSA is at NIST's call stage, not a standard; post-quantum passkeys ship in one product (1Password, October 2026) and in no FIDO specification found; Sui's native answer is a weighted multisig, and none of its schemes is post-quantum yet. ◐ **Q6 part A walked and written, 28 November**: two nodes (`threat-modeling-methods-2026`: the Manifesto, OWASP's chooser, STRIDE, LINDDUN, attack trees, PASTA, ATT&CK, D3FEND; `security-frameworks-small-organization-2026`: CSF 2.0 and SP 1300, CIS IG1, SSDF, ASVS 5.0, SAMM, SLSA 1.2, SP 800-53); ISO 27001 blocked (403, and sold). ✅ **Q6 part B walked and written, 30 November**: three nodes (`vulnerability-research-methods-2026`: SP 800-115, OWASP on static analysis and fuzzing, OSS-Fuzz, AWS formal methods; `vulnerability-disclosure-and-sharing-2026`: CVE, CISA's KEV feed (1,808 entries on 27 November 2026), CERT's CVD guide, RFC 9116, ISACs; `example-threat-models-and-learning-path-2026`: 1Password's white paper, Tor's threat model, and open learning resources). **Q1, Q2 and Q6 (CoBuild's most urgent) are done. Q3 walked and written, 30 November**: five nodes in `security-architecture` (`tee-memory-interposer-attacks-2025-2026`: WireTap, Battering RAM, TEE.fail, DDRop; `lit-protocol-chipotle-tee-key-release-2026`; `umbral-threshold-proxy-re-encryption-2018`; `zama-tfhe-rs-performance-and-security-2026`; `secure-hardware-apple-android-aws-nitro-2026`), 54 quotations, all matched; finding: server TEEs fall to physical memory-bus devices with no vendor fix, and Lit moved onto exactly that hardware on 31 March 2026. **Q4 walked and written, 30 November**: two nodes (`civicrm-security-advisories-and-policy-2026`: 81 advisories in 2026 against 6 to 24 a year before; `secure-by-design-memory-safety-reproducible-builds-2026`), 18 quotations, all matched. **Q5 walked and written, 30 November**: two nodes (`prompt-injection-defenses-by-design-2023-2025`: Willison's dual LLM, CaMeL, six design patterns; `policy-engines-cedar-opa-2024-2026`), 20 quotations, all matched. **Q7 walked and written, 30 November**: two nodes (`quantum-attack-estimates-and-machines-2025-2026` in `post-quantum-transition`; `ai-assisted-vulnerability-discovery-big-sleep-2024`), 18 quotations, all matched; the first brief and a proposed format. ✅ **All seven questions answered. Next: the Steward's review of the response, then delivery to CoBuild** (not for public citation until ratified). Held already and not walked again: money transmission (Montana and federal), Open Payments, the GENIUS Act, the Credit Commons, the post-quantum cluster, Intel TDX and AMD SEV-SNP, NVIDIA confidential computing, Arcium, key mental models |

    *   **Done, with what is still owed:**

        | # | Strand | Answer | Still owed |
        |---|---|---|---|
        | a | Thread 1: which reconstruction code and weights may lawfully ship (PC-61) | `corpus/syntheses/THREAD_1_RECONSTRUCTION_LICENSES.md` (17 November) | The Steward: whether to apply for Meta's gated VGGT-1B-Commercial checkpoint (applying discloses the applicant); the questions for counsel in the synthesis. Small license follow-ups only if `indelible.Infrastructure` asks |
        | b | Bittensor in full (PC-62) | `corpus/syntheses/PC62_BITTENSOR_TRUST_TEST.md` and `PC62_BITTENSOR_WHITEPAPER_COMPANION.md` (closed 24 November) | Only if a Bittensor build is chosen: the triumvirate's members; bonds, liquid alpha and commit-reveal as implemented |
        | c | CoBuild's consent, contribution and shared value request (PC-64) | `corpus/syntheses/PC64_RESPONSE_TO_COBUILD.md` (all nine deliverables, 23 November) | **Ratification of the nodes CoBuild would cite (none is ratified)**; the questions for counsel at the end of deliverables 1, 4 and 5. Gaps walked only if CoBuild asks: county 30% housing burden (Census API key, the Steward's call); Montana DPHHS BRFSS; Apertus's card (gated); Targon's attestation flow; time-bank software; community land trusts; what small nonprofits use; independent tool-calling scores |
        | d | Foundations: diplomatics, measurement, evidence law, AI governance (PC-63) | `corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md` (23 November; revised 24 November) | SensorML, when a capture thread needs it |
        | e | Threads 2 to 6, sensors throughout, and post-quantum durability (Proposals C, G, H, I) | `corpus/syntheses/TRUSTWORTHY_SPATIAL_RECONSTRUCTION.md` (24 November; non-public under Blocker 9) and `corpus/syntheses/POST_QUANTUM_DURABLE_RECORD.md` (25 November; 14 nodes with NATO's RFP of 27 November) | A GPU run test (seeded COLMAP, seeded 3DGS, re-rendering a view), the Steward's call; Sui's validator and checkpoint signatures; RFC 4998 evidence records and SP 800-131A's revision (how a signature made before its algorithm is retired stays checkable); C2PA's signature format |

    *   **Where the pieces go:** source nodes → `corpus/sources/<cluster>/`; each strand's answer → one synthesis in `corpus/syntheses/`; progress → this block and the week log. Deliverables go to whoever asked: `indelible.Infrastructure` (thread 1), the Steward (PC-62, PC-63), CoBuild (PC-64, PC-65). **Only ratified nodes may be cited outside Lemma.**
    *   **Rules that hold across the queue:**
        *   **The walk comes first** (Steward, 17 November): no threat modeling, hardening or prototyping before it; this reaches the ventures through the Steward, since Lemma does not edit sibling repositories.
        *   NeRF and superseded methods are not walked.
        *   **Ideas are conceived with the Steward, off the corpus,** recorded under a named person; a license reading is not freedom to operate.
        *   Commit and push once per work session; wind down by about 75% of context, asking the Steward for the meter (Steward, 21 November: chats are exported whole as part of the archive, so none may compact).
        *   **No agent drafts bid or proposal material for solicitations that reject AI-prepared proposals**, as NATO's RFP-ACT-SACT-26-90 does.
    *   ⚠ **Open for the Steward:**
        *   the name on the conception records, and a disclosure decider (Blocker 9);
        *   the provenance of NATO's RFP (marked NATO UNCLASSIFIED; ACT's page refused R1), before its node `nato-hq-sact-quantum-zero-beacon-rfp-2026` may be quoted;
        *   a form defect in the ratified node `post-quantum-transition-anchor-durability`: its quotation of the IR 8547 draft changes the source's em dashes to commas (not edited; re-ratification is the Steward's);
        *   the questions for counsel in `corpus/syntheses/THREAD_1_RECONSTRUCTION_LICENSES.md`.
2.  **Lemma becomes the CoBuild Research Cooperative (CRC)** (Steward, 29 October; full direction in the archived week of 26 October). At least four founding individuals; three to five organizations hoped for, such as University of Montana labs and `indelible.`; all 16 MUS campuses to be approached; no university partnership is official yet. `indelible.`'s patentable work is to go to the CRC's patent commons on identical terms. **The foundation redesign starts from a case-study walk** (leads in the archived week of 26 October). **Its order against priority 1 is the Steward's to set; one research seat cannot run both at once.** ⚠ **Legal questions for counsel before any IP transfer or offering:** prior public disclosure (R-CON was public), nonprofit private benefit, securities rules for membership offerings, including fractional ownership of revenue as drafted for Solve.
3.  **MIT Solve 2027 Global Climate Challenge: submitted, awaiting the response.** CoBuild Montana and `indelible.`, jointly, in the climate resilience track (Steward, recorded 17 November; the date and the as-submitted text are not held here). ⚠ **Seven nodes the drafts cited are unratified** (R1's task file; **SRC-010** against one): **ratify them before the Solution Profile can go public** at the semifinal stage.
4.  **Part 2 of the technical narrative awaits the Steward's review**; G9 to G14 and the R-CON walk's nodes are unratified, and none may appear in an external artifact until ratified. **Standing rulings (Steward, 3 and 4 October):** spoofing material as findings, limits and implications; unreachable sources dropped; the Wayback rule and the live-URL refinement (corpus README); inside-source misinformation in the SRC series; **narratives carry findings and sources only**.
5.  **Lemma's own agent organization: S0 and R1.** Further seats are the Steward's to decide. **The research queue and register** live in this file (priority 1 and the Research register); the corpus tracker was retired 21 November 2026.

---

## Research register

**Every piece of held research work, by ID, in one place.** Full detail for each ID is in the retired tracker, `docs/archive/TRACKER_competitive-landscape_retired-2026-11-21.md`. ⭐ **Every item is walked, in full and with the Steward, until none is left** (Steward, 21 November): this is the last research push before prototype development across the stakeholder groups. **An item closes as ● done (filed in the corpus) or ✖ dismissed (with the reason); its row is then deleted from the retired tracker and from this register, and the week log records it. When the tracker is empty, it is deleted.** ⛔ blocked and ◐ partial are states along the way, never endings. IDs are permanent. Method: `docs/technical/method/INTERNAL_research-protocol.md`, last section.

**1. Active: the queue under priority 1.** **PC-65** (opened 28 November). Owed from closed strands: PC-64's ratification and counsel's questions. (PC-61, PC-62, PC-63 and PC-64 are walked; their answers are in `corpus/syntheses/`.) **Proposals still open:**
*   **F6** (Near). F's Bittensor part closed with PC-62; F3 and F4 walked 23 November.
*   Proposals **C, G, H and I** were folded into strands (a) and (e) and are walked; their open leads are at the end of `TRUSTWORTHY_SPATIAL_RECONSTRUCTION.md` and `POST_QUANTUM_DURABLE_RECORD.md`.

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

**9. Sources to collect** (Steward, 21 and 30 November: every source the corpus cannot reach on its own, with its URL, in one table here). **The Steward collects a copy and names the row; R1 reads it, extends the named node and deletes the row.** When the Steward lets one go, its row is deleted with a line in the week log. **Agents add a row whenever a fetch is refused.** It holds sources to read, not every node's child links (those are R1's leads). Device tests and conversations are listed once at the end (9e).

**9a. Refused to automated fetches, paywalled, or behind a login: the Steward's to collect**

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
| NSA, *Announcing the Commercial National Security Algorithm Suite 2.0* (cybersecurity advisory) and its FAQ | https://media.defense.gov/2022/Sep/07/2003071834/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS_.PDF ; https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF | media.defense.gov and nsa.gov returned HTTP 403 to automated fetches | `post-quantum-transition` (no node yet) |
| GateHub, fee schedule and terms | https://gatehub.net ; https://support.gatehub.net/hc/en-us | the site returns a script shell to automated fetches; the support site returned HTTP 403 | `open-payments-providers-and-interledger-fees-2026` |
| Fireblocks, *BitForge* disclosure of threshold-wallet vulnerabilities (2023) | https://www.fireblocks.com/blog/bitforge-fireblocks-researchers-uncover-vulnerabilities-in-over-15-major-wallet-providers/ | HTTP 403 | `key-custody-incidents-parity-2017-bybit-2025` |
| Parity Technologies, *A Postmortem on the Parity Multi-Sig Library Self-Destruct* (2017) | https://www.parity.io/blog/a-postmortem-on-the-parity-multi-sig-library-self-destruct | the page renders no text to automated fetches | `key-custody-incidents-parity-2017-bybit-2025` |
| ISO/IEC 27001:2022, information security management systems | https://www.iso.org/standard/27001 | HTTP 403; the standard is sold | `security-frameworks-small-organization-2026` |
| CISA, Known Exploited Vulnerabilities catalog page and Binding Operational Directive 22-01 | https://www.cisa.gov/known-exploited-vulnerabilities ; https://www.cisa.gov/news-events/directives/bod-22-01-reducing-significant-risk-known-exploited-vulnerabilities | HTTP 403 (the JSON feed was read instead) | `vulnerability-disclosure-and-sharing-2026` |
| picoCTF, About page | https://picoctf.org/about.html | HTTP 403 | `example-threat-models-and-learning-path-2026` |
| Intel, security announcement 2026-08-11-001 (physical memory-bus attacks on TDX, DDRop) | https://www.intel.com/content/www/us/en/security-center/announcement/intel-security-announcement-2026-08-11-001.html | HTTP 403 | `tee-memory-interposer-attacks-2025-2026` |
| DARPA, AI Cyber Challenge (results of the final, 2025) | https://aicyberchallenge.com/ | HTTP 403 | `ai-assisted-vulnerability-discovery-big-sleep-2024` |
| May First, email deliverability wiki | https://support.mayfirst.org/wiki/email-deliverability | anti-bot challenge (Anubis); not bypassed | `gmail-sender-guidelines-shared-reputation-2026` |
| CISA et al., *Shifting the Balance of Cybersecurity Risk: Principles and Approaches for Secure by Design Software* (October 2023) | https://www.cisa.gov/resources-tools/resources/secure-by-design ; NCSC New Zealand's copy https://ncsc.govt.nz/assets/NCSC-Documents/Joint-Guidance-Security-by-Design-and-Default.pdf | CISA returned HTTP 403; NZ's PDF link returned 404 | `secure-by-design-memory-safety-reproducible-builds-2026` |

**9b. Blocked from the competitive-landscape walk (register item 4): journal access and documentation**

*Identifiers and URLs found 30 November by search; titles and DOIs are from Crossref, DBLP or the authors' pages as noted, not from the papers.*

| ID | Source | URL | Why blocked | Node it would extend |
|---|---|---|---|---|
| PTM-2 | Zhang et al. (2017), the attack on RF-4(a)'s out-of-band pairing method, as cited by Valente et al. in *ACM Transactions on Cyber-Physical Systems* (2019) | Valente et al.'s reference list: https://dl.acm.org (search the TCPS 2019 paper; **exact title not yet found**); DTIC report AD1210544: https://apps.dtic.mil/sti/citations/AD1210544 | ACM access; DTIC returned 403 | `saxena-visual-channel-device-pairing-2006` |
| PTM-3 | Gilbert, Cox, Jung and Wetherall, *Toward Trustworthy Mobile Sensing*, HotMobile 2010, pp. 31 to 36 | https://doi.org/10.1145/1734583.1734592 (DOI per a Dartmouth citation; one ACM reference list gives …1734593) | ACM access | `saroiu-wolman-trusted-sensors-2010` |
| PTM-10 | Chatterjee, Sahoo, Mukhopadhyay and Chakraborty, *Trustworthy Proofs for Sensor Data using FPGA based Physically Unclonable Functions*, DATE 2018; and their TODAES 2020 paper (title not yet found) | DATE 2018: https://www.date-conference.com/proceedings-archive/2018/pdf/0735.pdf (**appears open; R1 reads it**) ; TODAES 2020: https://dl.acm.org/journal/todaes | TODAES needs ACM access | `puf-sensor-commodity-devices` |
| PTM-12 | *Malicious Attacks on Physical Unclonable Function Sensors of Internet of Things*, IEEE 28th North Atlantic Test Workshop (NATW) 2019, pp. 206 to 211 | https://ieeexplore.ieee.org/document/8758732 (DOI 10.1109/NATW.2019.8758732) | IEEE access | `puf-sensor-commodity-devices` |
| FP-1 | Albisani, Iuliani and Piva, *Checking PRNU Usability on Modern Devices*, ICASSP 2021 | https://doi.org/10.1109/ICASSP39728.2021.9413611 ; repository record https://flore.unifi.it/handle/2158/1244084 | IEEE access; the author's page has no PDF | `prnu-non-unique-artifacts-2025` |
| FP-1 | Baracchi et al., *Facing image source attribution on iPhone X* (2021, Springer) | https://link.springer.com/chapter/10.1007/978-3-030-69449-4_15 ; authors' page https://lesc.dinfo.unifi.it/papers/facing-iphone-x/ | Springer access (the authors' page not yet tried) | `prnu-non-unique-artifacts-2025` |
| FP-1 | Bhat and Bianchi, on Samsung, Huawei and Xiaomi (ICIP 2022) | https://iris.polito.it/bitstream/11583/2973098/2/bhat_ICIP2022_OA.pdf (**an open-access copy found 30 November; R1 reads it**) | was not located open in September | `prnu-non-unique-artifacts-2025` |
| FP-1 | Montibeller et al., *Shedding Light on some Leaks in PRNU-based Source Attribution*, IH&MMSec 2024 | https://dl.acm.org (search by title; **DOI not yet found**) | ACM access | `prnu-non-unique-artifacts-2025` |
| Items 28, 29 | Solana Mobile, SKR White Paper (TEEPIN; the Guardian Network's election and revocation) | **URL not yet found**; every known path returns 404 | missing document | `solana-mobile-teepin-guardian-network` |
| Sources | JPEG Trust, ISO/IEC 21617-1:2025 (Part 1, core foundation) and Part 3 (watermarking, in development) | https://www.iso.org/standard/86831.html ; overview https://jpeg.org/jpegtrust/ | sold by ISO | the standards nodes in `adversarial-analysis` |
| Sources | SWGDE, *Best Practices for Digital Video Authentication* (23-V-001-1.2, 7 March 2024) | https://www.swgde.org/documents/published-complete-listing/23-v-001-best-practices-for-digital-video-authentication/ (**appears open; R1 reads it**) | was not reached in September | the standards nodes in `adversarial-analysis` |
| Sources | Lemieux, *Searching for Trust: Blockchain Technology in an Age of Disinformation* (Cambridge University Press, 2022) | https://www.cambridge.org/core/product/B2F64551393899EBC6306EB42FCBE856 | a book; the library or a purchase | `archival-science` theme |
| Sources | Aumann and Lindell, *Security Against Covert Adversaries: Efficient Protocols for Realistic Adversaries*, *Journal of Cryptology* 23(2), 281 to 343 (2010): to check whether the deterrence language changed from the 2007 version read | https://link.springer.com/doi/10.1007/s00145-009-9040-7 | Springer access | the covert-adversary node (PC-39) |
| Sources | The AMAS policy paper of July 2026 and its member list; Annex B of the ISO-IEC-ITU technical report, read as rendered; the original ibreakphotos moon demonstration; Pixel 10 Auto Best Take and Apple's Deep Fusion and Photonic Engine at source; the CAC filing rules and the Beijing Internet Court portal; InterPARES Trust and Blockchain@UBC outputs; the Data Foundation (403); Marc Levoy's computational-photography lectures | **URLs not yet found** for these; R1 adds them as each is looked up | as named | the nodes named in the retired tracker, section 3 |
| Systems | For `indelible.Systems`: the Black Hat USA 2026 abstract and schedule; BT6's published work; Gemini Robotics-ER documentation; FG-EAI working documents and deliverables; Bittensor's scoring and anti-gaming documentation | **URLs not yet found** | as named | `indelible.Systems` leads (PC-53) |
| Item 40 | Japan, South Korea and India: evidentiary treatment of hash and ledger evidence | none; needs local-language sources or a regional analyst | language | the evidence-law nodes |
| Item 69 | Gartner, *Emerging Market Quadrant for Deepfake Detection* (2026) | https://www.gartner.com (subscription) | Gartner access; its bot check may not be bypassed | `disinformation-security-category` |
| Item 7 | Four of Verisk's nine collateral assets, delivered by form | Verisk's site (form-gated) | business access | the Verisk nodes |
| PC-30 | SensoPUF's unread tables (page 3536) | the paper's PDF, rendered | needs a PDF rasterizer or a rendered copy | `sensopuf-2026` |

**9c. Gaps named in the PC-65 response to CoBuild**

*Every "what this does not establish" line in `corpus/syntheses/SECURITY_ARCHITECTURE_RESPONSE_TO_COBUILD.md` that a document could close. Lines already in 9a (GateHub, BitForge, Parity, ISO 27001, CISA's KEV page and BOD 22-01, the Seal whitepaper v2, Intel's advisory, CISA's secure-by-design guidance) are not repeated. **Who:** "Steward" means paywalled or refused; "R1" means open, and R1 reads it; "search" means no document has been identified yet. URLs marked "to verify" were written from R1's knowledge and not yet fetched.*

| Q | Gap | Document that would close it | URL | Who | Node it would extend |
|---|---|---|---|---|---|
| 1 | FedNow's transaction limits; a Montana credit union's member price | FedNow FAQ (returned 404); a credit union's fee schedule (Clearwater Federal Credit Union first) | https://www.frbservices.org/financial-services/fednow (FAQ path to find) | R1, then a call by the Steward for member prices | `fednow-fees-and-montana-participants-2026` |
| 1 | Whether FinCEN revised FIN-2019-G001; the GENIUS Act's rules for service providers | FinCEN guidance and rulings since 2019; Treasury's GENIUS Act rulemakings | https://www.fincen.gov/resources/statutes-regulations/guidance | R1 | `fincen-cvc-guidance-fin-2019-g001` |
| 1 | Other states' money transmitter laws | CSBS's state licensing map, or the Money Transmission Modernization Act's adoption list | https://www.csbs.org (to verify) | R1 | `money-transmission-montana-federal-2026` |
| 1 | Network fees on stablecoin rails | Sui's and Base's published gas schedules | search | R1 | `open-payments-providers-and-interledger-fees-2026` |
| 2 | Whether Sui's multisig accepts passkey, zkLogin or ML-DSA keys today | Sui's TypeScript SDK and the `sui` repository's multisig code | https://github.com/MystenLabs/sui | R1 | `sui-key-schemes-multisig-zklogin-passkeys-2026` |
| 2 | Bybit's theft mechanism | Sygnia's or Bybit's own incident report (February 2025) | search | R1 (Steward if refused) | `key-custody-incidents-parity-2017-bybit-2025` |
| 2 | Threshold-wallet implementation flaws | Verichains, *TSSHOCK* (Black Hat USA 2023) | https://verichains.io/tsshock/ (to verify) | R1 | `rfc-9591-frost-threshold-schnorr-2024` |
| 2 | NIST's threshold call: candidates and status | NIST Multi-Party Threshold Cryptography project | https://csrc.nist.gov/projects/threshold-cryptography | R1 | `post-quantum-sign-in-and-threshold-status-2026` |
| 2 | A FIDO Alliance roadmap for post-quantum passkeys | none identified | search | search | `post-quantum-sign-in-and-threshold-status-2026` |
| 6 | PASTA's full method | UcedaVélez and Morana, *Risk Centric Threat Modeling* (Wiley, 2015) | https://www.wiley.com (book; to verify) | Steward | `threat-modeling-methods-2026` |
| 6 | The SEI's comparison of threat-modeling methods (cited by OWASP) | SEI, *Threat Modeling: A Summary of Available Methods* (2018) | https://insights.sei.cmu.edu/library/threat-modeling-a-summary-of-available-methods/ (to verify) | R1 | `threat-modeling-methods-2026` |
| 6 | Whether the SSDF (SP 800-218) has a newer revision | NIST CSRC's SP 800-218 page | https://csrc.nist.gov/pubs/sp/800/218/final | R1 | `security-frameworks-small-organization-2026` |
| 6 | How long a first threat model takes a small team | none identified | search | search | `threat-modeling-methods-2026` |
| 6 | A neutral list of open-source static-analysis tools | OWASP's *Source Code Analysis Tools* page (did not render); NIST SAMATE | https://owasp.org/www-community/Source_Code_Analysis_Tools | R1 (a rendered copy from the Steward if it fails again) | `vulnerability-research-methods-2026` |
| 6 | NIST's current guidance on penetration testing and red teaming | none identified beyond SP 800-115 | search | search | `vulnerability-research-methods-2026` |
| 6 | Bug bounty platforms and safe-harbor terms | disclose.io's safe-harbor terms | https://disclose.io (to verify) | R1 | `vulnerability-disclosure-and-sharing-2026` |
| 6 | Which information-sharing group serves small nonprofits | MS-ISAC and the nonprofit ISACs' membership terms | search | R1 | `vulnerability-disclosure-and-sharing-2026` |
| 6 | 1Password's *Beware of the Leopard* appendix | 1Password Security Design white paper, the appendix | https://1password.com/files/1Password-White-Paper.pdf (to verify) | R1 | `example-threat-models-and-learning-path-2026` |
| 3 | Any audit of Lit's Chipotle, and Lit's response to TEE.fail and DDRop | none identified | search | search | `lit-protocol-chipotle-tee-key-release-2026` |
| 3 | Arcium's post-quantum status and trust assumptions | Arcium's documentation | https://docs.arcium.com (to verify) | R1 | `arcium-mpc` |
| 3 | A lattice-based proxy re-encryption ready for use | none identified | search | search | `umbral-threshold-proxy-re-encryption-2018` |
| 3 | Breaks of current phone secure hardware (Secure Enclave, Android TEEs, StrongBox) | none identified | search | search | `secure-hardware-apple-android-aws-nitro-2026` |
| 3 | Whether AWS Nitro is exposed to memory-bus attacks | AWS's *Security Design of the AWS Nitro System* white paper | https://docs.aws.amazon.com/whitepapers/latest/security-design-of-aws-nitro-system/ (to verify) | R1 | `secure-hardware-apple-android-aws-nitro-2026` |
| 4 | A study comparing custom and adopted software for small organizations | none identified | search | search | `civicrm-security-advisories-and-policy-2026` |
| 4 | Severity of CiviCRM's 2026 advisories and why their number jumped | each advisory's own page; CiviCRM's blog | https://civicrm.org/advisory | R1 | `civicrm-security-advisories-and-policy-2026` |
| 4 | The vulnerability-lifetime study Google cites | Alexopoulos et al., *How Long Do Vulnerabilities Live in the Code?*, USENIX Security 2022 | https://www.usenix.org/conference/usenixsecurity22/presentation/alexopoulos (to verify) | R1 | `secure-by-design-memory-safety-reproducible-builds-2026` |
| 5 | Production use of CaMeL, Cedar or OPA as guards for AI agent tool calls | none identified; CaMeL's code release https://github.com/google-research/camel-prompt-injection | R1 | `prompt-injection-defenses-by-design-2023-2025` |
| 5 | How often people approve agent requests without reading them | none identified (the usability literature on warning fatigue is the place to look) | search | search | `prompt-injection-defenses-by-design-2023-2025` |
| 5 | Spending limits for AI agents | none identified | search | search | `policy-engines-cedar-opa-2024-2026` |
| 5 | The design-patterns paper's case studies; CaMeL's appendices and costs | arXiv 2506.08837 and 2503.18813, already held | https://arxiv.org/abs/2506.08837 | R1 | `prompt-injection-defenses-by-design-2023-2025` |
| 7 | The EUROCRYPT 2026 elliptic-curve estimate (1,193 logical qubits) and the June 2026 open construction | the papers (seen in search results only) | search | R1 | `quantum-attack-estimates-and-machines-2025-2026` |
| 7 | Google Quantum AI's 2026 hardware milestones | Google Quantum AI's announcements | https://quantumai.google (to verify) | R1 | `quantum-attack-estimates-and-machines-2025-2026` |
| 7 | The Global Risk Institute's full 2025 report and method | the report PDF, linked from its page | https://globalriskinstitute.org/publication/quantum-threat-timeline-report-2025b/ | R1 | `quantum-attack-estimates-and-machines-2025-2026` |
| 4 | Upkeep hours for either path | none identified | search | search | `civicrm-security-advisories-and-policy-2026` |

**9d. Open but not yet read: R1's, no action needed from the Steward**

Listed so the Steward does not spend time on them. **PC-65:** the four TEE attack papers behind `tee-memory-interposer-attacks-2025-2026` (WireTap, Battering RAM, TEE.fail, DDRop; the project pages link them); FinCEN FIN-2013-G001 and FIN-2014-R012 (`fincen-cvc-guidance-fin-2019-g001`); Threshold Network's TACo (`umbral-threshold-proxy-re-encryption-2018`); Zama's threshold key management (`zama-tfhe-rs-performance-and-security-2026`). **9b:** the DATE 2018 PUF paper, Bhat and Bianchi's open copy, and SWGDE's video guide, marked there.

**9e. Not a source: needs a device, a test or a conversation**

PC-7 (Sony's 3D depth check: a Sony technical paper or a teardown, and a test rig); PC-8 (a C2PA validator and a recovered credential); Item 2 (a Pixel 10 through carrier intake); Item 32 (a real photograph through OpenAI's verifier); Item 77 (iPhone Photo Library on current iOS); PTM-13 (Apple's platform security guide for iOS 27: **the August 2026 guide is now read, in `secure-hardware-apple-android-aws-nitro-2026`; whether it covers the iPhone 18 Pro sensor is for R1 to check**); Item 53 (Verisk's capture roadmap: a conversation); Item 66 (Attestiv: a direct question); Items 87 and 91 (Krawetz's data: one outreach). PC-14: kill recommended since 13 September; the Steward decides.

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

*   **Remote: `origin` is `git@github.com:LCknowledge/lemma.git`**, Lemma's own account. **Branch:** `main`. **Last pushed: the commit of 30 November** (R1 sessions 18 and 19; before it `2cf9816`, 24 November, the work session of 22 to 24 November, committed once on the Steward's approval); `main` matches `origin/main`.
*   **Committed and pushed 30 November** on the Steward's approval: R1 session 18 (25 to 27 November: the `post-quantum-transition` cluster, `POST_QUANTUM_DURABLE_RECORD.md`, the revised Sui node and strand (e) synthesis) and R1 session 19 (28 to 30 November: PC-65 in full, the sprint file's reorganization, the regenerated `INDEX.md` and `CITATIONS.md`). Nothing uncommitted at the close of session 19.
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

⚠ **The roll of `WEEK_OF_NOVEMBER_23.md`, November's consolidation and the §4b review were due at the end of Sunday 29 November and did not run** (R1, 30 November: no S0 session ran; R1's work of 30 November is recorded in that week document under its own day, for S0 to move at the roll). ⚠ **A roll needs a session.** Twice in two months a roll was missed because no Lemma session ran on its day. **When the Steward next opens a session after a missed roll, the roll comes first.**

---

## Surfaced for the next research proposal

*Not queued. One line each; added as the walk turns them up.*

*   **RFC 4998, *Evidence Record Syntax (ERS)*, and RFC 6283, its XML form**: renewing evidence for archived data, the first lead on how a signature made before its algorithm is retired stays checkable, which no source in the post-quantum walk answers (`POST_QUANTUM_DURABLE_RECORD.md`) (25 November).
*   **Mozilla's Human-Scale AI reading list** (Hooker, "On the Slow Death of Scaling"; Gebru, "Frugal AI"; the Small AI papers): the case for small, fit-for-purpose models (20 November).
*   **Subnets that declare alignment, verified execution or physical sensing** (SN23, SN37, SN53, SN72, SN87 and others): if PC-62 step 2 finds real mechanisms, which could `indelible.` build with or on (17 November).
*   **Anchored inputs plus verified inference:** every "verified" subnet proves which model or code ran, none proves its inputs true of the world (C1). Whether `indelible.` pairs with SN92, SN96 or SN70 rather than rebuilding that half (21 November).
*   **A forecast subnet scored against authenticated field measurements:** SN18 scores against ERA5, an institutional reanalysis; `indelible.`-sealed sensor records could replace or audit that ground truth. The clearest meeting point found for C2 (21 November).
*   **Robot trial video sealed at the camera:** SN80 publishes every scored real-robot trial on video and lets anyone challenge a reward; capture sealed at the sensor would make that challenge rest on proof. Physical robot data is now bought on SN58 and SN80 with no provenance or consent shown, which joins capture to PC-64 (21 November).
