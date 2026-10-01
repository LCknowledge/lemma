---
node: gloe-can-we-trust-image-forensics-2007
cluster: sensor-roots
themes: [sensor-root-of-trust, anchor-vs-reach, threat-models, verification-rnd]
status: analyzed
title: "Can We Trust Digital Image Forensics? (Gloe, Kirchner, Winkler and Böhme, ACM Multimedia 2007): the paper that answers its own title with no, and forges camera origin by inverse flatfielding"
author: "Thomas Gloe, Matthias Kirchner, Antje Winkler and Rainer Böhme (Technische Universität Dresden)"
url: http://ws.binghamton.edu/kirchner/papers/2007_MM.pdf
source_type: paper
date_published: 2007-09-01
date_captured: 2026-09-12
epistemic_status: "**primary, peer-reviewed, read from the second author's own copy hosted at Binghamton** (7,294 words extracted with `pdftotext -layout`, no user-agent header). **Read directly: the abstract, the introduction and its courtroom framing, the description of the two target forensic methods, the undetectable-resampling counter-technique, the origin-forgery construction by inverse flatfielding including equation 12, and the closing discussion in full.** ⚠ **NOT read line by line: the resampling p-map mathematics, the per-camera correlation figures, and the figures themselves.** **Read for PC-2, the anti-forensics half of the PRNU thread.**"
relevance: "PC-2 asked what published methods exist for removing or forging a sensor fingerprint. This is the foundational counter-forensics paper, it forges camera origin rather than merely erasing it, and its authors generalise the result well past the two methods they attacked."
parents: [chen-fridrich-prnu-origin-integrity-2008, prnu-court-error-rates-off-nominal-2024]
children: [prnu-copy-attack-triangle-test, kirchner-bohme-tamper-hiding-2007, popescu-farid-resampling]
cite_authors: Gloe, T., Kirchner, M., Winkler, A., & Böhme, R.
cite_year: 2007
cite_title: "Can we trust digital image forensics?"
cite_container: "Proceedings of the 15th ACM International Conference on Multimedia"
cite_publisher: ACM
cite_pages: 78-86
cite_doi: 10.1145/1291233.1291252
cite_type: conference
cite_status: agent-verified
cite_provenance: external
---

# Can we trust digital image forensics?

## Summary

**A paper that names its question in the title and answers it in the conclusion, against itself.** The authors take two respected forensic methods, resampling detection and sensor-noise camera identification, and build working counter-techniques for both: **one that resamples undetectably, and one that forges the origin of an image.**

## Key claims (with quotes)

### 1. 🚨 The conclusion, which is the most quotable sentence in the PRNU thread

> *"the results presented in this paper suggest that the question whether digital image forensics can be trusted has to be answered with no; at least to the extent that currently known techniques are concerned."*

**And they close off the obvious rebuttal before it is made:**

> *"the two selected forensic techniques are not known to be weak or unreliable tools. On the contrary, these particular methods were chosen in order to build example attacks against powerful and challenging forensic algorithms. And we believe that many other published techniques would be vulnerable to targeted attacks of comparable sophistication."*

⭐⭐ **That is the authors generalising their own result past their own experiments**, which is unusual and is what makes it citable beyond the two methods they broke.

### 2. The gap they identify is an adversary gap, not a mathematics gap

> *"most publications in this emerging field still lack rigorous discussions of robustness against strategic counterfeiters, who anticipate the existence of forensic techniques."*

🚨 **This is the fifth time this corpus has found the same structural omission**, after Vronicle scoping out physical attacks, SynthID assuming constrained compute, the C2PA Certificate Policy checking only at enrollment, and [[sensopuf-2026]] answering physical attack with unclonability alone. ⭐ **Here it is named as a field-wide methodological defect in 2007, by researchers inside that field.**

**And they name the application that makes it matter:**

> *"Particular attention has to be drawn to courtroom applications, in which the authenticity of photographs as pieces of evidence deserves utmost importance."*

### 3. ⭐⭐ Origin forgery by inverse flatfielding, and what it costs the attacker

**The construction is flatfielding run backwards and forwards:** remove the true camera's multiplicative and additive noise, then apply the target camera's, giving `y = x · f_forge + d_forge` (their equation 12).

⚠ **The attacker's cost is stated and it is the load-bearing constraint:**

> *"the application of inverse flatfielding requires access to the flatfielding frames of the corresponding digital camera"*

**So the attack needs the camera being impersonated, or enough of its images to estimate its fingerprint.** ⭐ **It is not a generic attack on any camera; it is an attack on a *specific* camera the adversary can reach.**

**A second practical constraint they note:** matching physical resolution matters, and *"in case of pretending a camera with a smaller resolution, images have to be cropped."*

## Relevance to indelible

🚨 **PC-2's answer, and it is worse than the row anticipated.** **The row asked about methods for removing or forging sensor fingerprints. Removal is the lesser problem.** **Forgery means PRNU can place an image on a camera that did not take it.**

⚠ **In our vertical the harm runs in an unexpected direction.** **The obvious fraud is a claimant hiding a photograph's true origin. The attack here enables the opposite: making a photograph appear to come from a device it did not come from.** **A carrier that treats a PRNU match as strong evidence of origin inherits the possibility of a fabricated match**, and the person harmed is whoever owns the impersonated camera.

⛔ **Claim-law consequence, and it stacks with the exposure finding in [[prnu-court-error-rates-off-nominal-2024]]:** **no artifact of ours may present PRNU as an unforgeable or physically-rooted identifier.** **It is an estimate of a statistical pattern, and the pattern can be transplanted.**

⭐⭐ **The contrast with our anchor is clean and is worth stating precisely.** **To forge a PRNU match, an adversary needs access to the target camera's images and some processing. To forge an anchor, an adversary needs to produce a different byte string with the same hash, or rewrite a public ledger's history.** **Those are not the same order of difficulty, and the difference is the whole reason the anchor tier and the reach tier sit on different rungs of ADR-008.** ⚠ **Said carefully: this does not make our anchor unforgeable in some absolute sense. It means the two mechanisms fail to very different adversaries, and a ladder that treats them alike would be wrong.**

⭐ **And it supports a framing we already use.** **Detection and forensic attribution degrade as attackers learn them; authentication of the real does not degrade in the same way, because there is nothing to learn about a hash.** **This paper is a 2007 demonstration of the first half, from inside the forensics community.**

## Open questions

1. **How much has the arms race moved since 2007?** **The counter-forensics line continued and produced counter-counter-forensics**, which is the triangle test in [[prnu-copy-attack-triangle-test]]. ⭐ **The shape of the exchange matters more than any round of it: a method whose security depends on the attacker not knowing it is not a security property.**
2. ⚠ **Does inverse flatfielding survive modern computational pipelines?** **Their construction assumes a comparatively simple capture chain.** **Multi-frame fusion and learned denoising change the noise model, and this is PC-3's question arriving from the attack side rather than the error-rate side.**
3. **What is reference [8], Kirchner and Böhme, *Tamper Hiding: Defeating Image Forensics*, Information Hiding 2007?** **The same group, the same year, on hiding tampering rather than forging origin.** **The corpus holds neither half of that pair.**

## Child links to follow

- **[[prnu-copy-attack-triangle-test]].** The defense against the fingerprint-copy attack, and the arms race that followed. **Written 12 September.**
- **kirchner-bohme-tamper-hiding-2007.** Reference [8], the companion counter-forensics paper. **Forward reference: spawned but unwritten.**
- **popescu-farid-resampling.** References [16] and [17], the resampling and CFA detectors attacked here, and already named as unwritten by [[chen-fridrich-prnu-origin-integrity-2008]]. ⭐ **Named from two directions now.**
