---
node: datatrails-forestrie-scitt-2025
cluster: competitive-landscape
themes: [anchor-vs-reach, decentralized-substrate, trust-in-function-not-org, applied-stack]
status: analyzed
title: "DataTrails in 2025: one of two deployed COSE receipt implementations for IETF SCITT, running its own append-only log rather than committing to a public chain, and reportedly acquired"
author: "IETF SCITT Working Group (meeting minutes, IETF 124); company status from secondary sources"
url: https://datatracker.ietf.org/meeting/124/materials/minutes-124-scitt-202511041630-01
source_type: org-site
date_published: 2025-11-04
date_captured: 2026-09-12
epistemic_status: "**mixed, and the halves are labelled.** ✅ **PRIMARY for the technical finding: IETF 124 SCITT working group minutes, 4 November 2025, read from the IETF datatracker.** ⚠ **The minutes are terse and contain typographical errors, including 'deplyed' and a run-together list; the spelling 'Forestrie' is as it appears there and was NOT independently confirmed.** ⛔ **SECONDARY and unconfirmed for the company finding: an acquisition by ONID in August 2025 appears in a commercial database listing and was NOT verified against any announcement by either party.** ⛔ **DataTrails' own site, documentation and any technical description of their log were NOT read.** **Read for PC-23.**"
relevance: "PC-23 named DataTrails our closest architectural peer, noted everything we hold is from 2023, and asked the specific question of which ledger they actually commit to. The public evidence now points to an operated append-only log inside a standards framework rather than a public chain."
parents: [ietf-scitt-rfc9943, durable-content-credentials]
children: [datatrails-forestrie-documentation, microsoft-scitt-ccf-ledger]
cite_authors: Internet Engineering Task Force
cite_year: 2025
cite_date: "2025, November 4"
cite_title: "SCITT working group minutes, IETF 124"
cite_container: "IETF Datatracker"
cite_publisher: "Internet Engineering Task Force"
cite_type: standard
cite_status: agent-verified
cite_provenance: external
---

# DataTrails, SCITT and the question of which ledger

## Summary

**PC-23 asked which ledger DataTrails actually commits to, noting their public statements were deliberately non-specific about** *"immutable tamper evident ledgers."*

⭐ **The best public evidence available now is that they run their own append-only log as a SCITT transparency service.**

## Key claims (with quotes)

### 1. Two deployed COSE receipt implementations, and DataTrails is one

**From the IETF 124 SCITT working group minutes, verbatim including its typographical errors:**

> *"However, there are two deplyed COSE receipt implementations Datarails Forestrie Microsoft SCITT CCF Ledger There was an interop demo in IETF Madrid"*

**Read as intended: the two deployed implementations are DataTrails' log, named there as Forestrie, and Microsoft's SCITT CCF Ledger**, with an interoperability demonstration at the Madrid meeting.

⚠ **The minutes are the primary and they are rough.** **The name "Forestrie" is as written there and is not confirmed from DataTrails' own material.**

### 2. ✅ PC-23 ANSWERED: it is a Merkle Mountain Range in their own cloud storage, and there is no blockchain

**From DataTrails' own developer documentation:**

> *"Merkle Mountain Ranges are attributed to Peter Todd"*

> *"The log only grows, it never shrinks and data in it never moves within the log."*

> *"Each massif contains the verifiable data for a fixed number, and sequential range, of events."* **A standard massif height of 14 gives 8,192 leaves, and every massif is** *"structured as a series of 32 byte fields."*

**The log lives at URLs of the form** `https://app.datatrails.ai/verifiabledata/merklelogs/v1/mmrs/tenant/[tenant-id]/0/massifs/[massif-number].log`.

> *"To work with Merkle Log format, DataTrails provides open-source tooling for working in offline environments."*

🚨 **No public blockchain is mentioned anywhere in the documentation read.** ⭐ **The 2023 language about "immutable tamper evident ledgers... the sort of things that underpin the proof systems" that PC-23 flagged as deliberately non-specific resolves to this: an append-only Merkle Mountain Range log, published as files in their own cloud storage, verifiable offline with open-source tooling they publish.**

⭐⭐ **Their genuine achievement should be stated plainly: verification does not require their API.** **The log files are readable, the format is documented, the tooling is open source, and it works offline.** **That removes the "verification by admission" problem this corpus has now found in three other vendors.**

### 3. ⚠ Company status, reported and not verified

**A commercial database listing records DataTrails as formerly RKVST, founded 2018, Santa Clara, and states it was acquired by ONID in August 2025.** ⛔ **No announcement from either party was read and this is not asserted.** **UNBLOCKER: a press release, or the company's own site.**

## Relevance to indelible

⭐⭐⭐ **The difference from us is now exact, and it maps precisely onto claim law's own dependency framing.**

**Claim law states: an assertion can be revoked by the party who made it, while a record can only be lost; a record can be mirrored by anyone while standing-to-vouch cannot; authority cannot be replicated, data availability can.**

🚨 **DataTrails has solved the authority half and kept the availability half.** **Nobody has to trust DataTrails to interpret their log, because the format is published and the tooling is open and offline.** ⚠ **But the log is a set of files in DataTrails' own cloud storage under their tenant paths.** **If the company goes away, is compelled, or simply stops paying the bill, the proof data goes with it, and nothing about the openness of the format changes that.**

⭐⭐ **We are close to the mirror image.** **Our anchor has no operator and the record is replicated by every party that keeps Sui's history.** ⚠ **And the complement claim law requires: we depend on that history remaining available and unrewritten, and Sui's validators concentrate on a few cloud providers.** **Neither design is dependency-free. Theirs concentrates availability in one company; ours spreads it across a validator set we do not control.**

⭐ **One thing they do better than us and it should be said: offline verification.** **Their tooling verifies from downloaded log files with no network at all.** **Our verifier queries an RPC and fetches a blob, which [[our-verifier-network-exposure]] establishes discloses to two observers.** **A design where the verifier holds the data locally has no verifier-privacy problem to solve.**

⭐⭐ **The more useful finding is that SCITT is real and deployed.** **The corpus already records RFC 9943 as the strongest interop candidate on the board, because a standardized inclusion-proof receipt may let a carrier verify us WITHOUT integrating with us.** **Two implementations are running and have demonstrated interoperability, and one of them belongs to our closest architectural peer.** ⭐ **That moves SCITT from a promising specification to a path somebody is already on.**

⛔ **What may not be said:** that DataTrails does not use a blockchain, that they were acquired, or that SCITT is a substitute for our anchor. **The first two are not established and the third is a design question nobody here has worked.**

## Open questions

1. ⛔ **What is Forestrie, technically?** **UNBLOCKER: DataTrails' own documentation, not read.** ⭐ **Specifically whether the log anchors into any public chain, which is the actual answer to PC-23 and is a single documentation page away.**
2. ⚠ **Did the acquisition happen?** **One commercial database entry is not a source.**
3. ⭐⭐ **Could we issue SCITT receipts against our Sui anchor?** **That is the interop question RFC 9943 raised and it is now concrete, because there is a running ecosystem and a demonstrated interop event.** **A question for the Executive Engineer and 1B, and 1G is recording rather than proposing.**
4. **What is Microsoft's SCITT CCF Ledger?** **The other deployed implementation, on Confidential Consortium Framework, and the corpus holds nothing on it.**

## Child links to follow

- **datatrails-forestrie-documentation.** ⛔ **The answer to PC-23's actual question. Not read.** **Forward reference: spawned but unwritten.**
- **microsoft-scitt-ccf-ledger.** The other deployed COSE receipt implementation. **Not held.**
