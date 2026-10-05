---
node: krawetz-arizona-c2pa-pilot
cluster: adversarial-analysis
themes: [anchor-vs-reach, capture-provenance, threat-models, regulatory, epistemic-infrastructure]
status: analyzed
title: "Crashing Arizona's C2PA Pilot (Krawetz, Hacker Factor, March 2025): a government election-records deployment taken apart file by file, where three official C2PA tools disagree about the same image and anyone can mint a certificate saying Arizona Secretary of State"
author: "Neal Krawetz (Hacker Factor)"
url: https://hackerfactor.com/blog/index.php?/archives/1060-Crashing-Arizonas-C2PA-Pilot.html
source_type: article
date_published: 2025-03-03
date_captured: 2026-09-11
epistemic_status: "**primary, read via a rendering browser after the site returned HTTP 403 to a direct fetcher**, which is the sanctioned route; **no user agent was spoofed and no bot challenge completed.** **Read directly: the surface evaluation of the pilot site, the deep-dive forensic analysis of the Prayer Breakfast photograph, the full timestamp-inconsistency analysis, the certificate-chain analysis, and the certificate-impersonation demonstration.** ⚠ **The page was read to a 18,000 character limit and the final section on addressing false certificates is TRUNCATED mid-sentence.** **Nothing in this node rests on the truncated portion.** ⚠ **This is adversarial analysis by C2PA's most prominent critic, who also sells a competing design (VIDA/SEAL) and runs the analysis tools he cites.** **Treated as a well-evidenced partisan source: the forensic observations are checkable and specific, the framing is not neutral.**"
relevance: "the clearest documented case of a provenance deployment failing in a government evidentiary setting, and the source of the certificate-impersonation finding that is the strongest argument in the corpus for binding a signer to a domain rather than to a text field."
parents: [krawetz-vida-dns-attestation, c2pa-formal-security-analysis-2026]
children: [truepic-cbc-multiple-certificates, ccadb-root-program]
cite_authors: Krawetz, N.
cite_year: 2025
cite_title: Crashing Arizona's C2PA pilot
cite_container: The Hacker Factor Blog
cite_publisher: Hacker Factor
cite_type: web
cite_status: agent-verified
cite_provenance: external
---

# Crashing Arizona's C2PA Pilot

## Summary

**In January 2025 the State of Arizona launched a pilot using C2PA to authenticate images released by the Secretary of State.** Krawetz downloaded every file and took them apart.

**His verdict:** *"every single example that they released demonstrates how C2PA does not work."*

⭐ **The corpus already holds the UMBC finding that an Arizona election-records image validated in January 2025 and failed a year later with the file unchanged. This is the same deployment examined from the inside, and it finds a different and larger set of problems.**

## Key claims (with quotes)

### 1. 🚨 Anyone can mint a certificate that says "Arizona Secretary of State"

**C2PA signing certificates carry a name in a text field and nothing that binds it to the named party.**

> *"With nothing more than me typing text on my computer, I could have a certificate that is as trustworthy as Arizona's real certificate, and just as valid."*

**He shows the OpenSSL prompts and his answers.** The cost of an issuing certificate: *"DigiCert sells them for $379 to $588 per year."*

⭐⭐ **And the comparison that makes the point land:**

> *"you cannot do this same type of certificate impersonation with web-based X.509 certificates. That's because web encryption (HTTPS) includes a domain name in the certificate. The cert is only good for that domain and I cannot impersonate Arizona's real domain. **However, the signing certs chosen for use by the C2PA specification do not include domain names; anyone can impersonate the signer's name.**"*

**He also notes it would not look anomalous:** *"there is no rule that says an organization can only have one certificate... Nobody would think twice if Arizona had two different signing certificates from two different authoritative signing chains."*

### 2. 🚨 Three official C2PA tools give three different answers about the same file

**On the same photograph:** Adobe/CAI reports it was *"produced"* and *"signed"* by the Arizona Secretary of State. **Microsoft** reports that the Secretary of State *"contributed to the creation of this file"*, leaving open whether there were other contributors. **Truepic** lists them as the *"Author"*.

> *"A lack of consistency between the official tools from Adobe/CAI, Microsoft, and Truepic calls into question the reliability of their findings. **(The scientific method requires the ability to reproduce results. Depending on which C2PA tool you use, you will see different interpretations.)**"*

**All three also mis-handle the embedded thumbnail**, reporting no image where a 256x170 preview exists in the JUMBF block, which he reads as shared back-end code.

### 3. ⭐⭐ The signing time is not the capture time, and the interface invites the confusion

> *"there's a signature timestamp that is adjusted to the local time zone... **This is the date when the picture was signed, not when it was photographed. (It was photographed nine months earlier.)**"*

**And on the certificate dates shown alongside:** *"the 'issued on' date could be long before or long after the photo was taken, and the expiration date is ignored by the C2PA specification. **(Worst case: a user may misinterpret the certificate's dates as denoting when the photo was captured.)**"* He calls it *"data for the sake of showing data."*

### 4. The nine-month gap is a broken chain of custody

> *"the C2PA metadata (JUMBF block) says the file was processed and signed on 2025-01-08 20:14:00Z, nearly 9 months later. We don't know what edits happened to this file between when the edits were recorded in the XMP and when the signature was assigned by C2PA. **If this were evidence in a court of law, we would have a broken chain of custody.**"*

**The eclipse images are worse:** the pictured event is 8 April 2024, **the signing certificate was not issued until 19 November 2024**, and signing happened 8 January 2025. *"the filename, pictured event, and signature 9 months later would not authenticate the media. **This could be a forgery.**"*

### 5. Actual timestamp contradictions inside the files

For the Prayer Breakfast photograph: **EXIF** says captured 2024-05-15 07:39:29 at offset -07:00, consistent with the real event. **XMP Create Date** says the same clock time but marked `Z`, that is GMT, **so the XMP appears to predate the capture by seven hours.** **IPTC** carries the same defect.

⭐ **His two teaching rules, which are worth keeping as rules:**

1. *"Unless you have a reason to distrust the metadata, take it at face value."*
2. *"**If there is any inconsistency in any of the metadata, then don't trust any of the metadata.** This is because metadata is too easy to manipulate."*

### 6. The content was substantially edited and the manifest does not say how

The history records one edit and says only *"Added elements"*. ⚠ **He reads error level analysis as showing selective sharpening and recoloring of the overhead sign, flags and parts of the audience**, and is careful: *"I'm not saying that people were added; I'm saying they were selectively sharpened and recolored."*

## Relevance to indelible

**All analysis in this section is 1G's.**

### ⭐⭐⭐ This and the VIDA post are one argument, and together they make the case for domain binding

**The certificate-impersonation finding is the concrete failure that VIDA's DNS binding exists to prevent.** ⭐ **A name in a text field is unverifiable; a domain is verifiable by anyone.** **Read as a pair, these two posts are the strongest coherent design argument in the corpus from outside our own work.**

⚠ **And it lands on us as a question, not as a win.** **Our anchor identifies a content hash and a time, and identifies no author at all.** **We do not have the impersonation problem because we make no attribution claim.** ⭐ **That is genuinely cleaner, and it is also a narrower product: a carrier who wants to know *who submitted this* gets nothing from our anchor.** **The corpus already records identity as a separate roadmap vein, and this is the sharpest illustration of why it is separate.**

### ⭐⭐ The capture-to-signing gap is the single most transferable finding

**Nine months between the photograph and the signature, with no record of what happened in between.** ⭐ **Our architecture's real advantage over the Arizona workflow is not cryptographic, it is temporal: we anchor at capture, so the gap is seconds rather than months.**

⚠ **But claim law's discipline still applies to us and this is why.** **RF-6 already requires that anything shipped say "anchored no earlier than T and no later than the anchoring transaction," never "captured at T."** ⭐ **Arizona is what happens when a system lets a reader collapse those two.** **A user interface showing a signing time next to a photograph, without saying which is which, produced exactly the misreading Krawetz documents.** ⚠ **Any verification surface we build has the same hazard, and this node should be read by whoever designs ours.**

### 🚨 The tool-disagreement finding is the one to carry into an insurance room

**Three official implementations of the incumbent standard give three different accounts of one file.** ⭐ **For an adjuster, or for a court, that is worse than no tool**, because it converts an evidentiary question into a question about which vendor's viewer was used.

⚠ **And the discipline it implies for us: independent re-derivation must give a bit-identical answer regardless of implementation, or we inherit the same problem.** **Our claim that anyone can re-derive the proof client-side is only as good as implementations agreeing.** **The corpus holds no test of that for our own verifier, and it should.**

### The absence-and-presence problem, seen a third way

**Our corpus already records that absence of a manifest must never read as inauthenticity, and that presence can be read as contradiction.** ⭐ **Arizona adds a third failure: presence read as CORROBORATION of the wrong thing.** **The signature was real, the certificate chain was valid, and the reader still learns almost nothing true about the photograph.** ⚠ **A valid signature over an ambiguous claim is not a small problem, and it is the failure mode a narrow claim is designed to avoid.**

## Open questions

1. **Do independent implementations of our verifier agree bit for bit?** ⭐ **Untested. It is the direct analogue of the failure documented here** and it is a cheap test to run once there is more than one implementation.
2. **Has the CCADB or any CA responded to the impersonation route?** ⚠ **The post's final section on addressing false certificates was truncated in this read.** **Worth re-reading that section specifically.**
3. **Does the Arizona pilot still exist?** Launched January 2025, criticized March 2025, and the UMBC study later found a file that validated then failed. ⛔ **Current status unknown.**
4. **What does our own verification surface show a non-technical reader?** ⚠ **This is a design question for 1E and 1A rather than research, and it is raised by the strongest available evidence that the question matters.**

## Child links to follow

- **truepic-cbc-multiple-certificates.** His earlier post on an organization holding multiple independent signing certificates, cited here. Forward reference: spawned but unwritten.
- **ccadb-root-program.** The Common CA Database, which he notes contains the Microsoft root but not most C2PA signing roots. ⭐ **The corpus holds the finding that C2PA's trust list is a parallel PKI; CCADB is the real one it parallels.** Forward reference: spawned but unwritten.
