---
node: krawetz-reversing-synthid-2026
cluster: adversarial-analysis
themes: [anchor-vs-reach, threat-models, capture-provenance, unforgeability-vs-surveillance, ai-control]
status: analyzed
title: "Reversing SynthID (Krawetz, Hacker Factor, April 2026): Google's watermark can now be detected, removed and INJECTED without Google, the detector hallucinates, and watermarking is structurally incompatible with content-hash anchoring"
author: "Neal Krawetz (Hacker Factor), reporting on proof-of-concept code by Alosh Denny"
url: https://hackerfactor.com/blog/index.php?/archives/1092-Reversing-SynthID.html
source_type: article
date_published: 2026-04-16
date_captured: 2026-09-11
epistemic_status: "**primary, read via a rendering browser after the site returned HTTP 403 to a direct fetcher**; **no user agent spoofed and no bot challenge completed.** **Read directly: the six stated limitations of invisible watermarking, the account of how SynthID works, the histogram-equalization demonstration, the full Gemini detection-failure exchange, the summary of Denny's reversal findings, and the malicious-intent scenarios.** ⚠ **The page was read to a 14,000 character limit and the closing section on Google's other motives is TRUNCATED mid-sentence.** Nothing here rests on it. ⚠⚠ **CRITICAL SOURCING CAVEAT: Alosh Denny's code and claims were NOT independently examined by 1G.** **Everything about the reversal is Krawetz reporting on someone else's work**, including his own correction of its accuracy from 90 percent to roughly 70 percent. **The primary artifact, Denny's release, has not been opened and is queued.** ⚠ **Krawetz sells a competing design and runs FotoForensics, which features in the account.**"
relevance: "the watermarking tier is the thing carriers and courts are most likely to encounter, and this is the most recent and most damaging public analysis of the leading implementation. It also surfaces a structural incompatibility between watermarking and content-hash anchoring that our canon does not address."
parents: [krawetz-vida-dns-attestation, google-deepmind-synthid]
children: [denny-synthid-reversal-code, krawetz-watermarking-paradox-1042, adobe-trustmark-false-positives]
cite_authors: Krawetz, N.
cite_year: 2026
cite_title: Reversing SynthID
cite_container: The Hacker Factor Blog
cite_publisher: Hacker Factor
cite_type: web
cite_status: agent-verified
cite_provenance: external
---

# Reversing SynthID

## Summary

**April 2026. A researcher named Alosh Denny released proof-of-concept code that detects, removes and injects Google's SynthID watermark without Google.** Krawetz independently ran it, ported it to C, and tested it against real images from his own forensics service.

⭐ **The injection capability is the one that matters most: a SynthID can be added to any image that Google never made.**

## Key claims (with quotes)

### 1. 🚨 The reversal, and what it establishes about the mechanism

**Denny's findings as Krawetz reports them:**

- **"SynthID is detectable in the frequency space. (FFT, DCT, DWT, etc.)"**
- *"The smallest resolution for reliable detection is 256x256 pixels."*
- *"SynthID is vulnerable to a **Multi-Resolution Spectral Bypass**. In laymen terms, this is a way to detect and surgically remove the watermark."*
- ⭐⭐ *"**The phase of the watermark appears to be nearly identical across all images from the same model.** This means that if you have a black-and-white reference image, then you can mathematically subtract the watermark from any other image Gemini creates without losing visual quality."*

**Three capabilities:** *"You can detect the watermark without using Google. You can remove the watermark from any Google image, and **you can inject a watermark into any non-Google image, making it detectable by Google and making people think the picture came from Google's AI.**"*

⭐ **And the detail that makes it durable:** *"Denny's tool does not use AI. It's strictly a numerical and statistical model."*

**Krawetz's own measurement, correcting the claim downward:** *"While he claims that his code is 90% accurate, I found it to be closer to 70%... But even at 70%, this is still damning to Google's claims about resiliency and accuracy."*

### 2. 🚨 The injection attack aimed at evidentiary imagery

> *"Imagine a camera capturing a crime in progress. In the background is a poster that contains a SynthID. The police capture the suspect and his defense attorney says '**This picture tests as AI from Google!**' As a result, the evidence is called into question and the suspect walks."*

**And the wearable version:** *"In theory, you could even print a pattern on a T-shirt and have every photo of you incorrectly tagged as being AI."*

**The other direction is equally available:** *"By removing the watermark, scammers can convert AI creations into pictures that appear to be legitimate proof. The picture can be combined with realistic metadata and forged C2PA signatures to make really authentic forgeries."*

### 3. ⭐⭐⭐ The six structural limitations of invisible watermarking, from his earlier work and recapped here

1. **Altered Content:** *"Adding in an invisible watermark alters the content. A human may not notice, but a checksum will. **This can be a problem for maintaining the chain of custody for evidence.**"*
2. **Disclosure:** *"if the watermarking method must be disclosed, then the watermark can easily be removed, altered, or forged."*
3. **Proprietary Methods:** if undisclosed, *"you have a proprietary, vendor-centric solution... this permits the vendor to track media and users."*
4. **Confidentiality Conflict:** *"If detecting the watermark requires submitting the media to a vendor, then the solution won't work for sensitive content. Often, **legal evidence, customer media, and government high-security content cannot be uploaded to someone else for validation.**"*
5. **Watermarking Paradox:** *"If the watermarking method is only known to a specific vendor, then how do you know which vendor? **Just because you cannot find the watermark, doesn't mean there isn't one.**"*
6. **Watermarking Corollary:** *"A single file may include multiple watermarks. Even if you find one watermark, you don't know if you found the only watermark."*

### 4. The detector is an AI that hallucinates, wrapped in another AI that interprets it

**Detection requires uploading to Gemini.** Krawetz found it *"right 2 out of 3 times"* on one image, and on another it claimed to have analyzed a URL, then admitted: *"That was an error on my part, essentially **a hallucination of capability**."* He checked his server logs and no Google address had fetched the file.

**His conclusion:** *"it means that **I cannot trust anything Gemini says about SynthID**."*

⭐ **And the structural version of the complaint, which generalizes past Google:**

> *"An AI system inserts a watermark... An AI system detects the watermark. We have no public metrics about how well it detects or under what conditions it cannot detect. **The AI detector never gives direct results to the user.** Instead, the results are interpreted by the front-end AI system... **regardless of how strong the detector's results are, the front end may hallucinate the interpretation.**"*

### 5. A known failure mode of the encoder

**The encoder marks everything; the decoder cannot read low-detail regions.** *"the encoder will put SynthID everywhere, but the detector is only trained to spot it when there is detailed content; it cannot detect SynthID on a low-detail or uniform-colored area."*

## Relevance to indelible

**All analysis in this section is 1G's.**

### 🚨 Watermarking and content-hash anchoring are structurally incompatible, and our canon does not say so

**His first limitation is the one nobody else in this corpus has stated:** *"Adding in an invisible watermark alters the content. A human may not notice, but a checksum will."*

⭐⭐ **Our anchor is a hash over the exact stored bytes. A watermark is a modification of those bytes.** **The two operations cannot both be last.** **If a pipeline watermarks after hashing, the hash no longer matches the file anyone receives. If it watermarks before, the mark is inside the anchored bytes and the anchor certifies a modified image.**

⚠ **This is not hypothetical for us.** **Capture pipelines increasingly watermark by default**, and a phone that marks its own output would break or silently reshape what our anchor covers. ⛔ **Nothing in canon addresses the interaction.** **Routed to the Executive Engineer and 1B, and it belongs in the threat-model mapping.**

### ⭐⭐ The confidentiality conflict is disqualifying in our vertical, and it is an argument for us

**Detecting SynthID requires uploading the image to Google.** ⚠ **Claim imagery is customer media, frequently depicts a policyholder's home or vehicle, and is sometimes evidence in a contested loss.** **Uploading it to a third party to ask whether it is synthetic is not a workflow a carrier can adopt.**

⭐ **That is a clean and defensible contrast with our design, because independent re-derivation of a hash against a public record sends nothing to anybody.** ⚠ **Stated carefully: it is an advantage over vendor-hosted watermark detection specifically.** **It is not an advantage over C2PA validation, which is also local, and blocker 24 still stands on the RPC-observability point.**

### ⭐⭐ The injection attack is the sharpest version of a harm the mission names

**Our corpus already records that absence of provenance must never read as inauthenticity.** ⭐ **This is the mirror: presence of a synthetic-content marker, injected by a third party or picked up from a poster in the background, reading as evidence that a real photograph is fake.**

⚠ **In an insurance context that is directly exploitable in both directions.** **A carrier could wrongly deny a genuine claim because a watermark detector fired on a background object.** **A fraudster could strip a watermark from a generated image and submit it with plausible metadata.** ⭐ **Neither is addressed by anchoring, and we should not imply that it is: our anchor says nothing about whether content is synthetic.**

### ⚠ It also constrains how we may speak about the detection tier

**The corpus records the C.I.C.'s 8 September ruling that the detection tier is a live vein rather than an adjacency to discard.** ⭐ **This node is evidence about the quality of that tier's leading implementation, and it is poor: unreliable detection, an interpretation layer that hallucinates, and a watermark that can be stripped and forged with non-AI code.**

⚠ **Which cuts both ways and both should be said.** It is a market opening, because the incumbent approach is weak. **And it is a warning, because a buyer burned by a watermark product will be sceptical of the next provenance claim that arrives**, including ours.

## Open questions

1. ⭐⭐⭐ **What does Denny's code actually do, from the primary?** ⛔ **Not opened.** **Every reversal claim here is secondhand**, and the corpus rule is that a node asserts the source was opened. **This node asserts only that Krawetz reports it.** **Highest-value follow-up.**
2. 🚨 **What happens to our anchor when the capture device watermarks its own output?** **An engineering question with a claim-law consequence and nobody has asked it.**
3. **Does any shipping phone camera insert a watermark today?** ⚠ **If a Pixel marks its own photographs, the previous question is live rather than theoretical.**
4. **Has Google responded to Denny's release?** ⛔ **Unknown as of this reading.**
5. **What are SynthID's published detection metrics?** Krawetz says there are none. **Worth confirming against Google DeepMind's own material, which the corpus already holds.**

## Child links to follow

- **denny-synthid-reversal-code.** ⭐⭐⭐ Open question 1. Forward reference: spawned but unwritten.
- **krawetz-watermarking-paradox-1042.** The original post these six limitations come from. ⚠ **Recapped here, not read.** Forward reference: spawned but unwritten.
- **adobe-trustmark-false-positives**, his post on TrustMark, which pairs with PC-9's Adobe TrustMark documentation. Forward reference: spawned but unwritten.
