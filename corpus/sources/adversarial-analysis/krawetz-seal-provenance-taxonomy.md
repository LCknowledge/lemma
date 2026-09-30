---
node: krawetz-seal-provenance-taxonomy
cluster: adversarial-analysis
themes: [anchor-vs-reach, capture-provenance, applied-stack, trust-in-function-not-org, indelible-positioning]
status: analyzed
title: "From VIDA to SEAL, SEAL and JavaScript, and Vulnerability Reporting (Krawetz, 2024 to 2026): the SEAL project thread, a five-way taxonomy of provenance methods that files us in the same category as C2PA, and his definition of a notary system which is almost word for word our own claim"
author: "Neal Krawetz (Hacker Factor)"
url: https://hackerfactor.com/blog/index.php?/archives/1093-SEAL-and-JavaScript.html
source_type: article
date_published: 2026-04-28
date_captured: 2026-09-11
epistemic_status: "**primary, three posts read via a rendering browser after the site returned HTTP 403 to a direct fetcher.** No user agent spoofed, no bot challenge completed. **Read directly: the VIDA to SEAL rename and its reason, the NIST AISIC workshop account, the SEAL versus C2PA comparison on capability, size and complexity; the SEAL-JS announcement, the full five-method provenance taxonomy table with limitations, and the SEAL origins account; and the vulnerability-reporting post's treatment of bug bounties and disclosure hoops.** ⚠ **All three pages were read to character limits and are TRUNCATED before their conclusions.** ⚠ **The fifth post named in tracker item PC-18, The Big Bulleted List (archive 1069), was NOT re-read**; a prior session confirmed it carries no current statistics and that finding is carried forward rather than re-derived. ⚠ **Self-description by the designer of a competing system.** ⚠ **Minor inconsistency noted and not resolved: the SEAL-JS post writes the former name as VITA where every other source says VIDA.**"
relevance: "his taxonomy places blockchain notaries, C2PA and SEAL in one category and defines that category in terms almost identical to our own anchor claim. It also contains his sharpest statement of the blockchain scaling objection, and a second independent instance of browser-side verification, which weakens a differentiator we had been leaning on."
parents: [krawetz-vida-dns-attestation]
children: [seal-specification-signmydata, huggingface-watermark-removal-2024]
cite_authors: Krawetz, N.
cite_year: 2026
cite_title: "SEAL and JavaScript; From VIDA to SEAL; Vulnerability reporting"
cite_container: The Hacker Factor Blog
cite_publisher: Hacker Factor
cite_type: web
cite_status: agent-verified
cite_provenance: external
---

# The SEAL project thread and Krawetz's provenance taxonomy

## Summary

**Three posts spanning September 2024 to April 2026: VIDA is renamed SEAL, presented at a NIST workshop, and gets a browser-based validator.** ⭐ **The most valuable thing in them is not SEAL. It is the taxonomy he writes to situate it, which files our architecture alongside C2PA in a category he defines with unusual precision.**

## Key claims (with quotes)

### 1. ⭐⭐⭐ His five-method taxonomy, and where we sit in it

| Method | What it does | His stated limitation |
|---|---|---|
| **Labels** (IPTC, Getty fields) | Text saying who made it | *"easily be added, altered, or removed without verifying the attribution"*. A *"better than nothing"* heuristic |
| **Visible watermarks** | Overlays and icons | Easy to remove, trivial to insert. **The industry has informally converged on a four-pointed star, and "Google AI has cycled through at least four different icons so far"** |
| **Invisible watermarks** | Steganographic marks | Every vendor differs; obscurity *"does not stop an attacker from removing an existing invisible watermark or injecting a false watermark"* |
| **Perceptual hashes** | Visual similarity search | Needs an index, so a null result is ambiguous; has false positives and negatives; ⭐ *"**Even if there is a match, it does not identify which (if any) is authoritative.**"* |
| **Notary systems** | **"Whether it is blockchain-based, C2PA, or SEAL"** | See below |

**His definition of the notary category:**

> *"the notary attests that the data was signed by a trusted service. **Notary systems make no attempt to authenticate the content itself. Instead, they denote that the data existed from a point of authority.**"*

### 2. 🚨 His scaling objection, in its sharpest form

> *"**Any blockchain solution has serious scaling issues.** (When you're as large as Google or Meta, **you either cannot add to the chain fast enough or you cannot verify it fast enough; you can't have both.**)"*

### 3. ⭐⭐ SEAL-JS, and it has the property we had been claiming as distinctive

> *"The SEAL-JS validator **runs entirely in your browser, requires no dependencies, does not upload files to a remote server, and needs no installs.**"*

### 4. Size and complexity, where SEAL's argument is strong

> *"A typical SEAL signature is under 1K (1024 bytes). A minimal C2PA signature is usually over 12K, and sometimes over 100K."*

⭐ **And the adoption consequence he draws from it:** *"**This is one reason why many social media services strip out metadata.** By keeping the size small, SEAL gives more incentive to keep the intact signature."*

**On complexity:** C2PA requires *"X.509, JUMBF, CBOR, XML, JSON, and more. (These are all required and not optional.) **Adobe's 'c2patool' compiles down to a 21 megabyte executable.**"* SEAL requires a hash, a signature algorithm, DNS, and *"a basic field=value set of strings."*

### 5. ⚠ The rename, and the reason should interest L1

**VIDA became SEAL, Secure Evidence Attribution Label, in September 2024.** The reason: *"one of our open source developers found a potential naming conflict. (**Non-US, non-Europe, which explains why I my previous searches didn't find it.**)"*

**He chose to change early:** *"it's easier to change the name now than battle any potential conflicts later."*

### 6. The NIST workshop, and one observation from it

He presented SEAL at a **NIST AI Safety Institute Consortium** workshop on Content Authentication in September 2024, under Chatham House Rules. Of the C2PA presenter: *"if you didn't already know what C2PA was, then you wouldn't know it from his presentation. He focused on naming companies that support C2PA and some of the currently outstanding bugs; **he never said what C2PA is or does.**"*

### 7. On bug bounties, which bears on escalation 20

> *"some companies have attached stipulations to the payments, such as 'by agreeing to this transaction, you will not make it public without coordinating the disclosure with us.'... **More than a few vendors use bug bounties as a way to bury the vulnerability by paying for silence.**"*

## Relevance to indelible

**All analysis in this section is 1G's.**

### ⭐⭐⭐ Our most-cited critic defines our category in our own words

**"They denote that the data existed from a point of authority."** ⭐ **Strip the last four words and that is our anchor claim.** **He also states, as the category's defining property, that notary systems "make no attempt to authenticate the content itself,"** which is the honesty floor.

⚠ **And the last four words are the whole argument.** **His notary category presumes a point of authority: a trusted service that signs.** **Our anchor has no signer whose authority a verifier must accept; it has a public record whose ordering anyone can re-derive.** ⭐ **That is the distinction to press, and it is now sharper because he has defined the category in a way we do not quite fit.**

### 🚨 The scaling objection needs a real answer, and our current one is incomplete

**The corpus records his earlier form, that no blockchain could handle the volume, and records that Merkle batching answers it.** ⚠ **This version is subtler and our answer does not fully meet it.** **He poses a tradeoff: add fast or verify fast, not both.**

**Batching does address both halves in principle**, since one root covers many captures and a single capture verifies by publishing its proof path. ⚠ **But at the scale he names, the roots still accumulate, and a verifier who wants assurance about the log's consistency has more to check over time, not less.** ⛔ **The corpus has not costed that, and our enterprise model priced gas rather than verification burden.**

⭐ **The honest position: our economics are modeled for insurance volumes, where the objection does not bite, and we have not established that the architecture reaches Google or Meta scale.** **Claim law forbids overclaiming here and this is a good example of why.**

### ⚠ A differentiator gets weaker again

**The corpus already records that browser-side verification with no backend does not distinguish us, because Verifieddit does it too.** ⭐ **SEAL-JS is the second independent instance, from a designer who built it in a few evenings.** ⚠ **It should now be treated as table stakes rather than as a feature, and any artifact presenting it as distinctive should be corrected.**

### ⭐⭐ But the size argument runs strongly in our favor, and we had not made it

**He identifies payload size as the driver of metadata stripping**, and positions SEAL's sub-1K signature against C2PA's 12K to 100K as an adoption advantage.

⭐⭐⭐ **Our anchor stores nothing in the file at all.** **The proof is a public record keyed by the content hash, so there is no sidecar to strip, no manifest to lose and no size to object to.** **On the axis he says drives real-world stripping behaviour, we are at zero where SEAL is at 1K and C2PA at 12K to 100K.**

⚠ **And the honest complement, which must travel with it: our hash does not survive re-encoding at all, where an embedded mark or a fingerprint survives it inexactly.** ⭐ **So the clean statement is that we survive stripping perfectly and re-encoding not at all, and the sidecar designs are the reverse.** **That is a complementary tradeoff between serious approaches, not a win.**

### ⚠ For L1, and it is timely

**A naming conflict in a non-US, non-Europe jurisdiction defeated a search he had actually performed.** ⚠ **`veracity` is routed to L1 on descriptiveness, and this is a reminder that jurisdictional coverage is a separate failure mode from descriptiveness.** **His response, change early because it is cheaper than a fight, is the relevant precedent and it cost him a rename six months in.**

### The bug-bounty note contextualizes escalation 20 without changing it

**Google paid Buchanan $7,500 and closed the report "Won't fix (infeasible)."** ⭐ **Krawetz describes paying-for-silence as a known pattern.** ⚠ **It did not apply in Buchanan's case, since he published.** **Recorded as context, not as evidence about Google's conduct, and 1G has not resolved the ambiguity in either direction.**

## Open questions

1. ⛔ **What is the verification burden of our anchor over a decade at scale?** **His tradeoff claim is the strongest technical objection to our architecture in the corpus and we have costed only gas.**
2. **What does the SEAL specification actually require?** ⛔ **Not opened.** The `signmydata.com` validator and the specification are both public.
3. **Does SEAL establish time?** ⚠ **The VIDA node found no timestamp mechanism.** **SEAL is the successor and this thread does not mention one either**, which strengthens the negative finding without closing it.
4. **What did he demonstrate against Hugging Face's watermark in 2024?** Cited in the taxonomy as his own earlier removal work. ⛔ **Not captured.**

## Child links to follow

- **seal-specification-signmydata.** Open questions 2 and 3. Forward reference: spawned but unwritten.
- **huggingface-watermark-removal-2024.** His 2024 watermark-removal demonstration, predating the SynthID reversal by two years. Forward reference: spawned but unwritten.
