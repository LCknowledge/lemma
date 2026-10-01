---
node: gao-puf-review-nature-electronics-2020
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, hardware-tee]
status: analyzed
title: "Physical unclonable functions (Gao, Al-Sarawi and Abbott, Nature Electronics 2020): the field's own review, used to calibrate how mature any PUF claim may be, and it demotes two things this cluster had been leaning on"
author: "Yansong Gao, Said F. Al-Sarawi and Derek Abbott (Nanjing University of Science and Technology, CSIRO Data61, and University of Adelaide)"
url: https://doi.org/10.1038/s41928-020-0372-5
source_type: paper
date_published: 2020-02-01
date_captured: 2026-09-11
epistemic_status: "**primary, peer-reviewed review article, read from the author-hosted PDF** at the University of Adelaide (1,919,692 bytes, extracted with pdftotext -layout at 11,590 words). **Read directly: the introduction and PUF taxonomy, the optical and memory-based intrinsic PUF sections, the weak-versus-strong classification, the public PUF section, the attacks and countermeasures section in full, the outlook, and the reference list.** ⚠ **NOT read: the Supplementary Information**, which the paper says carries the virtual-proof-of-reality and digital-PUF material, and which was not fetched. ⚠ **Figures and Table 1, the attack and countermeasure summary table, were not viewed**; what is reported here is from body text only. ⚠ **CITATION CORRECTION: tracker item PC-29 attributes this to \"Wang et al.\" The authors are Gao, Al-Sarawi and Abbott**, Nature Electronics 3, 81-91."
relevance: "the calibration source the cluster needed before making any maturity claim about a PUF. It weakens the challenge-space criterion this cluster adopted yesterday, supplies a demonstrated physical cloning attack, and shows by omission how little attention sensor-derived PUFs have had."
parents: [brzuska-pufs-universal-composition-2011, pappu-physical-one-way-functions-2002, ruhrmair-secret-free-security-2022]
children: [kim-lee-cam-puf-2018, mems-cryptographic-keys-feasibility]
cite_authors: Gao, Y., Al-Sarawi, S. F., & Abbott, D.
cite_year: 2020
cite_title: Physical unclonable functions
cite_container: Nature Electronics
cite_publisher: Nature Portfolio
cite_volume: 3
cite_pages: 81-91
cite_doi: 10.1038/s41928-020-0372-5
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Physical unclonable functions: the field's own review

## Summary

**The authoritative review of the PUF field, read here for one purpose: to calibrate how mature any claim in this cluster may be before we make one.** It covers optical, delay-based and memory-based constructions, error correction, attacks, and applications up to oblivious transfer and virtual proofs of reality.

⭐ **It does three useful things to this cluster, and two of them are demotions.**

## Key claims (with quotes)

### 1. The strong and weak classification, and the criterion underneath it

> *"Optical PUFs and APUFs are generally classified as strong PUFs due to a very large CRP space, whereas an SRAM PUF is categorized as a weak PUF."*

> *"The main threat model difference between the strong PUF and weak PUF is whether the CRP interface can be directly accessed by the attacker: a strong PUF interface is publicly [accessible]."*

**Strong PUFs are what the advanced protocols need:** *"strong PUFs are deployed in advanced cryptographic protocols such as oblivious transfer, bit commitment, and multi-party computation where PUFs are adopted into the universal composition (UC) framework and virtual proof of reality."*

### 2. 🚨 A large challenge space is necessary and NOT sufficient

> *"PUFs with a very large CRP space, in particular, the APUF and its variants, **turn out to be vulnerable to various powerful modelling attacks when not protecting their interface**, for example, via encryption."*

⚠ **Arbiter PUFs are classified as strong on exactly the criterion Brzuska requires, and they are broken by machine learning anyway.**

**The remedy named is not free:** *"to guarantee high security, these PUFs should often be combined with other building blocks, for example, challenge generation bound to a TRNG to prevent repeated response measurements, and/or response error correcting followed by cryptographic hashing to apply strong obfuscation, in order to prevent modelling attacks."*

### 3. 🚨 A physical clone has been demonstrated, and it is not a modeling attack

> *"a focused ion beam can be used to physically edit a different SRAM array exhibiting a similar start-up pattern to the targeted SRAM PUF victim, which differs from copying the responses into the NVM for challenge response behaviour impersonation and hence **breaks the hardware 'unclonability'**."*

**They then qualify it honestly:** *"To a large extent, this is not a truly physical clone at the micro- or nanoscale. Eventually, a defender can examine multiple dimensional behaviours of the PUF to detect 'cloned' hardware, **though this may require the hardware to be at hand**."*

⭐ **The proposed defense is multidimensionality:** data remanence, degree of sensitivity to environmental parameters, and bit-specific reliability, because *"simultaneous bit-specific reliability behaviour is even harder to physically imitate."*

### 4. PPUF and SIMPL were invented twice, independently, in 2009

> *"In 2009, a public PUF (PPUF) was proposed, concurrently and independently dubbed the Simulation Possible but Laborious system (SIMPL), that resembles asymmetric cryptography."*

**This corroborates Rührmair's own account** in [[ruhrmair-secret-free-security-2022]] from an independent review.

### 5. ⚠ Sensor-derived PUFs get one subordinate clause

**CMOS image sensor PUFs appear in this review exactly once in the body**, inside the phrase *"Although there are intrinsic PUFs not based on memory,"* citing **Kim and Lee, "Cam PUF: physically unclonable function based on CMOS image sensor fixed pattern noise," DAC 2018**, alongside a MEMS-derived-keys paper. **They are not classified, not analysed, and not discussed again.**

### 6. The outlook names reliability, not unclonability, as the live problem

Future work is *"bit-specific reliability, opportunities enabled by nano elements, the flip-side of PUF unreliability in specific applications, and integrating PUFs into public-key infrastructure."*

## Relevance to indelible

**All analysis in this section is 1G's.**

### 🚨 This weakens a criterion this cluster adopted yesterday, and the correction matters

**On 11 September this cluster took from [[brzuska-pufs-universal-composition-2011]] that a super-polynomial challenge space is the bar, and that only optical PUFs cleared it.** ⚠ **This review shows the bar is necessary and not sufficient.** **Arbiter PUFs clear it and are broken by modeling attacks anyway.**

⭐ **So the question to ask of any sensor-root candidate is now two questions, not one:** is the challenge space large enough to prevent exhaustive readout, **and** is the challenge-response behaviour resistant to being learned from a sample? **Cao's construction has to answer both, and the second is what PC-35's sorting attack goes after.**

⚠ **And the remedy the review proposes should be read carefully, because it costs us something.** Protecting the interface with a TRNG, error correction and cryptographic hashing **puts trusted digital components back around the PUF.** **That is in tension with the whole secret-free argument**, and it is worth noticing that the field's practical answer to modeling attacks is to reintroduce exactly the machinery the secret-free programme wants to remove.

### 🚨 The focused-ion-beam result is a counterexample we should respect

**"Unclonable" is the U in PUF, and a physical edit to a different SRAM array producing a similar start-up pattern is a physical clone by any reading a non-specialist would apply.** ⚠ **No artifact of ours may state or imply that a PUF is physically unclonable without qualification.** The honest form is the one the authors use: cloning the primary response is achievable, cloning **every** behavioural dimension simultaneously is much harder, **and detecting it may require the hardware in hand**, which in our case it never is.

### ⚠ The omission is itself the maturity finding, and it is the most useful thing here

**The field's flagship review, in Nature Electronics, devotes one subordinate clause to CMOS image sensor PUFs.** ⭐ **That is a strong signal about how much scrutiny the construction this cluster is evaluating has actually received.**

**Two readings and they are not exclusive.** It may be genuinely peripheral to the PUF field's concerns, which are keys and authentication in embedded silicon. **Or it may be underexplored, which is where research opportunities live.** ⚠ **1G is not picking between them**, and notes only that **a construction the field has barely examined should not be described by us as established.**

### What this licenses us to say, and what it does not

⭐ **We may now calibrate rather than assert.** Optical PUFs are strong and have the largest evidence base. Memory and delay PUFs are strong or weak by construction and are extensively attacked. **Sensor-derived PUFs are barely covered.** **Virtual proofs of reality appear in this review as an application of strong PUFs, which independently confirms the cluster is reading the right literature.**

⚠ **It licenses no claim about our own system**, which contains no PUF of any kind.

## Open questions

1. ⭐⭐ **How does "Cam PUF" (Kim and Lee, DAC 2018) differ from Cao's construction?** **This corpus holds Cao and did not know Cam PUF existed.** **Two independent CMOS image sensor PUF constructions is a different picture from one.**
2. **What is in the Supplementary Information?** The paper says the virtual-proof-of-reality material is there. ⛔ **Not fetched. It may be the most directly relevant part of the paper to this cluster.**
3. **Has anyone applied the multidimensional-behaviour defense to a sensor PUF?** Data remanence, environmental sensitivity and bit-specific reliability are all available in an image sensor in principle. ⚠ **Asking whether they should be combined is a design act and is left as a question.**
4. **Does interface protection defeat the secret-free argument in general?** The review's countermeasure and Rührmair's programme point in opposite directions. **Worth putting to both literatures.**

## Child links to follow

- **kim-lee-cam-puf-2018**, *"Cam PUF: physically unclonable function based on CMOS image sensor fixed pattern noise,"* DAC 2018. ⭐⭐ Open question 1. Forward reference: spawned but unwritten.
- **mems-cryptographic-keys-feasibility**, Willers et al., *"On the feasibility of deriving cryptographic keys from MEMS sensors,"* J. Cryptographic Engineering. The other sensor-derived-key paper cited in the same clause. Forward reference: spawned but unwritten.
