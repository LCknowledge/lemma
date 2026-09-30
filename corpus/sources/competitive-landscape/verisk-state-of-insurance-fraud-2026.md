---
node: verisk-state-of-insurance-fraud-2026
cluster: competitive-landscape
themes: [insurance-economics, market-demand, capture-provenance, indelible-positioning, regulatory]
status: analyzed
title: "Verisk State of Insurance Fraud Study, March 2026"
author: Verisk Analytics (Verisk Anti-Fraud Analytics)
url: https://www.verisk.com/49411b/siteassets/media/campaigns/gated/claims/verisk-state-of-insurance-fraud-study.pdf
source_type: paper
date_published: 2026-03-01
date_captured: 2026-09-07
cite_authors: Verisk Analytics
cite_year: 2026
cite_date: 2026, March
cite_title: Verisk state of insurance fraud study
cite_publisher: Verisk Analytics
cite_type: report
cite_status: agent-verified
epistemic_status: "primary, READ IN FULL. The 10-page study PDF, extracted locally. Note the access route: the file sits behind a lead-capture form on Verisk's site, but the asset URL under `/siteassets/media/campaigns/gated/claims/` resolves directly, so no form was submitted and no details were given. Methodology is stated by Verisk and is reproduced verbatim below. Verisk sells anti-fraud analytics and commissioned both surveys, so it has a commercial interest in a large problem; every figure is a self-reported attitude, not measured fraud. (This node was first written on 7 September from the press release alone and was rebuilt the same day from the study, per the full-text rule.)"
relevance: the strongest insurance-specific evidence in the corpus, and the study that independently prices the second half of our problem statement. It also contains two figures that undercut the publisher's own moat.
parents: [naic-annual-pc-2025]
children: [verisk-digital-media-forensics, verisk-published-strategy-no-provenance]
---

# Verisk, State of Insurance Fraud Study (March 2026)

## Summary

Two commissioned surveys, read in full. **Its most useful findings for us are the three that work against the company that published it:** insurers name tool integration and cross-carrier visibility as their top problems, **73 percent do not think industry data sharing is strong and effective**, and consumers fear wrongful denial more than they fear fraud getting through.

## Methodology, verbatim

> "Verisk commissioned two separate surveys: one of **1,000 U.S. consumers ages 18 and older who own a smartphone, computer, or tablet**, and another of **300 U.S. insurance claims professionals at the manager level or above** working at property and casualty, life, and reinsurance companies, as well as third-party insurance administrators. **Data was collected from December 2025 through January 2026.**"

**Note the insurer sample is not P&C-only.** It spans P&C, life, reinsurance and third-party administrators. **Any use of these figures in a P&C-specific claim must say so.**

## Key claims (with figures and denominators)

### Insurers, all shares of 300 claims professionals

| Finding | Share |
|---|---|
| Agree AI editing tools are fueling a rise in digital media fraud | **98%** |
| Have encountered manipulated or AI-altered documentation | **99%** |
| **Have acted in response to digital media fraud** | **100%** |
| Say submissions have grown more sophisticated in the past year | **76%** |
| Believe digital media fraud goes undetected "often" or "very often" | **66%** |
| Very confident detecting edits to real photos or video | **58%** |
| Very confident assessing authenticity **at scale** | **43%** |
| Very confident identifying a **deepfake** | **32%** |
| Believe at least half of altering policyholders **do not realise it is fraud** | **53%** |

**What they use:** 65% third-party or vendor AI detection, **58% general consumer AI image-detection tools**, 50% internally developed AI, 44% manual review, 20% non-AI automated.

> **Re-verified against the study PDF page 6 on 9 September, because 58 appears twice in this node with two different meanings and that is the signature of a transcription collision.** It is not one. **The study says both, verbatim, on the same page:** the layered-defense list above, and separately *"58% of insurers are 'very confident' they can detect edits to real photos or videos, compared with just 32% for deepfakes."* **The record was already right. Recorded because checking was correct and the answer was that nothing needed changing, which is a result worth leaving visible.**

**Three figures from page 6 were missed on the first pass and are added here.** The node said READ IN FULL and the reading was incomplete rather than wrong.

*   **Of insurers relying on manual review, "half require it for all submissions, while 42% use it only for suspicious or high-risk submissions."**
*   On assessing authenticity at scale, 43% are very confident **but "a greater share (55%) are only somewhat confident."**
*   ⭐ **The trust gap, and it is the most useful number in the study.** Against the 58% of insurers who are very confident they can detect edits to real photos or videos, **"only 21% [of consumers say] insurers are 'very likely' to detect edits to real photos or videos, and 22% saying the same for deepfakes."**

**Top challenges [Fig. 4]:** integration **39%**, tools miss too much **38%**, too many false positives **35%**, keeping pace **34%**, **lack of cross-carrier visibility 34%**.

**What they actually did in the past year [Fig. 5]:** increased internal training **54%**, new adjuster guidance **51%**, internal audits **48%**, **built or bought detection technology 47%**, updated workflows **45%**, claims/SIU collaboration **42%**, **joined or expanded cross-carrier data sharing 33%**.

**How they view industry data sharing [Fig. 6]:** inconsistent and leaves gaps **34%**, happens but only moderately effective **32%**, **strong and highly effective 27%**, weak and insufficient **7%**.

**What they expect in three to five years [Fig. 8]:** higher technology adoption **48%**, **more regulation or consistency in media documentation across the industry to enable fraud detection 48%**, **more stringent documentation or proof-of-loss requirements for claimants 45%**, operational strain 36%, higher premiums 35%, longer cycle times 35%, SIU caseloads 29%, loss ratios 27%, more disputes and denials 26%.

### Consumers, all shares of 1,000

| Finding | Share |
|---|---|
| Have used AI editing tools | **57%** (smartphone 68%, laptop 27%, tablet 5%) |
| Would be at least somewhat likely to make a small rule-bending edit | **36%** |
| Gen Z / millennials / Gen X / boomers who would | **55% / 49% / 28% / 12%** |
| Know someone who used AI editing for financial gain | **41%** (Gen Z 64%, millennials 54%) |
| Believe people use AI to manipulate claim documents often or very often | **62%** |
| Believe fraud raises premiums for everyone | **69%** |

**Which edits consumers find acceptable [Fig. 2]:** brightness or contrast **52%**, flip or rotate **41%**, repair a blurry photo **41%**, crop background **39%**, none of the above **20%**, **exaggerate damage 15%**, **create a photo of damage that did not occur 13%**, **remove image metadata 13%**, **edit image metadata 13%**, alter invoice amounts **11%**.

**Top consumer concerns [Fig. 7]:** higher premiums for honest customers **42%**, **a legitimate claim being denied because photos are mistakenly flagged as suspicious 36%**, AI used to exaggerate or fabricate **26%**, stolen identity **26%**, **insurers relying too heavily on AI instead of human review 22%**, **insurers missing manipulated photos and paying fraudulent claims 21%**.

## Relevance to indelible

### 1. It prices the half of our problem statement that nobody prices

Our executive summary says: *real evidence gets dismissed as fake, and "that cost lands on the claimant who did nothing wrong."* **We wrote that as an assertion. This study measures it.**

**36 percent of consumers name wrongful denial from a mistaken fraud flag as a top concern, and 22 percent name over-reliance on AI over human review. Only 21 percent name fraud getting through.** **The public is more afraid of being wrongly disbelieved than of fraudsters succeeding**, and that is the entire second failure mode, sourced.

**It also makes detection's false-positive rate a consumer-protection problem rather than an efficiency problem.** 35 percent of insurers already cite false positives as a top challenge. **Every false positive is an honest claimant being accused.** Proof established at capture removes the question rather than improving the guess.

### 2. Two figures undercut the moat of the company that published them

**73 percent of insurers do not consider cross-carrier data sharing strong and effective**, and only 33 percent expanded participation in it this year. **Verisk's entire advantage is a cross-carrier database**, and its own study says the buyer does not think that layer works well. **Cite this carefully and without gloating**, because the same data explains why they are investing in it.

**And 34 percent name lack of cross-carrier visibility as a top challenge while 39 percent name tool integration.** The two loudest complaints are both about **plumbing between systems**, not about detection accuracy.

### 3. The regulatory expectation is the strongest demand signal in the corpus

**48 percent of insurers expect "more regulation or consistency in media documentation across the industry to enable fraud detection," and 45 percent expect "more stringent documentation or proof-of-loss requirements for claimants."**

**That is the market forecasting the arrival of a capture standard, in its own words, without being asked about one.** Nothing else in the corpus comes close to this as a demand signal. It belongs on the differentiation slide.

### 4. Their detection depends on a field their own respondents will edit

Verisk's Digital Media Forensics validates "capture date, time, and location" from image metadata. **This study reports that 13 percent of consumers consider removing image metadata acceptable and 13 percent consider editing it acceptable** , the same share who consider fabricating damage acceptable. **The incumbent's stated method rests on a field a meaningful slice of claimants regard as fair game.**

### 5. The response is training, not technology, and that is a market-timing fact

**100 percent of insurers acted, but the top actions are training (54%) and adjuster guidance (51%).** Only 47 percent built or bought technology. **The industry has recognised the problem and has not yet bought a solution.** That is the window, and it is stated by the vendor selling into it.

### 6b. The 58 percent consumer-tools figure, dug into as tracker item 59 asked

**More than half of carriers are running claim evidence through general-purpose consumer AI image detectors.** Free or near-free web tools, built for curiosity rather than adjudication.

**Three things follow, and the third is the one that matters.**

**One, the methodological problem.** These tools publish no error rates against any claims-representative corpus, offer no chain of custody, and give a probability where a coverage decision needs a reason. **Our own corpus already records that off-the-shelf AI image detectors perform poorly on real-world inputs**, and item 42's watermarking preprint is filed as a caution precisely because its experimental section does not support its numbers. **The tools in that 58 percent are the same category.**

**Two, it sharpens the incumbent's own admission.** Verisk's president of Anti-Fraud Analytics says *"detection tools that aren't fully integrated into claims workflows can create blind spots."* **A consumer web tool is the least integrated instrument imaginable**, and 58 percent is not a fringe practice. **Read alongside 66 percent believing digital media fraud goes undetected often or very often, the picture is an industry reaching for whatever is to hand.**

**Three, and this is the argument input: it is an evidentiary exposure, not just a quality problem.** A claim denied on the output of an unaccredited consumer detector is a denial the carrier may struggle to defend, and consumers have already named that fear: **36 percent say their top concern is a legitimate claim denied because photos were mistakenly flagged.** **Our corpus holds the other half of this.** FRE 902(14) makes hash-verified records self-authenticating, and 12 V.S.A. § 1913 presumes ledger records authentic while explicitly declining to extend that to the truthfulness of contents. **An anchored record has a defined evidentiary standing that a consumer detector's score does not and cannot have.**

**The honest framing for a room, and it concedes rather than attacks:** carriers are not being careless. They are using consumer tools because the integrated ones do not answer the question at intake. **That is a gap, not a failure, and it is upstream of every tool in that list.**

### 6c. The trust gap is the strongest single number for a carrier conversation

**58 percent of insurers are very confident they can detect edits to real photos or videos. Only 21 percent of consumers think insurers are very likely to catch them.**

**A 37-point gap between what carriers believe about themselves and what their own policyholders believe about them.** And the policyholders are the population that also told this survey that 36 percent of them would consider a rule-bending edit, rising to 55 percent among Gen Z.

**Both halves of our problem statement are in that one comparison.** Fraud passes, because a third of claimants would try and only a fifth expect to be caught. And **real evidence is arguable**, because a carrier whose detection credibility is this low with its own customers cannot settle a disputed image by asserting its own judgment. **Anchoring does not ask anyone to believe the carrier.**

### 6. Cautions on use

- **The insurer sample spans P&C, life, reinsurance and TPAs.** Do not present these as P&C-only figures.
- **Everything here is self-reported attitude.** It measures belief about fraud, not fraud.
- **Verisk commissioned it and sells the remedy.** Attribute explicitly every time.
- **"98 percent" must never appear unqualified.** It is 98 percent of 300 claims professionals agreeing about a trend, and the corpus quarantines a different, unsourced 98 percent.

## Open questions

- Question wording is not published, only summarised findings. **"Very confident" and "somewhat likely" are the load-bearing phrases and we cannot see how they were asked.**
- No margin of error, weighting, or panel provider is stated.
- Is there a P&C-only cut of the insurer sample? That is the number our beachhead actually needs.
- ~~**58 percent of insurers use "general consumer AI image-detection tools" for claims work.** That is a startling operational fact and deserves its own investigation.~~ **Worked 9 September as tracker item 59. The figure is verified verbatim against study page 6, and the analysis is in Relevance 6b and 6c above.** **What it opens rather than closes: which tools, specifically?** The study does not name them, and a named list would tell us exactly what a carrier's current intake check actually is. **Askable of a carrier contact; not answerable from public sources.**

## Child links to follow

- [[verisk-digital-media-forensics]], the product this study sells
- [[verisk-published-strategy-no-provenance]], where the same company's strategy omits provenance
- The remaining gated Verisk assets, listed in the tracker
