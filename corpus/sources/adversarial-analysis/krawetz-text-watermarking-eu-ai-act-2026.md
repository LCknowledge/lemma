---
node: krawetz-text-watermarking-eu-ai-act-2026
cluster: adversarial-analysis
themes: [regulatory, ai-control, threat-models, anchor-vs-reach, epistemic-infrastructure]
status: analyzed
title: "Mark My Words (Krawetz, Hacker Factor, August 2026): EU AI Act Article 50 is now enforceable, it does not actually mandate watermarking, and text watermarking works better than image watermarking while still resting on a secret"
author: "Neal Krawetz (Hacker Factor)"
url: https://hackerfactor.com/blog/index.php?/archives/1101-Mark-My-Words.html
source_type: article
date_published: 2026-08-14
date_captured: 2026-09-11
epistemic_status: "**primary, read via a rendering browser after an HTTP 403 to a direct fetcher**; no user agent spoofed, no bot challenge completed. **Read directly: the Article 50 quotation and his reading of it, the consolidated empirical summary of the three image watermarking systems, the texto steganography background, the Kirchenbauer/KGW green-list mechanism, and the stated weaknesses of text watermarking.** ⚠ **Page read to a 7,000 character limit and TRUNCATED inside the weaknesses section.** ⚠⚠ **A FIGURE DISCREPANCY IS RECORDED AND NOT RESOLVED:** here he states Meta's Stable Signature has *\"a collision rate of 1 in 4\"*, where his own June 2026 post reported a 450-image cluster in 10,000, about 4.5 percent, plus sixty further clusters. **The two are not obviously the same statistic and 1G has not reconciled them. Neither figure may be cited until it is.** ⚠ **The Article 50 text is quoted as he gives it and was NOT checked against the official regulation.**"
relevance: "the regulatory half of the watermarking thread, and the most current statement of it. It also establishes that the binding EU obligation is to mark synthetic output in a machine-readable way, not to watermark, which is a distinction our regulatory position depends on."
parents: [krawetz-watermarking-paradox-2024, ai-regulation-labelling-china-eu-california]
children: [eu-ai-act-article-50-text, kirchenbauer-kgw-text-watermarking]
cite_authors: Krawetz, N.
cite_year: 2026
cite_title: Mark my words
cite_container: The Hacker Factor Blog
cite_publisher: Hacker Factor
cite_type: web
cite_status: agent-verified
cite_provenance: external
---

# Mark My Words

## Summary

**August 2026. EU AI Act Article 50 has become enforceable, and the obligation lands on OpenAI, Anthropic, Google, Microsoft and Adobe.** Krawetz reads what it actually requires, notes that every vendor is meeting it with the technique he has spent two years demonstrating does not work, and then explains why **text** watermarking is a genuinely better case than image watermarking.

## Key claims (with quotes)

### 1. ⭐⭐⭐ What Article 50 actually says, and what it does not

**He quotes it:**

> *"2. Providers of AI systems, including general-purpose AI systems, generating synthetic audio, image, video or text content, shall ensure that **the outputs of the AI system are marked in a machine-readable format and detectable as artificially generated or manipulated**."*

⭐ **And the reading that matters:**

> *"**Article 50 does not mandate the use of watermarking.** A company could use metadata, logging, fingerprints, or some other technique. **However, watermarking is the approach that they all seem to be employing.**"*

### 2. The consolidated empirical summary

**Gemini/SynthID:** *"a 1 in 20 error rate, where it fails to detect its own watermarks. Moreover, the detection depends on how you ask the question."*
**TrustMark:** *"a 10%-20% false-positive rate."*
**Meta Stable Signature:** ⚠ *"a collision rate of 1 in 4."* **See the epistemic-status caveat; this figure is not reconciled with his own June reporting and is not citable.**

**His summary:** *"None of these image-based solutions are reliable. **In some cases, you're better off flipping a coin.**"*

### 3. ⭐ Why text is a different and better case

> *"text-based content is special because there is no hidden metadata; **you cannot store binary signatures between letters without being noticed.** For this reason, many companies are focusing on AI-based text watermarking."*

**The mechanism, Kirchenbauer/KGW:** a secret key seeds a weighted random selection at each token, partitioning the vocabulary into **green** and **red** words and biasing sampling toward green. *"This doesn't exclude red words from being used; it just makes them less likely."* The detector regenerates the green list from the preceding tokens and counts.

⭐ **Why length matters:** *"it is very possible for a few words in a sentence to have lots of green words, but very unlikely for an entire essay to be mostly green."*

**His verdict:** *"Watermarked text has been demonstrated as feasible (**at least more accurate than their image watermarking**). However, it's far from perfect."*

### 4. The ancestor, and it is thirty years old

**`texto`**, a 1990s steganographic text system working like Mad Libs over 256-word lists per part of speech. **The AI approach differs by building the encoding into the whole decision tree rather than a fixed sentence template.**

### 5. Named weaknesses of text watermarking

**Word Choice:** *"The word selection can often be sub-optimal. If the AI starts sounding odd, then it's probably due to the weighted words."*
**Repetition:** *"The system cannot spot the watermark from one sentence. It needs a paragraph or more."*
⚠ **The list is truncated in what was read.**

**And the structural problem persists:** *"The AI vendors have not disclosed their specific watermarking algorithms."*

## Relevance to indelible

**All analysis in this section is 1G's.**

### ⭐⭐⭐ This confirms and sharpens our binding regulatory position

**Claim law records that no artifact may imply regulatory tailwind for capture anchoring, on the finding that China, the EU and California all compel marking of AI output and none obliges anyone to prove a photograph authentic.** ⭐ **Article 50 is now enforceable and its text confirms the finding exactly: the duty falls on the producer of synthetic content, not on anyone asserting a photograph is real.**

⭐⭐ **And it adds a distinction worth carrying: Article 50 requires marking in a machine-readable format, not watermarking.** ⚠ **Every vendor has chosen watermarking anyway.** **So the regulation is technology-neutral and the market has converged on the weakest available implementation of it**, which is a more interesting and more defensible thing to say in a room than either half alone.

### ⚠ The obligation runs the opposite way from our product, and we should keep saying so

**Article 50 makes generators mark their output.** ⭐ **Nothing in it creates a duty, an incentive or a safe harbour for a carrier who wants to establish that a claim photograph is genuine.** **A carrier's regulatory exposure on imagery is unchanged by this.**

⚠ **Which means any pitch that gestures at the EU AI Act as a reason to buy capture anchoring is misreading the regulation**, and claim law already forbids it. **This node is the citable basis for that prohibition rather than an assertion of it.**

### ⭐ Text watermarking is a different modality and the corpus should not conflate it

**The C.I.C. ruled on 8 September that real-time identity and communication-modality verification is a live vein, on the reasoning that voice, video, documents and photographs are the same trust problem in four modalities.** ⭐ **Text is a fifth, and it behaves differently: there is nowhere to hide a payload, so the mark has to be in the choices rather than in the bits.**

⚠ **The consequence for us is that our anchor is entirely modality-agnostic in a way watermarking is not.** **A hash over stored bytes works identically for text, audio, image and video, because it never touches content.** ⭐ **That is a genuine structural property and it is worth stating precisely**, ⚠ **while noting that it is also why our anchor says nothing about whether any of it is synthetic.**

### The detection asymmetry is the thing to remember

**Text watermarking needs a paragraph or more to detect.** ⭐ **Every marking scheme in this thread degrades toward the short, the cropped and the low-detail**: SynthID cannot read low-detail regions, text needs length, visible marks are croppable. ⚠ **A content hash has no such gradient; it matches or it does not.** **That is a real difference in kind and it is the cleanest single statement of what anchoring buys.**

## Open questions

1. ⚠ **Reconcile the Meta collision figures.** **1 in 4 here against roughly 4.5 percent in June.** ⛔ **Neither is citable until this is settled**, and it is exactly the class of defect that cost us three dead citations on 7 September.
2. ⛔ **Verify the Article 50 text against the official regulation**, and establish the enforcement date. **Quoted from a blog and not checked.**
3. **Do Anthropic and OpenAI actually watermark text, and does either publish the method?** ⚠ **He reports it as news.** **This bears directly on PC-13, which asks for Anthropic's own provenance announcement at the primary.**
4. **Has anyone attacked KGW text watermarking successfully?** ⛔ **Unknown to this corpus.** **The image watermarks all fell; the text case is untested here.**

## Child links to follow

- **eu-ai-act-article-50-text.** Open question 2. Forward reference: spawned but unwritten.
- **kirchenbauer-kgw-text-watermarking.** The academic source of the green-list method. Forward reference: spawned but unwritten.
