---
node: prnu-copy-attack-triangle-test
cluster: sensor-roots
themes: [sensor-root-of-trust, anchor-vs-reach, threat-models, verification-rnd]
status: analyzed
title: "The PRNU fingerprint-copy attack and the triangle test (Barni, Santoyo García and Tondi, arXiv 1805.02899, on Goljan, Fridrich and Chen's 2011 defense): PRNU can be transplanted to frame an innocent camera, and the defense needs the victim's own image set to work"
author: "Mauro Barni, Héctor Santoyo García and Benedetta Tondi (University of Siena; National Polytechnic Institute of Mexico), on the triangle test of Goljan, Fridrich and Chen (IEEE TIFS 2011)"
url: https://arxiv.org/abs/1805.02899
source_type: paper
date_published: 2018-05-08
date_captured: 2026-09-12
epistemic_status: "**primary for the improved statistic, secondary for the attack and the original defense.** **Read from the arXiv PDF** (4,469 words, `pdftotext -layout`, no user-agent header). **Read directly: the abstract, the full introduction describing the fingerprint-copy attack, the mechanism of the original and pooled triangle test, the one-tail observation motivating the new statistic, and the funding statement.** ⚠ **NOT read: the statistical derivation, the experimental setup and the results tables.** 🚨 **The ORIGINAL defense paper, Goljan, Fridrich and Chen, *Defending Against Fingerprint-Copy Attack in Sensor-Based Camera Identification*, IEEE TIFS 6(1), 2011, was NOT obtained: the author-hosted path 404s and IEEE is paywalled.** **Everything below about the 2011 triangle test is this paper's account of it, not our reading of it, and is labelled as such.** ⚠ **Funded in part by DARPA and the Air Force Research Laboratory under FA8750-16-2-0173.**"
relevance: "it completes PC-2 by naming the specific attack that transplants a camera fingerprint onto another camera's image, and the specific defense against it. The defense's operating requirement is the part that matters to an insurance deployment."
parents: [gloe-can-we-trust-image-forensics-2007, chen-fridrich-prnu-origin-integrity-2008]
children: [goljan-fridrich-chen-triangle-test-2011]
cite_authors: Barni, M., Santoyo García, H., & Tondi, B.
cite_year: 2018
cite_title: "An improved statistic for the pooled triangle test against PRNU-copy attack"
cite_container: arXiv
cite_identifier: "arXiv:1805.02899"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# The fingerprint-copy attack, and the triangle test against it

## Summary

**The attack, in one sentence:** Eve estimates Alice's camera fingerprint from a set of Alice's publicly available photographs, superimposes it on an image taken with a different camera, **and the forged image now attributes to Alice's camera.**

**The defense, in one sentence:** a forged image shares with the images Eve used **more than just the PRNU**, so it correlates with those specific photographs more strongly than it should, and that excess is detectable.

## Key claims (with quotes)

### 1. The attack is framing, not concealment

**The paper's own framing of what the attack is for is an image**

> *"shot by a different camera"*

**carrying Alice's fingerprint.** ⭐ **The threat model is that an innocent party is placed at the origin of an image they never took.** ⚠ **This is the same result [[gloe-can-we-trust-image-forensics-2007]] reached by inverse flatfielding, reached by a different route and given a name that stuck.**

### 2. ⭐⭐ Why the defense works, and it is a nice piece of reasoning

> *"The test exploits the fact that an image forged with the fingerprint-copy attack shares with the images used by Eve to estimate the PRNU other noise components in addition to the PRNU, hence resulting in an unnaturally high correlation between the forged image and the images used to create the forgery."*

**The attacker's estimate is imperfect, and its imperfections are not random: they are the residue of the particular photographs it was estimated from.** ⭐ **The forgery carries a trace of its own construction.**

**Two versions:**

> *"In its simplest version, the triangle test allows Alice to understand which images, in a set of publicly available images acquired by her camera, have been used to produce the forgery."*

**and where identification is not needed, a pooled version proves forgery without naming the subset.**

### 3. 🚨 The operating requirement is the finding for us

**Read the mechanism again: the test is a correlation between the questioned image and *the candidate images*, meaning**

> *"those image suspected to have been used during the attack."*

⚠ **The defense therefore requires possession of a candidate set of the victim's own photographs.** **No candidate set, no test.** ⭐ **That is a very different operational shape from a hash check, and it is the part an insurance deployment would collide with.**

### 4. The arms race is live and the defense is currently ahead

> *"The pooled test is generally very powerful and the effectiveness of the counter-forensic methods proposed so far against the single-image triangle test... is dramatically reduced when the pooled triangle test is considered."*

**And this paper improves the pooled test further**, for the cases where it is weakest: *"when the number of images Eve has access to is large and when the size of the analysed image is small."*

⚠ **Both of those weak cases are ordinary conditions, not exotic ones.** **A person with a public photo stream gives an attacker many images, and a cropped or downscaled claim photograph is small.**

## Relevance to indelible

⭐⭐ **PC-2 is answered, and the shape of the answer is what matters.** **PRNU is not a physical seal. It is a statistical estimate that can be removed, transplanted, and defended against, in a published exchange that has been running since 2007 and is still running.**

🚨 **The deployment problem, for 1D and the Executive Engineer.** **If a carrier ever relies on PRNU in the reach tier, the defense against its known attack requires holding a set of the claimant's other photographs to correlate against.** ⚠ **That is a surveillance-shaped requirement sitting inside a fraud check**, and it runs directly against the self-custody and privacy commitments in the Constitution. **Recorded as an architectural observation, not a proposal, per the standing method ruling.**

⭐⭐⭐ **And it clarifies the anchor-versus-reach split better than anything else in this thread.** **Every PRNU result is a correlation, so every PRNU result has an adversary who can move the correlation, and every defense is another statistic.** **An anchor is an equality test against a public record: there is no statistic to shift, no threshold to tune, and no candidate set to hold.** ⚠ **The honest complement stays the same: the anchor answers a narrower question, and says nothing at all about an image that carries no record.**

⛔ **What may not be said:** that sensor fingerprints are unforgeable, that a PRNU match establishes origin, or that the counter-forensics problem is solved. **The literature's own current position is that the pooled triangle test is winning a round.**

## Open questions

1. ⛔ **The original 2011 defense paper was not obtained and should be.** **Goljan, Fridrich and Chen, IEEE TIFS 6(1), 2011.** **UNBLOCKER: an IEEE Xplore lookup, the same route that would clear PTM-12.** ⚠ **Until then, everything this node says about the triangle test is one group's account of another group's method.**
2. ⭐ **What are references [7], [8] and [9], the counter-forensic methods aimed at the single-image triangle test?** **They are the attacker's current move in this exchange and the corpus holds none of them.**
3. **Does the triangle test have a false-positive rate, and under what image conditions?** ⚠ **Given what [[prnu-court-error-rates-off-nominal-2024]] found about exposure, any PRNU-adjacent statistic should be assumed content-dependent until measured.** **Not stated in what was read.**

## Child links to follow

- **goljan-fridrich-chen-triangle-test-2011.** ⛔ The original defense. **Not obtained; author-hosted path 404s and IEEE is paywalled.** **Forward reference: spawned but unwritten.**
