---
node: ledger-provenance-patent-landscape
cluster: competitive-landscape
themes: [regulatory, indelible-positioning, capture-provenance, decentralized-substrate, trust-in-function-not-org, anchor-vs-reach]
status: analyzed
title: "Ledger-anchored media provenance: the patent landscape (Attestiv, Adobe, Microsoft) and C2PA's patent policy"
author: "Attestiv Inc; Adobe Inc; Microsoft; Coalition for Content Provenance and Authenticity"
url: https://patents.google.com/patent/US11797519B2/en
source_type: paper
date_published: 2023-10-24
date_captured: 2026-09-09
epistemic_status: "**primary patent records and primary standards text, read directly.** US11797519B2 and US11632238B2 read via Google Patents including bibliographic data, legal status and claim text; C2PA's patent policy read verbatim from §20 of the live 2.3 specification in a rendering browser. **Extended later on 9 September with two further Attestiv patents, US11120013B2 and US11709823B2**, also via Google Patents: bibliographic data and legal status for both, claim 1 verbatim for US11120013B2. **USPTO's own PDF endpoint returns 403 to a fetcher, so the USPTO full texts are unread and the Google Patents records are what stand behind this node.** **NOT a freedom-to-operate analysis and NOT legal advice.** 1G has no standing to assess patentability, infringement or validity and has not attempted any of the three. **What this node contains is what the documents say**, assembled so L1 can start from facts rather than from a search. Claim text for the Adobe patent and for US11709823B2 was not returned in a clearly delineated form and is recorded as unread."
relevance: "assembles the prior-art and freedom-to-operate picture for ledger-anchored capture provenance, which is our core architecture. Corrects two errors that were live in our own tracker: the Attestiv WO application ceased but its US national phase is granted and active to 2041, and C2PA's patent policy is a W3C royalty-free commitment rather than the bare 'make available' our adversarial source described."
parents: [attestiv-anchoring-to-detection, krawetz-c2pa-original-review-2023]
children: []
cite_title: "Ledger-anchored media provenance: The patent landscape"
cite_type: patent
cite_status: agent-verified
cite_provenance: composite
---

# Ledger-anchored media provenance: the patent landscape

## Summary

**Three commercial parties hold granted, active patents on anchoring media fingerprints to distributed ledgers.** All predate this venture. This node records what the documents say and nothing more.

> **⚠ Revised later on 9 September. Attestiv holds a family of at least three granted, active US patents, not one.** This node's own open question asked whether US11797519B2 was the only granted member. **It is not.** Two further grants share the 22 June 2018 priority, and one of them is a continuation filed in September 2021. **Everything below that reads as though the Attestiv position is a single patent is superseded by the table.**

| Patent | Assignee | Priority | Granted | Status | Expires |
|---|---|---|---|---|---|
| **US11797519B2** *Atomic capture of a set of related files, using a distributed ledger, for proof of authenticity* | **Attestiv Inc** | 22 Jun 2018 | 24 Oct 2023 | **Active** | **24 Mar 2041** |
| **US11120013B2** *Real time visual validation of digital content using a distributed ledger* | **Attestiv Inc** | 22 Jun 2018 | 14 Sep 2021 | **Active** | **19 Jun 2039** |
| **US11709823B2** *Real time visual validation of digital content using a distributed ledger* | **Attestiv Inc** | 22 Jun 2018 | 25 Jul 2023 | **Active** | **19 Jun 2039** |
| **US11632238B2** *Traceability of edits to digital documents via distributed ledgers* | **Adobe Inc** | 16 Nov 2018 | 18 Apr 2023 | **Active** | **16 Nov 2038** |
| US11146381B2, same title | Adobe Inc | 2018 |, | not yet read |, |
| US7660981B1 *Verifiable chain of transfer for digital documents* | Adobe Inc |, |, | not yet read |, |
| US11720754B2 *Systems and methods for extracting evidence to facilitate claim verification* | Microsoft |, |, | not yet read |, |

## ⚠ Two corrections to what our own tracker held

**One. The Attestiv WO application ceased; the family did not.**

Tracker item 68 and `SPRINT_STATUS.md` escalation 18 both cite **WO2019246188A1**, and Google Patents lists that publication as **Ceased**, with an anticipated expiration of 22 December 2020. **Read alone, that looks like the threat evaporated.**

**It did not. The US national phase granted.** `US11797519B2`, same four inventors, same 22 June 2018 priority, **granted 24 October 2023, currently Active, anticipated expiration 24 March 2041.**

**This is the number L1 needs, and it is not the number that was routed.** A ceased PCT publication and a granted US patent to 2041 are entirely different objects.

**Two. C2PA's patent policy is a royalty-free commitment, and our source overstated this.**

Krawetz wrote in November 2023 that **"'make available' does not mean 'free to use'"** and that "none of the C2PA participants have agreed to waive, exclude, or provide a royalty-free license." **The live specification says otherwise**, at §20:

> "The C2PA has adopted an open standard patent policy via **W3C's Patent Mode (2004)**... each Working Group Participant agrees to make available any of its Essential Claims, as defined in the W3C Patent Policy... **under the W3C RF licensing requirements Section 5**... as if that Approved Deliverable was a W3C Recommendation."

**W3C RF is royalty-free**, and the default runs toward licensing rather than away from it:

> "**If an issued patent or pending patent application that may contain Essential Claims is not set forth in the Exclusion Notice, those Essential Claims shall continue to be subject to the licensing commitments** under this agreement."

**What survives of Krawetz's criticism:** the exclusion mechanism is real, a participant may file an Exclusion Notice before a deliverable is approved, and **whether any participant has filed one is not published anywhere we can find.** That is a genuine transparency gap. **It is not the same as "no royalty-free commitment exists."**

**Recording this because correcting an adversarial source when it overstates is the same discipline as correcting ourselves.** We have leaned on Krawetz heavily and correctly across four nodes. This one he got wrong, and our own honesty floor does not have an exception for sources that happen to be useful.

## Key claims (with quotes)

### Attestiv US11797519B2, independent claim 1, verbatim

> "A method performed by an authentication server, comprising: **receiving a transaction object from a mobile device**, the transaction object including at least a reference to a content object, **a fingerprint for the content object**, and metadata indicating at least a timestamp related to the content object; **inserting the fingerprint for the transaction object into a distributed ledger, with the distributed ledger returning a ledger address**; and **creating and storing a manifest object** containing the transaction object, the ledger address, and a list of the content object and optionally related edits."

**Structural elements the claim recites**, stated as observation rather than analysis:

- The method is **performed by an authentication server**, which **receives** from a mobile device.
- The fingerprint, not the content, goes to the ledger. Content sits in separate repositories (the specification names S3, private servers, cloud).
- The ledger **returns a ledger address**.
- A **manifest object is created and stored**, bundling the transaction, the address, and the content list with optional edits.
- Verification is by **regenerating the fingerprint** and comparing against the ledger.

**The specification describes fingerprinting "at the point of or near the point of creation"** and names Factom, Ethereum and Hyperledger as ledger implementations.

### Attestiv US11120013B2, independent claim 1, verbatim

**The same four inventors, the same 22 June 2018 priority, filed 19 June 2019 and granted 14 September 2021.** This is the earlier grant and it is broader on its face than US11797519B2, because it recites no server and no mobile device:

> "A method for validating digital content, comprising: **calculating a first fingerprint for a first content object**; determining other metadata for the first content object; **calculating a second fingerprint for a second content object**; determining other metadata for the second content object; **storing a transaction object** comprising an identifier for the first content object, the first fingerprint, an identifier for the second content object, and the second fingerprint; and **associating the transaction object with an identifier for a location within an immutable distributed ledger.**"

**Structural observations, offered as reading rather than analysis:**

- **No authentication server is recited**, and no mobile device. The claim is a bare method.
- It recites **two content objects in one transaction object**, which is the "set of related files" idea in its general form.
- **The ledger is reached by association with "an identifier for a location"** rather than by the ledger returning an address to a server.

**This matters to the question L1 was asked.** The distinction 1G flagged on US11797519B2, that its claim recites an authentication server which receives from a mobile device and which our no-backend architecture may not have, **does not appear on the face of this claim.** Whether that difference is legally significant is exactly the question for counsel, and 1G is not answering it.

### Attestiv US11709823B2

**Same title as US11120013B2, same four inventors, same 22 June 2018 priority. Filed 9 September 2021, granted 25 July 2023, active to 19 June 2039.** Filed after the parent granted, which is the shape of a continuation.

**Claim 1 was not returned in usable form and has not been read.** Recorded as a gap rather than paraphrased. **The specification discusses fingerprints indexed alongside the blockchain address and used as lookup keys, and refers to an "encrypted fingerprint of metadata contents." No perceptual hashing is described.**

### Adobe US11632238B2

**Assignee Adobe Inc. Inventors include Gavin Stuart Peter Miller, Xuejun Xu, Max Gray Edell, John Bevil Bates, Matthew Keith Albright.** Priority 16 November 2018, granted 18 April 2023, active to 2038.

Covers recording cryptographic fingerprints and edit histories on immutable distributed ledgers, so that document alterations are "detectable via the document fingerprints encoded in the blocks," and provenance "can be audited from its time of creation via the decentralized ledger." **Uses both cryptographic and perceptual hashing.**

**Claim 1 was not returned in usable form and has not been read.** Recorded as a gap rather than paraphrased.

## Relevance to indelible

### 1. What can be said, and it is narrow

**Three independent commercial parties, all filing in 2018, hold live granted patents on hashing media and anchoring the hash to a distributed ledger for provenance.** Two run to 2038 and 2041.

**Any artifact of ours that claims novelty for the combination "hash the capture, anchor it to a public ledger, verify by recomputation" is wrong**, and `SPRINT_STATUS.md` already says so under escalation 18. **This node supplies the citations behind that statement and corrects the Attestiv one.**

### 2. What must not be said, by me or by any research agent

**I have not assessed whether any claim reads on our architecture, and I will not.** Claim construction is a legal exercise with a defined method, and a research agent producing a confident answer here would be doing exactly what the honesty floor forbids.

**The observations above are factual readings of claim language, offered so L1 can start from the text.** They are not an opinion about infringement, validity, or design-around.

### 3. The factual questions that would help L1 most, and where we differ on the face of the text

**These are questions, not conclusions.** Attestiv's claim 1 recites an **authentication server** that **receives** a transaction object from a mobile device and **creates and stores a manifest object**.

**Our architecture, as recorded in canon:** the capture client computes the hash on device and anchors it; verification is client-side re-derivation with **no backend of ours in the path**; there is no stored manifest object of the kind the claim describes. **The sponsorship proxy is a service we run**, and ADR-011 designs it toward Seal threshold custody. **Whether the proxy is or is not "an authentication server" in the sense of this claim is precisely a question for counsel and not for me.**

### 4. A factual coincidence worth flagging and not interpreting

**Attestiv's inventors include "John W. Bates." Adobe's include "John Bevil Bates."** These may be the same person or two people. **We do not know, and it does not matter unless L1 says it does.** Flagged because an inventor moving between the two most relevant patent positions in this space would be a fact worth having, and because noticing it and not saying so would be worse.

### 5. On C2PA interoperability, the picture improved

**If C2PA interop ever reaches our roadmap, the patent position is better than our tracker recorded.** A W3C RF commitment with opt-out-by-notice is a workable footing. **The open question is whether any Exclusion Notices exist**, and that is answerable by asking the C2PA working group chair, which is the mechanism the policy itself names.

## Open questions

- **Do any C2PA Exclusion Notices exist?** The policy requires them in writing to the Working Group chair. **Not published. Directly askable.**
- **Adobe US11632238B2 claim 1 is unread**, as are US11146381B2, US7660981B1 and Microsoft US11720754B2.
- **Are Truepic's "dozens of pending" applications from 2023 now granted?** Krawetz named four; three years have passed. **Truepic is the issuer of record for the Snapdragon fleet, so their position is the most commercially live of any here.**
- ~~**Is Attestiv's US11797519B2 the only granted member of its family?**~~ **Answered 9 September, and the answer is no.** At least three granted active US patents share the 22 June 2018 priority: **US11120013B2, US11709823B2 and US11797519B2.** US11709823B2 was filed in September 2021, after its parent granted, which is the continuation shape this question anticipated. **The question now becomes whether the family is still open**: if a continuation is pending, claims can still be drafted with 2026 knowledge against a 2018 priority date. **That is checkable on the USPTO Patent Center by application number and it is the single most useful next fact for L1.**
- **Claim 1 of US11709823B2 is unread**, and USPTO's PDF endpoint returns 403 to a fetcher. **A rendering browser or a manual download would settle it.**
- **Is there non-US family in either portfolio**, particularly EP?
- Are John W. Bates and John Bevil Bates the same person?

## Sources referenced in this node

**These are the primary documents this node reads from. None has a node of its own, and every one is separately citable.** Harvested into [`CITATIONS.md`](../../CITATIONS.md) by `tools/gen_citations.py`.

```refs
- key: attestiv-us11797519b2
  authors: Bates, J. W., Morley, T. M., Parasirakis, E., & Vekiarides, N.
  year: 2023
  title: Atomic capture of a set of related files, using a distributed ledger, for proof of authenticity
  identifier: U.S. Patent No. 11,797,519 B2
  publisher: U.S. Patent and Trademark Office
  type: patent
  status: ratified
  url: https://patents.google.com/patent/US11797519B2/en
- key: attestiv-us11120013b2
  authors: Bates, J. W., Morley, T. M., Parasirakis, E., & Vekiarides, N.
  year: 2021
  title: Real time visual validation of digital content using a distributed ledger
  identifier: U.S. Patent No. 11,120,013 B2
  publisher: U.S. Patent and Trademark Office
  type: patent
  status: ratified
  url: https://patents.google.com/patent/US11120013B2/en
- key: attestiv-us11709823b2
  authors: Bates, J. W., Morley, T. M., Parasirakis, E., & Vekiarides, N.
  year: 2023
  title: Real time visual validation of digital content using a distributed ledger
  identifier: U.S. Patent No. 11,709,823 B2
  publisher: U.S. Patent and Trademark Office
  type: patent
  status: ratified
  url: https://patents.google.com/patent/US11709823B2/en
- key: adobe-us11632238b2
  authors: Miller, G. S. P., Xu, X., Edell, M. G., Bates, J. B., & Albright, M. K.
  year: 2023
  title: Traceability of edits to digital documents via distributed ledgers
  identifier: U.S. Patent No. 11,632,238 B2
  publisher: U.S. Patent and Trademark Office
  type: patent
  status: ratified
  url: https://patents.google.com/patent/US11632238B2/en
- key: adobe-us11146381b2
  authors: Adobe Inc.
  year: 2021
  title: Traceability of edits to digital documents via distributed ledgers
  identifier: U.S. Patent No. 11,146,381 B2
  publisher: U.S. Patent and Trademark Office
  type: patent
  status: unverified
- key: microsoft-us11720754b2
  authors: Microsoft Technology Licensing, LLC
  title: Systems and methods for extracting evidence to facilitate claim verification
  identifier: U.S. Patent No. 11,720,754 B2
  publisher: U.S. Patent and Trademark Office
  type: patent
  status: unverified
- key: c2pa-spec-2-3-patent-policy
  authors: Coalition for Content Provenance and Authenticity
  year: 2026
  title: C2PA specification version 2.3, section 20, patent policy
  container: C2PA
  type: standard
  status: ratified
```

## Child links to follow

- [[attestiv-anchoring-to-detection]], the company behind the closest architectural precedent
- [[krawetz-c2pa-original-review-2023]], which surfaced the Adobe and Microsoft numbers
- [[birthmark-standard-sensor-consortium]], the third prior-art item already with L1
- [[puf-sensor-ip-landscape]], the sensor-side IP node, same "landscape awareness only" caveat
- Truepic's patent portfolio, unexamined since 2023
