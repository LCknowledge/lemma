---
node: privacy-ledgers-monero-midnight
cluster: network-ecosystems
themes: [network-ecosystems, privacy, anchor-vs-reach, indelible-imagery, lemma-open-research]
status: analyzed
title: "Monero stealth addresses and Midnight's dual-state ledger: the write-side exposure in blocker 42 has a deployed, decade-old answer, and the read-side exposure in blocker 24 does not. They are two different problems and only one of them is solved"
author: "Monero Project; Midnight Foundation"
url: https://www.getmonero.org/resources/moneropedia/stealthaddress.html
source_type: org-site
date_published: "Monero stealth addresses in production since 2014; Midnight page read 2026-09-15"
date_captured: 2026-09-15
epistemic_status: "**Both read from the projects' own documentation, through a fetcher.** 🚨 **RETRIEVAL CAVEAT under the rule taken on 15 September: these are WEB PAGES and could not be extracted and searched locally the way a PDF can. Quotations are attributed to the pages AS READ and are not independently verified.** ⛔ **Read at the level of a definition page and a product landing page. NOT read: the Monero cryptography (CryptoNote, RingCT, ring signatures) in any technical depth, Midnight's technical documentation or whitepaper, and any independent analysis or attack literature on either.** ⚠ **Monero in particular has a substantial adversarial literature on transaction-graph analysis that this node does NOT cover and that would have to be read before any design rested on it.**"
relevance: "Proposal F's F1 group, and the highest-value question in the cluster: does anything in a privacy-by-design ledger answer blocker 24 or blocker 42, our two recorded and unanswered exposures? The answer separates the two blockers in a way we had not previously separated them."
parents: []
children: []
cite_authors: "Monero Project"
cite_year: 2026
cite_title: "Stealth address (Moneropedia)"
cite_publisher: "Monero Project"
cite_type: webpage
cite_status: unverified
cite_provenance: external
---

# Privacy ledgers against our two exposures

> ⭐ **BUCKET: `indelible.Imagery` most directly, since both exposures are in the shipping capture and verification path, and Lemma open research because the mechanism question is architectural rather than product-specific.**
> ⛔ **BLOCKER 23 BINDS THIS NODE HARDEST. Nothing here is a shortlist, an integration plan or an architecture decision. 1G maps; EE and 1B decide.**

## 1. 🚨 The finding: our two exposures are not the same problem, and only one has an off-the-shelf answer

**This corpus records two privacy exposures against our own architecture, both found by reading our own source code.**

| | what it is | side |
|---|---|---|
| **Blocker 42** | **What we publish on chain is permanent and unstrippable**, in the field set privacy researchers name as the tracking surface. **`creator: address` survives both the standard and the sovereign path**, linking every capture from one account | **WRITE side** |
| **Blocker 24** | **A default verification discloses WHICH RECORD to the RPC provider and WHICH BLOB to the aggregator operator**, correlatable inside one verification | **READ side** |

⭐⭐⭐ **They had been carried together as "privacy exposures". They are a disclosure problem and a query problem, and the mechanisms that address them are different families.**

---

## 2. The write side has a deployed answer that is twelve years old

**Monero's own definition, as read:**

> Stealth addresses are an important part of Monero's inherent privacy. They allow and require the sender to create random one-time addresses for every transaction on behalf of the recipient.

**And what it achieves:** a recipient publishes a single address while **all incoming payments are directed to unique addresses on the chain that cannot be connected to the published address or to each other.**

⭐⭐ **That is precisely the mechanism blocker 42 hypothesised, written down before we knew it had a name and a deployment: "A per-capture or stealth address would break the linkage."** **It is not a research direction. It is production infrastructure with a long adversarial literature behind it.**

**Midnight approaches the same side differently**, describing a **"dual-state ledger"** that **"uses ZK proofs to have a public, on-chain state and a local, private state interact with each other"**, with the goal to **"protect all user data and disclose only what's necessary, when it is necessary."**

⭐ **Read against our own `Capture` object, which publishes GPS latitude, longitude, altitude and accuracy, accelerometer axes, compass heading, session id, device key, provenance grade and creator address permanently and in the clear**, selective disclosure is the shape of the answer to blocker 42's substantive half, as stealth addressing is the shape of the answer to its identifier half.

🚨 **AND THE OBSTACLE IS NOT TECHNICAL, WHICH IS THE ACTUAL FINDING.** **Blocker 42 already stated the tension and this node confirms the mechanism exists to trigger it: a per-capture or stealth address breaks the linkage, and it also breaks any property a carrier wants that depends on establishing that two captures came from the same claimant.** ⛔ **That is a product and underwriting decision, not a cryptography decision, and it belongs to the C.I.C. with 1D and S3.**

---

## 3. 🚨 The read side is NOT answered here, and it is worth being exact about why

**Neither page addresses query privacy.** **Midnight's page, as read, does not address metadata or transaction-graph privacy at all: it describes hiding transaction contents and user identity, not who is looking things up.**

⚠ **AND A SECOND, DEEPER READ OF MIDNIGHT ON 16 SEPTEMBER CONFIRMED IT RATHER THAN CHANGING IT.** **Its developer documentation describes a dual-state model where public state is *"traditional blockchain data stored on-chain, visible to all network participants"* and private state is *"encrypted data stored locally by users, never exposed to the network"*, with users computing locally and submitting *"a zero-knowledge proof of this computation"* plus *"any intended public outputs"*, which validators verify in *"only milliseconds."*** ⭐ **Selective disclosure is described as *"the ability to prove facts about data without revealing the data itself."*** 🚨 **TWO SEPARATE DOCUMENTATION PAGES, ASKED DIRECTLY, DO NOT ADDRESS TRANSACTION-GRAPH OR METADATA PRIVACY.** ⚠ **Two pages is weaker evidence than a grep over a whitepaper, and it is recorded as an absence from what was read, not as a property of the system.** **The documentation also notes *"optional compliance mechanisms"* for regulated entities, which is a disclosure exception worth knowing about before anyone treats the privacy model as absolute.**

⛔ **Blocker 24 is about the observer of a LOOKUP.** **When a verifier resolves a capture, the RPC provider learns which object was queried and the aggregator learns which blob was fetched.** **Stealth addressing does not help: the record still has to be found, and finding it is the disclosure.**

⭐⭐ **The corpus already holds the shape of the answer and it comes from a competitor, not from a ledger.** **Krawetz's VIDA puts keys in DNS, and "DNS uses a request-relay architecture, so the authoritative DNS provider never knows who is doing a lookup."** **The family is relay and oblivious retrieval, not confidential transactions.** ⚠ **Private information retrieval is the obvious formal name for it and this corpus holds nothing on PIR.** ⛔ **Recorded as the gap, not proposed as a design.**

---

## 3b. 🚨🚨 FP-3, 16 September 2026: the attack literature was read, and it argues AGAINST the recommendation this node made

**The audit ranked this the third-highest risk on the board, because section 2 put stealth addressing forward as the deployed answer to blocker 42's identifier half WITHOUT having read the attacks on Monero. Those attacks have now been read.**

**Möser, Soska, Heilman, Lee, Heffan, Srivastava, Hogan, Hennessey, Miller, Narayanan and Christin, *An Empirical Analysis of Traceability in the Monero Blockchain*, PETS 2018. Downloaded and extracted locally, 1,527 lines.**

**Verbatim:**

> about **62% of transaction inputs with one or more mixins are vulnerable to "chain-reaction" analysis**, that is, the real input can be deduced by el[imination]

> Most Monero transaction inputs **(64.04% of all transaction inputs) do not contain any mixins at all** ("0-mixin transactions")

> **Most Monero transaction inputs prior to February 2017 contain deducible mixins, and can be traced to prior transactions via analysis**

⚠ **THE FAIR READING FIRST, because this is not a hit piece on Monero.** **These attacks target a historical protocol configuration that permitted zero-mixin transactions and small rings. Monero responded with protocol changes raising the minimum ring size, and the corpus's own search surfaced MRL-0004 recommending minimum 3 and then 5.** ⛔ **This node does NOT claim Monero is traceable today, and no such claim was read.**

🚨🚨🚨 **AND THE LESSON THAT MATTERS TO US IS NOT ABOUT MONERO AT ALL.**

**Records already published became traceable LATER, through better analysis, against a protocol that had already accepted them.** **The privacy of a transaction was not settled when it was written; it was settled retroactively by what analysts figured out afterwards.**

⛔ **THAT IS A DIRECT CAUTION AGAINST THIS NODE'S OWN SECTION 2, and it follows from blocker 42's own finding.** **What we publish on chain is PERMANENT AND UNSTRIPPABLE.** **So any privacy mechanism we adopt is one whose failure would be RETROACTIVE AND UNFIXABLE: every record already written stays written, and a later heuristic unwinds all of them at once.**

⭐⭐ **The design consequence, and it sharpens rather than cancels the earlier finding.** **A privacy mechanism that works by CONCEALMENT AMONG DECOYS degrades as analysis improves. A mechanism that works by NOT PUBLISHING THE FIELD AT ALL does not.** ⭐ **Which argues that for permanent records, Midnight's direction, keeping data off-chain and publishing only a proof, is structurally safer than Monero's direction, publishing data obscured among alternatives.** ⚠ **Stated as a structural argument by 1G, NOT as a cryptographic result, and it needs someone qualified before it goes near a design.**

⛔ **And the simplest option remains the one blocker 42 already implies: publish less.** **Sovereign mode already publishes materially less than the standard path. Nothing beats a field that was never written.**

---

## 4. What may and may not be said

⛔ **No artifact may claim we are aligned with, partnered with, building on, or evaluating Monero or Midnight.** **We have read two web pages.**
⛔ **No artifact may imply our architecture currently offers stealth addressing or selective disclosure. It does not.**
⭐ **What may be said, and it is stronger than silence: the sovereign path, which is on by default, publishes materially less than the standard one, and the remaining exposure is documented rather than hidden.**
⚠ **And the honest complement: a mechanism existing in another network is not a mechanism we have. Sui is not Monero.** ⛔ **Whether any of this is portable to our substrate is an EE and 1B question that this node does not touch.**

## Connections

- **Blockers 24 and 42**, which this node separates into a read-side and a write-side problem for the first time.
- **VIDA's DNS request-relay property**, already in the corpus, which is the read-side family.
- **[[world-privacy-forum-c2pa-review-2025]]**, which named the tracking surface our `Capture` object publishes.
- ⛔ **Unread and owed: Monero's cryptography and its adversarial transaction-graph literature; Midnight's technical documentation; anything at all on private information retrieval.**
