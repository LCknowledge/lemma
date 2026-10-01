---
node: light-client-privacy-and-pir-2024
cluster: verification-stack
themes: [privacy, design-inputs, anchor-vs-reach, indelible-imagery, verifier-privacy]
status: analyzed
title: "Kotzer and Rottenstreich, Privacy Comparison for Bitcoin Light Client Implementations (AFT 2024): blocker 24 is the light-client privacy problem, it is peer-reviewed, the tradeoff is inherent, and there is a deployed middle option that is not PIR"
author: "Arad Kotzer and Ori Rottenstreich, Technion"
url: https://drops.dagstuhl.de/storage/00lipics/lipics-vol316-aft2024/LIPIcs.AFT.2024.15/LIPIcs.AFT.2024.15.pdf
source_type: academic
date_published: 2024
date_captured: 2026-09-16
epistemic_status: "**Read from the open Dagstuhl LIPIcs PDF and extracted locally with `pdftotext -enc UTF-8`, 2,685 lines.** **Quotations verified present in the extracted text.** ⚠ **Read at abstract, framing and PIR-discussion depth. The privacy metrics, the empirical Bitcoin analysis and the proposed aggregation model were NOT worked through.** ⚠ **It is about BITCOIN light clients. The analogy to a Sui object lookup is 1G's and is argued below rather than assumed.** ⛔ **NOT read: the PIR protocols themselves, OnionPIRv2, WhisPIR, or the TEE-based light client line the paper names and sets aside.**"
relevance: "Blocker 24 records that a default verification discloses which record to the RPC provider and which blob to the aggregator. This is the same problem, studied under its own name in a peer-reviewed venue, with the design space mapped and a cost curve attached. The C.I.C. asked for design inputs for the next sprint; this is the one with an implementable middle option."
parents: [privacy-ledgers-monero-midnight]
children: []
cite_authors: "Kotzer, A., & Rottenstreich, O."
cite_year: 2024
cite_title: "Privacy comparison for Bitcoin light client implementations"
cite_container: "6th Conference on Advances in Financial Technologies (AFT 2024), LIPIcs vol. 316"
cite_type: conference-paper
cite_status: ratified
cite_provenance: external
---

# Light client privacy, and what it gives blocker 24

> ⭐ **BUCKET: `indelible.Imagery`, the shipping verification path. `indelible.Infrastructure` inherits it.**

## 1. Blocker 24 is a named, studied problem

**The paper's own framing, verbatim:**

> To be able to keep track of the updated state of their addresses, light clients rely on full nodes to provide them with the required information. **To do so, they must reveal information about the addresses they are interested in.**

⭐⭐⭐ **That is blocker 24.** **Our `verifyCapture.ts` calls `getObject` against a public RPC, which blocker 24 correctly describes as a direct lookup that names the capture rather than a scan it could hide in.** **A light client asking a full node about an address is the same disclosure with different nouns.**

⚠ **The analogy is 1G's and has a limit worth stating: a Bitcoin light client follows addresses over time, while our verifier makes a one-shot lookup of a known object.** **The disclosure shape is the same; the frequency and the linkability over time are not, and our one-shot case may be the easier one.**

**And the tradeoff is inherent, not an implementation defect:** the paper studies *"the inherent privacy-communication tradeoff"*. ⛔ **There is no free fix. Every option buys privacy with bandwidth.**

---

## 2. ⭐⭐⭐ The design menu, and the middle option is the design input

**The paper compares implementations and positions PIR against them.** **PIR protocols *"allow clients to query a server and retrieve data"* without revealing which item, and the paper compares to *"a PIR light client, which provides maximal privacy"*, finding that *"PIR light clients achieve similar privacy as Trivial, having a much lower communication overhead."***

**Where Trivial means download everything: perfect privacy, worst bandwidth.**

| option | what it does | what it costs |
|---|---|---|
| **Direct lookup** | name the record to the RPC | **what we do today.** Full disclosure |
| **SPV-style filters** | a filter that matches a superset | leaks, studied and quantified in this paper |
| **Neutrino-style** | server sends compact filters, **client matches LOCALLY** | more bandwidth, materially better privacy |
| **PIR** | query without revealing which item | **maximal privacy, far less bandwidth than Trivial** |
| **Trivial** | fetch everything and filter locally | maximal privacy, maximal bandwidth |
| TEE-based | named by the paper and explicitly set aside | not analysed here |

🚨 **THE SPRINT-LEVEL DESIGN INPUT IS THE MIDDLE ROW AND IT REQUIRES NO NEW CRYPTOGRAPHY.** **The Neutrino pattern is: do not ask the server which record you want. Fetch a range or a filter and do the matching on the client.** **It is deployed, it is ordinary engineering, and it converts a named lookup into a set membership the server cannot resolve.**

⭐⭐ **Applied to us that is a question about query shape rather than about protocol design: can a verifier fetch a window of anchor events and match locally, instead of calling `getObject` on a known id?** ⛔ **Whether Sui's RPC surface supports that economically is an EE and 1B question and 1G has not checked.**

⚠ **And it only addresses one of our two observers.** **Blocker 24 names the RPC AND the Walrus aggregator, correlatable within one verification.** **Local filtering hides which anchor was checked; the blob fetch by blob id still names the blob.** ⛔ **The aggregator half needs its own answer and this paper does not supply one.**

---

## 2b. ✅ FP-5, 16 September 2026: PIR now has NUMBERS, and they are better than expected

**The audit flagged that this node was a map with no cost figures. OnionPIRv2 (IACR ePrint 2025/1142) was downloaded and extracted locally, 544 lines.**

**Its own abstract, verbatim:**

> OnionPIRv2 achieves **3.7x response overhead for 3 KB entries** and up to **1372 MB/s server computation throughput** in our evaluation.

⭐⭐⭐ **A 3.7x response overhead on a small entry is a very low price for removing a disclosure.** **Our verification fetches a small object, so the response-size cost of hiding WHICH object would be close to negligible.**

🚨 **AND THE REAL COST IS NOT IN THAT SENTENCE, so it has to be said plainly.** **Single-server PIR requires the server to process the ENTIRE database for every query, because any item the server did not touch is an item it knows you did not want.** ⛔ **So the cost is server computation LINEAR IN DATABASE SIZE, and 1372 MB/s is the throughput at which that linear work is done.** ⚠ **A rough orientation rather than a figure: at that throughput a one-gigabyte database implies on the order of a second of server work per query.**

⭐⭐ **Which reframes the design question usefully.** **The question is not "can we afford PIR" but "how large is the set we need to hide a query within."** **Hiding one capture among a day's captures is a different cost from hiding it among all captures ever made, and that is a design choice rather than a cryptographic constraint.**

⚠ **Also noted and NOT read: the field is moving fast, with Spiral, HintlessPIR, YPIR, WhisPIR and Respire all named in the recent literature as competitive, and Respire reporting a 3.4 to 7.1x reduction in total communication for batch queries.** ⛔ **Any number here dates quickly.**

⭐ **And an adjacent paper worth its own read: *Peer2PIR: Private Queries for IPFS*, which is the same problem for content-addressed storage.** ⛔ **Unread, and it is the closest analogue to blocker 24's SECOND observer, the Walrus aggregator, which none of this addresses.**

---

## 3. What this does not settle

⛔ **PIR's concrete cost for our shape of query is not established here.** **The paper's comparison is for Bitcoin light clients over time; we have a different access pattern.**
⛔ **The TEE-based option is named and set aside by the authors, and given everything this corpus holds about attested hardware, that is not an option we should reach for without a very careful look.**
⚠ **Nothing here changes what we may claim.** **Blocker 24 stands: a default verification discloses to two observers, and no artifact may present us as clean on verifier privacy.**

## Connections

- **Blocker 24**, whose read-side half this maps.
- **[[privacy-ledgers-monero-midnight]]**, which established that the write side and read side are different problems.
- **VIDA's DNS request-relay property**, already in the corpus, which is the same relay intuition from a competitor.
- ⛔ **Unread: OnionPIRv2, WhisPIR, and the PIR protocols themselves.**
