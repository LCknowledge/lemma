---
node: ruhrmair-simpl-systems-2009
cluster: sensor-roots
themes: [sensor-root-of-trust, verification-rnd, threat-models, applied-stack]
status: analyzed
title: "SIMPL Systems: On a Public Key Variant of Physical Unclonable Functions (Rührmair, IACR ePrint 2009/255), read with the implementation candidates enumerated from the 2022 survey: how you make the descriptor small enough to publish, and a 2009 material prescription that a 2024 Nature Communications paper fabricated"
author: "Ulrich Rührmair, with implementation candidates enumerated from the reference list of Rührmair (2022)"
url: https://eprint.iacr.org/2009/255
source_type: paper
date_published: 2009-06-01
date_captured: 2026-09-11
epistemic_status: "**primary, read from the IACR ePrint** (411,302 bytes, extracted with pdftotext -layout at 7,074 words). **Read directly: the abstract, the definition of a SIMPL against a PUF, Section 6.2.1 on deriving a SIMPL from Pappu's optical PUF, the integrated-optical-SIMPL treatment including the superposition vulnerability and the non-linear-materials remedy, and the differential-equation fast-verification discussion.** ⚠ **NOT read: the formal protocol definitions in Sections 4 and 5, and the security analysis.** ⚠ **This is an ePrint and not a peer-reviewed venue paper; Rührmair published related SIMPL treatments at SOFSEM 2011 and in a Springer LNCS volume, neither of which was opened.** ⚠⚠ **The implementation enumeration below was extracted from the REFERENCE LIST of [[ruhrmair-secret-free-security-2022]] and the entries were NOT individually opened.** **They are a bibliography, not readings, and the node says which is which.**"
relevance: "PC-41 asked for the SIMPL implementation candidates with priority on optical and differential-equation designs. This supplies both, and its optical prescription answers the descriptor-size problem that Pappu's paper created for this cluster."
parents: [ruhrmair-secret-free-security-2022, pappu-physical-one-way-functions-2002, all-silicon-optical-puf-cmos-2024]
children: [potkonjak-goudar-public-pufs-2014, nano-ppuf-memristor-2012, gassel-analog-public-puf-thesis-2018, ruhrmair-electrical-simpl-wistp-2010]
cite_authors: Rührmair, U.
cite_year: 2009
cite_title: "SIMPL systems: On a public key variant of physical unclonable functions"
cite_container: IACR Cryptology ePrint Archive
cite_publisher: International Association for Cryptologic Research
cite_identifier: "Report 2009/255"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# SIMPL Systems: a public key variant of PUFs

## Summary

**The founding SIMPL paper.** A SIMPL is *"physically unique and non-reproducible"* like a PUF, **but it has a publicly known numerical description `D(S)` that allows anyone to simulate it**, with the requirement that *"any digital simulation of a SIMPL system S must work at a detectably lower speed than its real-time behavior."*

⭐ **Read for PC-41, which asked for implementation candidates with priority on the optical and differential-equation designs. It supplies both, and the optical one answers a problem this cluster raised against itself earlier today.**

## Key claims (with quotes)

### 1. ⭐⭐⭐ How you make the descriptor small enough to publish

**The move is to deliberately reduce the disorder.** From Pappu's optical PUF: *"Its complexity can be reduced almost continuously by taking smaller and smaller numbers of scatterers. **As a concrete figure, we suggest to use around 10^5 scatterers** in a suitable matrix."*

**Two fabrication constraints make the simulation tractable:** *"The scatterers should be as equal in size and as perfectly spherical in shape as possible. The material between the scatterers should be perfectly homogeneous in its refractive index. **These two constraints seem to be achievable by current nanofabrication techniques**."*

**And the payoff:** *"a numerical simulation of the described structure does not need to consider the pairwise interplay of all volume subunits... Instead, it suffices to consider the interplay of the 10^5 scattering centers."*

⭐ **So the public description is small:** *"**The individual description D(S) must merely include the position of the scattering centers.** These can be determined sufficiently accurately by established optical imaging techniques (also in 3D), for example NMR."*

### 2. ⭐⭐ Integrated optical SIMPLs, and the linearity attack on them

**If the scattering medium is linear, responses can be predicted by superposition** from the set of single-diode challenges. *"Eve can apply the above procedure to infer from many CRPs a prediction model. **On the other hand, also Alice can apply this procedure in order to obtain and publish D(S).**"*

**He judges the tradeoff favorable:** *"Eve's prediction will likely not work on the same timescales as the real optical system, especially if a large number of laser diodes is employed. **This makes integrated optical systems good and perhaps even more practical candidates than standard optical PUFs.**"*

### 3. 🚨 The 2009 material prescription, which somebody built in 2024

> *"**Non-Linear Materials.** Also non-linear scattering media, **for example quantum dots**, may be used in connection with the described integrated systems. **This disables output prediction by superposition and the application of simple and straightforward machine learning techniques.** It realizes higher effective information densities in the scattering medium."*

### 4. Differential-equation designs, and why they are the fast-verification route

> *"If the physical behavior of S is governed by differential equations, for example, Bob's verification may be sped up by **inserting certain intermediate values measured by Alice directly into the differential equations, and checking them for correctness (instead of doing a full simulation from scratch)**."*

**The prover can help deliberately:** *"S may be designed in such a way that it generates such values intendedly."*

### 5. The implementation candidates, enumerated

⚠ **Extracted from the 2022 survey's reference list. These were NOT opened. This is a bibliography.**

| Family | Reference |
|---|---|
| **Optical, from Pappu** | Rührmair 2009 (this paper), Section 6.2.1 |
| **Integrated optical** | this paper, Figure 1 |
| **Public PUF survey** | ⭐ Potkonjak and Goudar, *Public physical unclonable functions*, **Proceedings of the IEEE 102(8), 1142-1156 (2014)** |
| **Differential public PUFs** | Potkonjak, Meguerdichian, Nahapetian and Wei, DAC 2007 |
| **Memristor** | ⭐ Rajendran, Rose, Karri and Potkonjak, ***Nano-PPUF: a memristor-based security primitive***, IEEE ISVLSI 2012 |
| **Electrical, integrated** | Rührmair, Chen, Stutzmann, Lugli, Schlichtmann and Csaba, *Towards electrical, integrated implementations of SIMPL systems*, WISTP 2010 |
| **Analog circuits** | Deyati, Muldrey, Singh and Chatterjee (IEEE Asian Test Symposium); Deyati PhD thesis, Georgia Tech |
| **Analog public PUF** | ⭐ Gassel, *Analog public PUF for hardware security*, Master's thesis, Georgia Tech 2018, **openly hosted at smartech.gatech.edu** |
| **Further SIMPL treatments** | Rührmair, SOFSEM 2011; Rührmair in *Cryptography and Security: From Theory to Applications* |

## Relevance to indelible

**All analysis in this section is 1G's.**

### ⭐⭐⭐ This answers the descriptor-size problem this cluster raised against itself today

**This morning the Pappu node established that an optical PUF is secure because its descriptor, a 10^10 x 10^10 scattering matrix, cannot be obtained or stored, and that a CMOS image sensor PUF's per-pixel noise map is small and storable, so it cannot borrow that argument.**

⭐ **A SIMPL inverts the requirement deliberately. The descriptor MUST be publishable.** **The design move is to reduce the disorder to about 10^5 scatterer positions, small enough to publish, while keeping simulation slower than measurement.**

⭐⭐ **So "the descriptor is small" stops being fatal and becomes a design target, provided the timing gap can be made to hold.** ⚠ **That is a large proviso and it is the whole of SIMPL security.** **It does not rescue Cao's construction, which publishes nothing and relies on the noise map staying secret.** **It says the family has a second branch our cluster had not been reading toward.**

### 🚨 A 2009 prescription and a 2024 fabrication, and nobody has connected them

**Rührmair names quantum dots in a non-linear scattering medium as the way to defeat the superposition attack on integrated optical SIMPLs.** ⭐ **[[all-silicon-optical-puf-cmos-2024]] fabricates, CMOS-compatibly, a silicon metasurface integrated with erbium-doped silicon quantum dots.**

⚠ **They built a tag, not a SIMPL.** **They publish no `D(S)`, make no simulation-speed argument, and their purpose is anti-counterfeiting.** ⭐ **But the material platform is the one the SIMPL programme asked for, in silicon, fifteen years later.**

**Whether anyone has noticed is an open question and 1G has not established that they have not.** ⚠ **Two failed searches are not evidence of absence and none have been run on this specific question.** **It is recorded because it is the kind of adjacency that is obvious in hindsight and invisible unless two literatures are read in the same week.**

### ⭐ The differential-equation branch is the one with the practical property

**Rührmair 2022 says SIMPLs with quick response verification *"would clearly constitute an important breakthrough in the area"* and are hard to implement.** ⭐ **This paper explains the mechanism: a system governed by differential equations lets the prover supply intermediate measurements that the verifier checks against the equations, instead of simulating from scratch.**

⚠ **That matters to us for a specific reason.** **Verification cost is the objection Krawetz raises against ledger anchoring at scale, and it is the objection this corpus has not costed.** ⭐ **A physical primitive whose verification is cheap by construction is interesting for exactly that reason**, and it is a different axis from everything else the cluster has been evaluating.

### What none of this gives us

⚠ **No SIMPL has been built into a sensor, let alone an image sensor.** **The 2022 survey names CMOS-compatible SIMPLs as open commercial work, PC-40 found no fabricated instance, and this paper is a theoretical proposal from 2009 whose implementation branch is a bibliography rather than a set of devices.** ⭐ **The honest position for any artifact: SIMPLs are a well-specified idea with fifteen years of implementation attempts and no deployed instance in an imaging context.**

## Open questions

1. ⭐⭐⭐ **Has anyone built a SIMPL on a quantum-dot non-linear scattering medium?** **The 2009 prescription and the 2024 fabrication are the same material class.** **This is the highest-value question the walk has generated in the sensor-roots cluster.**
2. ⭐ **What is in Potkonjak and Goudar, Proceedings of the IEEE 2014?** ⛔ **Not opened.** **A Proc. IEEE survey of public PUFs is the natural companion to the Gao review and the corpus holds neither side of the PPUF literature.**
3. **Does the Gassel thesis report a working analog public PUF?** ⛔ **Openly hosted at Georgia Tech and not opened.** **A master's thesis is the kind of place a negative result gets stated plainly.**
4. **How large is a publishable `D(S)` in bytes for a 10^5-scatterer system?** ⚠ **Position of 10^5 scattering centers in 3D at nanometre precision is a concrete quantity and nobody in the corpus has computed it.**
5. **What timing gap do the electrical and analog branches actually achieve?** **Rührmair 2022 says seconds to minutes and calls it highly challenging; these papers are where the numbers would be.**

## Child links to follow

- **potkonjak-goudar-public-pufs-2014.** ⭐ Open question 2. Forward reference: spawned but unwritten.
- **nano-ppuf-memristor-2012.** The memristor branch, and the CMOS-compatible PPUF direction PC-40's search surfaced as proposals. Forward reference: spawned but unwritten.
- **gassel-analog-public-puf-thesis-2018.** Openly hosted. Open question 3. Forward reference: spawned but unwritten.
- **ruhrmair-electrical-simpl-wistp-2010.** The electrical integrated branch. Forward reference: spawned but unwritten.
