---
node: nist-ai-100-4-final
cluster: competitive-landscape
themes: [regulatory, capture-provenance, anchor-vs-reach, indelible-positioning, market-demand, epistemic-infrastructure, threat-models]
status: analyzed
title: "NIST AI 100-4, Reducing Risks Posed by Synthetic Content: An Overview of Technical Approaches to Digital Content Transparency (FINAL, November 2024)"
author: "National Institute of Standards and Technology, U.S. Department of Commerce"
url: https://doi.org/10.6028/NIST.AI.100-4
source_type: report
date_published: 2024-11-20
date_captured: 2026-09-10
cite_authors: National Institute of Standards and Technology
cite_year: 2024
cite_date: 2024, November 20
cite_title: "Reducing risks posed by synthetic content: An overview of technical approaches to digital content transparency"
cite_identifier: NIST AI 100-4
cite_publisher: U.S. Department of Commerce
cite_doi: https://doi.org/10.6028/NIST.AI.100-4
cite_type: report
cite_status: agent-verified
epistemic_status: "primary and **FINAL**, published 20 November 2024, retrieved from `nvlpubs.nist.gov` and extracted locally with pypdf. **This is the citable NIST position and supersedes [[nist-ai-100-4-synthetic-content-ipd]] for every purpose except reading the 2024 comment docket.** Sections 3.1.2 and its subsections, the Section 3 taxonomy, the glossary and the tools and frameworks appendices were read in full and are quoted here; the watermarking, detection, CSAM/NCII and AI RMF sections were surveyed by search and nothing is quoted from them. ⚠ **Note for anyone following our earlier trail: NIST's own AIRC technical-reports page still links the initial public draft**, which is how the corpus acquired the wrong version first."
relevance: "the settled US standards position. It names, in its own words, the exact weakness that anchoring solves and does not name anchoring as the solution; it describes hash lookup in a *trusted* repository, which is our architecture with the trust assumption we remove; and it defines a signature as a notarization of existence at a time, conditional on the clock being right. It also corrects an argument the draft node made."
parents: [nist-ai-100-4-synthetic-content-ipd, truepic-nist-ai-100-4-response]
children: []
---

# NIST AI 100-4 final: the gap they describe and do not fill

## Summary

**The final, published 20 November 2024, is materially better for us than the draft and it changes two of our conclusions.**

**It names the weakness anchoring exists to solve**, in a sentence: a hash appended as metadata can simply be recomputed and overwritten. **Its answer is digital signatures. It never reaches a public ledger.**

**It describes hash lookup in a "trusted repository," which is our architecture with the one word we remove.** And it defines a signature's technical function as **notarizing existence at a time, "assuming the clock used for signing was set accurately."**

**⚠ It also retires an argument the draft node made**, and that correction is the most important thing in this node.

## Key claims (with quotes)

### The taxonomy, and Truepic's recommendation was adopted

> "**Provenance data tracking** (Section 3.1): Recording information about the origins and history for digital content... This category consists of techniques to record **overt or covert digital watermarks or cryptographically signed or unsigned metadata.**"

**The draft said only "record metadata as well as overt and covert digital watermarks."** Truepic's comment asked NIST to distinguish signed from unsigned metadata. **The final does. A vendor comment moved a US standards taxonomy.**

The second category remains **synthetic content detection**. **There is still no third category for anchoring.**

### ⭐⭐⭐ The weakness they name, and the solution they do not reach

> "Metadata on its own is neither tamper-evident nor reliably attributable. Some degree of tamper-evidence can be achieved via a fingerprint of the content and metadata, typically a cryptographic hash or checksum. **The fingerprint can be appended as additional metadata. However, if the content or metadata is modified, it is straightforward to simply recompute the fingerprint and overwrite that piece of metadata.**"

> "**A more robust solution is digital signatures.**"

### ⭐⭐⭐ What a signature actually does, in NIST's words

> "A signature cannot verify that the metadata is accurate; on a technical level, **it merely serves a notarization function, indicating that the signer attested to the existence of the metadata at a given time (assuming the clock used for signing was set accurately).**"

> "Additional inferences, such as that the signer is confident in the metadata, **would have to rely on social conventions**, e.g., that signers sign only after validating the metadata, **and on trust in the signer to adhere to those conventions.**"

### ⭐⭐ The limit of signed metadata, which is Krawetz's argument in NIST's voice

> "It is also difficult to make sure recorded metadata is accurate; **this is typically not verifiable even by cryptographic means. The most that can be established through signed metadata is that the signer claims the metadata is accurate**; the signer may still be incorrect, or the metadata may not perfectly reflect the full provenance (**e.g., an image signed by a camera may still have been modified by on-camera AI**)."

### ⭐⭐ Hash lookup in a repository, which is our architecture with one word added

> "One way to link content with external metadata is via hashes. Hashes, or digital fingerprints, are identifiers that can be predictably generated from the content itself. When a user wishes to find canonical metadata for a piece of content (**including if they do not find metadata attached to the content or distrust the metadata they find**), they can compute the hash and **look it up in a trusted repository of metadata.**"

> "the user can recover or update the metadata **using just the locally computed hash without having to reveal or repeatedly send copies of the content.**"

**On hash sensitivity, which is our anchor-versus-reach distinction stated neutrally:**

> "Hashing algorithms can be made extremely sensitive to even small changes in the content... **If such hashes are used to link content to metadata, a lookup will not retrieve metadata for content that was modified in any way.** An alternative is 'perceptual hashing'... The **International Standard Content Code** is one example."

### On metadata stripping

> "metadata, which is **often stripped when content is disseminated**"

### ⭐⭐⭐ Attestiv was reclassified between draft and final

| | Draft, April 2024 | Final, November 2024 |
|---|---|---|
| Attestiv | "**Blockchain-based authentication**" | "**Detection**" |

**Same media types, same description, different category.** In both versions the description reads "Media validation and fraud detection."

### Blockchain survives only as an appendix tag

In the frameworks appendix, **Numbers Protocol** is described as "the Decentralized Provenance Standard... secures digital media provenance through a decentralized ecosystem and blockchain," tagged **Blockchain/Web3 · Digital fingerprinting · Embedded metadata**, type **Framework**.

**"Distributed ledger" and "immutable" appear zero times in the final.** In the draft, four and zero.

### The glossary definition of authentic

> "**Content authentication:** Use of provenance data tracking methods, or detection of information recorded using such methods, to determine that content is authentic, **i.e., that it is not synthetic.**"

## Relevance to indelible

### 1. ⚠⚠ A correction to our own reading, and it is the most important item here

**[[nist-ai-100-4-synthetic-content-ipd]] argues that we satisfy NIST's definition of content authentication by a method their taxonomy does not list.** That argument rested on the draft's gloss: authenticity means **"the content has not been altered."**

**That gloss is gone. The final defines authentic as "not synthetic."**

**So we do not meet NIST's final definition of content authentication, and we should never claim to.** Our anchor establishes that specific bytes existed at a time and are unchanged. **It says nothing whatever about whether content is AI-generated**, which is what NIST now means by authentic.

**The draft-node argument is retired.** It is corrected here rather than quietly deleted, because **this is exactly the failure the caveat on that node was written to prevent**, and it would have reached an artifact as a confident claim about NIST recognizing us. **The caveat worked.**

### 2. ⭐⭐⭐ They name the problem anchoring solves and their answer stops one step short

> "**it is straightforward to simply recompute the fingerprint and overwrite that piece of metadata**"

**That is the entire argument for anchoring, written by NIST, in the section where they explain why hashes alone are insufficient.** Their answer is a digital signature, which relocates the problem to whoever holds the key, as this corpus documents at length.

**The step they do not take: put the fingerprint somewhere the holder of the content cannot overwrite it.** A hash committed to a public ledger cannot be recomputed and overwritten, because the adversary does not control the record.

**This is a much stronger and more honest position than the draft-node claim it replaces.** We are not claiming NIST endorses us. **We are pointing at a gap NIST describes precisely and then routes around, and saying what fills it.**

### 3. ⭐⭐ "A trusted repository" is our architecture with the word we remove

> "they can compute the hash and **look it up in a trusted repository of metadata**"

**NIST has described hash-keyed external metadata lookup as a recognized technique.** The load-bearing word is **trusted**.

**Our contribution, stated exactly: we replace a trusted repository with a public record nobody has to trust.** The lookup is the same; the trust assumption is removed. **That is a one-sentence explanation of our design to anyone who has read this document**, and it maps onto NIST's own framing rather than fighting it.

**And the privacy property survives in the final in different words:** "without having to reveal or repeatedly send copies of the content." **Usable, with the standing caveat that our own verifier-privacy finding about RPC observability still applies.**

### 4. ⭐⭐ "Notarization... assuming the clock used for signing was set accurately"

**NIST defines the technical function of a signature as attesting that something existed at a given time, and immediately flags the clock as an assumption.**

**That assumption is the whole of the timestamp thread in this corpus:** `faketime` forging a signing time against an expired certificate, and the Pixel 10 running two clocks that disagree by up to ten seconds.

**Our anchor's time does not rest on a clock anyone controls. It rests on the block.** So NIST has, in one parenthesis, named the condition our design satisfies and certificate-based signing does not. **Say it in exactly those terms: they identified the assumption; we removed it.**

### 5. ⭐⭐⭐ NIST reclassified Attestiv from blockchain-authentication to detection, in 2024

**This is independent, dated, standards-body corroboration of a finding this corpus reached from Attestiv's own 2026 website and their DeepScan launch, and it dates the shift roughly two years earlier than our evidence did.**

**`SPRINT_STATUS` blocker 18 asks whether Attestiv's move from anchoring to detection is real or marketing simplification, and records that we deliberately did not pick the flattering explanation.** This is the strongest evidence yet that it is real: **a third party with no stake changed their classification between April and November 2024.**

**It does not answer why**, which remains the important question and remains a C.I.C. and S3 matter. **But the what is now solid.**

### 6. Signed metadata is worth only the signer's claim, per NIST

> "**The most that can be established through signed metadata is that the signer claims the metadata is accurate**"

> Additional confidence "would have to rely on **social conventions**... and on **trust in the signer**"

**That is Krawetz's "keeping honest people honest" argument, in a US standards publication, with the social-convention dependency named explicitly.** It is the more citable version for any room that would discount a blogger.

**And their parenthetical is the composite-image problem:** "an image signed by a camera **may still have been modified by on-camera AI**." **NIST anticipated in 2024 what Krawetz found on every Pixel 10 photograph in 2025.**

### 7. The taxonomy gap survives, and so does the procurement risk

**Provenance data tracking is still watermarking plus metadata. Blockchain appears only as an appendix tag on frameworks, and "distributed ledger" appears zero times.**

**So the procurement observation from the draft node stands unchanged, and is now confirmed against the final:** a compliance function working from NIST's framework still has no box for us. **That is a real environmental fact and it belongs in the strategic conversation, not just the corpus.**

## Open questions

- **Why did NIST reclassify Attestiv?** Vendor-supplied categories, an editor's judgement, or a change at Attestiv? **The comment docket may say.**
- **Did anyone in the docket argue for a ledger category?** Twenty-plus filings, of which we have read one.
- **International Standard Content Code / ISO 24138**, named here as the perceptual-hashing example and named by Norton Rose as a proposed EU AI Act compliance route. **Two independent pointers to the same standard and we hold nothing on it.**
- **Has NIST published anything since November 2024?** The AIRC page lists "Frontier Research on Mitigating Risks from Synthetic Content: A Call to Action," unread.
- **The AI RMF mapping in Section 6** is unread and is the part a compliance-driven carrier would actually be handed.

## Sources referenced in this node

```refs
- key: iso-24138-iscc
  authors: International Organization for Standardization
  title: International Standard Content Code (ISCC)
  identifier: ISO 24138
  type: standard
  status: unverified
- key: numbers-protocol-nist-listing
  authors: Numbers Protocol
  title: Numbers Protocol, the decentralized provenance standard
  type: webpage
  status: unverified
```

## Child links to follow

- The NIST-2024-0001 comment docket beyond Truepic's filing
- ISO 24138, the International Standard Content Code
- NIST, "Frontier Research on Mitigating Risks from Synthetic Content: A Call to Action"
- [[nist-ai-100-4-synthetic-content-ipd]], the draft this supersedes and corrects
- [[truepic-nist-ai-100-4-response]], the comment that changed the taxonomy
