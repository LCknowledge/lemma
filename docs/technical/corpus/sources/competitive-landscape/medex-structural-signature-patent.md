---
node: medex-structural-signature-patent
cluster: competitive-landscape
themes: [capture-provenance, threat-models, indelible-positioning, market-demand]
status: analyzed
title: "Medex Forensics' structural-signature patent (US11809482B2), co-assigned to the FBI, and what it does not claim"
author: Daniel John Fischer, Bertram C. Lyons, Walter Bruehs; assigned to Medex Forensics, Inc. and the Federal Bureau of Investigation
url: https://patents.google.com/patent/US11809482B2/en
source_type: paper
date_published: 2023-11-07
date_captured: 2026-09-10
epistemic_status: "**primary patent record, read directly from the served Google Patents HTML** after the page's shadow DOM defeated in-browser text extraction and Justia returned HTTP 403. **Read in full: the abstract, the cross-reference and government-rights statements, the background and summary, the complete legal-status and assignment history, and claims 1 through 6.** **Not read: the remaining claims, the detailed description, or the continuation US20240119084A1.** ⚠ **Google's own disclaimers apply: legal status and assignee listings are assumptions, not legal conclusions. 1G has no standing to assess patentability and has not tried.**"
relevance: "item 57 wanted the file-structure method stated precisely, because Medex is the forensic-examiner tier's structural-analysis engine. It states the method, and it also turns up a third patent family in this space with an assignee nobody expected."
parents: [magnet-medex-forensics-tier, ledger-provenance-patent-landscape]
children: [medex-continuation-us20240119084a1]
cite_authors: Fischer, D. J., Lyons, B. C., & Bruehs, W.
cite_year: 2023
cite_date: 2023, November 7
cite_title: Source identifying forensics system, device, and method for multimedia files
cite_publisher: U.S. Patent and Trademark Office
cite_identifier: U.S. Patent No. 11,809,482 B2
cite_type: patent
cite_status: agent-verified
cite_provenance: external
---

# Medex Forensics: US11809482B2

## Summary

The patent behind the structural-analysis engine in the forensic-examiner tier. **It identifies the device or software that wrote a video file by fingerprinting the file's internal binary structure, and matching that fingerprint against a database of known writers.** It says nothing about content and makes no claim about authenticity.

## Key claims (with quotes)

### The method, from claim 1

The system holds **"a database including a plurality of profile structural signatures corresponding to at least one of known hardware and software"**, and then:

> "**parsing the multimedia file to separate structural elements** of the multimedia file, wherein the structural elements that are parsed include **complete binary structures and incomplete binary structures** in the multimedia file;
>
> **generating at least one Media Examiner profile structural signature** for the multimedia file that characterizes a combination of attributes **specific to a type of device that wrote the multimedia file**;
>
> **determining a percentage match** of the generated... signature with the plurality of profile structural signatures of the database; and
>
> providing an indication of the at least one of the known hardware and software..."

Dependent claims add a two-tier signature where **"the second grouping includes 'trak' structure(s) for MP4, MOV, 3G2, 3GP, and M4V files and the first grouping excludes the 'trak' structure(s)"**, and a **"Naïve Bayes classification of data structures and semantic metadata."**

**Two properties follow directly and both matter to us.** It is a **percentage match against a reference database**, so it is comparative and probabilistic, with an error rate that depends on database coverage. And it works on **incomplete** binary structures, which is what makes it robust to the truncation and re-muxing that ordinary metadata inspection cannot survive.

### The background states the gap it fills, and draws our own distinction for us

> "Multiple methods for forensic analysis of video file formats are known, most commonly those that focus on '**scene content**' within the file, including manipulation detection, or video content authentication."

> "Conventionally, there is **no automated or practical approach to identify hardware and/or software sources** of multimedia content on a large-scale **using file format structural analysis**."

### ⭐⭐ The assignee list is the finding item 57 was not looking for

* **Priority 12 August 2019**, from provisional 62/885,472. Filed 10 August 2020, **granted 7 November 2023, Active, adjusted expiration 20 October 2040.**
* Originally assigned to **Audio Visual Preservation Solutions, Inc.**, reassigned to **Medex Forensics, Inc.** in January 2023.
* **Current assignees are Medex Forensics Inc AND "The United States of America as represented by the Federal Bureau of Investigation, Department of Justice,"** following inventor Walter Bruehs's assignment on 5 September 2024.
* **"This invention was made with Government support under contract numbers DJF-15-1800-P-0004974"** and two further DOJ contracts, with government license rights.
* **A continuation is pending: US18/477,425, published as US20240119084A1.** So this is a family, not a single patent.
* **6 November 2024: a grant of security interest to Blue Owl Technology Finance Corp. as collateral agent.**

## Relevance to indelible

**1. It is not our patent space, and saying why is more useful than the fact.** Medex fingerprints **the writer of the container**. We hash **the exact stored bytes** and anchor them publicly. **Their signature is a probabilistic match against a database of known devices; ours is an equality check against a public record.** Different question, different failure mode, different evidentiary standing. **This is a genuinely clean distinction and it is worth having, because most of the landscape blurs at this point.**

**Their approach also degrades exactly where ours does not**: a device absent from the reference database yields no match, and a percentage match invites the Daubert error-rate question that [[evidentiary-standing-hash-and-ledger]] records a hash does not face.

**2. ⚠ For L1, and this is the substance to route.** **A third patent family in the adjacent space, and one co-assigned to the FBI**, alongside the Attestiv family of three and the Adobe and Microsoft ledger-provenance positions. It carries **government license rights from three DOJ contracts** and has a **pending continuation** whose claims are unread. **1G has no standing to assess patentability and has not tried.** The specific question for L1: **does the continuation US20240119084A1 broaden beyond container-structure analysis?** If it does, the boundary between their space and ours is worth checking rather than assumed.

**3. The FBI co-assignment is a market fact as much as a legal one.** The structural-analysis method used at the forensic-examiner bench was built under DOJ contract and is part-owned by the Bureau. **Whatever an insurer's SIU eventually accepts as evidence will be shaped by what the FBI's own toolchain treats as evidence.** That is a route into the admissibility question our own rubric scores zero on institutionally.

**4. It corroborates the examiner-tier finding rather than complicating it.** The tier's engine is device attribution from file structure, not provenance verification. **Combined with item 14, where C2PA appears nowhere in Amped's product page or across its entire blog archive, the picture is consistent: the examiner bench does not read provenance standards. It reconstructs history from the artifact.**

## Open questions

* **What does the continuation claim?** US20240119084A1 is unread and is the only part of this that could bear on our own space. **This is the L1 question.**
* **How large is the reference database, and what is the false-attribution rate?** The percentage-match structure implies both, and neither is public. **It is the Daubert question for their method** and it is the natural counterpart to the PRNU error-rate figures already in the corpus.
* **What does the Blue Owl security interest imply about Medex's position?** Debt secured against IP in a tier that has just consolidated, given Magnet acquired Medex in August 2024. **Possibly nothing; possibly the financing structure of that acquisition.**
* Does Medex's platform read C2PA? **Not addressed by this patent**, and item 14's negative finding for Amped does not transfer to them.

## Child links to follow

* **US20240119084A1**, the pending continuation, unread and the highest-value follow-up here.
* **The Magnet Forensics acquisition terms**, which would explain the security interest.
