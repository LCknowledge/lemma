---
node: starling-lab
cluster: verification-stack
themes: [capture-provenance, mission-kin, indelible-positioning]
status: analyzed
title: "Starling Lab for Data Integrity, Capture / Store / Verify"
author: Starling Lab (Stanford EE + USC Shoah Foundation)
url: https://www.starlinglab.org
source_type: org-site
date_published: "ongoing (framework ~2021–2026)"
date_captured: 2026-07-22
epistemic_status: primary org-site + secondary write-ups (FFDW / Filecoin Foundation); capability framing is promotional, but named deployments (ICC OTP filing, Reuters transition archive, USC Shoah 56k testimonies) are externally corroborated. Treat capability claims as directional.
relevance: closest existing mission-kin to indelible, capture-first provenance for human records, non-extractive, on decentralized storage; the Layer 0 exemplar and the most natural outreach relationship in the map.
parents: [applied-verification-stack]
children: [c2pa-content-credentials, mysten-walrus, project-dokaz-icc, https://dispatch.starlinglab.org]
cite_authors: Starling Lab for Data Integrity
cite_title: Starling Lab for Data Integrity
cite_publisher: Stanford University and USC Shoah Foundation
cite_type: webpage
cite_status: ratified
cite_archived: "unavailable: JS-rendered site; Wayback captures the shell, not the text. Verified against a same-day capture 20260921160308."
cite_archived_date: 2026-09-21
cite_provenance: external
---

# Starling Lab for Data Integrity, Capture / Store / Verify

## Summary

Starling Lab is a research lab co-founded by Stanford's Department of Electrical Engineering and the USC Shoah Foundation, building cryptographic and decentralized-web methods to establish trust in "our most sensitive digital records." Its organizing framework is **Capture / Store / Verify**, the same capture-first provenance discipline indelible is built on, but deployed for journalism, human-rights law, and historical preservation rather than for the AI-model race. Of everything on the map, it is the closest existing mission-kin: same layers, same purpose, different level of abstraction (a lab assembling tools per engagement, where indelible aims to be the governed protocol).

## Key claims (with quotes)

- **Framework:** "Capture, Store, Verify with fellows and collaborators in journalism, law, history, and technology."
- **Capture:** "secure metadata from the moment a digital asset is created," including "date- and timestamps, as well as GPS coordinates and device metadata." (Prototypes mobile apps and camera firmware to authenticate content at the point of capture.)
- **Store:** "store and establish immutable records using Web3 tools, creating metadata using standards such as C2PA." The Starling Integrity Pipeline runs "automation and protocols to encrypt data, add Authsign certificates, add additional metadata," then places records in "distributed storage like IPFS and Storj and archived on Filecoin."
- **Verify:** "immutable ledgers to register digital content, enabling experts to audit, or verify, the provenance and authenticity of that content"; uses "IPFS, Filecoin, and registration on the NEAR blockchain."
- **Deployments (externally corroborated):**
  - USC Shoah Foundation's "56,000 genocide survivor testimonies" archived on Filecoin's decentralized storage.
  - **Project Dokaz**, with collaborator Hala Systems, "filed submissions to the Office of the Prosecutor (OTP) of the International Criminal Court" documenting Ukrainian war crimes. (Evidence-grade, not a demo.)
  - With Reuters, authenticated the 2021 US presidential-transition archive (C2PA + decentralized storage).
  - *The DJ and the War Crimes* (Rolling Stone) used "a ground-breaking cryptographic image workflow" with "Zero Knowledge Proofs" for redacted documents.
- **Funding lineage:** ~$2M from Protocol Labs / Filecoin Foundation (FFDW).

## Relevance to indelible

**Mission-kin, not competitor, and the single most instructive node in Layer 0.** Starling is the existence proof for indelible's core wager: that capture-first cryptographic provenance for *human* records is real, fundable, and legally consequential (ICC filings, authenticated news archives), not a thought experiment. It also validates the substrate bet: Starling's permanence layer is IPFS/Filecoin; indelible's is Walrus, the same architectural choice one generation newer.

The difference is precisely the opening. Starling operates as a **lab/service** that assembles best-of-breed tools per project (Authsign + C2PA + IPFS/Filecoin + NEAR, hand-integrated). indelible aims to be the **protocol**, one governed primitive where the value and governance stay with the record's producer by construction (the CDA/anti-concentration invariant), not with the integrating institution. Both sit at Layers 0–2, which is exactly why Starling is the sharpest study target and the most natural outreach relationship on the whole map: shared purpose, complementary abstraction.

**Honest read:** Starling is ahead on real-world human-rights deployment and institutional trust; indelible's edge is protocolization and non-extractive governance-by-design, not components. Any pitch that frames indelible as "the first to do provenance for human records" is false and Starling is the counterexample, cite them as antecedent, not rival.

## Open questions

- Where does "assemble tools per engagement" stop serving Starling's own users, and a governed protocol start serving them better? Is there a collaboration where indelible is the substrate under a Starling-style capture front-end?
- Their ZKP redaction workflow (Rolling Stone) is a concrete capture ↔ selective-disclosure bridge; how does it compare, in trust model, to Seal's policy-governed access control ([[mysten-seal]])?
- Governance/value-flow: Starling is grant-funded. Does the record-*producer* retain control and value, or does the lab? This is the CDA contrast, and the honest differentiator to probe before any outreach.

## Child links to follow

- C2PA / Content Credentials, their store-layer standard → [[c2pa-content-credentials]]
- Walrus, indelible's storage analog to their Filecoin/IPFS → [[mysten-walrus]]
- Project Dokaz / ICC OTP submission, the evidentiary-provenance case worth its own node → [[project-dokaz-icc]]
- Starling Dispatch (ongoing Substack) → https://dispatch.starlinglab.org

---

## ⚠ VERIFIED LIVE AND PARTLY CORRECTED, 21 September 2026 by S0

**Checked because the archival-snapshot pass failed on this node twice, including on a capture taken the same day.**

**✅ The substance holds and was confirmed on the live site, read through a browser returning rendered page text.** **The Starling Framework is presented as three numbered steps, in these words: `01. CAPTURE` *"Establish a root-of-trust when you capture photo, audio, and video in the field."* · `02. STORE` *"Ensure files are not changed as they are stored in as many locations as possible."* · `03. VERIFY` *"Allow multiple experts to review files..."*** **The framing *"authenticity by design"* is also live, as is the three-way practice split into Journalism, History and Law.**

⚠ **The exact sentence this node quotes, *"Capture, Store, Verify with fellows and collaborators in journalism, law, history, and technology"*, is NOT on the current site in that wording.** **It is from an earlier version.** ⛔ **Quote the three steps as they now read, or attribute the older sentence to the version it came from. Do not present the old wording as current.**

⛔ **ARCHIVAL SNAPSHOT: DECLARED UNAVAILABLE, and this is a genuine Class C failure rather than a missing attempt.** **A fresh Wayback capture was obtained on 21 September at `web.archive.org/web/20260921160308/`. It is 355,566 bytes of HTML that render to fewer than 6,000 characters of text, and the framework wording is absent from it.** **The site is JavaScript-rendered and the archive captures the shell.** ⭐ **The qualifying test caught this on a same-day capture, which is exactly the case a status code would have passed.**
**Recorded as `cite_archived: unavailable: JS-rendered site; Wayback captures the shell and not the framework text; verified against a same-day capture` and the reason is stated here per the README.** ⚠ **A second archive should be tried before this is treated as settled.**

---

## 🚨 SCOPE GAP CLOSED, 21 September 2026 by S0, at C.I.C. prompting. This node had been reading the front door and missing the workshop.

**Question asked: given we could not verify the cited link, what else about Starling do we not know.** **Answer: their PROTOTYPE CATALOGUE, which this node never mentioned and which overlaps our roadmap more than anything else in the corpus.** **Read live from `starlinglab.org/prototypes/` on 21 September through a browser returning rendered page text.**

**Their own framing of what they do, and it is a positioning contrast worth holding:**

> Instead of developing new technologies, we find new ways to implement proven ones.

> The software, workflows, and methodologies created by Starling Lab are open source, though many of the tools we use in our prototypes are proprietary.

**The catalogue, with the maturity state THEY assign to each. Tags are theirs.**

| Prototype | Their state | Tags |
|---|---|---|
| **Secure Enclave Signing** | **IN DEVELOPMENT + FIELD TESTED, 2021** | Capture, Journalism, Law, History |
| **Companion Secure Enclave Authentication** | **FIELD TESTED, 2022** | Capture, Journalism, Law, History |
| **Authenticated Camera Capture** | **FIELD TESTED, 2022** | Capture, Journalism |
| 5G Network Attestation | FIELD TESTED, 2024 | Capture, Verify, Journalism, History |
| Timestamp Verification | FIELD TESTED, 2022 | Capture, Verify |
| Document Redaction | FIELD TESTED, 2022 | Capture, Verify, Law |
| Authenticated Web Archives | FIELD TESTED, 2022 | Capture, Journalism, Law, History |
| Authenticated Change Tracking | FIELD TESTED, 2022 | Store |
| Distributed Storage | FIELD TESTED, 2021 | Store, Journalism, Law, History |
| Evidence Collection & Consent | FIELD TESTED, 2021 | Store, Law |
| Four Corners WordPress Plugin | FIELD TESTED, 2022 | Verify, Journalism |
| ProofMode Authentication | FIELD TESTED, 2020 | Journalism, Law, History |
| **Radiance Fields** | listed | **SPATIAL** |
| **Still Photogrammetry** | IN DEVELOPMENT, 2023 | **Capture, Law, History** |
| Witness Servers | IN DEVELOPMENT, 2023 | Capture, Journalism, Law |
| Authenticated Attributes | IN DEVELOPMENT, 2024 | Verify |
| Comfy C2PA Signer | IN DEVELOPMENT | |
| SD Card Encryption | PLANNED | Capture, Journalism, Law |

### ⛔ THREE FINDINGS, and the first one constrains what we may say

**1. 🚨 OUR ROADMAP IS THEIR FIELD-TESTED WORK FROM 2021 AND 2022.** **The Constitution lists per-capture signing in the secure element as *Roadmap. Written and unit-tested, not deployed.*** **Starling lists `Secure Enclave Signing` as field tested in 2021 and `Companion Secure Enclave Authentication` as field tested in 2022.** ⛔ **No artifact may present secure-enclave capture signing as frontier work, ours or anyone's.** ⭐ **It tightens the existing rule rather than adding one: claim law already forbids claiming we are first or alone at capture, and this dates the specific mechanism we have not yet shipped to five years before us, in the field, by a named lab.**

**2. ⭐⭐ THEY HAVE A SPATIAL PRACTICE, AND IT IS `indelible.Infrastructure`'s DOMAIN.** **`Radiance Fields` is tagged SPATIAL and `Still Photogrammetry` is tagged Capture, Law and History.** **This is the first mission-kin this corpus has found in the spatial venture's territory rather than in Imagery's.** **The coverage audit already flagged `reconstruction-provenance` as `indelible.Infrastructure` material that no synthesis cites; this is the same gap seen from the outside.** **For whoever scopes Infrastructure, and it should not be forced into the Imagery narrative.**

**3. Their positioning is the inverse of ours and saying so is fair to both.** **They implement proven technologies in new ways and publish the methods open source.** **Our sensor-roots programme is aimed at a layer that does not exist yet.** ⭐ **Neither is better. The distinction is useful because it explains why they are ahead on deployment and why our research direction is not redundant with theirs.**

⚠ **WHAT IS STILL NOT READ: every individual prototype page.** **The catalogue gives names, states and tags only.** ⛔ **Do not characterise any prototype's mechanism from this table; it says what exists, not how it works.** **`Secure Enclave Signing`, `Authenticated Camera Capture` and `Radiance Fields` are the three worth opening first.**

⛔ **No archival snapshot is possible for this page either, for the same reason recorded above: the site is JavaScript-rendered and Wayback captures the shell.** **The reading stands on the browser-rendered text read on 21 September 2026.**

---

## 🚨 ALL EIGHTEEN PROTOTYPE PAGES AND THE PUBLIC CODE, read 21 September 2026 by S0 at C.I.C. direction

**Pages fetched from within the site and read as rendered text; repositories read from the GitHub API.** ⚠ **No archival snapshot is possible for the pages, per the JS-rendering failure recorded above.** **The repository list IS independently checkable at `api.github.com/orgs/starlinglab/repos`.**

### 1. 🚨🚨 They identified OUR unaddressed problem in 2024 and built a mitigation for it

**`5G Network Attestation`, field tested 2024, partners T-Mobile, Deutsche Telekom and Vonage.** **Their problem statement, verbatim:**

> since mobile phones are controlled by the end users, they permit manipulation of all forms of metadata, like GPS spoofers to fake location data. It is not enough for the location data collected by the Starling Capture app to be derived from metadata recorded solely by that mobile phone; it must be cross-referenced against the data signals transmitted and received by GPS, WiFi, cell towers, and/or beacons so that there is third-party attestations that the mobile phone is reporting location data correctly.

> Starling Lab is moving the "trust anchor" from the individual handset to the fixed infrastructure of the 5G network... we enable a new class of "Network Attestations" that treat the mobile carrier as a reputable, independent witness to the capture of digital evidence.

⛔ **That is our gap stated by somebody else, and ours is worse than stated because we PUBLISH the self-reported values.** **Our device grade is self-reported by the capture client, our GPS is self-reported, and blocker 42b records that sovereign captures write those coordinates to a public ledger in plaintext.** ⭐ **A carrier-as-witness design is one answer. There is a live UN submission attached to it, *Authenticity for human rights defenders in remote areas*.** **For 1D and EE, and it bears directly on the threat models.**

### 2. The trust-relocation picture is richer than this corpus recorded, and one item changes a narrative claim

*   🚨 **THEY RUN A CERTIFICATE AUTHORITY.** **Public repository `starling-certificate-authority`, last pushed 10 December 2025.** ⛔ **`NARRATIVE.md` §2.1 describes Starling as a lab whose trust sits in an institution and in integration judgement. That is true and INCOMPLETE: they also operate PKI, which is the same relocation Truepic makes.** **The section should say so.**
*   ⭐⭐ **`Witness Servers`, in development 2024, with Webrecorder, FFDW and Harvard Library Innovation Lab, is a THIRD architectural strategy that §2.1's spectrum does not contain.** **In their words, it exists to *"replicate social trust in digital capture by involving reputable institutions as simultaneous observers of the web"*: a local capture dispatches simultaneous independent crawls to partner institutions, producing *"a multi-perspective record of the same web content at that exact moment."*** **Truepic concentrates trust in one issuer, we try to remove the issuer, and Starling MULTIPLIES independent observers. Three strategies, not two.**
*   **`starling-archives-access-tokens`, MIT, pushed 9 February 2026: a smart contract governing data-access tokens using Lit Protocol.** ⭐ **A direct comparand to Seal, and the same class of dependency our 2.2 names as the key-server operator.**

### 3. Secure-enclave capture, dated and partnered

*   **`Secure Enclave Signing`, 2022, partners HTC and Numbers Protocol.** **Their own honest limit:** *"hardware secure enclaves and similar technology, are not widely included in professional capture devices, or implemented with sufficient firmware that supports these digital signing use cases."*
*   **`Companion Secure Enclave Authentication`, 2020-24, partners HTC, Inside Climate News, Bay City News and Numbers**, tethering a professional camera to a phone's secure enclave, with the stated field problems of *"Wi-Fi connection issues, battery drain, and the technical complexity of managing multiple devices."*
*   **`Authenticated Camera Capture`, 2020-26, partners Canon, Reuters, Adobe CAI and Leica.** **It names the Liar's Dividend explicitly as the harm.**

⭐⭐ **NUMBERS PROTOCOL APPEARS AS A PARTNER ON TWO OF THESE.** ⛔ **§2.1 currently presents Starling and Numbers as separate positions on a spectrum. They are collaborators. Treating them as independent data points overstates how many distinct actors the landscape holds.**

### 4. The spatial work is `indelible.Infrastructure`'s problem, already worked

**`Radiance Fields`, 2024-26:** *"an experimental pipeline for embedding cryptographic provenance into 3D reconstructions using Neural Radiance Fields (NeRF) and 3D Gaussian Splatting (3DGS)"*, which *"anchors specific points in a reconstructed scene back to their authenticated source images, creating a tamper-evident chain of custody that persists through the non-deterministic reconstruction process."*

**Their problem statement is Infrastructure's thesis:** generative-augmented reconstruction *"fill[s] spatial gaps algorithmically, generating plausible geometry, lighting, and texture where no source photograph exists"*, and without a way to separate authenticated from hallucinated data these models *"risk being dismissed in high-stakes environments like courtrooms, newsrooms."*

**`Still Photogrammetry`, 2022-26**, states the same defect plainly: *"integrity and provenance data is lost in the computing that renders the 3D models."* **Case study: Authenticity in XR Spaces for Rapid Documentation in Ukraine.**

⭐ **There is a published paper, *Verifiable Reality*, and a piece by Basile Simon on authenticity in NeRF and 3DGS. Neither is read.** ⛔ **This belongs to whoever scopes `indelible.Infrastructure` and must not be pulled into the Imagery narrative.**
⭐⭐ **And the shape is ours: a non-deterministic transform breaks byte-exact anchoring, and their answer is to anchor components back to authenticated sources. That is the derivative and lineage problem of §2.6 in a different medium.**

### 5. Ledger anchoring, and it reinforces a rule we already hold

**`Timestamp Verification`, 2020-24, names as partners: Hedera, ProvenDB, OpenTimestamps, Numbers Protocol and Solana**, with a NEAR-anchored collection via Numbers Protocol. ⭐ **Claim law already says the ledger is not a differentiator and lists six independent instances. This is more of them, across five further networks, by one lab.**

### 6. The rest, recorded so the catalogue is complete

**`Document Redaction`, 2022, with the Stanford Applied Cryptography Group**, zero-knowledge proofs that redact PII while proving nothing else changed, presented by Trisha Datta and Dan Boneh. **`Authenticated Attributes`, 2024**, metadata as independently verifiable atoms of fact, with a stated problem we have under another name: *"There is no standard way to reference the same image or file across different organizations."* **`Distributed Storage`, 2021-25**, Filecoin, IPFS, Storacha and USC Libraries. **`Evidence Collection & Consent`, 2022**, Signal and Telegram ingestion binding media to documented consent. **`Authenticated Web Archives`**, with Webrecorder and the Internet Archive, plus a whitepaper on admissible web archives. **`Authenticated Change Tracking`, 2022-25**, with Reuters, a tamper-evident audit trail retrofitted into a CMS. **`ProofMode Authentication`, 2022-23**, Guardian Project, Hala Systems, Signal. **`Four Corners WordPress Plugin`, 2022. `Comfy C2PA Signer`, 2025**, signing generative output at the moment of generation. **`SD Card Encryption`, 2022, with Swissbit**, hardware-encrypted cards against seizure.

### 7. ⚠ The open-source claim, checked rather than accepted

**49 public repositories.** **Licences: 25 MIT, 3 GPL-3.0, 2 AGPL-3.0, 1 Apache-2.0, 1 unrecognised, and 17 WITH NO LICENCE FILE AT ALL.**

⛔ **A repository with no licence is not open source; default copyright applies.** **Their claim that *"The software, workflows, and methodologies created by Starling Lab are open source"* is substantially true and is not true of every repository, and `starling-certificate-authority` is one of the unlicensed ones.**

**The live pipeline is `integrity-v2`, Go, MIT, last pushed 21 July 2026, described as the monorepo for the next iteration of their integrity pipeline**, superseding `integrity-backend` and `integrity-preprocessor`, both MIT and last pushed October 2023.

⚠ **NOT read: any source file in any repository.** **This is a metadata reading of the repository list, not a code review.** ⛔ **No claim may be made about what their code does on the strength of this section.**

---

## 🚨 THE CODE AND THE PAPER, read 21 September 2026 by S0. Both were listed as unread above and both are now read.

### A. `Verifiable Reality`, the paper. ⚠ MOVED TO ITS OWN NODE, [[simon-verifiable-reality-nerf-3dgs-2026]], on 21 September 2026. It is a separate work by named authors and an org-site node cannot carry its citation. Summary retained here for continuity; the node is authoritative

**Simon, B., Caronna, M., Żemojcin, M., Szarzyński, P., and Ivanenko, A., *Verifiable Reality: Contrasting Approaches to Photorealistic VR Using NeRF Streaming and Gaussian Splatting Technologies*, Starling Lab for Data Integrity, Stanford and USC, February 2026.** **PDF at `starlinglab.org/wp-content/uploads/2026/02/Verifiable-Reality-Contrasting-Approaches-to-VR-1.pdf`.**

**The question it asks is Infrastructure's question, verbatim:**

> how can a user trust that what they are seeing is a faithful representation of a real place and time, and how can they inspect the history (or provenance) of the data?

**The mechanism, verbatim:**

> Provenance integrity verification was implemented using a multi-ledger approach. This registration of content hashes (or CIDs) creates immutable timestamps and proof-of-existence. We implemented references to AVALANCHE, NUMBERS, ISCN, FILECOIN (for decentralized, content-addressed storage), and emerging standards like C2PA providing a robust chain of verification (or "provenance chain"). This allowed users to **trace any point in the environment back to its original source imagery** and verify capture metadata including location, time, and equipment used.

⭐ **That is component-level lineage as the answer to a non-deterministic transform: do not try to anchor the output, anchor the inputs and keep the path from any output point back to them.** **It is §2.6's derivative problem solved in a different medium, and it is the nearest thing to a worked precedent for the spatial venture.**

🚨 **AND THEY STATE THE OPEN PROBLEM THEMSELVES, which is the most valuable sentence in the paper:**

> the underlying challenge for both is formally documenting the entire pipeline – from C2PA-stamped source images to the processing steps and the final CIDs of the 3D models – in a standardized, verifiable manifest. **Neither NeRF nor GS has an inherent advantage here.**

⭐⭐ **Tracing a point to a source image is solved. Proving what the pipeline did BETWEEN them is not.** **For `indelible.Infrastructure` that is the unclaimed ground, stated as unclaimed by the people furthest into it.**

⚠ **Everything else in the paper is VR engineering and does not transfer**: pixelstreaming from a CUDA render node, low-poly proxy geometry for collision detection, Oculus Quest 2, teleportation navigation to limit motion sickness, and a finding that Gaussian Splatting outperforms NeRF on headset hardware while NeRF can reach higher fidelity with more compute. **Their honest limitation is that complex lighting degrades both, with Gaussian Splatting more robust.**

### B. The pipeline source

**`integrity-v2`, Go, MIT, Linux only, last pushed 21 July 2026.** **Tools in the monorepo: `aa`, `c2pa`, `cid`, `encrypt`, `decrypt`, `export`, `genkey`, `importers`, `nectar`, `pfp`, `preprocessor`, `register`, `relate`, `search`, `set`, `sync`, `upload`, `webhook`.** **External dependencies named in setup: `rclone`, Adobe's `c2patool`, and `w3` for web3.storage.**

🚨 **THE ARCHITECTURAL FACT THAT MATTERS, from their own setup document:**

> Authenticated Attributes is the centerpiece of this pipeline.

**And from that repository's README: it is built on the Hyperbee key-value store, runs as a service with an HTTP API, and setup begins with `openssl genpkey -algorithm ED25519 > signing_key.pem`.**

⭐⭐ **So the authenticity of their metadata rests on a signature from a key the operator of the instance generates and holds.** **That is a conventional relocation, cleanly done, and it is the same shape as every other one in the landscape.** ⛔ **It is NOT a criticism and must not be used as one: our own on-chain context is self-reported and carries no signature at all, so on this axis they have a guarantee we do not.**

⭐ **One component name is worth following: `relate`.** **A tool for relationships between assets is where an archival bond would live if they have built one.** ⚠ **Not opened.**

**A second architectural contrast, recorded without judgement: their pipeline requires a running service, a database and an operator.** **Ours requires a running service for sponsorship and a key server, and requires none for verification.** **Neither is free of services; the services sit in different places.**

⚠ **NOT read: any Go or JavaScript source file, the `relate` tool, the AA `docs/database.md`, and the `starling-certificate-authority` repository, which is one of the seventeen carrying no licence.**
