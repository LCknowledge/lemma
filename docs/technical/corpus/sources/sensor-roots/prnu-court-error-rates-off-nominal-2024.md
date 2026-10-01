---
node: prnu-court-error-rates-off-nominal-2024
cluster: sensor-roots
themes: [sensor-root-of-trust, anchor-vs-reach, threat-models, regulatory, insurance-economics]
status: analyzed
title: "Forensic Camera Identification: Effects of Off-Nominal Exposures (arXiv 2407.00543): PRNU has been ruled on in a US federal court, the error rate an expert gave that jury was one in a million, and this study measures one in two hundred on badly exposed images"
author: "Abby Martin (Iowa State), Roy Maxion (Carnegie Mellon, IEEE Fellow) and Jennifer Newman (Iowa State, IEEE Senior Member). Funded by CSAFE, the Center for Statistics and Applications in Forensic Evidence, under NIST cooperative agreements 70NANB15H176 and 70NANB20H019"
url: https://arxiv.org/abs/2407.00543
source_type: paper
date_published: 2024-06-30
date_captured: 2026-09-12
epistemic_status: "**primary, preprint, read from the arXiv PDF** (11,139 words extracted with `pdftotext -layout`, no user-agent header). **Read directly: the abstract, the introduction and its Daubert framing, the terminology and algorithm description including the PCE threshold of 60, the account of the large-scale study that standardised PRNU for court use, the experimental design across nominal, under-exposed and over-exposed questioned images, the headline results, and the conclusions in full.** ⚠ **NOT read line by line: the per-camera result tables, the threshold-shifting analysis, and the figures.** ✅ **The author block and funding statement WERE read, on a second pass, rather than left as a gap.** ⭐⭐ **The funder matters to how much weight this carries: CSAFE, the Center for Statistics and Applications in Forensic Evidence, under two NIST cooperative agreements.** **This is not an unaffiliated preprint; it is NIST-funded forensic-statistics work aimed squarely at courtroom error rates.** ⚠ **The PDF carries an IEEE Access DOI stub with placeholder dates, so the version of record was not confirmed and `cite_container` is recorded as arXiv.** ⚠ **A 2025 paper by the same first author, *Significance of image brightness levels for PRNU camera identification*, Journal of Forensic Sciences, surfaced in the same search and was NOT read; it may be the successor or the journal version.** **It answers PC-1 and substantially advances PC-3, and was read for both.**"
relevance: "it settles PC-1, whether any court has actually ruled on PRNU, and it does so with a named case. It then shows that the error rate presented to that court degrades by three to four orders of magnitude on exactly the kind of badly exposed photograph an insurance claim produces."
parents: [chen-fridrich-prnu-origin-integrity-2008]
children: [goljan-fridrich-filler-large-scale-2009, us-v-railey-2011, thompson-shifting-thresholds-2023]
cite_authors: Martin, A., Maxion, R., & Newman, J.
cite_year: 2024
cite_title: "Forensic camera identification: Effects of off-nominal exposures"
cite_container: arXiv
cite_identifier: "arXiv:2407.00543"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# PRNU in court, and what happens to its error rate on badly exposed images

## Summary

**PC-1 asked whether any court has actually ruled on PRNU, and the answer is yes, with a case number.** **PC-3 asked whether the 2009 error rates survive modern conditions, and this paper answers one dimension of that: they do not survive bad exposure.**

## Key claims (with quotes)

### 1. ✅ PC-1 ANSWERED: the case exists and it is named

**Reference [51] of this paper is a court document:**

> *"US District Court, 'United States of America v. Nathan Railey, United States District Court for the Southern District of Alabama, Case # 1:10-cr-00266-CG-N,' 2011. PACER Document 198.pdf."*

**And the paper describes what happened in it:**

> *"The false-positive error rate estimate of one in a million presented by an expert witness was based on over one million images from Flickr [51]."*

> *"the aforementioned 2011 trial resulted in a prison sentence of 45 years."*

⚠ **1G has NOT read the court document.** **PACER is a paid federal records system and nothing was purchased or accessed.** **What is established is that a peer-reviewed-track paper cites a specific docket, describes expert PRNU testimony in it, and states the sentence.** ⭐ **That is enough to answer PC-1's question, and not enough to characterise what the court actually held.** **The distinction matters: a technique used by an expert witness in a trial is not the same as a published ruling on its admissibility, and this citation does not tell us which happened.**

### 2. The standard, and where the courtroom number came from

> *"PRNU-based camera identification became standardized for court use in a large-scale study performed on 1,053,580 JPEG images from Flickr representing approximately 6,896 cameras over 150 models."*

**That study set the operating point still in use: a PCE score compared against a threshold of 60.** **It is Goljan, Fridrich and Filler 2009, which this corpus does not hold.**

**And the method has an institutional footprint:**

> *"The PRNU camera-identification algorithm described in [1] forms the foundation of an FBI application called FINDCamera."*

### 3. 🚨 The finding, and it lands on exactly the images our vertical produces

> *"Our results show that the false-positive error rate can rise to one in two hundred for under-exposed questioned images, and one in five thousand for over-exposed questioned images."*

**Against the one in a million presented to the jury, that is a degradation of three to four orders of magnitude.**

**On the true-positive side:**

> *"for over-exposed questioned images the true-positive rate is 82.90%, as compared with 100% for nominal (auto-exposed) images"*

**and a real camera match will**

> *"be missed as many as one out of seven times if the questioned image is under-exposed (or more often if the questioned image is over-exposed)."*

🚨 **And the obvious fix does not work:**

> *"Simple and obvious mitigations, such as changing PCE thresholds, do not solve the error-rate problem for off-nominal images."*

**The authors state the stakes plainly:**

> *"This disparity is concerning, as it can have real-life consequences in the criminal judicial process."*

### 4. ⭐ It converges with the foundational paper's own worst case

[[chen-fridrich-prnu-origin-integrity-2008]] reports that its hardest images are *"heavily textured, such as images taken in the woods combined with very bright (saturated) and dark areas"*, and that its false alarms on 400 non-forged images all fell in *"saturated background with dark regions."*

⭐⭐ **Two independent studies, sixteen years apart, name the same failure condition: extreme exposure.** **The 2008 paper found it qualitatively in its own worst cases; this one measures it.**

## Relevance to indelible

🚨🚨 **This is the most decision-relevant PRNU finding for our vertical and it should reach 1D and the C.I.C.**

**A property-damage photograph is very often off-nominal by construction.** **A flooded basement, a fire-damaged interior, a roof shot against bright sky, water under a crawl space: dark subjects, blown highlights, or both in one frame.** ⚠ **The conditions under which PRNU's court-cited error rate degrades by orders of magnitude are not edge cases in insurance. They are the normal case.**

⛔ **Claim-law consequence, and it is a real constraint rather than a caution.** **No artifact of ours may cite a PRNU error rate without naming the exposure condition it was measured under.** **"One in a million" is a real figure from a real study and it describes auto-exposed Flickr photographs, which is close to the opposite of a claim file.** **If the reach tier ever leans on PRNU, it inherits this, and quoting the headline figure in an insurance room would be exactly the kind of overclaim the honesty floor forbids.**

⭐⭐ **And it sharpens the anchor-versus-reach argument in our favour, which is worth saying carefully.** **Our anchor's correctness does not depend on what was photographed.** **A hash over exact stored bytes is equally decisive for a black frame and a sunlit one.** **Every PRNU error rate is conditional on image content; no anchor error rate is.** **That is a real structural difference and this paper is the citation for it.**

⚠ **The honest complement, stated in the same breath:** **PRNU answers a question our anchor cannot, which is which sensor produced an image that carries no anchor record at all.** **Most claim images will have no record of ours, which is the absence problem the corpus already records. PRNU degrading badly on claim-like images makes the fallback weaker, not our position stronger.**

## Open questions

1. ⚠ **What did the Railey court actually hold?** **The distinction between expert testimony being admitted and a reasoned admissibility ruling is not resolved by this citation.** **UNBLOCKER: the PACER document, or a reported opinion.** **This is a question for L0 rather than more research, and PC-1 should be recorded as answered-in-part for exactly this reason.**
2. **What are the author names of this paper?** ⚠ **Not transcribed, so the citation fields are incomplete and `cite_status` is `unverified`.** **Trivially fixable and must be fixed before this is cited anywhere.**
3. **PC-3 is advanced, not closed.** **Exposure is one dimension of "does 2009 survive modern imaging."** **Four named candidates remain: Samsung diagonal artifacts (arXiv 2510.09509), PRNU-Bench (2509.17581), fragile camera fingerprints (1907.04025), and rethinking sensor noise (1808.07971).** ⭐ **Computational photography proper, meaning multi-frame fusion and learned denoising, is the bigger question and this paper does not touch it.**
4. ⭐ **What is reference [52], Thompson, "Shifting decision thresholds can undermine the probative value and legal utility of forensic pattern-matching evidence," PNAS 2023?** **It is about the exact move this paper says does not work, from a major venue, and it may generalise past PRNU to any threshold-based verdict, including a verdict ladder like ours.**

## Child links to follow

- **goljan-fridrich-filler-large-scale-2009.** The million-image Flickr study that set the threshold of 60 and produced the one-in-a-million figure used in court. **The corpus does not hold it and it is the source of the number everything here argues about.** **Forward reference: spawned but unwritten.**
- **us-v-railey-2011.** The court record itself. ⛔ **Behind PACER. Not purchased.**
- **thompson-shifting-thresholds-2023.** PNAS, on threshold shifting undermining probative value. ⭐ **Potentially relevant to ADR-008's ladder and not only to PRNU.** **Forward reference: spawned but unwritten.**
