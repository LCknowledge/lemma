---
node: yamada-cis-puf-modeling-attacks-2021
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, hardware-tee]
status: analyzed
title: "Modeling Attacks Against Device Authentication Using CMOS Image Sensor PUF (Yamada, Okura, Shirahata and Fujino, IEICE Electronics Express 2021): the first successful attack on our candidate construction in this corpus, and it gets stronger as the pixel array gets bigger"
author: "Hiroshi Yamada, Shunsuke Okura, Masayoshi Shirahata and Takeshi Fujino (Ritsumeikan University)"
url: https://doi.org/10.1587/elex.18.20210058
source_type: paper
date_published: 2021-04-10
date_captured: 2026-09-12
epistemic_status: "**primary, peer-reviewed, open access, read IN FULL from the publisher's own PDF on J-STAGE** (5 pages, 3,402 words, extracted with `pdftotext -layout`, no user-agent header required). **All five sections read: the CIS PUF operation and response-generation methods, the theoretical entropy argument, the simple sorting attack and its simulation results, the column-FPN attack and its results, the pixel-array scaling study, and the conclusion.** ⚠ **The figures are images and were NOT read; every number below is from the body text.** ⚠ **The RAW pixel variation is MEASURED, from five chips including a 2-Mpixel array, and the attacks are then SIMULATED on that measured data.** **It is not an attack executed against a live authentication system.** ✅ **PTM-6's attribution was checked and is correct**, unlike PTM-5's, which named the wrong authors."
relevance: "it is the first paper in this corpus that successfully attacks the CMOS image sensor PUF, the construction the whole sensor-roots direction has been circling. It also supplies, from a different direction, the empirical test of Brzuska's challenge-space constraint that PC-35 was supposed to provide and is blocked on."
parents: [cmos-image-sensor-puf, gavra-deep-learning-puf-attacks-2021, brzuska-pufs-universal-composition-2011]
children: [cis-puf-sorting-attacks, campuf-fixed-pattern-noise, ruhrmair-modeling-attacks-2010, image-sensor-puf-perceptual-hash]
cite_authors: Yamada, H., Okura, S., Shirahata, M., & Fujino, T.
cite_year: 2021
cite_title: "Modeling attacks against device authentication using CMOS image sensor PUF"
cite_container: "IEICE Electronics Express"
cite_publisher: "The Institute of Electronics, Information and Communication Engineers"
cite_volume: 18
cite_pages: 1-5
cite_doi: 10.1587/elex.18.20210058
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Modeling attacks against device authentication using CMOS image sensor PUF

## Summary

**The corpus has been recording for a week that it holds no successful attack paper against the CMOS image sensor PUF. It does now.**

**The result splits the construction in two.** A CIS PUF that compares **fixed** adjacent pixel pairs (they call it *confined*) resists the attack completely. A CIS PUF that compares **randomly selected** pairs (*extensive*), which is the variant with the large challenge space, is broken: **unknown responses predicted at over 87.8 percent accuracy from 0.31 percent of the challenge-response pairs.**

🚨 **And the finding that matters most to us is in the scaling study: the attack gets stronger as the pixel array gets larger.**

## Key claims (with quotes)

### 1. 🚨 The big challenge space is an illusion, and this is the paper's real result

**The extensive variant looks like a strong PUF.** With 4096 pixels it offers 4096 × 4095 / 2, about **8.4 million response bits**, against the confined variant's 2048.

**But the responses are not independent, because they are all comparisons drawn from one underlying ordering:**

> *"the theoretical entropy is log2 4096! = 43.25k bits, because the possible combination of the pixel output is 4096!. Therefore, the theoretical entropy of the extensive CIS PUF is only 21 times larger than that of the confined CIS PUF."*

**A 4,095-fold increase in responses buys a 21-fold increase in entropy.** **The leak is transitivity, stated by the authors in one line:**

> *"if the attacker knows p0,0 > p1,0 and p1,0 > p2,0, the attacker is able to predict that p0,0 > p2,0."*

⭐⭐⭐ **This is the empirical answer to the constraint PC-35 was queued to test.** [[brzuska-pufs-universal-composition-2011]] requires a super-polynomial challenge space and says only optical PUFs plausibly have one. **The CIS PUF appears to have one and does not**, because its challenges index pairs of a single sorted list rather than independent secrets. **PC-35 remains blocked and this paper substantially answers the question it was holding.**

### 2. The numbers, and the impersonation probability they imply

**Simple sorting attack:** extensive CIS PUF predicted at **over 90 percent accuracy from 0.52 percent of CRPs.** Confined CIS PUF: *"predicted with an accuracy of 50 ± 8%, even if more than 90% of the CRPs were collected."* **Chance.**

**Column-FPN-assisted attack:** **87.8 percent accuracy from 0.31 percent of CRPs**, at a training-time cost of *"only about 10.3%"* more than the simple attack.

**And what that buys an attacker:**

> *"let's suppose that the threshold HD in device authentication is 15%. The attacker's success probability of impersonation (Pim) for a 128 bit length ID is given by... Therefore, Pim is 85% at x is 0.878."*

⚠ **An 85 percent chance of impersonating the device, from under a third of one percent of its challenge-response pairs.**

### 3. ⭐⭐ Column fixed-pattern noise is structure, and structure is the enemy of entropy

> *"Vertical stripes caused by the variation in the column parallel circuits are visible, where the standard deviation among the columns is 58.9% of that among the pixels."*

**The attack replaces random initialization with a sort of column averages, computed from a "winning rate" over observed comparisons.**

🚨 **This inverts, at one level up, the finding this cluster recorded on 11 September from the Edmund Optics reading.** **There, fixed-pattern noise was the property an optics vendor files under defects and the PUF literature harvests as entropy.** **Here, column-level fixed-pattern noise is correlated structure that a PUF must not have, because correlation is predictability.** ⭐ **The honest formulation: pixel-level variation is the entropy, and column-level variation is a leak in it.** **Fixed-pattern noise is not one thing, and an artifact that treats it as one would be wrong.**

### 4. 🚨 The attack improves with resolution, and that is the finding for us

> *"The results show that the prediction accuracy increased as the number of pixels increased and the proposed attack was more effective against the CIS PUF with a larger pixel array."*

**Tested up to 1920 × 540, from measurement data on a 2-Mpixel array.** **And the effective response length at 87.8 percent accuracy sits at about 50 percent of theoretical entropy.**

⛔ **This is the opposite of the scaling property any camera application needs.** **The cluster has been asking whether a sensor PUF could scale from [[sensopuf-2026]]'s five levels toward imaging.** **On this evidence, scaling the array toward camera resolutions makes the construction easier to model, not harder.**

## Relevance to indelible

⭐⭐ **Three things change in the cluster's picture, and none of them is comfortable.**

**One: the candidate construction has a known, cheap, published break in one of its two forms, from 2021, by the group that builds it.** [[cmos-image-sensor-puf]] is the anchor node of this entire direction. **Any future discussion of a CIS PUF has to name which variant it means**, because the confined form is the one that survives and it is also the one with a small challenge space, which is the form [[gao-puf-sensor-unreliability-2017]]'s reverse-fuzzy-extractor route was built to accommodate. **The two constraints point the same way: toward weak PUFs with a secret-bearing verifier, and therefore back to the registrar.**

**Two: the scaling direction is wrong.** **A design that gets weaker as the sensor gets bigger cannot be the root of a camera, and this is a sharper version of the [[sensopuf-2026]] resolution ceiling rather than a separate problem.**

**Three, and it is the one to carry:** ⭐ **this is an honest field.** **The attack was published by the same laboratory that proposed the CIS PUF and that later built the OP-TEE tamper-detection system in [[oyama-cis-puf-optee-tampering-2024]].** **They attacked their own construction and published the result in a letter journal.** **When we describe this literature, that should be said**, because it is the behavior we claim to want from ourselves and it is evidence the maturity warnings in this cluster are the field's own, not our skepticism about it.

⛔ **What may not be said:** that sensor PUFs are unbroken, that a large challenge space makes a PUF strong, or that fixed-pattern noise is simply entropy. **All three are contradicted here.**

⚠ **What this does NOT do:** it does not touch our anchor tier, which rests on no device secret at all. **It constrains a research direction, not the shipping architecture.**

## Open questions

1. ⭐⭐ **Does the confined variant survive a deep-learning attack?** [[gavra-deep-learning-puf-attacks-2021]] breaks XOR arbiter PUFs with far fewer CRPs than classical methods, and this paper's confined result is against a **sorting** attack only. **The two papers have not been read against each other by anyone, and the confined variant is the survivor everything else now rests on.**
2. **Is a total ordering the right model at all for a pairwise-comparison PUF?** **The entropy bound here is log2 N! precisely because every response is a comparison in one global order.** **Any construction that breaks that assumption escapes the bound, and whether one exists is a question for a cryptographer rather than for more reading.**
3. **How much of PC-35 does this leave?** ⛔ **PC-35 is the countermeasure paper to this attack and is still blocked on a C.I.C.-supplied PDF.** ⭐ **Its value is now different rather than lower: the attack is understood, so what PC-35 holds is whether the defense works and at what cost.**
4. **What is reference [23], Cao et al. on image sensor PUF as root of trust for birthmarking of perceptual image hash, AsianHOST 2016?** **A third paper in the perceptual-hash thread this corpus keeps meeting and has not captured.**

## Child links to follow

- **cis-puf-sorting-attacks.** ⛔ **PC-35, the countermeasure to this exact attack.** Still blocked on access. **Forward reference: spawned but unwritten.**
- **campuf-fixed-pattern-noise.** Reference [21], Kim and Lee, *CamPUF*, DAC 2018. **Already forward-referenced by [[cmos-image-sensor-puf]] and still unwritten.**
- **ruhrmair-modeling-attacks-2010.** Reference [24], Rührmair et al., *Modeling attacks on physical unclonable functions*, ACM CCS 2010. **Already forward-referenced by [[gavra-deep-learning-puf-attacks-2021]]. The foundational modeling-attack paper and the corpus still does not hold it.**
- **image-sensor-puf-perceptual-hash.** Reference [23] here and reference [18] of [[oyama-cis-puf-optee-tampering-2024]]. **Named from three directions now and still uncaptured.**
