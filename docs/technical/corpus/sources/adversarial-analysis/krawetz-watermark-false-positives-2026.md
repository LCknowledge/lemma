---
node: krawetz-watermark-false-positives-2026
cluster: adversarial-analysis
themes: [anchor-vs-reach, threat-models, ai-control, capture-provenance, epistemic-infrastructure]
status: analyzed
title: "TrustMark's False Positive Problem and Meta's Un-Stable Signature (Krawetz, Hacker Factor, June 2026): empirical false-positive rates of 10 to 20 percent for Adobe's watermark, exact 48-bit collisions for Meta's, and one shared statistical error underneath all three major AI watermarking systems"
author: "Neal Krawetz (Hacker Factor)"
url: https://hackerfactor.com/blog/index.php?/archives/1097-TrustMarks-False-Positive-Problem.html
source_type: article
date_published: 2026-06-18
date_captured: 2026-09-11
epistemic_status: "**primary, two consecutive posts from one investigation, both read via a rendering browser after the site returned HTTP 403 to a direct fetcher.** **No user agent spoofed, no bot challenge completed.** **Read directly: the TrustMark model and ECC taxonomy, the test methodology, the October 2025 and January 2021 result tables, and the false-positive reasoning; and in the Stable Signature post, the algorithm comparison across the three vendors, the empirical clustering results, the full binomial probability table, and the independence-assumption analysis.** ⚠ **Both pages were read to a 9,000 character limit and BOTH are TRUNCATED before their conclusions.** **The TrustMark post cuts off mid-example and the Stable Signature post cuts off at the start of its Core Problem section**, so the final articulation of the shared error is taken from its own introduction rather than from that section. ⚠ **This is one researcher's empirical work on his own service's image corpus, self-published, not peer reviewed.** **His datasets carry a stated bias he names himself.** **The vendor claims he tests against are peer-reviewed and published; his refutations are not.**"
relevance: "the empirical counterweight to every vendor watermarking claim, and it lands on ADR-008 directly: if AI watermarks behave like perceptual hashes, they inherit the limits our own verdict ladder already assigns to perceptual hashing."
parents: [krawetz-reversing-synthid-2026]
children: [meta-stable-signature-paper, adobe-trustmark-specification, krawetz-watermarking-paradox-1042]
cite_authors: Krawetz, N.
cite_year: 2026
cite_title: "TrustMark's false positive problem; and Meta's un-stable signature"
cite_container: The Hacker Factor Blog
cite_publisher: Hacker Factor
cite_type: web
cite_status: agent-verified
cite_provenance: external
---

# Watermark false positives: TrustMark and Stable Signature

## Summary

**Krawetz set out to build an invisible-watermark detector for FotoForensics and could not, because the watermarks do not work.** These two posts are the result: an empirical audit of Adobe's TrustMark and Meta's Stable Signature against tens of thousands of real uploaded images, following his SynthID work.

**His summary of the whole investigation:** *"Not only do none of the modern AI-based algorithms work as they claim, **it turns out that they are all making the same fundamental mistake**."*

## Key claims (with quotes)

### 1. 🚨 TrustMark detects itself in images that predate it by two years

**He ran all four TrustMark models over 72,424 unique FotoForensics images from October 2025 and got 7,358 matches.** The distribution looked wrong: *"the more lenient the ECC algorithm, the more matches it had."*

**So he ran the control.** **January 2021, more than two years before TrustMark was released, 68,336 unique pictures:**

> *"According to Adobe's library, there were 7,046 (10.3%) pictures with TrustMark. **That's an impossibility (because TrustMark didn't exist in 2021).** Depending on the data set I tested, I repeatedly saw **between 10% and 20% false positives** from real-world pictures."*

**His conclusion:** *"**If you see a TrustMark signature, then it is very likely random noise and not an actual signature.**"*

### 2. ⭐⭐ Vendors report resilience and call it accuracy

**On Adobe's published figure**, that TrustMark *"can exceed 96% bit accuracy at around 42-45dB PSNR quality under severe noise degradations"*:

> *"**that statistic focuses on resilience and not accuracy.**"*

**On Google's:** their peer-reviewed paper claims a true positive rate *"above 99.97%, meaning that they will miss their own watermarks no more than 3 in 10,000 times. However, my own empirical testing found that is it much closer to **1 in 20**."*

### 3. 🚨 Meta's Stable Signature produces exact 48-bit collisions

**Against 10,000 uncurated images from May 2026**, with a claimed false-positive rate below 1 in a million:

> *"I had **25 different pictures that had the exact same bit sequence**... With a 1 in a million collision rate, this should not happen!"*

**By his own probability table, a perfect 48-bit match should occur about 1 in 281.47 trillion.** At a Hamming distance of 6, which Meta's threshold of 7 sits just above, he found a cluster of **450 pictures, 4.5 percent of the dataset**, plus clusters of 184 and 58, and **"over 60 clusters with more than 10 pictures each."**

### 4. ⭐⭐⭐ The shared error: the bits are not independent

> *"I went back to Meta's research paper... in section 3.1: They tested their system against the hypothesis that the 48-bits are each independent and uniformly distributed. **The problem is, they use one neural network to generate the bits. That explicitly means that the bits are dependent, not independent.**"*

**The binomial math that produces the 1-in-a-million claim assumes independence. A single network generating all the bits violates that assumption by construction.**

### 5. ⭐⭐⭐ And what the collisions are actually tracking

**The 25 colliding images were not related by source.** *"All of these pictures have dark/black backgrounds and something bright in the middle. **This suggests that Stable Signature operates more like a perceptual hash than an invisible watermark.**"*

**He also found no Meta-associated clusters at all**, which *"suggests that Meta does not use their own Stable Signature watermarking software found on GitHub."*

### 6. The three vendors' noise-reduction strategies, compared

**SynthID** stores few bits and uses heavy repetition. **TrustMark** uses BCH error correction, which doubles as a checksum. **Stable Signature** uses a plain Hamming distance with no checksum. ⭐ **The ordering of their false-positive behaviour tracks that: TrustMark's checksum should suppress false positives and does not.**

## Relevance to indelible

**All analysis in this section is 1G's.**

### 🚨 This lands on ADR-008 precisely, and it is the most useful connection in the node

**ADR-008 demotes perceptual hashing to discovery-only.** ⭐⭐⭐ **If AI-based watermarks behave like perceptual hashes, as the clustering strongly suggests, then they inherit exactly the limitation our own verdict ladder already assigns to perceptual hashing, and for the same reason: they measure something about the image rather than recovering something placed in it.**

⭐ **That means our existing architecture already has the correct position on watermarking, arrived at independently and before this evidence existed.** ⚠ **It also means we should say it carefully: this is one researcher's empirical inference from clustering behaviour, not a proof about how these systems work.** **Do not state it as established.**

### ⭐⭐ It sharpens the C2PA durable-credential question the corpus already has open

**The corpus holds PC-8, asking whether a C2PA validator distinguishes a RECOVERED durable credential from an intact one, and flags that recovery via watermark or perceptual fingerprint is reach-tier by ADR-008.** ⭐ **If the recovery mechanism has a 10 to 20 percent false-positive rate, then a "recovered" manifest may be attached to an image that never carried one.** ⚠ **That is worse than the anchor-versus-reach collapse PC-8 anticipates: it is a mechanism that can manufacture an association.**

### ⚠ And the evidentiary harm is symmetrical and real

**Combined with the injection capability from the SynthID node, the picture for a claims context is bad in both directions.** **A 10 to 20 percent false-positive rate means a detector will regularly report a watermark on an ordinary photograph.** ⚠ **In an insurance setting that is a mechanism for wrongly doubting a genuine claim**, which is the exact harm the mission names. **And a stripped watermark lets a generated image pass as unmarked.**

⭐ **No artifact of ours may cite watermark detection as corroboration of anything.** **If a carrier proposes to use it alongside our anchor, the honest advice is that the two are not comparable evidence**, and we should say so even though it is a vendor-neutral point that costs us nothing to make.

### ⭐ The methodological lesson is worth adopting for ourselves

**The distinction between resilience and accuracy is the one to carry.** ⭐ **Every vendor in this space reports how well the mark survives degradation, and none reports how often the detector fires on material that carries no mark.** ⚠ **The equivalent question for us is not robustness; it is: how often does independent re-derivation produce a false match?** **For a cryptographic hash the answer is essentially never, and that is a genuine structural advantage we can state precisely rather than gesture at.**

⭐ **His control experiment is the method: run the detector against material that predates the mechanism.** **It is cheap, decisive, and nobody had done it.**

## Open questions

1. **Do the vendor papers report false-positive rates at all?** ⛔ **Meta's and Google's papers were not opened.** **Krawetz says the reported statistics measure resilience.** **Confirming that from the primaries would convert a critic's characterization into a checkable fact, and it is the single highest-value follow-up.**
2. **Is the perceptual-hash reading correct?** ⚠ **It rests on 25 images sharing a visual character.** **Suggestive, not established, and the node says so.**
3. **What do the truncated conclusions of both posts say?** ⛔ **Both were cut off.** **The Stable Signature post's Core Problem section is exactly where the shared-error argument is developed.**
4. **Does Meta actually deploy Stable Signature?** He found no Meta-associated clusters and infers they do not use their published code. ⚠ **An inference from absence, and the corpus rule is that two failed searches are not evidence of absence.**

## Child links to follow

- **meta-stable-signature-paper**, the research paper and GitHub code. Open question 1. Forward reference: spawned but unwritten.
- **adobe-trustmark-specification**, and the CAI's published accuracy claims. Pairs with PC-9. Forward reference: spawned but unwritten.
- **krawetz-watermarking-paradox-1042**, the original post whose six limitations are recapped in the SynthID node. Forward reference: spawned but unwritten.
