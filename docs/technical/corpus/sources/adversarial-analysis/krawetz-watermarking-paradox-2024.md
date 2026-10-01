---
node: krawetz-watermarking-paradox-2024
cluster: adversarial-analysis
themes: [anchor-vs-reach, threat-models, regulatory, unforgeability-vs-surveillance, epistemic-infrastructure]
status: analyzed
title: "The Watermarking Paradox (Krawetz, Hacker Factor, September 2024): the structural case against invisible watermarking, four US bills trying to mandate it, and the sentence that names insurance evidence and the checksum problem outright"
author: "Neal Krawetz (Hacker Factor)"
url: https://hackerfactor.com/blog/index.php?/archives/1042-The-Watermarking-Paradox.html
source_type: article
date_published: 2024-09-08
date_captured: 2026-09-11
epistemic_status: "**primary, read via a rendering browser after the site returned HTTP 403 to a direct fetcher**; no user agent spoofed and no bot challenge completed. **Read directly: the legislative survey, the visible-versus-invisible taxonomy, the full enumeration of invisible-watermark hiding places, the problems section including altered content, disclosure, proprietary lock-in and the confidentiality conflict, the local-processing dilemma, the Watermarking Paradox itself and the multiple-watermark corollary.** ⚠ **The page was read to a 10,000 character limit and is TRUNCATED inside the multiple-watermarks discussion**; the corollary's final statement is taken from its recap in [[krawetz-reversing-synthid-2026]] rather than from this page. ⚠ **Legislative details, including bill numbers and the COPIED Act section reference, are as he states them and were NOT independently verified against the bill texts.** **They are queued for verification before any use.**"
relevance: "the structural argument beneath the two empirical audits, and the source of the explicit statement that watermarking breaks a checksum and is therefore wrong for insurance evidence. It also surfaces four pieces of US legislation attempting to mandate the technique."
parents: [krawetz-reversing-synthid-2026]
children: [copied-act-s4674, hr7766-deceptive-ai-act, california-ai-watermark-bill]
cite_authors: Krawetz, N.
cite_year: 2024
cite_title: The watermarking paradox
cite_container: The Hacker Factor Blog
cite_publisher: Hacker Factor
cite_type: web
cite_status: agent-verified
cite_provenance: external
---

# The Watermarking Paradox

## Summary

**Written in September 2024, before the two empirical audits, this is the structural argument: invisible watermarking cannot work for provenance regardless of how well any particular implementation is built.** The two 2026 posts are the measurements; this is the theory they confirm.

⭐ **It also opens with something the corpus did not have: four US legislative efforts to mandate watermarking, backed by the C2PA steering committee.**

## Key claims (with quotes)

### 1. ⭐⭐⭐ The sentence that names our vertical and our architecture in one breath

> *"**Watermarking alters the image contents.** Even if a human can't see it, the fact that the contents were modified can be problematic for some applications (**e.g., photographic evidence for legal, insurance, or banking industries**). **If the checksum doesn't match, then it breaks the chain of custody. For this reason, you should never watermark content after submitting it as evidence.**"*

### 2. ⭐⭐ Four attempts to legislate it, backed by the incumbents

- **A California bill** to require watermarking all AI images, backed by **Adobe, Microsoft and OpenAI**, all C2PA steering committee members.
- **H.R. 7766**, the *Protecting Consumers from Deceptive AI Act*.
- **S. 2765**, the *Advisory for AI-Generated Content Act*.
- 🚨 **The COPIED Act**, which *"would make it illegal to remove watermarks from AI-generated images, **with no exceptions for unintentional removals due to post-processing and editing by creators**. (See the bill's text, Section 6(b)(1).)"* Supported by **Microsoft, Google and other C2PA steering committee members.**

**His reading:** *"It appears that Microsoft, Adobe, and other members of C2PA are trying to codify the faulty C2PA approach into law."*

### 3. 🚨 The confidentiality conflict, with an example that forecloses the workaround

**Detection by upload fails for sensitive material.** His example is deliberately extreme and decisive: **submitting known child sexual abuse material to a vendor for watermark detection is distribution, a felony.** *"**Even law enforcement cannot do this.** (This is one of the significant oversights in the EU's recent passing of the 'AI Act'.)"*

⭐ **And the alternative is closed too.** Local detection *"requires vendors to distribute their solutions to users. This permits users to reverse-engineer the technology and leads to the same disclosure problem that permits easy removal, alterations, and forged watermarks."*

**So the dilemma is structural: upload and lose confidentiality, or distribute and lose the secret.**

### 4. The Paradox itself

> *"If the watermarking method is only known to a specific vendor, then how do you know which vendor?"*

**Metadata cannot resolve it:** *"if the metadata says 'OpenAI' but OpenAI's tools find no watermark, does that mean there is no watermark? Or could the metadata be altered and misleading?"* **And there is "no 'complete list of watermarking technologies'."**

**Which produces the closing question:** *"if you can't find a watermark in a file, then is the file watermarked?"*

### 5. ⭐ An attack predicted in 2024

> *"I eagerly await **watermark hijacking attacks**, where someone can decode the same watermark but intentionally returns alternate information. Then they just need to replace the C2PA soft bindings to specify the attacker's watermark validation service."*

### 6. Vendor continuity as a failure mode

> *"What if the vendor goes out of business? Then nobody can validate it anymore."*

### 7. On visible watermarks he is notably fair

*"Personally, I have no problems with visible watermarks... The visible watermark shows the intent of the owner to retain their intellectual property... As attribution methods go, visible watermarks are often a 'good enough' solution."* ⭐ **He is not against watermarking as such; he is against it carrying an evidentiary claim.**

## Relevance to indelible

**All analysis in this section is 1G's.**

### ⭐⭐⭐ The checksum conflict is now sourced rather than inferred

**In the SynthID node 1G inferred that watermarking and content-hash anchoring are structurally incompatible and flagged it as unaddressed in canon.** ⭐ **This post states it directly, names insurance among the affected industries, and gives the operational rule: never watermark content after submitting it as evidence.**

⚠ **The inference is now a sourced claim, and the open engineering question it raises is unchanged and still unanswered: what happens to our anchor if the capture device watermarks its own output?** **Routed to the Executive Engineer and 1B.**

### 🚨 The legislative thread is genuinely new and may matter more than the technical one

**The corpus holds a regulatory node establishing that China, the EU and California compel marking of AI output and that none obliges anyone to prove a photograph authentic.** ⭐ **This adds that at least four US efforts have tried to mandate the specific mechanism that the 2026 audits show does not work.**

⚠ **The COPIED Act provision is the one to watch: criminalizing watermark removal with no exception for ordinary post-processing would make routine editing a legal hazard**, and every one of these bills is backed by the companies whose implementations carry 10 to 20 percent false-positive rates.

⭐ **It also sharpens our existing claim-law position rather than changing it.** **No artifact may imply regulatory tailwind for capture anchoring, and that holds.** ⚠ **But the honest observation is that the regulatory current runs toward marking the synthetic, not toward proving the real, and these bills are more of the same current.** ⛔ **Their current status is unknown to this corpus and 1G has not verified the bill numbers against their texts.**

### ⭐ The confidentiality argument is the strongest market point in the whole watermarking thread

**A carrier cannot upload claim imagery to a vendor to ask whether it is synthetic.** ⭐ **His CSAM example proves the general case by extremity: there exists material that legally cannot be submitted, so any detection architecture requiring submission is incomplete by construction.**

⚠ **And it is an argument we may make cleanly because it costs us nothing and is not about us.** **Our verification sends nothing to anyone.** **Blocker 24's RPC-observability caveat still applies and is a much smaller leak than uploading the image itself.**

### The paradox has a mirror aimed at us, and we should hold it

**"If you can't find a watermark in a file, then is the file watermarked?"** ⭐ **Our version: if a file has no anchor record, what does that mean?** **The corpus already records the answer as nothing, and that absence must never read as inauthenticity.** ⚠ **Krawetz's paradox is the same epistemic shape, and it is a useful reminder that our own honest answer to it is unsatisfying to a buyer.** **Saying so first is the practice claim law requires.**

## Open questions

1. ⛔ **What is the current status of the four bills, and do the numbers and the COPIED Act section reference check out?** **Stated by Krawetz in September 2024 and NOT verified.** **Must be verified before any use, per the sourcing rule that cost us three dead citations on 7 September.**
2. **Has a watermark hijacking attack been demonstrated since 2024?** He predicted it. ⛔ **Unknown.**
3. **Does the EU AI Act really have the detection-by-submission gap he describes?** ⚠ **His claim, unverified, and it bears on the regulatory node the corpus already holds.**
4. **How many watermarking technologies exist?** His paradox rests on there being no complete list. ⚠ **Worth testing rather than assuming; a partial list would already weaken the paradox.**

## Child links to follow

- **copied-act-s4674**, **hr7766-deceptive-ai-act**, **california-ai-watermark-bill.** Open question 1, all three unverified. Forward references: spawned but unwritten.
