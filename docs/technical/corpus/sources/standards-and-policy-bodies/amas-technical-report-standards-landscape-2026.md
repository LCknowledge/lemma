---
node: amas-technical-report-standards-landscape-2026
cluster: standards-and-policy-bodies
themes: [standards-bodies, regulatory, competitive-landscape, anchor-vs-reach, indelible-positioning]
status: analyzed
title: "IEC, ISO and ITU, Technical Report on AI and Multimedia Authenticity Standards, Edition 2 (2026): the official map of the whole landscape contains ZERO references to hardware, attestation, sensors, devices or capture time, and relegates ledgers to a supporting technology"
author: "Secretariats of IEC, ISO and ITU, under the World Standards Cooperation (AI and Multimedia Authenticity Standards Collaboration)"
url: https://s41721.pcdn.co/wp-content/uploads/2022/06/IEC-ISO-ITU-Technical-Report-on-AI-and-Multimedia-Authenticity-Standards_Edition2.pdf
source_type: org-site
date_published: "2026 (Edition 2; announced by ITU 10 July 2026)"
date_captured: 2026-09-13
epistemic_status: "**Read in full from the publisher-hosted PDF, fetched and extracted locally with `pdftotext -enc UTF-8`, 1,474 lines.** **Every quotation verified present in the extracted text.** ⚠ **DATE: the document states Edition 2 and carries a 2026 copyright line; it does NOT print an exact publication date inside the text as read. ITU's own hub article is dated 10 July 2026 and a search summary said 3 July. The exact date is NOT established and is written here as 2026.** ⚠ **The PDF's embedded metadata title is `WSC_2025_negative`, which is cover artwork from May 2025 and is NOT the document's identity.** ⚠ **Annexes A and B are tables and survive extraction poorly; the standard-by-standard categorization tables were not read cell by cell.** ⭐ **The absence findings below were tested with individual term searches over the complete extracted text rather than inferred from a single combined search.**"
relevance: "Proposal E was opened on the reasoning that this is the room where the rules get written, and that if the landscape map names a gap our architecture fills, that would be the single most useful sentence available to this organization. It does not name that gap. It does not contain the vocabulary in which that gap could be stated. That absence is a larger finding than the sentence would have been."
parents: []
children: [amas-policy-paper-multimedia-authenticity-2025]
cite_authors: "International Electrotechnical Commission, International Organization for Standardization, & International Telecommunication Union"
cite_year: 2026
cite_title: "Technical report on AI and multimedia authenticity standards: Mapping the standardisation landscape (Edition 2)"
cite_publisher: "World Standards Cooperation"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# Technical Report on AI and Multimedia Authenticity Standards, Edition 2

## Summary

**This is the ISO, IEC and ITU map of the entire digital media authenticity standards landscape, produced by the three secretariats under the World Standards Cooperation.** It sorts the field into **five clusters: content provenance, trust and authenticity, asset identifiers, rights declarations, and watermarking**, and carries a gap analysis in four categories.

🚨🚨 **The whole capture layer is missing from it, and so is our vertical.**

---

## 1. The absence, measured rather than asserted

**Individual case-insensitive term counts over the complete extracted text of the official landscape map:**

| term | occurrences |
|---|---|
| **hardware** | **0** |
| **attestation** | **0** |
| **secure element** | **0** |
| **sensor** | **0** |
| **device** | **0** |
| **capture time / capture-time** | **0** |
| **PUF** | **0** |
| **evidence** | **0** |
| **court** | **0** |
| **chain of custody** | **0** |
| **insurance** | **0** |
| camera | 1, in a list of example workflows |
| blockchain / ledger | 3 each, all in one paragraph |

⭐⭐⭐ **A body convened by three international standards organizations to map this exact field does not use the word "device" once.** **Media authenticity, as the official landscape defines it, is a problem about metadata, manifests, identifiers, rights and watermarks attached to content after it exists.**

**And the report's own definition of the leading cluster says who it is for, verbatim:**

> This is particularly important in use cases and applications where the authenticity and accountability of content is paramount, such as in **journalism, scientific research, and digital art**.

⛔ **Not evidence. Not claims. Not insurance.**

⚠ **AND THE SCOPE OF THAT OBSERVATION HAS TO BE STATED, because 1G wrote it unscoped first and the C.I.C. corrected it on 15 September.** **Read against `indelible.Imagery`, whose Constitution fixes it permanently and exclusively to deepfake prevention for insurance carriers, those three constituencies are out of scope and the absence is total.** **Read against the organization, it is not.**

**The four-bucket venture scope, which this corpus established on 12 September in `canon/THREAT_MODEL_GROUNDING.md` and carries as the venture-scope column on every cluster proposal, is what makes the difference sayable:**

| bucket | how the report's named constituencies land |
|---|---|
| **`indelible.Imagery`** | **Out of scope, and the absence of evidence, claims and insurance from the map is the finding** |
| **`indelible.Infrastructure`** | ⭐ **Scientific research is arguably IN scope**, given the environmental remote-sensing path |
| **`indelible.Systems`** | **Neither named nor excluded by this report, which does not reach AI coordination at all** |
| **Lemma open research** | ⭐⭐ **Journalism, scientific research and digital art are all plausible licensees of the shared research.** **The architecture exists so others build what this venture does not** |

⭐⭐ **And one sharper point from the C.I.C., 15 September: the insurance narrowing is not as narrow as it sounds.** **Carriers underwrite every industry, so a claims capture pipeline reaches whatever underwriters insure.** ⚠ **That is an observation about reach, NOT a licence to widen the venture's stated scope, which the Constitution fixes and only the C.I.C. can change.**

---

## 2. What this means, and it cuts both ways with the unfavorable side being larger

⭐ **The favorable reading.** **The room where the rules get written has not addressed capture-time anchoring at all.** **It is genuinely unoccupied space in the official map, which is unusual for a field this crowded, and a gap analysis that does not mention the capture layer is not a gap analysis that rejected it.**

🚨 **The unfavorable reading, which is better supported.** **This compounds two findings already on our board rather than relieving them.** **This corpus already records that three jurisdictions compel marking of AI output and none obliges anyone to prove a photograph authentic, and therefore that no artifact may imply regulatory tailwind.** **Now the standards side says the same thing from a different direction: there is no standardization tailwind either.** ⛔ **If the bodies convening the field do not have vocabulary for capture-time hardware provenance, there is no standards-driven demand forming behind it.**

⚠ **And it sharpens blocker 18.** **Blocker 18 asks why anchoring did not sell. Part of the answer may be that it was never on anybody's map.**

---

## 3. 🚨 Ledgers are filed under "Related Standards", not under provenance

**The five core clusters do not include distributed ledgers.** **DLT appears in Section 5, Related Standards, introduced as covering "foundational technologies and practices that complement the main categories."** **Verbatim:**

> Blockchain and Distributed Ledger Technologies (DLT) provide a well-established approach to decentralized, tamper-evident ledgers that can be used to record information about the provenance and integrity of digital assets. By leveraging cryptographic techniques, these technologies enable transparent and immutable records of content creation, modification, and transfer. Standards such as those from ISO TC 307 (Blockchain and distributed ledger technologies) and the W3C (e.g., Verifiable Credentials and DIDs) are increasingly referenced in digital media workflows.

⭐⭐ **This is independent support for claim law blocker 23, from the highest-authority source available.** **"A well-established approach" is exactly the opposite of a differentiator, and the international standards bodies place ledgers beside Creative Commons licensing as complementary infrastructure rather than as a provenance mechanism in their own right.** ⛔ **No artifact may present ledger anchoring as novel or as a category of its own. The bodies that define the categories do not give it one.**

⭐ **What survives is the distinction blocker 23 already draws and it survives intact:** **the difference is in WHAT is anchored, a content hash rather than a pointer, and nothing in this report engages that question at all.**

---

## 4. The gap analysis, quoted in full because it is short and it is not about us

> The standards landscape faces systemic challenges that hinder their efficacy, adoption, and societal alignment. These challenges and gaps can be categorized into governance, access, technical performance, and societal impact. High barriers to entry and non-transparent decision-making processes marginalize diverse stakeholders, while fragmented, paywalled, and IP-encumbered standards complicate implementation for SMEs and researchers. As these standards are adopted, especially at scale, they can struggle with adaptive threats, end-to-end lifecycle security, and consistent privacy protections.

> The slow pace of traditional standardization fails to keep up with the rapid evolution of AI technology, leading to fragmented industry solutions. Bridging these gaps requires a move toward agile, open-access, and rights-respecting standards that include sector-specific implementation profiles and rigorous, standardized performance metrics.

⭐⭐ **Three phrases in there are worth keeping and none of them is about capture.**

*   **"paywalled, and IP-encumbered standards complicate implementation for SMEs and researchers."** ⭐ **The convening bodies name paywalling and IP encumbrance as a barrier.** **That is the patent-commons argument and the open-verification argument, stated by ISO, IEC and ITU about their own field.** ⚠ **It is not an endorsement of us and must never be quoted as one.**
*   **"they can struggle with adaptive threats, end-to-end lifecycle security."** **An acknowledgment that the deployed standards do not hold up end to end, which is consistent with everything this corpus holds on C2PA.**
*   **"sector-specific implementation profiles."** ⭐ **A named, official mechanism for a vertical profile.** **Insurance is a sector. This is the closest thing in the document to a place our work could attach.** ⛔ **Purely an observation about the mechanism. We have read a report, and nothing more.**

---

## 5. What the report does cover, so the map is not misread as empty

**JPEG Trust is covered across three parts:** Core foundation, Trust profiles catalogue, and Media asset watermarking. **C2PA appears eight times.** **The related-standards section also names IETF SCITT**, which this corpus already holds as RFC 9943, **and the Decentralized Identity Foundation's Creator Assertion Working Group**, which is the body the World Privacy Forum report warns about in the identity vein.

⚠ **So the report is thorough about the manifest-and-watermark stack and thin to absent about everything below it.** **That is a boundary in the field, not a defect in the report.**

## Connections

- **[[amas-policy-paper-multimedia-authenticity-2025]]**, the policy half, which independently shows the same absence.
- **Claim law blocker 23**, which this node supports from the highest-authority source in the field.
- **The no-regulatory-tailwind finding**, which now has a standards-side twin.
- **Blocker 18**, why anchoring did not sell, which this makes harder rather than easier.
- ⛔ **JPEG Trust itself is still unread. This report describes it; the standard is a separate source and the corpus holds none of it.**
