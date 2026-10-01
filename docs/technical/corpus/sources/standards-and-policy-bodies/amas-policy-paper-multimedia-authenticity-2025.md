---
node: amas-policy-paper-multimedia-authenticity-2025
cluster: standards-and-policy-bodies
themes: [standards-bodies, regulatory, competitive-landscape, indelible-positioning, anchor-vs-reach]
status: analyzed
title: "AMAS Policy Paper, Building Trust in Multimedia Authenticity through International Standards (Buttle and Parokkil, 2025): C2PA is being accelerated into an ISO standard, and an ISO-led paper states our mission's second failure mode in its own words"
author: "Carol Buttle and Cindy Parokkil, for the AI and Multimedia Authenticity Standards Collaboration (IEC, ISO, ITU under the World Standards Cooperation)"
url: https://s41721.pcdn.co/wp-content/uploads/2021/10/AMAS-Policy-Paper-Building-Trust-in-Multimedia-Authenticity-through-International-Standards-Web-V5.pdf
source_type: org-site
date_published: "2025-07-11 (launched at the AI for Good Global Summit, Geneva)"
date_captured: 2026-09-13
epistemic_status: "**Read in full from the publisher-hosted PDF, fetched and extracted locally with `pdftotext -enc UTF-8`, 1,985 lines.** **Every quotation verified present in the extracted text.** **Edition 1, authored under the Policy Pillar of AMAS, which is led by ISO.** ⚠ **The launch date of 11 July 2025 comes from ISO's and ITU's announcements rather than from a date printed in the body as read.** ⚠ **The document contains checklists and tables that survive extraction unevenly; the argument and the named standards were read, the checklist tables were not read row by row.** ⚠ **A more recent policy paper on the emerging legal landscape for generative AI (July 2026) was named in the cluster proposal and was NOT located as a retrievable document in this session. UNBLOCKER: a direct link from the AMAS publications page.**"
relevance: "Proposal E dot 3 asked for the policy half of the AMAS output. It supplies two things the technical report does not: the single most authoritative external statement of our mission's second failure mode, and the news that the incumbent standard is being accelerated into an ISO standard."
parents: [amas-technical-report-standards-landscape-2026]
children: []
cite_authors: "Buttle, C., & Parokkil, C."
cite_year: 2025
cite_title: "Policy paper: Building trust in multimedia authenticity through international standards"
cite_publisher: "World Standards Cooperation"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# AMAS Policy Paper: Building Trust in Multimedia Authenticity

## Summary

**The policy companion to the standards landscape map, aimed at policymakers and regulators.** Two findings matter and they point in opposite directions: **it states our mission's harder half better than most of our own artifacts do**, and **it reports that C2PA is on track to become an ISO standard.**

---

## 1. ⭐⭐⭐ Our mission's second failure mode, stated by an ISO-led policy paper

**Verbatim:**

> This not only endangers victims but erodes public confidence in all forms of media, leading to outright dismissal of authentic media. This has profound implications for journalism, governance, justice and social cohesion, especially if **legitimate evidence is wrongly perceived as fabricated**. The risk is in no longer just being fooled, **it's in becoming cynical of everything, including the truth**.

⭐⭐⭐ **Compare the Constitution, Part 1: "Two things break at once. Fake evidence passes as real, and real evidence is dismissed as fake. The second failure is the one nobody prices: once any record could be fake, every record is arguable, and that cost lands on the person who did nothing wrong."**

**This is that argument, from IEC, ISO and ITU, in a document written for regulators.** ⭐⭐ **It is better differentiation and better mission material than a vendor quote, because the source has no product to sell and no stake in our category.** ⚠ **It is an unratified citation like everything else in this corpus, and no artifact may use it until ratification happens.**

⚠ **And it corroborates a constraint rather than only a claim.** **This corpus already records that a false positive in a claims context is a mechanism for wrongly doubting a genuine claim, which is the harm the mission names.** **"Legitimate evidence wrongly perceived as fabricated" is the same sentence from the policy side.**

---

## 2. 🚨 C2PA is being accelerated into an ISO standard

**Verbatim:**

> Content Credentials is being accelerated to become an ISO standard; **ISO/CD 22144, Authenticity of information - Content credentials**, and as a result, it could soon be officially recognized as a global standard for content provenance and authentication. It provides for cryptographically signed metadata describing the provenance of media that can be attached to the media content during export from software **or even at creation time on hardware**. With the use of Durable Content Credentials two additional layers of preservation for the retrieval of Content Credentials can be incorporated by adding a digital watermark to the media and implementing a robust media fingerprint matching system.

🚨 **This is a material change to the competitive picture and it should reach S4 and S3.** **The specification this corpus documents as failing every one of its own claimed security goals, per the first independent formal analysis, is being accelerated into an international standard.**

⚠ **Two things must travel with that and neither is comfortable.**

*   ⛔ **It does not become less broken by becoming ISO/CD 22144.** **The UMBC formal analysis, the Buchanan forgeries against Assurance Level 2, the Certificate Policy's enrollment-only controls and the optional safe paths are all unaffected by a standards number.**
*   🚨 **And it does not become easier to argue against.** **"The international standard" is a much stronger position in an insurance procurement conversation than "the industry specification", and any artifact that treats C2PA as merely a vendor consortium output will be out of date.**

⭐ **Note the single mention of hardware in the entire paper: "or even at creation time on hardware."** **That is the whole of the capture layer in an ISO-led policy document, and it describes attaching a manifest at creation, not attesting the device.** ⚠ **It confirms the technical report's absence rather than contradicting it.**

⭐⭐ **And Durable Content Credentials are described exactly as this corpus already characterises them: a watermark plus a fingerprint-matching system layered on to recover a manifest that can be stripped.** **Our record already holds that both recovery layers are empirically weak, with TrustMark at a 10 to 20 percent false-positive rate and SynthID reversed.** **The policy paper presents them as preservation; our evidence says they are the reach tier.**

---

## 3. It does reach the courtroom, once, and not our part of it

**Verbatim, on use cases:**

> They can be used to proving ownership and originality in the arena of Digital Art & Non-Fungible Tokens (NFTs); for journalism where it is essential to verify the authenticity of user-submitted photos or videos; social media for detecting manipulated or fake content and **an area of growing importance is making sure digital media used in court has not been altered**.

⭐ **"Making sure digital media used in court has not been altered" is precisely the anchor-tier claim**, named as an area of growing importance by the policy arm of the standards bodies. ⚠ **It is one clause in a list and must not be inflated into a market finding, exactly as the 保险 mention in the Chinese platform material was not.**

⛔ **Measured over the full text: insurance 0, chain of custody 0, attestation 0, sensor 0.** **Court appears once, in the clause above.** **The evidentiary vertical is acknowledged and not developed.**

**It also names SWGDE**, the Scientific Working Group on Digital Evidence, as providing *"guidelines for metadata analysis in digital video authentication."* ⭐ **New to this corpus and worth a node: it is a digital-forensics standards body rather than a media-provenance one, and it sits closer to our claim than AMAS does.**

**And it names ProofMode** alongside ObscuraCam and InformaCam, from the Guardian Project and OpenArchive, as *"leveraging mobile apps ... to support cryptographically verifiable photo, video and audio capture."* ⚠ **ProofMode is already one of the six ledger-anchored instances recorded under blocker 23.**

## Connections

- **[[amas-technical-report-standards-landscape-2026]]**, the technical half, whose absence of the capture layer this paper confirms.
- **Claim law's no-regulatory-tailwind rule**, which this supports from the policy side.
- **The C2PA security record already in this corpus**, which ISO/CD 22144 does not repair.
- ⛔ **SWGDE, named and unread.** ⛔ **JPEG Trust, described and unread.** ⛔ **The July 2026 legal-landscape policy paper, named and not located.**
