---
node: f4-the-graph-and-data-foundation-2026
cluster: network-ecosystems
themes: [decentralized-substrate, consent, capture-provenance]
status: analyzed
title: "Proposal F4: The Graph's indexers and the Data Foundation (formerly Story) on their own documentation, November 2026"
author: "The Graph (documentation); The Data Foundation (datafdn.org)"
url: https://github.com/graphprotocol/docs
source_type: org-site
date_published: 2026-11-23
date_captured: 2026-11-23
epistemic_status: "**Primary, each organization's own pages, fetched 23 November 2026.** (1) **The Graph:** `graphprotocol/docs` at `413669deb8`; read: the Indexing overview's sections on stake, proofs of indexing, allocations and disputes (the operator tooling reference skimmed), the Upgrade Indexer page in full, and the Graph Horizon overview. (2) **The Data Foundation:** datafdn.org's home page (sha256 prefix d595e91968c2f6f5), its post *We're becoming The DATA Foundation* (88cdb5ad8da6eaf0) and its FAQ (f0f1cb0e400979ed), read in full as rendered. **The post's page carries two dates (25 June and 23 September 2026); which is its publication date is not resolved.** The September read was blocked (HTTP 403); it opened now. **The Data Foundation pages are a token project's own marketing:** claims such as *tamper-proof* and billions of records are its statements, not verified; Trace was not queried. Quotations machine-checked against the extracted texts."
relevance: "Proposal F4: who holds an index or registry, what happens to a record when its keepers stop, and what such a registry proves. The Data Foundation is also a consent-and-provenance registry for human-contributed AI data, which bears on PC-64, and it is moving onto Walrus, the ventures' own storage layer."
parents: [network-ecosystems-map-2026]
children: []
cite_authors: "The Graph"
cite_year: 2026
cite_title: "The Graph documentation: Indexing overview"
cite_container: "GitHub"
cite_url: "https://github.com/graphprotocol/docs"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); the repository commit fixes the version read"
cite_status: agent-verified
cite_provenance: external
---

# Proposal F4: The Graph and the Data Foundation

## Summary

**F4 asked who holds the index and what happens to a record when they stop.**

**The Graph's answer is staked, disputable indexers, and a foundation as the fallback.**
- An index is derived data: a proof of indexing is a digest of the entity-store transactions for a subgraph up to a block.
- Indexers stake GRT, and it can be slashed (at most 10%) through disputes raised by "Fishermen".
- An allocation whose proof goes stale for 28 days can be force-closed by anyone.
- The Graph Foundation runs an "Upgrade Indexer" so new subgraphs are served at once. It auto-prunes history and supports no time-travel queries.
- **No page read guarantees that someone keeps serving a given index.** Curation signal attracts indexers.

**The Data Foundation is Story Protocol, renamed after its IP-licensing thesis met resistance.** It now runs **Trace**, a public registry of human-contributed AI training data. Each record carries:
- a content hash;
- signed consent;
- versioned license terms;
- payment status;
- a lifecycle log.

The data itself is kept confidential. **Its FAQ says it is moving to Sui, with Walrus as its storage layer.**

## Key claims (with quotes)

**The Graph.**
- *"A Proof of Indexing (POI) is a cryptographic proof that an Indexer has correctly indexed a subgraph deployment up to a given block."*
- Stake *"can be slashed if Indexers are malicious and serve incorrect data to applications or if they index incorrectly."* *"Slashing parameters are now flexible, with a maximum cap of 10% (the recommended default is 2.5%)."*
- *"The Upgrade Indexer is a specialized Indexer operated by The Graph Foundation."* *"All Subgraphs on the Upgrade Indexer are auto-pruned."*

**The Data Foundation.**
- The pivot: *"Story is becoming The DATA Foundation, $IP becomes $DATA, Story Network becomes DATA Network."* Why: *"companies behind the most valuable music, games, and brands guard their most valuable IPs jealously"*.
- The claim: *"Billions of human-contributed records now have a tamper-proof provenance trail."*
- What a Trace record holds: *"content hash, signed consent, versioned license agreements, payment status, compliance details, and a complete lifecycle log"*. *"Contributor identities remain fully anonymized. The data itself remains confidential."*
- Authenticity screening is claimed, not described: *"Poseidon screens out content that is scraped, synthetic, or altered, so only real human data moves through."*
- An interest to weigh: *"Avi Patel, Kled's founder and CEO, is joining the Foundation as Chief Data Officer."* Kled is the marketplace supplying most of the records.
- The move: *"Trace will integrate with the Sui ecosystem, with Walrus serving as its decentralized storage layer."* *"Walrus is expected to become the default storage layer for DATA Foundation applications within the coming months"*.

## Relevance to indelible

- **F4 answered: an index is not where a record lives.** The Graph's index is derived from chain data and rebuildable by whoever indexes it (R1's inference from what a POI is; no page read states rebuild guarantees). Service of any one index is guaranteed by no one. **A record anchored by hash survives its indexers; a record reachable only through an index does not.** That confirms the September map's pointer-versus-hash finding ([[network-ecosystems-map-2026]]).
- ⭐ **The Data Foundation is the nearest existing instance of PC-64's consent and contribution chain**, built for AI training data:
  - hash, signed consent, versioned license, payment and lifecycle log per record;
  - contributors paid in stablecoins;
  - data kept confidential.

  R1's reading against `corpus/syntheses/PC64_RESPONSE_TO_COBUILD.md`:
  - **what is shown:** a registry design;
  - **what is not shown:** how consent is captured or withdrawn, whether contributors hold their own records, and how "authenticity" screening works;
  - **governance:** its marketplace partner's founder sits in the Foundation's leadership. That is the concentration-of-power risk PC-64's deliverable 7 names (whoever records contribution).

  **Worth reading at Trace itself before CoBuild treats it as a model.**
- **It joins the ventures' own stack.** A consent-and-provenance registry moving onto Sui and Walrus is a neighbor, a possible partner or a competitor on the same substrate. R1 records the fact and makes no recommendation. **Its "tamper-proof" claim is the C6 Casey says does not exist** ([[casey-error-uncertainty-digital-evidence-2002]]). A hash-anchored receipt is tamper-evident at best, and only for the hash.
- **Its pivot is evidence too.** Permissionless licensing of high-value IP met owners' wish to keep control. That bears on the CRC's patent commons (Priority 2) as a market signal, not a finding about commons.

## Open questions

- Trace itself (trace.datafdn.org) and the Confidential Data Rails documentation, not read: what a receipt contains on chain, how consent is withdrawn.
- The Graph's Arbitration Charter (GIP-0085) and whether any party is obliged to keep an index served.
- The date of the rename post.
- Proposal F6 (Near), not walked.

## Child links to follow

- https://trace.datafdn.org ; the Data Foundation's documentation (linked as Confidential Data Rails).
- GIP-0085, Graph Horizon Arbitration Charter (`graphprotocol/graph-improvement-proposals`).

```refs
- key: data-foundation-becoming-2026
  authors: The Data Foundation
  title: We're becoming The DATA Foundation
  year: 2026
  publisher: The Data Foundation
  url: https://datafdn.org/blog/were-becoming-the-data-foundation
  type: webpage
  status: agent-verified
- key: data-foundation-faqs-2026
  authors: The Data Foundation
  title: FAQs (DATA joins the Sui stack)
  year: 2026
  publisher: The Data Foundation
  url: https://datafdn.org/faqs
  type: webpage
  status: agent-verified
```
