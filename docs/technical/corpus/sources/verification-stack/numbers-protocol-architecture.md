---
node: numbers-protocol-architecture
cluster: verification-stack
themes: [capture-provenance, indelible-positioning, decentralized-substrate, public-goods-governance, anchor-vs-reach, trust-in-function-not-org]
status: analyzed
title: "Numbers Protocol, full architecture teardown and the 2026 agent-provenance repositioning"
author: Numbers Protocol
url: https://docs.numbersprotocol.io/introduction/faq/why-numbers-mainnet-is-permissioned/
source_type: org-site
date_published: "ongoing; docs read at 2026-07-30, weekly summaries current to 2026-07-24"
date_captured: 2026-07-30
epistemic_status: primary vendor documentation, read directly (docs site, FAQ, whitepaper site, ProofSnap product page, weekly summaries). Capability claims are promotional and unaudited by us; governance and token facts are quoted from their own docs and are therefore strong. No code or contract audit performed.
relevance: deepens [[truepic-numbers]] on the Numbers half, the closest architectural sibling. Establishes where their trust root actually sits (app-layer, not sensor-layer), and documents a governance structure that is a live instance of the operating question (public good vs site of extraction).
parents: [truepic-numbers]
children: [c2pa-content-credentials, puf-sensor-securing-physical-measurements]
cite_authors: Numbers Protocol
cite_title: Numbers Protocol documentation
cite_publisher: Numbers Protocol
cite_type: webpage
cite_status: ratified
cite_archived: "https://web.archive.org/web/20260921161153/https://docs.numbersprotocol.io/introduction/faq/why-numbers-mainnet-is-permissioned/"
cite_archived_date: 2026-09-21
cite_provenance: external
---

# Numbers Protocol, architecture teardown and the 2026 repositioning

## Summary

The deep read behind [[truepic-numbers]], which captured Numbers only at bracket level. Numbers has **repositioned during 2026** from media authentication toward *commerce provenance for AI agents*, tagline now "Provenance Infrastructure for human & AI." Their stack is real, shipped, and standards-leading. Two structural facts matter for indelible: the trust root sits **in the app, not at the sensor**, and the chain is **permissioned by its issuer** with pay-to-participate governance.

## Key claims (with quotes)

### Architecture

- Chain: Numbers Mainnet "Jade," an L1 **built on Avalanche Subnet**, chain ID **10507**, NUM as gas. Supersedes earlier IOTA and Avalanche C-chain work.
- Data model: **Nid** (content ID), **Commit** (git-like history), **AssetTree** (metadata). Storage is hybrid: *"Every registered content file should have its own assetTree file in IPFS"*, with only *"The IPFS Cid of the assetTree file ... as well as its Sha256 and Signature"* held on-chain.
- Commits are **permissionless**: *"Everyone can make commits for the digital media file in order to provide the full and decentralized history of it"*, with filtering to distinguish owners, creators and verified sources.
- Standards: they authored **ERC-7053** ("Interoperable Digital Media Indexing") and emit **C2PA** Content Credentials readable in Adobe's and Microsoft's authenticity interfaces. ISO 27001 certified.

### The 2026 repositioning (new since the July 22 capture)

- **ProofSnap**, a free iOS camera app distinct from Capture Cam: *"Photos and videos are sealed at the moment of capture with C2PA Content Credentials and an ERC-7053 on-chain receipt."*
- **x402 (HTTP-402)** micropayments in USDC.n, so an AI agent's payment becomes part of the asset's provenance trail: *"AI systems can pay, and everyone gets a receipt that becomes part of the asset's provenance trail."*
- **Witness Nodes**: a *"NUM-staked third party that attests to real-world events"*, with slashing.
- Thesis from their 24 Jul 2026 summary: agent identity is valuable only when verifiable across system handoffs. *"A reusable receipt is better than a persuasive screenshot."*
- Partnerships named: Wager Predict (prediction markets), PyroImage (licensing over x402).

### Where the trust root sits (the load-bearing finding)

- ProofSnap *"Sign[s] locally on your phone."* Nothing in the Capture or ProofSnap documentation mentions hardware attestation, secure enclave, App Attest, DeviceCheck, or Play Integrity.
- GPS, identity and metadata fields are **opt-in per capture**.
- Their own product page concedes the limit: time and place verification *"relies on optional GPS and trusted timestamps, not independent verification of actual capture conditions."*

### Governance and token facts (quoted from their docs)

- **Permissioned chain, no timeline to change it:** *"Numbers Mainnet is a permissioned public chain, and our ultimate goal is to make it permissionless. However, at this early stage, we have implemented this restriction to protect our ecosystem from being overwhelmed by unrelated contracts."* Live since December 2022.
- **Control is a stated design goal.** Their "Why Numbers needs its own blockchain" answer lists flexibility, business collaboration (partners join as validators), stability, and *"greater control over the network and its governance. This includes the ability to set policies and rules and manage disputes."*
- **Governance is priced.** Voting requires a CAPTCH-A NFT at Snow tier or above and is cast by **burning NUM** on a quadratic curve (1 NUM = 1 vote, 9 NUM = 3 votes). Proposing requires staking **5,000 NUM, burned if the proposal is rejected**.
- **Allocation** (1B total): team and advisors 15%, pre-listing partners and consultants 1.5%, private sale 17.51%, public sale 3.19%, user reward and staking 27%, ecosystem 25.3%, liquidity 10%, marketing 0.5%.
- On C2PA they are explicitly complementary, not competitive: *"Our API enables seamless integration by allowing users to upload files to the decentralized web, inject C2PA metadata, and establish blockchain provenance all at once."*

## Relevance to indelible

**1. They are at position 1 of the sensor-roots spectrum, and so are we.** [[puf-sensor-securing-physical-measurements]] sets out three positions: app above OS, in-sensor/ISP signing, and PUF sensor. ProofSnap is position 1 without even a stated TEE dependency, so it is app-layer signing of whatever bytes the OS hands it. **indelible today is also position 1**, as that node concedes. This is a shared weakness, not a differentiator, and any pitch that implies otherwise fails the Honesty Floor. The differentiator is *direction of travel*: the sensor-roots cluster is a research programme aimed at position 3, and nothing in Numbers' documentation suggests they are working the physical layer at all. Their trajectory is upward into licensing, payments and agent identity; ours is downward into the transduction event.

**2. Keep B3 and B6 separate here, as everywhere.** A ProofSnap credential on a photograph of a 4K monitor is fully valid. That is B6, the analog hole, and it is **not** closed by the sensor-roots direction either. What position 3 addresses is B3, injection between sensor and signature. Stating the monitor attack as *our* differentiator would be exactly the overclaim the root node warns against.

**3. The UX critique in the current vertical positioning is now stale and must be retired.** Existing messaging describes Numbers as "complicated, unfriendly user blockchain processes." ProofSnap is free, iOS-native, works offline, and is marketed as proof *without the crypto learning curve*. They solved the complaint. Worse, the critique attacks decentralized storage and on-chain notarization, which indelible also uses, so it is an own-goal as well as an inaccuracy.

**4. The real differentiation is governance, and their own documentation supplies the evidence.** A verification network whose chain is permissioned by its issuer, whose stated rationale for owning the chain includes control over policies and disputes, and whose governance requires burning tokens to vote and staking 5,000 NUM to propose, is a system you must trust its operator to run. That recreates the problem verification exists to solve. This is the operating question with a named instance and a paper trail, and it is a much stronger and more defensible line than any UX or architecture complaint. It also connects to `trust-in-function-not-org`: their trust rests on the organisation, ours is supposed to rest on the function.

**5. Honest credit where due, and it is substantial.** They are shipped and indelible is not: free consumer app on iOS, Android app, Chrome extension, SDK, public verification engine and API, an adopted Ethereum standard they authored, ISO 27001, named commercial partners. The x402 provenance-as-payment-receipt idea is genuinely novel and nobody else is executing it. `STATUS` records indelible as built but not deployed at scale. On deployment this is not close, and [[truepic-numbers]]'s standing instruction against "no one else does this" claims holds with more force after this read, not less.

**6. Layer separation reframes the relationship.** Numbers is building *above* the credential: indexing, discovery, licensing, agent payment rails. The sensor-roots programme is *below* it: whether the capture had physical origin at all. Both sit on C2PA, as does indelible by its own commitment. They are plausibly a downstream consumer of what a position-3 anchor would prove, rather than a rival for the same ground.

## Open questions

- Does the Capture SDK's "Asset Signature Verification" path use platform attestation (App Attest / Play Integrity) without saying so in marketing? Absence from a product page is not absence from a build, and this decides how thin the position-1 gap really is.
- Witness Nodes attest to "real-world events." What is the actual attestation mechanism, and is it a social/staking claim rather than a physical one? If social, it is reach dressed as anchor and should be named as such.
- AssetTree lives in IPFS. What is the pinning guarantee? If a pin drops, the metadata is gone and only the on-chain hash remains, which is a liveness dependency their permanence framing does not address.
- Their threat-model documentation does not address private-key compromise, witness collusion, or oracle failure. Is there a non-public security document?
- Does permissionless *commit* plus permissioned *chain* create a spam or reputation-poisoning surface on the commit layer?
- Their 2028-facing agent-provenance pivot overlaps the treaty/agent-verification ladder in `treaty-verification-hardware-cluster`. Are they climbing the same staged ladder from the commercial end?

## Child links to follow

- Capture SDK asset-signature-verification docs (`docs.captureapp.xyz`), decides Q1 above, the highest-value branch
- ERC-7053 specification text
- x402 / HTTP-402 specification and the USDC.n bridge
- C2PA, the shared standard beneath both → [[c2pa-content-credentials]]
- The physical-layer contrast case → [[puf-sensor-securing-physical-measurements]]

---

## ⚠ Source-page repair, 21 September 2026 by S0

**This node quoted a documentation SITE and recorded only its entry point, so no quotation in it could be traced to the page that carries it.** **Found when the archival-snapshot check failed: the Wayback capture of `introduction/` is a real page and contains none of the quoted sentences, because they are on other pages of the same site.** ⭐ **A human following the old link would have failed the same way, which makes this a citation defect rather than an archiving one.**

**Located exactly, via the site's own generated search index (`/search/search_index.json`, 879 documents), rather than by guessing at URLs:**

| Quotation | Page |
|---|---|
| *"Numbers Mainnet is a permissioned public chain..."* | `introduction/faq/why-numbers-mainnet-is-permissioned/` ⭐ **now the node's `url`** |
| *"greater control over the network and its governance. This includes the ability to set policies and rules and manage disputes."* | `introduction/faq/why-numbers-needs-its-own-blockchain/` |

⛔ **Both are load-bearing in `NARRATIVE.md` §2.1, which is why they were the two chased first.** ⚠ **The remaining quotations in this node, on the data model, ProofSnap, x402, Witness Nodes and the token allocation, have NOT been individually traced to their pages.** **The method above takes about a minute per quote and is the way to do it.**
⚠ **No archival snapshot exists for either page and Save Page Now is rate-limited, so snapshots are owed.**

```refs
- key: numbers-why-own-blockchain
  authors: Numbers Protocol
  title: Why Numbers needs its own blockchain?
  container: Numbers Protocol Documentation
  type: webpage
  status: agent-verified
  url: https://docs.numbersprotocol.io/introduction/faq/why-numbers-needs-its-own-blockchain/
```
