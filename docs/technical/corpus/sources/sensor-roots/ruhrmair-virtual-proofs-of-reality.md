---
node: ruhrmair-virtual-proofs-of-reality
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, capture-provenance, anchor-vs-reach, verification-rnd, unforgeability-vs-surveillance]
status: analyzed
title: "Virtual Proofs of Reality (Rührmair, 2014): proving a physical statement to a remote verifier without secret keys or tamper-resistant hardware"
author: "Ulrich Rührmair"
url: https://eprint.iacr.org/2014/415
source_type: paper
date_published: 2014-06-01
date_captured: 2026-09-10
epistemic_status: "**primary, read in full from the IACR ePrint PDF**, downloaded and extracted locally with `pdftotext -layout`. ⚠⚠ **CRITICAL VERSION DISTINCTION, and conflating these two would produce a bad citation.** What was read is **ePrint 2014/415, *Virtual Proofs of Reality*, single-authored by Rührmair**, which is the **concept paper**: it contains **zero experimental results** (checked programmatically, not by impression) and its own Future Work opens with *'An obvious next step is the full experimental implementation of our concepts.'* **The IEEE Symposium on Security and Privacy 2015 paper is a different document**, titled *Virtual Proofs of Reality **and their Physical Implementation***, with **eight authors** (Rührmair, Martinez-Hurtado, Xu, Kraeh, Hilgers, Kononchuk, Finley, Burleson), pages 70 to 85. **That one is NOT read.** Every claim below is from the concept paper. **No experimental result may be attributed to this node.**"
relevance: "the first design in this entire corpus whose adversarial model is ours: a prover with full physical possession, permitted to open and alter the hardware, who still cannot prove a false statement. It also names the answer to the registrar problem that every other node in this cluster runs into, and its own Future Work poses our exact research question."
parents: [puf-sensor-securing-physical-measurements, cmos-image-sensor-puf]
children: [ruhrmair-vp-physical-implementation-2015, fisch-freund-naor-physical-zk-2014, simpl-systems-public-puf, pappu-physical-one-way-functions]
cite_authors: Rührmair, U.
cite_year: 2014
cite_title: Virtual proofs of reality
cite_container: Cryptology ePrint Archive
cite_identifier: Report 2014/415
cite_type: preprint
cite_status: ratified
cite_provenance: external
---

# Virtual Proofs of Reality

## Summary

A framework for the question this dive exists to answer, posed and named in 2014.

> "how **physical statements can be proven remotely over digital communication channels without using classical secret keys, and without assuming tamper-resistant and trusted measurement hardware in the location of the prover.**"

Examples given: that an object is at temperature X, that two objects are at distance X, that an object **"has been irreversibly altered or destroyed."** For want of an existing name the author calls these **virtual proofs of reality (VPs)**.

The mechanism is a **witness object** handed from verifier to prover beforehand. It holds no digital key and is not assumed tamper-resistant.

## Key claims (with quotes)

### 🚨 The adversarial model is ours, stated explicitly

> "The prover is allowed to **open, inspect and alter these objects** in our adversarial model, only being limited by current technology, **while he shall still be unable to prove false claims to the verifier.**"

**This corpus now records four independent literatures that scope out the adversary with physical possession**: Vronicle declares physical attacks out of scope, SynthID scopes robustness to adversaries with *"limited information and constrained compute"*, the C2PA Certificate Policy checks the device only at enrollment, and a quantum-IoT survey rests on physical access being *"often impractical."*

> **This paper does the opposite. It hands the adversary the hardware, lets them take it apart, and asks what can still be proven. In insurance the claimant owns the phone. This is the first design in the corpus built for that.**

### Why secret keys are rejected as the foundation

Quoting Rivest's Crypto 2011 keynote:

> "calling a key 'secret' does not make it so, but rather **identifies it as an interesting target for the adversary**."

> "This suggests that standard secret keys should be avoided whenever possible."

**That is the confused-deputy lesson arriving from the other direction.** Escalation 20 shows hardware key protection answering custody and never authorization. This paper's response is to stop resting the argument on a key at all.

### ⭐⭐ Public set-up phase, which is the answer to the registrar problem

Every other node in this cluster hits the same wall: Cao requires a secure CRP database held by a trusted party, Ma requires an enrolment phase and a verifier holding enrolled responses. **Our stated invariant forbids that registrar.** This paper distinguishes two kinds of VP, and the second does not need one.

On **SIMPL systems**, a public virtual proof of possession:

> "**no data on the SIMPL system needs to be stored privately at the verifier.** Rather, **a full description of the SIMPL system can be made public without compromising the protocol's security. The prover could also fabricate the SIMPL system himself**, again without compromising security."

Related public constructions named: **Beckmann and Potkonjak's public PUFs**, and **Majzoobi, Elnably and Koushanfar's time-bounded authentication**.

### ⭐ Timing is a first-class resource in the framework

> "Apart from the digital content of the messages, **also the timing by which they arrive at the two parties may be exploited in the proof.**"

The SIMPL proof of possession **"exploits the timing by which the messages arrive over the digital channel."**

**RF-6 asks what can bind *when*. This framework treats message timing as a proof primitive rather than as metadata**, and it is the same idea as the distance-bounding import RF-6 already names.

### The completeness and soundness conditions, plainly stated

> "The proof shall achieve **completeness** in the sense that the prover can indeed convince the verifier with high probability if the claimed statement is true. It shall also achieve **correctness** in the sense that **the verifier will notice with high probability if the prover tries to convince him of a false statement.**"

### 🎯 The Future Work section contains our research question, verbatim

> "**Can disordered, unclonable cameras be designed in order to prove the authenticity of pictures or movies via virtual proofs?**"

**Posed as open future work in 2014, by the person who created the framework, at the field's top venue.** Nothing this corpus has read since answers it.

### The honest limits, stated by the author

* The **optical VP of distance** resolves **"down to the order of the wavelength of the employed laser light"**, and **"Distance changes much smaller than that wavelength can no longer be resolved."** Also: **"large distances between the two witness objects (such as meters or larger) also cannot be proven."**
* An optional **"closed system"** assumption is used in some arguments, meaning the prover's system has no physical exchange with the outside apart from the digital channel. **The author is explicit that no such general assumption is made**, and uses it mainly for impossibility arguments.
* **This document is concept and plausibilization, not implementation.** *"Our main focus in this work were not potential practical applications."*

## Relevance to indelible

**1. It gives the problem a name, a formal shape, and a venue.** We have been describing the goal in our own words, as *two processes become one* and *physical unforgeability tethered to presence at the moment of measurement*. **The field's term is a virtual proof of a physical statement, and the correctness condition is that a lying prover is caught with high probability.** Adopting that vocabulary makes our position legible to reviewers, patent examiners and security researchers who already know this literature.

**2. ⭐⭐ The public-setup variant is the most important single idea in this cluster, and it is harder to get than this node first said.** Every sensor-PUF design we have read assumes a registrar, and our architecture forbids one. **This paper says a virtual proof need not have a private setup, that the witness object's full description can be public, and that the prover may even fabricate it.**

> ⚠ **CORRECTED 11 September 2026, and the correction matters.** This paragraph originally concluded that public setup *"moves the registrar problem from an apparent contradiction to an open engineering question."* **[[fisch-freund-naor-physical-zk-2014]], read the next day, shows that is too optimistic.** Public observation proofs are the formal version of this idea, and the authors state plainly: *"we don't know of a general method for converting any physical zero-knowledge protocol into a public observation zero-knowledge protocol... **We do not know of any general analogous method for hashing physical messages.**"*
>
> **So public setup is not a technique that can be applied to a private-setup protocol afterwards. It is a property a construction either has by design or does not have.** The registrar problem is therefore not an engineering detail to be solved later; **it is a constraint on the shape of any design from the first line.** SIMPL systems and public PUFs matter precisely because they are constructions that carry the property natively.

**3. VPs of distance prove place and time together.** *"VPs of distance can be used to prove that one or more objects were at a particular place in a particular point in time."* **That is B5 geolocation and RF-6 timing as one construction rather than two.**

**4. ⚠ Scale and maturity must be stated carefully and this node must not be over-read.** The distance proof works at **laser wavelengths and fails at metres**. The witness objects are optical scattering media and temperature-sensitive ICs, **not cameras**. The concept paper carries **no experimental results at all**. **No artifact may say the field has demonstrated proofs of physical presence for imaging.** What it has demonstrated is that the question is well posed and that adjacent physical statements are provable in principle.

**5. It sharpens what our anchor tier is and is not.** Our anchor proves a record existed at a time and is unchanged. **In this framework that is not a virtual proof of reality at all**, because it makes no claim about a physical system. **The distinction is clarifying rather than deflating**: the anchor is the part that works today and carries no physical claim, and the sensor root would be the part that adds one. Keeping them separate in our own language is exactly what claim law already requires.

## Open questions

1. **What did the eight-author IEEE S&P 2015 paper actually implement, and how well?** ⭐⭐ **The highest-priority unread item in this cluster.** The concept is established; the implementation paper is where resolutions, error rates and practicality live.
2. **Has anyone answered the disordered-camera question since 2014?** ⭐ **The single most valuable search in this dive.** A forward-citation search on this paper would settle whether the question is open or quietly solved.
3. **Can a public-setup VP be built where the witness object is the image sensor itself?** The witness object here is handed over by the verifier. **In our case the sensor is already in the claimant's phone and was never handed over by the carrier**, which may break the setup phase entirely or may be exactly what a public setup fixes.
4. **What are SIMPL systems, concretely, and did they ever get built?** They carry the public-setup property and appear in this corpus only by reference.
5. **How does the framework treat a prover who is honest about the device but lying about the scene?** A staged scene is a true physical statement about a false situation. **The analog hole is untouched by any of this**, and that should be checked rather than assumed.

## Child links to follow

- ⭐⭐ [[ruhrmair-vp-physical-implementation-2015]]: *Virtual Proofs of Reality and their Physical Implementation*, IEEE S&P 2015, pages 70 to 85, eight authors. **A different paper from this one and the one that carries the experiments.**
- ⭐ [[fisch-freund-naor-physical-zk]]: *Physical Zero-Knowledge Proofs of Physical Properties*, CRYPTO 2014.
- [[simpl-systems-public-puf]]: SIMPL systems and public PUFs, the public-setup constructions, plus Beckmann and Potkonjak, and Majzoobi, Elnably and Koushanfar on time-bounded authentication.
- [[pappu-physical-one-way-functions]]: the optical PUF the witness objects are built from.
- **A forward-citation search on this paper**, which answers open question 2 and is cheap.
