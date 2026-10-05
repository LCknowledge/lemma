---
node: bentley-itwin-imodelhub-changeset-ledger
cluster: spatial-data-vendors
themes: [capture-provenance, anchor-vs-reach, trust-in-function-not-org, decentralized-substrate]
status: analyzed
title: "Bentley Systems, iTwin platform documentation (iModelHub and the iModels API): an infrastructure digital twin's history is kept as a linear chain of changesets, each identified by 'a hash value based on the contents of ChangeSet file and its parentId', held by Bentley's iModelHub as 'an immutable ledger of all changes'; the hash chain makes history tamper-evident, but the ledger, the record of who changed what, and the means to check it sit with one vendor"
author: "Bentley Systems (iTwin.js and iTwin Platform developer documentation)"
url: https://www.itwinjs.org/learning/imodelhub/
source_type: org-site
date_published: 2024-06-13
date_captured: 2026-10-04
epistemic_status: "**A vendor's developer documentation.** Three pages read in full, **all through the r.jina.ai reader because itwinjs.org refused direct connections from this environment**: (1) 'iModelHub - The Backbone for iTwin.js Applications' (sha256 of reader output `78e0519fe4d816e6`); (2) the ChangeSet class reference, imodeljs-clients v1 API, and its `id` property page ('Last Updated: 13 June, 2024', used as `date_published`; sha256 of the `id` page output `58b027d4caef2820`); (3) the iTwin Platform iModels API 'Create iModel Changeset' operation (developer.bentley.com; `dca189a9b28960c2`). **Every quotation below was machine-checked against the local extractions.** ⚠ **The hash algorithm is not named in the pages read.** A search-engine summary said SHA-1; the example IDs are 40 hexadecimal characters, which is the length of a SHA-1 digest but does not establish the algorithm. **SHA-1 is not asserted here.** ⚠ The v1 client reference is for an older API; the v2 iModels API page was read for the same parent-ID rule. ⚠ No snapshot sought (Wayback 429 throughout)."
relevance: "PC-49, AEC and BIM digital twins (Steward, 4 October). Bentley's iTwin is a major infrastructure digital-twin platform; Bentley's reality-capture product, iTwin Capture Modeler, was checked earlier on 4 October and its two-page data sheet carries no integrity terms (tracker PC-49). Its change ledger is the AEC world's built-in answer to 'who changed the model, and when', and it is a vendor-held one."
parents: []
children: []
cite_authors: "Bentley Systems"
cite_year: 2024
cite_title: "iModelHub: The backbone for iTwin.js applications"
cite_container: "iTwin.js documentation"
cite_url: "https://www.itwinjs.org/learning/imodelhub/"
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# Bentley iTwin: the iModelHub Changeset Ledger

## Summary

**An iModel is Bentley's database for an infrastructure digital twin** (a road, plant or building model that many parties edit over its life). iModelHub, Bentley's cloud service, stores the model's history as a sequence of changesets, the way a version-control system stores commits. Read for: how history is protected, and who holds it.

## Key claims (with quotes)

**1. The ledger, in Bentley's words.** *"iModelHub holds an immutable ledger of all changes to an iModel. Similar to an accounting system for financial data, the ledger can provide a reliable record of what-happened-when and by whom."* And: *"In this manner, iModelHub provides the means to sign the timeline rather than create external (and potentially forgeable) snapshots for archival or reference."* *(The source italicizes "sign the timeline"; rendered here without emphasis.)*

**2. Hash-linked changesets.** The changeset ID: *"It's a hash value based on the contents of ChangeSet file and its parentId."* Every changeset records its parent (*"Id of this ChangeSet's parent ChangeSet."*), and the service enforces a single line: *"iModelHub enforces that ChangeSets it accepts must always be based on (i.e. synchronized with) the most recent Changeset."* *(The source italicizes "based on"; rendered without emphasis.)* The v2 API rejects pushes whose parent is stale: *"'parentId' does not match latest Changeset."*

**3. Who and what is recorded.** Each changeset carries the pushing user (*"Id of the user that pushed this ChangeSet."*), the application, and the briefcase (the local copy) it came from.

## Relevance to indelible

⭐⭐ **Tamper-evident history, held by one party.** Chaining each changeset's ID to its parent's means a silent rewrite of history would change every later ID, so the history is tamper-evident to anyone holding the IDs (Key claim 2). **But the ledger lives in Bentley's service, the user identities are Bentley's accounts, and the pages read describe no signature by the editing party and no external anchoring of the chain** (our reading). "Immutable" here means "Bentley's service does not allow edits", which is a policy of the operator, not a property a third party can check without trusting it. The documentation's own phrase, *sign the timeline*, describes the aim; the pages read do not describe a cryptographic signature on it.

⭐ **The AEC pattern differs from capture.** In reality capture the integrity question is "is this the scan?" ([[faro-scan-digital-signature-hashing]], [[leica-rtc360-data-security-signing]]); in a BIM twin it is "who changed the model, and when?" Bentley answers with a vendor ledger; buildingSMART answers at file level with vendor signatures ([[buildingsmart-ifc-digital-application-authentication-2025]]). **Neither binds the model to the physical asset it represents** (our reading).

⛔ **What it is NOT evidence for.** Not evidence of the hash algorithm. Not evidence about Bentley's internal controls or audits. Not evidence that the chain is exposed for independent verification.

**R-CON use (sources only, attributed).** *Said, by Bentley:* iModelHub keeps an "immutable ledger" of changes to an iModel; each changeset ID is a hash of its contents and its parent's ID, and the service enforces a single linear history.

## Open questions

- **The hash algorithm**, and whether changeset IDs can be verified outside iModelHub.
- **Whether any signature by the editing user or application is applied.** None described.
- **Named Versions and archival exports**: whether they carry the chain.

## Child links to follow

- iTwin.js documentation on Briefcases and Concurrency Control.
