---
node: lemieux-archival-evaluation-framework-2017
cluster: blockchain-recordkeeping
themes: [archival-science, anchor-vs-reach, claim-law, indelible-positioning, vocabulary]
status: analyzed
title: "Lemieux, Blockchain and Distributed Ledgers as Trusted Recordkeeping Systems: An Archival Theoretic Evaluation Framework (FTC 2017): the definitions in a peer-reviewed paper, the ARCHIVAL BOND we have no concept of, and a direct objection to hash aggregation that our Merkle proof paths answer only if they survive"
author: "Victoria L. Lemieux, School of Library, Archival and Information Science, University of British Columbia"
url: https://saiconference.com/Downloads/FTC2017/Proceedings/4_Paper_279-Blockchain_and_Distributed_Ledgers_as_Trusted.pdf
source_type: academic
date_published: 2017-11-29
date_captured: 2026-09-15
epistemic_status: "**Read in full from the FTC 2017 proceedings PDF on the conference publisher's own site, extracted locally with `pdftotext -enc UTF-8`, 273 lines.** **Every quotation verified present in the extracted text.** **Also published in IJACSA 9(1) Special Issue, 2018, DOI 10.14569/SpecialIssue.2018.090104.** ⚠ **RETRIEVAL NOTE worth recording: a fetching summarizer earlier supplied a confident 'Direct PDF link' for this paper that returned 404. The working path came from the conference proceedings page instead. A fabricated URL is the same failure family as a fabricated quotation and is logged in `ledger/FABRICATIONS.md`.** ⚠ **Figures 1 to 3 are diagrams and do not survive extraction; the framework's visual structure was NOT read.**"
relevance: "Proposal B's threads 1, 2 and 3 at once. It puts the archival definitions into a peer-reviewed paper rather than a slide, it is Lemieux's critical evaluation framework applied to blockchain recordkeeping, and it contains a specific technical objection to hash aggregation that bears directly on the Merkle batching our enterprise model depends on."
parents: [interpares-authenticity-reliability-duranti]
children: []
cite_authors: "Lemieux, V. L."
cite_year: 2017
cite_title: "Blockchain and distributed ledgers as trusted recordkeeping systems: An archival theoretic evaluation framework"
cite_container: "Proceedings of the Future Technologies Conference (FTC) 2017"
cite_doi: "10.14569/SpecialIssue.2018.090104"
cite_type: conference-paper
cite_status: ratified
cite_provenance: external
---

# An Archival Theoretic Evaluation Framework

> ⭐ **BUCKET: claim law and architecture, so all four buckets. The batching finding is `indelible.Imagery` and `indelible.Infrastructure` operationally, and EE and 1B own the engineering consequence.**

## 1. The definitions, now in a peer-reviewed paper rather than a slide deck

> In archival science, the term **reliability** refers to "the trustworthiness of a record as a statement of fact; that is, **to its ability to stand for the facts it is about**"

> Archival **authenticity** is defined as "the trustworthiness of a record as a record; i.e., the quality of a record that establishes that **it is what it purports to be and that it is free from tampering or corruption**"

⭐⭐ **These match [[interpares-authenticity-reliability-duranti]] exactly and upgrade the finding's standing from a presentation slide to a cited, peer-reviewed paper.** **"Its ability to stand for the facts it is about" is the clearest phrasing yet of the thing we do not claim.**

**And reliability has three named components:** *"completeness at the point of creation; consistency with formal rules of creation; and 'naturalness'"*, where completeness *"refers to the presence of all the elements required by the creator and a legal-administrative system for the record to be capable of generating consequences"* and *"typically includes signatures and dates of creation."*

⚠ **Worth noticing: completeness is about whether the record can generate legal consequences, not about whether the bytes are whole.** **Our integrity claim is not archival completeness, and the two words should never be used interchangeably.**

**The framework evaluates three properties:** *"it is possible to identify gaps in, or threats to, **the accuracy, reliability, and long-term authenticity** of such systems."*

---

## 2. 🚨🚨 The objection to hash aggregation, and the condition under which our design survives it

**Lemieux's critique of bundling, verbatim:**

> Some blockchain-based recordkeeping solutions hash all the documents that are part of the logical transaction... and place all the hashes into a metadocument, which is then hashed again. The latter hash is then the item that is placed into the blockchain... **the hashing of the metadocument transforms the encapsulated hashes into a new document which destroys (since the hash cannot be reverse engineered) the individual identities of the documents** within the metadocument that have contributed to the formation of the new hash. **As a result, subsequent determination of the identity (and authenticity) of all those documents that contributed to the formation of the metadocument may become impossible.**

🚨 **This lands directly on our enterprise model, where one Merkle root over 100 captures takes year-three gas from $1,705,561 to $17,056.** **Batching is not optional in that model; it is the difference between a 83.3 percent and a 93.9 percent gross margin.**

⭐⭐⭐ **And our design already answers the objection, with one condition.** **A flat metadocument hash destroys individual identity, which is what Lemieux describes. A MERKLE TREE does not: the proof path from a leaf to the root reconstructs exactly the individual identity she says is lost.** **`SPRINT_STATUS.md` already records that a single capture still verifies independently by publishing its proof path.**

⛔ **THE CONDITION IS THE FINDING, AND IT IS NOW AN ARCHIVAL REQUIREMENT RATHER THAN AN ENGINEERING PREFERENCE.** **If the proof paths are not durably retained and available, our batching becomes exactly the construction she criticises and individual identity is destroyed.** **"We publish the proof path" moves from a nice-to-have to a load-bearing commitment.** **Routed to EE and 1B, not acted on.**

⚠ **She also names a timing objection that does NOT apply to us:** *"it is inefficient to have to wait to bundle all logically related transactions together before hashing and anchoring"*, because land sales take months or years. ⭐ **Our batches are captures over a short window, not legally related transactions over years, so the archival bond she is preserving is not the bond we are batching across.**

---

## 3. ⭐⭐ The ARCHIVAL BOND, a concept we do not have

**The relationship linking records created in the course of the same activity.** Lemieux observes that *"blockchain-based recordkeeping systems generally lack such functionality"*, and that this *"impedes the establishment of a unique identification of blockchain based records, since **the data content of transactions alone is insufficient to distinguish the purpose of the data and the real world effects that it has been created to generate. This can only be ascertained from an understanding of the source and procedural context of the records.**"*

⭐⭐ **This is the derivative problem ADR-008 leaves open, named by a discipline that has a word for it.** **The Birthmark Standard's `parent_image_hash` and `modification_level`, already in the corpus as the nearest existing answer, are an attempt at an archival bond without the vocabulary.**

**And her warning about how it is usually implemented is one we should hear:** sidechain-based linking *"relies upon the continued existence and operation of the sidechain. **If the sidechain goes, so does the archival bond**."* ⭐ **Which is blocker 23's pointer problem again, one level up: a bond that depends on somebody continuing to operate something.**

---

## 4. One further weakness she names that we already concede

> governance of blockchain-based systems has been noted as another possible source of weakness that could affect integrity negatively. Researchers have observed a systemic tendency towards centralization, at least in the case of the Bitcoin blockchain miners

⭐ **Claim law already requires us to concede that Sui's validators concentrate on a few cloud providers, and to never say we have "no dependency."** **This is that concession arriving from archival science rather than from our own honesty rules, which makes it harder for anyone to dismiss as marketing modesty.**

## Connections

- **[[interpares-authenticity-reliability-duranti]]**, whose definitions this confirms in a peer-reviewed venue.
- **[[lemieux-help-or-hype-2016]]**, the same investigator's SSHRC study.
- **The enterprise model's Merkle batching**, which this makes conditional on retaining proof paths.
- **ADR-008's open derivative problem**, which has an archival name: the archival bond.
- ⛔ **Unread: Figures 1 to 3, which carry the framework's visual structure; and Lemieux 2016 in RMJ, still paywalled.**
