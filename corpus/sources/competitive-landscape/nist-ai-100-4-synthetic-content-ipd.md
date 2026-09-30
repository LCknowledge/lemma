---
node: nist-ai-100-4-synthetic-content-ipd
cluster: competitive-landscape
themes: [regulatory, capture-provenance, anchor-vs-reach, indelible-positioning, market-demand, epistemic-infrastructure]
status: analyzed
title: "NIST AI 100-4, Reducing Risks Posed by Synthetic Content: An Overview of Technical Approaches to Digital Content Transparency (initial public draft)"
author: "National Institute of Standards and Technology, U.S. Department of Commerce"
url: https://airc.nist.gov/technical-reports/
source_type: report
date_published: 2024-04-29
date_captured: 2026-09-10
cite_authors: National Institute of Standards and Technology
cite_year: 2024
cite_title: "Reducing risks posed by synthetic content: An overview of technical approaches to digital content transparency (Initial public draft)"
cite_identifier: NIST AI 100-4 ipd
cite_publisher: U.S. Department of Commerce
cite_type: report
cite_status: agent-verified
epistemic_status: "primary, **the full 46-page-plus-appendices PDF supplied by the C.I.C. and extracted locally with pypdf.** ⚠⚠ **THIS IS THE INITIAL PUBLIC DRAFT, not the final publication.** It is the version Truepic and C2PA filed comments against, which is why it is the right document for that purpose and **the wrong document to cite as NIST's settled position.** **A final version exists and is unread.** Read in full for the taxonomy (§3, Figure 1), metadata recording (§3.1.2) and Appendix B; the watermarking, detection, CSAM/NCII and testing sections were surveyed by search rather than read line by line, and nothing is quoted from them."
relevance: "the US standards body's map of this problem space, and our architecture is not on it. Provenance data tracking is defined as metadata recording plus digital watermarking, with no category for anchoring a content hash to a public ledger, even though a ledger-based vendor appears in the tools appendix. That is simultaneously an opportunity and a procurement risk."
parents: [truepic-nist-ai-100-4-response]
children: []
---

# NIST AI 100-4: the official map, and the category we are not on

> **⚠⚠ SUPERSEDED FOR CITATION, 10 September 2026. Read [[nist-ai-100-4-final]] instead.** The final was published **20 November 2024** and this draft should be cited **only** when the subject is the 2024 comment docket, which is what it was read for. **NIST's own AIRC technical-reports page still links this draft**, which is how the corpus acquired the wrong version first.
>
> **🚨 One argument below is RETIRED and must not be used.** Section 2 argues that we satisfy NIST's definition of content authentication, resting on this draft's gloss that authenticity means **"the content has not been altered."** **That gloss is gone from the final**, which defines content authentication as determining "that content is authentic, **i.e., that it is not synthetic.**"
>
> **We do not meet the final definition and must never claim to.** Our anchor says nothing about whether content is AI-generated. **The replacement argument is stronger and is in the final's node:** NIST names the exact weakness anchoring solves, that an appended fingerprint "is straightforward to simply recompute and overwrite," and their answer stops at digital signatures.
>
> **The caveat on this node did its job.** It was written to stop a draft being cited as a settled position, and the thing it caught was a confident claim about NIST recognizing us that would have been wrong.

## Summary

**NIST's overview of technical approaches to digital content transparency divides the field in two:** provenance data tracking, and synthetic content detection. **Provenance data tracking is then defined as exactly two techniques: metadata recording and digital watermarking.**

**Anchoring a content hash to a public ledger is not a category.** It appears in the bibliography, and one ledger-based vendor is listed in the tools appendix, **but the method has no place in the taxonomy the rest of the document is built on.**

**And yet we satisfy NIST's own written definition of content authentication.** That gap between definition and taxonomy is the whole of this node.

## Key claims (with quotes)

### The taxonomy, Figure 1 and §3

> "Digital content transparency mechanisms can be broken down into **provenance data tracking** and **synthetic content detection**, each with multiple subcategories."

> "**Provenance data tracking** records the origin and history for digital content, which assists in determinations about authenticity. **It consists of techniques to record metadata as well as overt and covert digital watermarks** on digital content."

> "**Current methods for provenance data tracking include digital watermarking and metadata recording.**"

### ⭐⭐ Their definition of content authentication, which we meet

> "**Content authentication** is a process that utilizes provenance data tracking methods (metadata recording and digital watermarking) to determine the authenticity of content by examining its origin and history. (**i.e., the content has not been altered**, or at least that the visual (or semantic) characteristics of the content are unchanged)."

> "Content authentication is **not a technique, but rather a process** that reveals the authenticity of all digital content (not just synthetic) by examining its origin and history. Therefore, **it operationalizes provenance data tracking methods.**"

### What NIST says metadata is, and how weak it is

> "Metadata... can be stored either **internally in the same file** or structure as the data (embedded metadata), or **externally in a separate file.**"

> "metadata can be applied to all media types... **but can be manipulated by anyone.**"

> "**metadata is often stripped when files are shared, such as via social media platforms. Metadata generally can also easily be wiped**, often for privacy reasons... **or through adversarial tampering.**"

### ⭐ Where hashing appears, and what it is for

Under the heading **"Using Digital Fingerprints to Identify Metadata"**:

> "**Digital fingerprints, which are hashes that are predictably generated from the content itself, can also be used to generate unique identifiers to which metadata can be associated externally to the content itself.**"

> "**Hashing (including both cryptographic and perceptual hashing) allows information about content to be shared without sharing the content itself, which serves to preserve privacy.**"

**The use case they describe is matching, not anchoring.** Their two named examples are the **Global Internet Forum to Counter Terrorism (GIFCT)** hash-sharing database and **Tech Against Terrorism's Content Analytics Platform**, both used "to rapidly identify and share signals" of known harmful content, plus CSAM and NCII hashing later in the document.

### The metadata categories they recognize

Descriptive, structural, administrative, technical, and **provenance** metadata, the last of which "provides information on the origins of a data resource, ownership," and history.

### Appendix B, Technical Tools

The tools table lists, among others, **Serelay Content Authentication** ("Verify authenticity of captured images/videos"), **Reality Defender** ("Detect deepfakes and generative content"), Azure AI Content Safety, Copyleaks, and:

> "**Attestiv Blockchain-based authentication**, Image, Video, Documents, **Media validation and fraud detection**"

**So a ledger-anchoring vendor is on the tool list while the technique is absent from the taxonomy.**

## Relevance to indelible

### 1. ⭐⭐⭐ We are not on the official map, and that cuts both ways

**NIST's provenance taxonomy is metadata recording and digital watermarking. That is the whole list.**

**The opportunity is real:** we are not competing inside a crowded, named category, and the two categories that exist are the two our own corpus has the most evidence against. **Metadata "can be manipulated by anyone" and "is often stripped," per NIST. Watermarking is a soft binding by C2PA's own vocabulary and by ours.**

**The risk is more concrete and less comfortable, and it is a procurement risk rather than a technical one.** **Regulation and enterprise procurement follow taxonomies.** A carrier's compliance function, a regulator, or a grant reviewer working from NIST's framework has **no box to put us in.** "We anchor a hash of the exact stored bytes to a public ledger" maps to nothing on their map, which makes it harder to buy and easier to wave away as a curiosity.

**That is a real, dated, checkable fact about our environment and it belongs in the strategic conversation**, not only in the corpus. **It also suggests a concrete action nobody has proposed: NIST's comment process is open and Truepic used it. A future NIST draft is a place where the taxonomy could gain a third category.** That is an S3, L6 and C.I.C. matter, not 1G's.

### 2. ⭐⭐ We meet their definition of authenticity by a method not on their list

> "**the content has not been altered**"

**That parenthetical is NIST's own gloss on what content authentication determines, and it is our integrity claim word for word.** We establish precisely that, over the exact stored bytes, and we do it without metadata that can be stripped and without a watermark that can be attacked.

**The usable framing, stated carefully: we satisfy NIST's definition of content authentication through a mechanism their taxonomy does not enumerate.** That is a stronger and more honest sentence than any claim to be recognized by NIST, which we are not.

**And note their own structural point in our favour:** content authentication is "**not a technique, but rather a process**" that "operationalizes provenance data tracking methods." **A process can operationalize a method the current taxonomy has not caught up with.**

### 3. ⭐ NIST endorses the privacy property of hashing, and we should use that

> "Hashing... **allows information about content to be shared without sharing the content itself, which serves to preserve privacy.**"

**That is a US standards body stating the privacy argument for our design.** It is directly usable when explaining why anchoring a hash is not surveillance, and it pairs with the sidecar critique already in the corpus, where C2PA's remote-manifest option lets the manifest host see every verification attempt.

**Caveat that must travel with it:** our own verifier-privacy finding stands. **A client must read the chain from somewhere, and a default public RPC provider sees which anchor is queried.** NIST's sentence supports the content-privacy claim, not a claim of perfect verifier privacy.

### 4. Their hashing use case is the one the industry already deploys, and it is not ours

**GIFCT, Tech Against Terrorism, CSAM and NCII hash databases are all matching systems: is this content the same as known-bad content.**

**That is exactly the deployed industry answer our insurance work already found**, in Verisk's and FRISS's duplicate detection. **Strong against a fraud ring reusing images, structurally blind to a first-time claimant submitting one fabricated image.**

**So NIST's taxonomy, the insurance incumbent's product, and the hash-sharing consortia all converge on matching**, and none of them addresses existence and integrity of a singleton. **That is a consistent, three-source description of the gap we occupy.**

### 5. It makes Truepic's comment legible

**Truepic asked NIST to distinguish signed from unsigned metadata within the metadata-recording category.** Read against this taxonomy, that is a vendor **sharpening its own sub-category**, not proposing a new one. **They were defending position inside the map, which is the rational move for the incumbent implementer.**

**Nobody in that comment docket appears to have argued for a third provenance category.** Worth confirming against C2PA's own response and the rest of the docket.

## Open questions

- **⚠⚠ Read the FINAL AI 100-4.** This is the initial public draft. **Everything above describes a document that has since been revised, possibly in response to the very comments we are reading.** **The single most important follow-on**, and `airc.nist.gov/technical-reports/` is the route.
- **Did the final version change the taxonomy, or add anything on ledger anchoring?** If it did, most of this node's argument shifts.
- **Did NIST adopt Truepic's signed-versus-unsigned metadata recommendation?** Directly checkable between the two versions.
- **What is in the rest of the comment docket?** Twenty-plus other filings. **Did anyone argue for a provenance category beyond metadata and watermarking?**
- **The watermarking, detection and testing sections were surveyed rather than read.** §4.2.2, Testing and Evaluating Provenance Detection Techniques, is the most likely to matter to us and is unread.
- **Is Serelay still operating?** Listed as a capture-authentication tool and absent from our competitive cluster.

## Sources referenced in this node

```refs
- key: gifct-hash-sharing-database
  authors: Global Internet Forum to Counter Terrorism
  title: Hash-sharing database
  type: webpage
  status: unverified
- key: tech-against-terrorism-tcap
  authors: Tech Against Terrorism
  title: Terrorist Content Analytics Platform (TCAP)
  type: webpage
  status: unverified
```

## Child links to follow

- **The final NIST AI 100-4**, via `airc.nist.gov/technical-reports/`
- The remainder of the NIST-2024-0001 comment docket
- Serelay, listed in Appendix B and absent from our competitive cluster
- [[truepic-nist-ai-100-4-response]], the comment filed against this draft
