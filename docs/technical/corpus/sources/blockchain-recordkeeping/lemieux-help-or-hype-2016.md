---
node: lemieux-help-or-hype-2016
cluster: blockchain-recordkeeping
themes: [archival-science, anchor-vs-reach, claim-law, indelible-positioning, regulatory]
status: analyzed
title: "Lemieux, Blockchain Technology for Recordkeeping: Help or Hype? (SSHRC, UBC, 2016): blockchain does not address RELIABILITY, and Ontario's land registry shows what does. Trustworthiness needs both a reliable record and the trustless preservation of the chain"
author: "Dr. Victoria L. Lemieux (Investigator), University of British Columbia, with contributing authors. SSHRC Knowledge Synthesis Grant Study"
url: https://blogs.ubc.ca/recordsinthechain/files/2018/06/FinalReport_Volume2.pdf
source_type: report
date_published: 2016-10
date_captured: 2026-09-15
epistemic_status: "**Read from the UBC-hosted open PDF, extracted locally with `pdftotext -enc UTF-8`, 3,545 lines.** **Every quotation below was verified present in the extracted text and its attribution was checked in surrounding context before being recorded.** ⚠ **THIS IS VOLUME 2: APPENDICES of a two-volume background paper. It is multi-contributor: the legal section quotes Lemieux in the third person, so those sections were written by contributors applying her framework.** **Attribution below distinguishes Lemieux's quoted words from a contributor's analysis, because the two carry different weight.** ✅ **VOLUME 1 WAS LOCATED AND READ on 15 September 2026, at the same UBC path with the filename changed, and its nine Key Messages are recorded below.** **Both volumes are now held and extracted locally.** ⚠ **Obtained after the C.I.C. could not get Lemieux 2016 (Records Management Journal) out from behind the Emerald paywall. This is a DIFFERENT work by the same investigator from the same year, not a substitute for that paper, and it is not cited as one.**"
relevance: "Proposal B's thread 2 asked where Lemieux says blockchain recordkeeping fails, with the standing instruction to read the criticism before the advocacy. This is that, it is open access, and it supplies the single clearest statement in the corpus of what our architecture does and does not deliver, in the vocabulary of the discipline that owns those terms."
parents: [interpares-authenticity-reliability-duranti]
children: []
cite_authors: "Lemieux, V. L."
cite_year: 2016
cite_title: "Blockchain technology for recordkeeping: Help or hype? Volume 2: Appendices"
cite_publisher: "University of British Columbia (SSHRC Knowledge Synthesis Grant)"
cite_type: report
cite_status: ratified
cite_provenance: external
---

# Blockchain Technology for Recordkeeping: Help or Hype?

> ⭐ **BUCKET: claim law, so all four buckets. Hardest on `indelible.Imagery`, where this is the objection a carrier's counsel would raise, and Lemma-wide as vocabulary.**

## 1. 🚨 Lemieux's own words, quoted in the report and attributed to her there

> Does using the Bitcoin Blockchain ensure the trustworthiness of the records? No. **Trustworthiness is only guaranteed if the records are both reliable and authentic.** Blockchain solutions do not address the reliability of records, and there are many features of the Bitcoin Blockchain that may negatively affect the authenticity of information as well.

⚠ **Attribution, checked rather than assumed: the report introduces this with "As Victoria Lemieux explains" and closes it "(2016)".** **These are her words, quoted inside a report she is the investigator of.**

⚠ **And the scoping condition matters, because the report states it immediately before the quote:** this applies *"at least with regards to systems where the records themselves are created and maintained OUTSIDE of the blockchain."*

⭐⭐⭐ **That scoping condition is the distinction blocker 23 draws, arriving from archival science.** **The report's author then continues, in their own voice rather than Lemieux's:** *"The issue of reliability is different with regards to cases such as smart contracts or smart probate, where the record itself is hashed to the blockchain. In such a case, reliability is inherently bound up in the blockchain."*

⚠ **Read carefully, because it is tempting to over-read.** **"Inherently bound up in" is not "guaranteed by", and the sentence is not elaborated.** **What it establishes is that the case where the record itself is hashed is treated as a DIFFERENT case from anchoring a pointer to a record held elsewhere.** ⭐ **We are in the second case. Adobe, per blocker 23, is in the first. This is the first source in the corpus to draw that line in reliability terms rather than in architectural ones.**

---

## 2. ⭐⭐⭐ Ontario's land registry, and the sentence that completes the argument

**On how reliability actually gets established in a working registry, from the report's legal appendix:**

> Under the Land Registration Reform Act, only "lawyers entitled to practice law and who have obtained the required Real Estate Practice Coverage Option (REPCO) from Lawyers Professional Indemnity Company are able to approve electronic documents containing compliance with law statements"... **In other words, a trusted party (a lawyer) must certify the reliability of the record in order to enter it into the system.** Once such a record is entered, the law presumes that other parties may rely upon it as being both reliable and authentic.

**And then the closing sentence, which is the whole thesis in one line:**

> Such a system could theoretically employ blockchain technology to improve its authenticity, but **the value of the records as a trustworthy memory of land rights needs both the trust of a reliable record and the trustless preservation of the blockchain.**

🚨🚨🚨 **That is simultaneously the strongest validation and the sharpest constraint this corpus holds.**

*   ⭐ **Validation: blockchain's contribution is to AUTHENTICITY, which is exactly and only what we claim.**
*   ⛔ **Constraint: trustworthiness needs BOTH, and the other half comes from a party who certifies reliability and carries liability for doing so.** **In Ontario that is a lawyer with professional indemnity coverage making a legally binding assurance.**

---

## 3. 🚨 The accredited-party pattern is now at five instances and it has a clean shape

**This corpus has been recording the same structure from five unrelated directions without naming the shape.**

| where | who supplies reliability |
|---|---|
| **eIDAS Article 41** | a **qualified trust service provider** |
| **Vermont 12 V.S.A. § 1913** | a **qualified person** making a declaration |
| **China, Online Litigation Rules Art. 17** | a **filed deposition platform**, assessed on four factors |
| **天平链 and 至信链** | **institutional endorsement**, stated as half the trust model |
| **Ontario land registry** | a **lawyer with indemnity coverage** certifying compliance |

⭐⭐⭐ **The shape: the technology supplies integrity and contributes to authenticity. An accredited party supplies reliability, and carries the liability that makes the certification worth something.** **We have deliberately refused to be an accredited party, and that refusal is architectural rather than accidental.**

⭐⭐ **Which reframes the objection usefully rather than defusing it.** **The right answer is not that we also supply reliability, because we do not.** **It is that we supply one half of a two-part requirement, we say which half, and we do not pretend the other half is unnecessary.** ⚠ **In an insurance claim the reliability half is the carrier's own adjudication, which they already perform and already own. That is an argument worth testing with S3 rather than asserting.**

---

## 3b. 🚨 Volume 1's nine Key Messages, and two of them are about us

**Located on 15 September at the same UBC path with the filename changed. 422 lines, extracted locally.** **These are the study's own numbered Key Messages, quoted verbatim.**

⭐⭐⭐ **Key Message 2 states our thesis, by an archival scientist, in 2016:**

> the blockchain aims to change the way that **the authenticity of records is established from reliance on a trusted third party to a system-based mode of establishing authenticity**

**That is exactly the distinction between us and the five-instance accredited-party pattern, named from the other side of the table.** ⚠ **She is describing what blockchain AIMS to do, not endorsing that it succeeds, and the rest of the report is largely about where it does not.**

🚨 **Key Message 3 is the warning, and it names a claim adjacent to ones we could easily make:**

> Claims associated with use of blockchain technology for recordkeeping are, in a number of cases, **overhyped**. As an example, **blockchain solutions that claim to provide "archival" solutions do not actually preserve or provide for long-term accessibility of records.**

⛔ **PROPOSED FOR CLAIM LAW, not made: no artifact of ours may describe what we do as archival, or as preservation.** **We anchor a proof; Walrus stores the bytes under its own retention terms; neither is long-term preservation in the archival sense, and this is the discipline saying so.**

**The other messages worth carrying:**

*   **Message 1: blockchain "is a recordkeeping technology, in the archival science sense of the term, as much as it is a value transfer technology."**
*   **Message 4: "There appears to be little awareness in the blockchain community of archival science... or of recordkeeping requirements and standards derived from them."** ⭐ **Which is why this cluster existed as a hole.**
*   **Message 7: blockchain records "must be managed as legal evidence alongside other records", including "how best to preserve their long-term authenticity and accessibility as evidence."**
*   **Message 9: "There is growing support for the introduction of technical standards relating to blockchain technology."** ⚠ **Read against the ISO-IEC-ITU landscape map, which nine years later files ledgers under Related Standards and does not reach recordkeeping at all.**

⭐⭐ **And the report's stated risk if the hype is not corrected, which is the harm our own mission names:**

> Businesses and citizens will not be able to protect their legal rights or defend against legal claims due to **unreliable and inaccessible records** created on overhyped blockchain solutions.

---

## 4. What this does NOT do

⛔ **It is not a substitute for Lemieux 2016 in Records Management Journal**, which remains paywalled and unread, and nothing here is cited as that paper.
⛔ **It is Volume 2, the appendices.** **Volume 1 holds the main findings and was not located.**
⚠ **It is from 2016 and refers to the Bitcoin Blockchain specifically.** **Ten years of both blockchain and archival scholarship sit on top of it.**
⛔ **No artifact may cite this until ratification, like everything else in this corpus.**

## Connections

- **[[interpares-authenticity-reliability-duranti]]**, the parent, which supplies the definitions this report applies.
- **[[china-spc-internet-court-provisions]]**, **[[china-judicial-deposition-platforms]]** and the eIDAS and Vermont record: the other four instances of the accredited-party pattern.
- **Blocker 23**, whose pointer-versus-content distinction this states in reliability terms.
- ⛔ **Owed: Volume 1 of this study; Lemieux 2016 in RMJ; and her IJACSA 2018 archival-theoretic evaluation framework, whose publisher PDF path 404'd.**
