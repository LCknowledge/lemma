---
node: philippe-warhead-zk-proof-2016
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, trust-in-function-not-org]
status: analyzed
title: "A physical zero-knowledge object-comparison system for nuclear warhead verification (Philippe, Goldston, Glaser and d'Errico, Nature Communications 2016): a physical zero-knowledge proof demonstrated in hardware, and the covert-adversary limit appearing again in a fourth literature"
author: "Sébastien Philippe and Alexander Glaser (Princeton University), Robert J. Goldston (Princeton Plasma Physics Laboratory), Francesco d'Errico (University of Pisa and Yale University)"
url: https://doi.org/10.1038/ncomms12890
source_type: paper
date_published: 2016-09-20
date_captured: 2026-09-11
epistemic_status: "**primary, peer-reviewed, open access, read in full for the parts this node relies on.** Downloaded from Nature's PDF endpoint (606,404 bytes), extracted with pdftotext -layout at 6,686 words. **Read directly: the abstract, the full introduction and its account of information barriers, the object-comparison mechanism, the complete inspection protocol from initialization through inspection, and the security reasoning around preload selection.** ⚠ **NOT read line by line: the experimental characterization of the superheated emulsion detectors and the statistical test derivations.** ⚠ **Figures not viewed.** ⚠ **CITATION CORRECTION: tracker item PC-27 names this as a 2018 paper. It is Nature Communications 7:12890, published 20 September 2016.** The correct reference was obtained from the bibliography of [[philippe-unclonable-neutron-sensor-2020]], not assumed."
relevance: "the protocol half of the arms-control thread, and the only experimental demonstration of a physical zero-knowledge proof in this corpus. It also puts the covert-adversary limit into a fourth independent literature, which matters for PC-39."
parents: [philippe-unclonable-neutron-sensor-2020, fisch-freund-naor-physical-zk-2014]
children: [glaser-barak-goldston-warhead-zk-2014, simmons-trustworthy-treaty-data-1988]
cite_authors: Philippe, S., Goldston, R. J., Glaser, A., & d'Errico, F.
cite_year: 2016
cite_title: A physical zero-knowledge object-comparison system for nuclear warhead verification
cite_container: Nature Communications
cite_publisher: Nature Portfolio
cite_volume: 7
cite_pages: "12890"
cite_doi: 10.1038/ncomms12890
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# A physical zero-knowledge object-comparison system for nuclear warhead verification

## Summary

**A zero-knowledge proof executed in physics rather than in arithmetic.** The problem: confirm that a presented object is a genuine nuclear warhead, identical to a reference, **without learning anything about its geometry or composition.**

**The mechanism is a complement preload, and it is elegant.** The host exposes non-electronic bubble detectors in advance with the *complement* of the reference item's neutron transmission image. When the inspected item is then radiographed onto those same detectors, an identical item fills in exactly the missing counts, **producing a flat profile at the maximum count with nothing but Poisson noise.** ⭐ **A passing result is, by construction, an image that carries no information.**

## Key claims (with quotes)

### 1. The zero-knowledge property is physical, not post-processed

> *"Such a radiograph with a flat profile of Nmax and Poisson noise conveys zero information."*

And the framing: *"Physical zero-knowledge protocols can be used to perform comparisons or computations on physical data such that **sensitive information is never measured and does not need to be protected afterwards**."*

**Nothing is measured and then hidden. The measurement is arranged so the sensitive quantity never exists as data.**

### 2. Why the usual answer fails, which is the trusted-electronics problem again

Conventional practice uses *"engineered information barriers"*: automated systems that process sensitive data and output only a valid or invalid verdict. **"These systems are, by their nature, at risk of electronic tampering and snooping, and their trusted implementation has so far proved difficult to realize."**

**Non-electronic detectors avoid both directions at once:** they avoid *"the risks of electronic tampering by the host once the preload has been selected and of electronic snooping by the inspector to attempt to learn the preload pattern."* ⭐ **Both parties are treated as adversaries, in opposite directions, by the same property.**

### 3. The anti-cheating mechanism is random assignment

The host prepares preloads **without the inspector present**. Then: *"the inspector is offered multiple sets of detectors preloaded by the host and then randomly selects which to use either with the reference item(s) or with the inspected item(s). **This prevents the host from matching with certainty a modified preload to a spoof warhead.**"*

**The inspector can also verify the instruments independently:** they choose a subset of detectors for use and *"can take home the others and independently confirm their calibration curves."*

### 4. 🚨 The covert-adversary limit, in a fourth literature

> *"This property remains guaranteed only if the prover follows the protocol. **Attempts at cheating open the possibility of information leakage, a potential deterrent for a range of attacks.**"*

**The security argument ends in a deterrent.** A deterrent works on an adversary who minds the consequence.

## Relevance to indelible

**All analysis in this section is 1G's.**

### 🚨 PC-39 is now visible in four independent literatures, and that changes its status

**PC-39 asks whether the covert-adversary model, which protects only against adversaries who avoid being caught, fits an insurance claimant who is by definition already willing to be caught doing something.**

**It was raised from Fisch, Freund and Naor. It now appears in:**

1. **Fisch, Freund and Naor (CRYPTO 2014)**, as the framework's stated threat model.
2. **Brzuska et al. (CRYPTO 2011)**, from a different direction entirely: the UC advantages largely disappear under permanent uncontrolled adversarial access.
3. **Valente and Cárdenas (CPS-SPC 2017)**, conceding they are weak against the anti-forensic attacker while noting everyone else scopes that adversary out.
4. **This paper**, where the zero-knowledge guarantee holds *"only if the prover follows the protocol"* and cheating is addressed by **deterrence**.

⭐⭐ **Four top-venue literatures, four different mechanisms, and the same soft spot at the end of each.** ⚠ **That is no longer an observation about one framework. It is a property of the field, and PC-39 should be understood as asking about the field rather than about one paper.** **Still not agent-decidable, and still for the C.I.C., 1D and eventually L0.**

### ⭐ The design idea worth carrying, stated as an idea and not a proposal

**The complement preload arranges a measurement so that the passing case is information-free.** ⭐ **That is a different move from anything else in the corpus: not "measure then protect", but "arrange the measurement so there is nothing to protect."**

⚠ **1G is not proposing an application of it.** The C.I.C.'s method ruling is that the landscape is explored fully before first-principles work, and the turn is a joint decision. **Recorded because it is the most transferable idea read this session and it should not be lost.**

### What does not transfer, stated plainly

⚠ **This is a comparison system, not a capture system.** It confirms two objects are alike. **It produces no record, no image anyone keeps, and no artifact that outlives the inspection**, which is the opposite of what we do. **No artifact may cite this as evidence that provenance or capture verification has been solved physically.**

⚠ **And it requires a reference item.** The whole protocol rests on at least one object the inspector already believes genuine. **There is no reference roof, no reference hailstone and no reference dent.**

## Open questions

1. **What does Glaser, Barak and Goldston 2014 actually specify?** ⭐ **The PC-38 version ambiguity is now resolved from this paper's own bibliography: it is *Nature* 510(7506), 497-502, 2014.** **Whatever 2012 INMM artifact PC-38 names is a different thing, and the tracker row should be corrected to the Nature paper.**
2. ⭐⭐ **What is in Simmons 1988?** *"How to insure that data acquired to verify treaty compliance are trustworthy,"* Proceedings of the IEEE 76(5), 621-627. **Found in the 2020 paper's bibliography.** 🚨 **1988, on trustworthy sensor data between mutually distrustful parties, by a foundational figure in authentication theory.** **If Friedman 1993 is a candidate for oldest prior art in our space, this is five years older and closer to the trust problem than to the camera.**
3. **Does the deterrence argument have a formal treatment anywhere?** Four papers now lean on it. ⛔ **This corpus holds no paper that analyses deterrence as a security property.**

## Child links to follow

- **simmons-trustworthy-treaty-data-1988.** ⭐⭐ See open question 2. Forward reference: spawned but unwritten.
- **glaser-barak-goldston-warhead-zk-2014.** Correct citation now established. Queued as PC-38, whose row needs the correction.
