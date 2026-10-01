---
node: goldwasser-kalai-rothblum-one-time-programs-2008
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, hardware-tee]
status: analyzed
title: "One-Time Programs (Goldwasser, Kalai and Rothblum, CRYPTO 2008): the minimal physical assumption in this literature is a single tamper-proof bit, and the device is in the adversary's hands with nobody else present"
author: "Shafi Goldwasser, Yael Tauman Kalai and Guy N. Rothblum (MIT; Georgia Tech)"
url: https://iacr.org/archive/crypto2008/51570039/51570039.pdf
source_type: paper
date_published: 2008-08-17
date_captured: 2026-09-12
epistemic_status: "**primary, peer-reviewed, obtained free from the IACR's own CRYPTO 2008 archive** (9,165 words extracted with `pdftotext -layout`). **Read directly and in full: the abstract, Section 1's introduction, the comparison to obfuscation and to prior hardware assumptions, and Section 3's complete definition of the one-time-memory device with both of its stated security assumptions.** ⚠ **NOT read line by line: the compiler from a Turing machine to a one-time program, the one-time-proofs construction, and the proofs.** ⚠ **The proceedings version was read; the authors refer to a full version for the argument that the two OTM assumptions imply black-box security, and that full version was NOT obtained.**"
relevance: "it establishes the floor of the whole tamper-proof hardware literature, and the floor is far lower than this cluster has been assuming. It also states, in one line, the deployment situation our vertical actually has: the device is in the hands of the party who might cheat, and the party who made it is gone."
parents: [goyal-founding-crypto-tamper-proof-tokens-2010, katz-tamper-proof-hardware-uc-2007]
children: [moran-naor-tamper-evident-seals]
cite_authors: Goldwasser, S., Kalai, Y. T., & Rothblum, G. N.
cite_year: 2008
cite_title: "One-time programs"
cite_container: "Advances in Cryptology, CRYPTO 2008 (Lecture Notes in Computer Science, Vol. 5157)"
cite_publisher: Springer
cite_volume: 5157
cite_pages: 39-56
cite_doi: 10.1007/978-3-540-85174-5_3
cite_type: conference
cite_status: agent-verified
cite_provenance: external
---

# One-time programs

## Summary

**A program that runs once on an input chosen at run time, leaks nothing else, and then self destructs.** Impossible in software, because software can be copied. **Possible with one very small piece of hardware**, and the paper's contribution to this cluster is how small that piece is.

## Key claims (with quotes)

### 1. ⭐⭐⭐ The physical assumption reduces to a single tamper-proof bit

**The device, in full:**

> *"An OTM is initialized with two keys (k0, k1), and one additional tamper-proof bit set to 0. The OTM input is a single bit b ∈ {0,1}. Upon receiving an input, the OTM verifies that the tamper-proof bit is set to 0, sets it to 1 and outputs kb. If the tamper-proof bit is not 0, the device outputs an error symbol."*

**And the security assumptions, in the authors' own words:**

> *"Our security assumptions from the OTM device are quite minimal: 1. The memory locations that are never accessed by the device are never leaked via a side channel, whereas a memory cell that is accessed may be immediately leaked. 2. The single bit b is tamper-proof (but is readable)."*

🚨 **One monotonic bit, plus the guarantee that unread memory does not leak.** **That is the entire physical requirement, and from it any Turing machine compiles into a one-time program.**

⭐⭐ **This reframes the sensor-roots direction and the correction is ours rather than theirs.** **This cluster has spent its whole life asking for unclonability**, a property that requires an unobtainable descriptor in Pappu's optical PUF, that [[brzuska-pufs-universal-composition-2011]] says only optical PUFs plausibly reach, and that silicon delivers at [[sensopuf-2026]]'s five levels and three bits of margin. **The formal literature's own minimum is a bit that cannot be set back to zero.** ⚠ **They are not interchangeable and one does not substitute for the other**: a monotonic bit gives one-shot semantics, never measurement authenticity. **But the cluster has been pricing the expensive assumption without noticing how much is built on the cheap one.**

### 2. ⭐⭐ The deployment situation named exactly, and it is ours

> *"the OTM is at the hands of the 'receiver' and the key generator is no longer present at the time that the OTM is used."*

**That sentence is the insurance capture scenario.** **The claimant holds the device. Nobody who might vouch for it is present at the moment it is used.** ⭐ **Among the physical-assumption papers in this corpus, this is one of very few that states the possessing-holder condition as the ordinary case rather than as an attack scoped out.** **It is not an adversarial model in the sense [[ruhrmair-virtual-proofs-of-reality]] means**, because the holder here is trying to *use* the device rather than to lie with it. **The physical situation is nonetheless the same one.**

### 3. The self-destruct is engineered around side channels, not just around replay

> *"There are several ways to formalize the concept of self destruction. The first would be to erase both keys after outputting kb. However, to circumvent side-channel attacks, we prefer that the device never access the key not retrieved."*

⭐ **Never touching the unchosen secret is a stronger discipline than erasing it afterward**, and it is a transferable design idea: **the safest secret is the one the device never reads.**

### 4. One-time proofs, and the property is unusual enough to note

> *"presenting the new concept of 'one-time proofs,' proofs that can only be verified once and then become useless and unconvincing."*

⚠ **This is the opposite of what we build.** **Our anchor is a proof anyone may check any number of times forever, which is the property a claim file needs.** ⭐ **Recorded because the contrast is clarifying: the value of a provenance record is precisely its unlimited reverifiability**, and a literature exists about deliberately destroying that. **Where verifier privacy is the goal, a one-time proof is a real design point, and it is the far end of the axis blocker 24 sits on.**

## Relevance to indelible

⭐⭐ **The transferable finding is the minimum, and it should change what this cluster asks for.** **Before committing further research to unclonability, ask what a capture device could prove with a monotonic counter and a memory-non-leakage assumption**, both of which every shipping secure element already provides. **Rollback protection is a deployed, ordinary feature. Unclonable imaging is not a thing that exists.**

⚠ **The limit, stated so this does not become an overclaim.** **A one-time memory bounds how many times something can be done. It does not attest what a sensor saw, and it does not stop a holder from feeding the device whatever they like.** **It is a constraint on use, not a guarantee about the world**, and our problem is a guarantee about the world.

⭐ **One honest use today:** RF-6's freshness question includes a cheap half, folding a public randomness beacon into the content hash to prove a capture happened *after* a known instant. **A monotonic counter is the same family of assumption, and it is the family that is actually available in shipping hardware.** ⚠ **Not proposing a design, per the standing method ruling. Recorded because it is transferable.**

## Open questions

1. ⭐⭐ **What is provable about a capture using only a monotonic counter and no unclonability?** **The corpus has never asked this question and it is cheap to ask.** **It belongs to the threat-model mapping.**
2. **Does the never-access-the-unchosen-secret discipline have a capture-path analogue?** **Our sovereign mode encrypts on device before storage; whether anything in the capture path reads a secret it did not need to is an engineering question for 1D and 1B.**
3. ⚠ **What does the full version actually prove about the two OTM assumptions implying black-box security?** **The proceedings version defers it and the full version was not obtained.** **UNBLOCKER: the full version, or the ePrint if one exists.**

## Child links to follow

- **[[moran-naor-tamper-evident-seals]].** The existing PC-36 node. **The two papers sit at the same end of this literature: the smallest physical assumption that still buys something.** ⭐ **Moran and Naor relax impregnable to detectable; Goldwasser, Kalai and Rothblum reduce tamper-proofness to one bit.** **Read together they are the strongest argument in the corpus for looking below unclonability.**
