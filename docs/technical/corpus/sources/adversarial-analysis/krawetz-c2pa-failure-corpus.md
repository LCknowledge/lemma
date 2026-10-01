---
node: krawetz-c2pa-failure-corpus
cluster: adversarial-analysis
themes: [anchor-vs-reach, capture-provenance, threat-models, trust-in-function-not-org, indelible-positioning, market-demand]
status: analyzed
title: "The Krawetz C2PA failure corpus, 2024 to 2025: two fully-validating forgeries, the Pixel 10 deployment where two steering-committee members disagree about the same photo, trusted hardware conceded as vaporware in the specification, and the circularity argument that a signature adds nothing to prior trust"
author: "Neal Krawetz (Hacker Factor)"
url: https://hackerfactor.com/blog/index.php?/archives/1073-What-C2PA-Provides.html
source_type: article
date_published: 2025-08-01
date_captured: 2026-09-11
epistemic_status: "**primary, SEVEN posts read via a rendering browser after HTTP 403 to a direct fetcher**; no user agent spoofed, no bot challenge completed. **Read directly: What C2PA Provides (1073), The Sideways Sidecar (1067), Google Pixel 10 and Massive C2PA Failures (1077), C2PA and Authenticated Disinformation (1046), ShmooCon and C2PA Forgeries (1058), C2PA and the CBC (1040), and C2PA and Authentication Updates (1065).** ⚠ **All seven were read to character limits and ALL are TRUNCATED before their conclusions.** ⚠⚠ **Of the nine posts tracker item PC-21 names, two are not read directly: IEEE, BBC, and C2PA (1024) RETURNED AN EMPTY PAGE to the browser and is recorded as a fetch failure rather than skipped; C2PA and the All-Adobe Show (1048) was not fetched, and its subject is covered by 1073's clarification section.** **The BBC episode 1024 covers is summarized in 1065, which was read.** ⚠ **Partisan source: the author designs a competing system and runs the analysis services cited throughout.** **His forgeries are demonstrated and checkable; his characterizations of other people's motives are not.**"
relevance: "the body of evidence behind every C2PA claim in our corpus, read at the primary. It contains the specification's own concession that trusted hardware does not exist, direct evidence that insurance imagery is already arriving C2PA-signed, and the circularity argument that is the strongest available case for anchoring over signing."
parents: [krawetz-seal-provenance-taxonomy, umbc-c2pa-formal-analysis, krawetz-arizona-c2pa-pilot]
children: [krawetz-big-bulleted-list-1069, c2pa-generator-product-security-requirements, pasawg-independent-evaluation]
cite_authors: Krawetz, N.
cite_year: 2025
cite_title: "What C2PA provides; and six related posts on C2PA failures"
cite_container: The Hacker Factor Blog
cite_publisher: Hacker Factor
cite_type: web
cite_status: agent-verified
cite_provenance: external
---

# The Krawetz C2PA failure corpus

## Summary

**Seven posts spanning August 2024 to September 2025, documenting C2PA failures with working demonstrations rather than argument.** ⭐ **Two of them are forgeries that pass every official validator.** One is the first phone deployment. One is the specification's own admission that its trust model depends on hardware that does not exist.

## Key claims (with quotes)

### 1. 🚨🚨 The specification concedes that trusted hardware is vaporware

**C2PA v2.2 splits assertions in two.** **Gathered assertions** come from unvetted sources and are *"explicitly untrusted"*, which he notes makes them *"as reliable as existing standard metadata fields, like EXIF, IPTC, and XMP. (But if it's just as reliable as existing standards, then why do we need yet-another new way to store the same information?)"*

**Created assertions** are the ones that carry the trust, and they are *"supposed to come from known-trusted and vetted hardware. (See the 'C2PA Generator Product Security Requirements', section 6.1.2.)"*

> *"**However, there is currently no such thing as trusted hardware.** There's one spec for some auto parts that describes a trusted camera sensor for the auto industry, but the specs are not publicly accessible... **Until it's officially released, it's vaporware.** Since the GPS, time, camera sensor, etc. can all be forged or injected, **none of these created assertions can be trusted.**"*

### 2. 🚨 Two forgeries that pass every official validator

**October 2024, a "TRÈS SECRET" French Embassy photograph of Kim Jong Un beside a nuclear button**, produced by an AI prompt. *"All of the signatures are valid. In fact, they have been compared against C2PA's proprietary known-trusted certificate list and are properly vetted. **I can forge many things, but I cannot forge validation against their root certs. The certificates and signatures are real.**"* Attributed to a real named diplomat, signed by Microsoft, with an ingredient signed by Truepic for CBC/Radio-Canada.

⭐ **The cost:** *"This entire forgery took me a few hours to create... **I think I could do it again in minutes.** This forgery method uses publicly available tools and has such an incredibly low technical requirement that **it can be easily automated**."*

**His conclusion:** *"**C2PA can be easily used to create authenticated propaganda and disinformation, and it cannot be used to distinguish real from fake.**"*

**February 2025, an image of Microsoft's C2PA presenter receiving a bag of cash from an Adobe employee**, made hours before that presenter's ShmooCon talk. *"The file contains multiple cryptographic signatures... All are valid. There is no indication of tampering and no mention of AI."*

### 3. 🚨 The Pixel 10: two steering-committee members disagree about the same photograph

**Google announced it as *"the first smartphone to integrate C2PA Content Credentials in the native Pixel Camera app"*, with both Pixel Camera and Google Photos as *"conformant Generator Products"*.**

**On one genuine, unaltered Pixel 10 photo:**

- **Adobe's Content Credentials:** all signatures valid, *"the image is legitimate."*
- **Truepic's Content Credentials:** *"Content credentials are invalid because this file was signed by an untrusted source."*

⭐⭐ **And Truepic's own attribute output on a real camera photograph reports `is_camera_captured: false`.**

> *"Both authoritative sites should authenticate the same content the same way. **This contradiction will definitely lead to user confusion.**"*

### 4. ⭐⭐ The Pixel 10 signs by calling Google over the network

> *"There is a cryptographically signed timestamp... **This is not when the picture was created; this is when the file was notarized by Google's online timestamp service.** This timestamp is four seconds after the EXIF data says the picture was captured. **This is because it required a network request to Google in order to sign the media.**"*

**And the certificate carries no device or user identity:** *"it's just a name. End-users cannot validate that the certificate actually belongs to Google. Moreover, this does not include any unique identifiers for the device or user. **Seeing this name is more 'branding' than authentication.**"*

### 5. ⭐⭐⭐ The circularity argument

**On CBC/Radio-Canada's flagship C2PA example:**

> *"The C2PA signature was issued by 'CBC/Radio-Canada'. **If you already trust CBC, then there's no reason to doubt their signature. And if you don't trust CBC, then their 'valid' signature doesn't add any additional confidence.** (Personally, seeing that the picture is hosted on their web site gives me more confidence that they provided the picture than the C2PA signature.)"*

**And the general form:** *"if your entire confidence is based on your belief the data is accurate, then you don't need C2PA; you can use EXIF, XMP, or other widely-accepted metadata standards and your belief can be just as reliable. **(Believing it is legitimate is not the same as proving it.)**"*

### 6. ⭐ Forensics beats the signature: the sun-angle contradiction

**The same CBC image carries a signed capture date of 21 April 2024, 8:48 AM local.** *"the photographer is facing south, the day is overcast but **the sunlight on the two towers in the background is coming from the west. That means it is afternoon and not morning.** The reported timestamp is inconsistent with the photo."*

### 7. The structural critique of how C2PA is governed

**No code:** *"C2PA only provides the specification; there is no implementation or code. CAI provides an implementation. My interpretation is that this is a **blame game**."*

**The specification outruns reality:** *"**Because C2PA does not release any code, everything about their specification is theoretical.** Moreover, the specification is usually 1-2 revisions ahead of any implementations. This makes it easy for C2PA to claim that something works since there are no implementation examples to the contrary. **By the time there are implementations that demonstrate the issues, C2PA has moved on to newer requirements and seems to disregard previous findings.**"*

**On the organizations:** *"there are no C2PA working groups that do not have any Adobe employee as the chair or co-chair"*, and **"The Content Authenticity Initiative (CAI) is not 'looks like Adobe'. No, it is Adobe. Owned, managed, operated, and all code is developed by Adobe employees."** ⚠ **v2.2 support when he asked: only OpenAI, and *"There are no tools that can fully validate v2.2 yet."***

### 8. The sidecar, and the exploit is in the specification

> *"my **sidecar swap exploit**, which permits undetectable alterations of the visual image in a signed file, **is made possible by the specification and not the implementation.**"*

**Manifests are large:** *"At minimum, it's over 13Kb but it can easily be over 100Kb"*, and his real-world example's remote manifest is **over 168K**. ⚠ **A naming ambiguity compounds it:** `dog.jpg`, `dog.png` and `dog.pdf` alongside one `dog.c2pa`, where *"a malicious user could construct a sidecar where it is independent of the parent file's format and always appears to be correct."*

### 9. ⭐ A PASAWG clarification that refines our own caveat

**He attends as a resource, not a researcher:** *"we're answering questions and discussing issues, but not doing their research... **The PASAWG researchers have not yet disclosed their findings to the group, and as far as I can tell, they do not agree with me on every topic. (Good! It means my opinion is not biasing them!)**"*

### 10. 🚨 Insurance imagery is already arriving C2PA-signed

**Explaining why he chose a particular sample file:** *"Other real instances include pictures of drivers licenses **or insurance claims**; things that I don't want to make public on my blog."*

## Relevance to indelible

**All analysis in this section is 1G's.**

### 🚨 Trusted hardware being vaporware is escalation 20 arriving from the specification side

**Escalation 20 rests on Buchanan breaking device attestation empirically.** ⭐ **This is the same conclusion reached by reading what C2PA v2.2 requires: its trusted tier depends on vetted hardware that does not exist, and everything else it carries is explicitly untrusted and no better than EXIF.**

⚠ **And it lands on us, not only on them.** **RF-3 and B2 describe per-capture hardware attestation, written and unit-tested and not deployed.** **Claim law already forbids attested-at-capture language, and this is a third independent reason why.** ⭐ **The forward-built ruling's safeguard, that markers clear against verified deployment state, is exactly the discipline C2PA lacks: their specification ships ahead of reality and ours may not.**

### ⭐⭐⭐ The circularity argument is the strongest case for anchoring in the entire corpus

**"If you already trust CBC, then there's no reason to doubt their signature. And if you don't trust CBC, then their 'valid' signature doesn't add any additional confidence."**

⭐ **That is the structural defect of every issuer-signed provenance scheme, and our anchor does not have it**, because there is no issuer whose reputation the verifier must price. **A content hash in a public record is checkable by someone who trusts nobody, including us.**

⚠ **Said carefully, because the honesty floor applies.** **What survives the circularity test is narrow: these bytes existed at this time and are unchanged.** **It does not tell a carrier who submitted the claim or whether the scene is real.** ⭐ **But it is the one claim in this space that does not reduce to "trust the signer," and that is worth stating precisely rather than broadly.**

### 🚨 Two market findings, and the second is directly actionable

**First, the Pixel 10 signs by calling Google.** ⚠ **Every Content Credential on that device involves a network request to a Google timestamp service at capture.** **That is a per-capture dependency on a single vendor, an offline-capture question, and a privacy exposure, all at once.** ⭐ **It is also the closest thing in the corpus to our own sponsorship-proxy question, and it means the largest deployment of capture provenance in the world has the dependency we are careful to disclose.**

**Second, and this one should reach S3 and the C.I.C.: C2PA-signed insurance claim images are already appearing at FotoForensics.** ⭐ **That is direct evidence, from someone with no interest in our market, that our beachhead is already receiving C2PA-signed material.** ⚠ **One sentence in an aside is not a market study, and it should not be inflated into one.** **But it is the first observation in the corpus that the incumbent standard has reached claim imagery in the wild.**

### ⚠ The forgeries are a warning aimed at us as much as at them

**Two fully-validating forgeries, one attributing classified material to a named diplomat, made in hours and automatable in minutes.** ⭐ **The mechanism is the gap between what a signature covers and what a reader infers from it.**

⚠ **Our exposure is smaller and it is not zero.** **We sign nothing and attribute nothing, so there is no name to forge.** **But an adversary can still anchor a generated image, and the corpus already records this: a rooted attacker can anchor any file, they simply cannot make it predate its creation.** ⭐ **The defense is the narrowness of the claim, and the risk is a reader who widens it.** **Arizona and these forgeries are the same failure at two removes, and both argue for the verification surface saying what it does not mean.**

### The governance critique is a lesson for `veracity` and belongs to others

⭐ **A specification that runs one to two revisions ahead of any implementation, with no reference code, cannot be falsified by testing, and by the time it can, it has moved on.** ⚠ **Any certification mark attaching to a standard inherits that property.** **1G has no standing on mark strategy and records it for L1 and whoever holds `veracity`.**

### One correction to our own record

**The corpus records that Krawetz attends PASAWG, so his critique and the UMBC analysis are not fully independent.** ⭐ **That caveat should be softened rather than dropped: he attends as a resource, does not conduct their research, and states that the researchers do not agree with him on every topic.** ⚠ **The overlap is real and the implied contamination is weaker than our current wording suggests.**

## Open questions

1. ⛔ **What is in the 27-page bulleted list (archive 1069)?** **He says he has found nothing needing correction in it, only more to add.** **It is the consolidated artifact behind all seven posts and the corpus holds only a prior session's note that it carries no current statistics.**
2. ⛔ **Has PASAWG published its independent evaluation?** **Pending as of August 2025.** ⭐ **An independent assessment of C2PA would be more citable for us than any of this.**
3. **What does the C2PA Generator Product Security Requirements section 6.1.2 actually require?** ⚠ **Quoted secondhand.** **It is the document that defines the trusted-hardware tier and it should be read at the primary.**
4. ⚠ **Is the Pixel 10 network dependency confirmed by Google's own documentation?** **Inferred here from a four-second gap.** **Load-bearing if we ever compare architectures publicly.**
5. **Archive 1024 returned an empty page.** ⛔ **Retry, or confirm the post has been removed.**

## Child links to follow

- **krawetz-big-bulleted-list-1069.** Open question 1. Forward reference: spawned but unwritten.
- **c2pa-generator-product-security-requirements.** Open question 3. Forward reference: spawned but unwritten.
- **pasawg-independent-evaluation.** Open question 2. Forward reference: spawned but unwritten.
