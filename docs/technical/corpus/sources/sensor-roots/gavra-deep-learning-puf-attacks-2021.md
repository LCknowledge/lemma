---
node: gavra-deep-learning-puf-attacks-2021
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, interpretability]
status: analyzed
title: "Developing New Deep Learning Methods to Break Strong Physical Unclonable Functions (Gavra, LMU Munich master thesis, 2021)"
author: "Sebastian Gavra, LMU Munich. Supervisor Prof. Dr. Peer Kroger; advisors Nadine Sarah Schuler and Prof. Dr. Dr. Ulrich Ruhrmair"
url: https://www.nm.ifi.lmu.de/~ruehrmair/IFI_LMU/MA_Sebastian_Gavra.pdf
source_type: paper
date_published: 2021-09-30
date_captured: 2026-09-11
epistemic_status: "**primary, a master thesis read in full**, downloaded from Rührmair's own LMU page and extracted locally with `pdftotext -layout`. Submitted 30 September 2021, **with minor additions in December 2022 before publication**, so the results are 2021-era with a 2022 revision. ⚠⚠ **THE LIMITATION THAT GOVERNS EVERY NUMBER IN IT: all challenge-response data is SIMULATED, generated with the `pypuf` library. There is no silicon in this thesis.** Checked directly rather than assumed, because the same distinction was the thing that nearly produced a bad citation on the Rührmair paper yesterday. **A master thesis is also not peer-reviewed**, though its advisor is the field's most-cited modeling-attack author. **Read directly: abstract, the Strong PUF definitions, data generation, the conclusion and all five future-work subsections.** **Not read line by line: the neural architecture chapters and the full results tables.**"
relevance: "the attack side of the PUF literature, and it constrains rather than supports the sensor-roots direction. It also sharpens a distinction the cluster has been leaning on: Cao's CMOS sensor PUF is a WEAK PUF, and this thesis attacks STRONG PUFs, so it does not reach our candidate directly. Recording exactly how far it does reach is the point."
parents: [ruhrmair-virtual-proofs-of-reality, cmos-image-sensor-puf]
children: [ruhrmair-modeling-attacks-2010, cis-puf-sorting-attacks, puf-attack-literature]
cite_authors: Gavra, S.
cite_year: 2021
cite_title: Developing new deep learning methods to break strong physical unclonable functions
cite_publisher: Ludwig Maximilian University of Munich
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# Developing New Deep Learning Methods to Break Strong PUFs

## Summary

A master thesis, advised by Rührmair, that builds convolutional neural network attacks against XOR Arbiter PUFs and beats the previous best method on data efficiency.

**The headline result: a 3D CNN reaches 99 percent validation accuracy using 19 to 82 percent fewer challenge-response pairs than the multilayer perceptron that was state of the art**, across (5 to 8)-XOR designs at 64, 125 and 216-bit challenge lengths. It usually takes longer in wall-clock time, by up to 269 percent.

**Why it is in `sensor-roots` rather than filed as general security reading: this is the adversary that every PUF-based design in this cluster has to survive, and the trend line is the finding rather than any single number.**

## Key claims (with quotes)

### The strong-versus-weak distinction, stated by the thesis itself

> "Strong physical unclonable functions (Strong PUFs) can be used for identification and authentication of devices... **Since the challenge-response interface is unprotected, it is necessary to require a large challenge space**, 2^64 being most commonly used in current research... The challenge space has to be large to prevent predictions of CRPs, even if an attacker has collected a large subset of CRPs. **Unlike Weak PUFs, which require a cryptographic key, there are no cryptographic keys required when using a Strong PUF.**"

**This is the distinction that decides how far the thesis reaches.** The attacks work because a strong PUF exposes a large, unprotected challenge-response interface that a model can be fitted to.

### The result, and the direction it points

> "This thesis introduced the first CNN to break an XPUF, the best being a 3D CNN method. It was compared to an MLP, the best method to date, **requiring 19% - 82% fewer CRPs.**"

> "**CNNs have shown potential to break Strong PUFs and should be considered for deep learning attacks in the future.**"

**And the harder the target, the better the new method does relatively:** *"the relative difference in data requirement gets bigger and the relative difference in training time gets smaller when the task gets harder."*

### ⚠ Everything is simulated

> "**Every dataset has been generated with the `pypuf` library.**"

**No silicon anywhere in the thesis.** The comparison against the prior best method is partly against *their* reported CRP counts on a different data source, and the thesis is explicit that its own pypuf reproduction of that method **needed more data than the original authors reported**, which it flags rather than hides.

### The future work is a roadmap of attacks not yet run

* **(9+)-XOR designs were not attacked** for lack of compute, and the thesis notes that during its writing another group released MLP results on 64-bit 10 and 11-XOR, **"designs that have not been broken by any deep learning method before."**
* **Other strong PUF families** are named as open targets.
* **Side-channel information** could be folded into the attack, citing a 2013 proposal where per-arbiter response bits are available to the attacker.
* **GPU training** is called out as a roughly tenfold speedup, limited mainly by GPU memory.

## Relevance to indelible

**1. ⚠ It does not reach our candidate mechanism directly, and saying otherwise would be the easy overreach.** [[cmos-image-sensor-puf]] is explicitly a **weak PUF**, and Cao argues that is a security property rather than a limitation: one response bit per addressable pixel, reset voltages mutually independent so **no additive linear model can be fitted**, and direct challenge-response access restricted behind an LFSR stream cipher. **The attack surface this thesis exploits, a large unprotected CRP interface fitted by a learner, is the thing Cao's design does not present.** **No artifact may say that machine learning has broken image-sensor PUFs on the strength of this thesis.**

**2. But the trend is the finding, and it lands on the whole family.** In 2010 Rührmair's own modeling-attacks paper opened this line. By 2021 a master student with consumer compute is beating the state of the art on data efficiency and naming (9+)-XOR as merely a compute problem. **The direction of travel is that PUF constructions which look secure because no one has fitted them yet are on a clock.** For a design we might build on, *"resistant to modeling attacks as of today"* is a weaker claim than it sounds, and it should never be written without the date attached.

**3. It is a concrete instance of the pattern this corpus keeps recording, from the defender's side.** [[qkd-security-paradox-szymanski-2026]] shows a physics-grounded proof whose premises the deployment does not meet. **Here the premise is different but the shape is the same: a security argument resting on an adversary's computational limits, in a field where those limits move every year.** **A sensor root that rests on unmodellability rather than on physical impossibility inherits this exposure.**

**4. It raises the priority of an item already queued and not read.** [[cis-puf-sorting-attacks]], *"Sorting Attacks Resilient Authentication Protocol for CMOS Image Sensor Based PUF"* (2024), is in the child links of the Cao node. **Its existence implies CIS PUFs face their own attack class, distinct from the modeling attacks here.** **That is now the more relevant attack paper for us than this one, and it is unread.**

**5. And it is a useful calibration on how this literature is produced.** The advisor of this thesis is the author of the virtual-proofs framework that [[ruhrmair-virtual-proofs-of-reality]] records as the most promising direction in the cluster. **The same research programme is building the proofs and breaking them.** That is healthy, and it is a reason to take the constructive half seriously rather than a reason to discount it.

## Open questions

1. **Has any modeling attack been published against a weak PUF with a protected challenge interface**, which is Cao's configuration? **The thesis's own framing suggests the attack class does not apply, but that is an argument from design rather than a result.**
2. **What did the 2024 sorting-attack paper actually break?** ⭐ **Higher priority than anything in this thesis for our purposes**, because it is aimed at exactly the construction we are evaluating.
3. **Do (9+)-XOR designs fall to these methods now?** The thesis leaves it as a compute question and five years have passed. **Cheap to check and it calibrates how fast this front moves.**
4. **Does a PUF sensor, where the response deliberately varies with a physical quantity, present a larger or smaller learning target than a conventional strong PUF?** [[puf-sensor-securing-physical-measurements]] deliberately selects the *unreliable* response bits. **Whether that helps or hurts a modeling adversary is not addressed anywhere this corpus has read.**

## Child links to follow

- **Rührmair et al., *Modeling attacks on physical unclonable functions*, ACM CCS 2010**, the origin of this line and cited as reference 1 territory in this thesis.
- ⭐ [[cis-puf-sorting-attacks]]: the 2024 attack aimed at CMOS image sensor PUFs specifically. **The directly relevant attack paper, still unread.**
- **Wisiol et al.**, cited here for MLP results on 64-bit 10 and 11-XOR, the hardest designs broken at the time of writing.
- **`pypuf`**, the simulation library every number in this thesis rests on, which is itself worth knowing about if we ever evaluate a candidate design.
