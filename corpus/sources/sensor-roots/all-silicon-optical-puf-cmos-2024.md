---
node: all-silicon-optical-puf-cmos-2024
cluster: sensor-roots
themes: [sensor-root-of-trust, verification-rnd, threat-models, applied-stack]
status: analyzed
title: "All-silicon multidimensionally-encoded optical physical unclonable functions (Wang et al., Nature Communications 2024): optical PUFs fabricated CMOS-compatibly, which removes one of the two constraints this cluster had stacked, and does not remove the other"
author: "Kun Wang, Jianwei Shi, Wenxuan Lai, Qiang He, Jun Xu, Zhenyi Ni, Xinfeng Liu, Xiaodong Pi and Deren Yang (Zhejiang University; National Center for Nanoscience and Technology, China)"
url: https://doi.org/10.1038/s41467-024-47479-y
source_type: paper
date_published: 2024-04-15
date_captured: 2026-09-11
epistemic_status: "**primary, peer-reviewed, open access, read from Nature's PDF endpoint** (3,209,605 bytes, extracted with pdftotext -layout at 8,757 words). **Read directly: the abstract, the two critical challenges it names, the five optical responses and their entropy, the evaluation-metric summary, the encoding-capacity comparison, the stability results, and the discussion.** ⚠ **NOT read line by line: the fabrication methods, the optical simulation setup, and the authentication protocol construction.** ⚠ **Figures and supplementary material not viewed.** ⚠ **This node was reached by search while working tracker item PC-40, which asked a different question. What it answers and what it does not is stated explicitly below rather than blurred.**"
relevance: "PC-40 asked whether anyone has built a CMOS-compatible Complex PUF or SIMPL since 2022. The answer is no for SIMPLs and yes for optical PUFs, and the second half matters because Brzuska's constraint said only optical PUFs clear the challenge-space bar while every sensor lives in silicon."
parents: [brzuska-pufs-universal-composition-2011, pappu-physical-one-way-functions-2002, gao-puf-review-nature-electronics-2020]
children: [silicon-photonic-puf-waveguide-2025, ppuf-memristor-nanowire-proposals]
cite_authors: Wang, K., Shi, J., Lai, W., He, Q., Xu, J., Ni, Z., Liu, X., Pi, X., & Yang, D.
cite_year: 2024
cite_title: All-silicon multidimensionally-encoded optical physical unclonable functions for integrated circuit anti-counterfeiting
cite_container: Nature Communications
cite_publisher: Nature Portfolio
cite_volume: 15
cite_pages: "3203"
cite_doi: 10.1038/s41467-024-47479-y
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# All-silicon optical PUFs, fabricated CMOS-compatibly

## Summary

**An optical PUF made entirely in silicon, using a silicon metasurface with erbium-doped silicon quantum dots, fabricated by a CMOS-compatible process.** It is an anti-counterfeiting label for integrated circuits, read by an external optical instrument.

⭐ **The field's own framing of why this was hard is the reason it matters to us.**

## Key claims (with quotes)

### 1. ⭐⭐ The two challenges the field names, and the first is ours

> *"While considerable efforts have been devoted to exploring optical PUFs, **two critical challenges remain: incompatibility with the complementary metal-oxide-semiconductor (CMOS) technology and limited information entropy.**"*

### 2. Five independent optical responses per pixel

**R1 random micropatterns, R2 photoluminescence intensity of the silicon quantum dots, R3 photoluminescence intensity of Er³⁺, R4 PL wavelength, R5 PL lifetime.** Together: **"an ultrahigh information entropy of 2.32 bits/pixel."**

**The responses are position-dependent**, arising from *"the varying coupling strengths between the Si metasurface and Er-Si QDs at different spatial positions."*

### 3. Encoding capacity, and the comparison they draw

**A theoretical encoding capacity of 5400 states**, which they render as **3.8726 x 10^279**, described as *"significantly larger than the encoding capacity (~10^20)"* of the prior work they compare against.

### 4. ⭐ Stability, which is the result this cluster most needed

**100 PUF images captured at different time intervals from the same position show** *"similarities exceeding 95%"*.

**And the environmental result:** *"the stability of the PUFs across extreme conditions such as **heating, abrasion, UV radiation, and laser exposure** has been demonstrated, validating their robustness for demanding applications."*

### 5. Evaluated on the field's standard metrics

Bit uniformity, similarity, intra- and inter-Hamming distance, false-acceptance and false-rejection rates, encoding capacity. **They also implement lightweight mutual authentication protocols for IoT on top.**

## Relevance to indelible

**All analysis in this section is 1G's.**

### ⭐⭐ What PC-40 actually asked, and the honest two-part answer

**PC-40 asked whether anyone has attempted a CMOS-compatible Complex PUF or SIMPL/PPUF since Rührmair named it as open commercial work in 2022.**

**For SIMPLs and PPUFs: no, as far as this search reaches.** ⛔ **What surfaced were proposals to use next-generation CMOS-compatible technologies such as memristors and nanowires, not fabricated systems.** ⚠ **A search is not a literature review and two failed searches are not evidence of absence, per the standing rule.** **The honest statement is that 1G found no fabricated CMOS-compatible SIMPL and did not establish that none exists.**

**For optical PUFs: yes, decisively.** ⭐ **This paper fabricates one entirely in silicon by a CMOS-compatible procedure, and a silicon photonic PUF with an eight-channel waveguide array followed in 2025.**

### ⭐⭐⭐ Why the second half matters more than the first

**This cluster stacked two constraints yesterday and today, and they appeared to be in tension.**

- **Brzuska:** withstanding adversarial access needs a super-polynomial challenge space, and *"currently only optical PUFs satisfy this."*
- **Pappu:** the reason is descriptor size, a 10^10 x 10^10 scattering matrix nobody can obtain or store.
- ⚠ **And every camera sensor is silicon, where optical PUFs of the Pappu kind are bulk disordered media.**

⭐ **This paper shows the tension is not permanent.** **Optical PUFs can be built in a CMOS process.** **So "you need an optical PUF" and "it has to be fabricable alongside a sensor" are no longer mutually exclusive as a matter of manufacturing.**

⚠ **That is a statement about fabrication and nothing more.** **It does not show that a CMOS optical PUF has a super-polynomial challenge space in Brzuska's sense**, and their encoding capacity figure is a count of distinguishable states for anti-counterfeiting, **which is not the same quantity as a challenge space resistant to exhaustive readout.** **Do not conflate them.**

### ⚠ And what it is not: it is a tag, not a sensor

**This device senses nothing.** ⭐ **It is a label, read by an external optical instrument, for proving a chip is genuine.** **In Rührmair's taxonomy that is a Unique Object, and UNOs carry his stated price: a trusted measurement apparatus on site.**

⭐⭐ **Which puts it precisely in the camera-as-instrument architecture this cluster identified, not the camera-as-witness one.** ⚠ **A CMOS-fabricable UNO does not give us a sensor root of trust.** **It gives a cheaply manufacturable unclonable object that something else has to read**, and in our beachhead the reader is the claimant's phone, which is the case that keeps failing.

### ⭐ The stability result is genuinely useful and fills a gap I named this morning

**The Pappu node recorded that high sensitivity is both tamper evidence and a drift problem, and that no node in this cluster states expected drift over a device lifetime.** ⭐ **This one does: 95 percent similarity across repeated reads, and demonstrated stability under heating, abrasion, UV and laser exposure.**

⚠ **For a label on a chip, not for a sensor in a pocket over three years**, and those are different duty cycles. **But it is the first quantitative durability evidence the cluster holds, and it points the right way rather than the wrong one.**

## Open questions

1. ⭐⭐ **Does a CMOS optical PUF have a challenge space in Brzuska's sense?** **Encoding capacity and challenge space are different quantities and this paper reports the first.** **The question that decides whether this line is relevant to us is the second.**
2. ⛔ **Is there any fabricated CMOS-compatible SIMPL or PPUF?** **Not found, not disproven.** **PC-41's enumeration of SIMPL implementation candidates is the right way to settle it, and this search does not substitute for it.**
3. **Can an optical PUF be co-fabricated with an image sensor rather than beside one?** ⚠ **A design question, deliberately left as a question** per the standing method ruling.
4. **What does the 2025 silicon photonic PUF add?** Reported with a false-acceptance rate of 4.06 x 10^-21. ⛔ **Not read.**

## Child links to follow

- **silicon-photonic-puf-waveguide-2025.** Open question 4. Forward reference: spawned but unwritten.
- **ppuf-memristor-nanowire-proposals.** The only CMOS-compatible PPUF direction surfaced, and proposals rather than devices. Forward reference: spawned but unwritten.
