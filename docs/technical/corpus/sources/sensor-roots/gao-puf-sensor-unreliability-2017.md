---
node: gao-puf-sensor-unreliability-2017
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, applied-stack]
status: analyzed
title: "PUF Sensor: Exploiting PUF Unreliability for Secure Wireless Sensing (Gao, Ma, Abbott and Al-Sarawi, IEEE TCAS-I 2017): the natural merging of cryptography and sensing, in silicon, and a resolution ceiling of three levels"
author: "Yansong Gao, Hua Ma, Derek Abbott and Said F. Al-Sarawi (University of Adelaide; Auto-ID Labs)"
url: https://doi.org/10.1109/TCSI.2017.2695228
source_type: paper
date_published: 2017-09-01
date_captured: 2026-09-11
epistemic_status: "**primary, peer-reviewed, read from the author-hosted PDF** at the University of Adelaide (2,273,768 bytes, extracted with pdftotext -layout at 11,247 words). **Read directly: the abstract, the introduction and its motivation, the PUF-sensor definition, the unreliable-response-bit mechanism, the discussion of physical attacks and the reverse fuzzy extractor, the temperature-compensation note, and the conclusion with its three named challenges.** ⚠ **NOT read line by line: the protocol construction, the sensing-capability derivations, and the ring-oscillator experimental characterization.** ⚠⚠ **PC-28 names TWO papers and only this one was obtained.** **The attack paper, *Malicious Attacks on Physical Unclonable Function Sensors of Internet of Things* (IEEE NATW 2019), could not be located by search and is recorded as blocked with its unblocker named.** ⚠ **The senior authors here are two of the three authors of [[gao-puf-review-nature-electronics-2020]]**, so the review and this paper are not independent of each other."
relevance: "the silicon instance of the idea claim law permits us to describe, that two processes become one. It also sets a resolution ceiling that may decide whether the PUF-sensor line can ever reach imaging, and it sidesteps Brzuska's challenge-space bar by a route worth understanding."
parents: [puf-sensor-securing-physical-measurements, gao-puf-review-nature-electronics-2020, ruhrmair-secret-free-security-2022]
children: [puf-sensor-malicious-attacks-natw-2019, sensopuf-2026, reverse-fuzzy-extractor]
cite_authors: Gao, Y., Ma, H., Abbott, D., & Al-Sarawi, S. F.
cite_year: 2017
cite_title: "PUF sensor: Exploiting PUF unreliability for secure wireless sensing"
cite_container: "IEEE Transactions on Circuits and Systems I: Regular Papers"
cite_publisher: IEEE
cite_volume: 64
cite_pages: 2532-2543
cite_doi: 10.1109/TCSI.2017.2695228
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# PUF Sensor: exploiting PUF unreliability for secure wireless sensing

## Summary

**The idea is an inversion.** A PUF's sensitivity to temperature and voltage is normally a defect to be corrected away. **Here it becomes the sensing mechanism:** the unreliable response bits are the ones that carry information about the environment, and the same physical structure both senses and authenticates.

⭐ **Their phrase for it is almost exactly ours.**

## Key claims (with quotes)

### 1. ⭐⭐⭐ Two processes become one, stated in IEEE in 2017

> *"Security of sensing in a PUF sensor is attributed to the **natural merging of cryptography and sensing to eschew the need for a standalone crypto module**."*

**And the definition:** *"a PUF naturally acting as a sensor or a PUF explicitly integrated with a sensor is called a PUF sensor."*

⭐ **Their protocol claim:** *"This protocol impedes sensory data spoofing **without reliance on traditional cryptographic algorithms and trusted communication channels**."*

### 2. Why the usual approach fails, and it is the familiar argument

> *"security of cryptographic algorithms relies on digital secret keys stored in non-volatile memory (NVM) that is assumed untouchable or unbreakable. **Such an assumption, in practice, cannot hold** as digital secret keys within NVM can be extracted under a variety of attacks including non-invasive, semi-invasive and invasive attacks."*

### 3. 🚨 The resolution ceiling, stated by the authors and decisive for imaging

**They scope the applicability themselves:**

> *"the PUF sensor [is] a lightweight alternative for secure wireless sensing, especially when the sensed PQ has higher security concern **while the resolution requirement is not that strict**, for examples, to securely sense: **hot, warm, cold; or too bright, normal bright, dark**."*

**Three levels.**

### 4. ⭐ They sidestep the strong-PUF requirement, and the route matters

**Using a reverse fuzzy extractor**, heavy decoding moves to the verifier and only helper data leaves the device. *"the regenerated response R' is **invisible to the adversary**, only helper data is observable."*

**The consequence:** *"the reverse fuzzy extractor does not need PUFs to have a large CRP space. Therefore, PUFs limited by the number of CRPs, e.g., SRAM PUF, typical ROPUF, can also be securely deployed as a kernel for the PUF sensor."*

### 5. The three challenges they name for themselves

1. **Resolution:** *"the sensitivity of response generation's reliance on the PQ needs to be amplified."*
2. ⭐ **The registrar, again:** *"**storage of large number of CRPs currently necessary for our authenticated sensing protocol should ideally be avoided** to ease the management and scalability."* Their proposed fix is *"storing a parameter model of the PUF sensor and later emulating necessary CRPs."*
3. **Bit selection** needs a better and more general method.

### 6. Two useful secondary results

**On physical attacks:** *"Physical attacks on some PUFs are feasible, they are, however, usually more complicated in comparison with physical attacks on the digital secrets stored in the NVM."* ⚠ **More complicated, not impossible.**

**On temperature stability:** current-starved inverters combined with regular inverters can make ring-oscillator PUF reliability *"nearly 100% when the temperature changes from -20C to 120C."*

### 7. An application idea worth recording

> *"encoding a message in such a way that the message can only be decrypted under a specific PQ range, e.g., **under dark or under a quiet sound background**."*

## Relevance to indelible

**All analysis in this section is 1G's.**

### ⭐⭐⭐ Claim law's framing has a silicon instance, and now two of them

**Claim law states that when describing the sensor research, the claim is that two processes become one, never that hardware proves reality.** ⭐ **[[philippe-unclonable-neutron-sensor-2020]] demonstrates it in a non-electronic medium; this demonstrates it in CMOS-adjacent silicon, six years earlier, and calls it "the natural merging of cryptography and sensing."**

⭐ **So the framing our honesty floor requires names a real and independently-arrived-at design category in two different physical regimes.** ⚠ **It licenses no claim about our own system, which contains no PUF.**

### 🚨 The three-level resolution ceiling is the most important finding for the dive

**Hot, warm, cold. Too bright, normal bright, dark.** ⭐ **That is the demonstrated resolution of a PUF sensor in 2017, stated by its designers as the regime where it is appropriate.**

⚠ **An image is millions of independent measurements at eight or more bits each.** **The gap between three levels and an image is not incremental.** **It is the same shape as the maturity warning this cluster already carries: light sensed in simulation, pressure in simulation, temperature on an FPGA, a room by radio wave, and nobody has built a camera.**

⭐ **This node makes that warning quantitative rather than anecdotal, and it should be the sentence any artifact uses if this line ever comes up:** **the PUF-sensor literature has demonstrated coarse, few-level environmental sensing and nothing approaching imaging.**

### ⭐⭐ The registrar problem appears for the fourth time, and their proposed fix is Rührmair's

**They name CRP storage as a scalability obstacle and propose "storing a parameter model of the PUF sensor and later emulating necessary CRPs."**

🚨 **That is a SIMPL.** ⭐ **A public description plus a simulation algorithm is exactly what [[ruhrmair-secret-free-security-2022]] defines**, and these authors arrive at it from a purely practical direction, as a way to avoid managing a database. ⚠ **They do not cite the SIMPL literature in what was read and do not address the timing gap that makes a SIMPL secure.** **Emulating CRPs to save storage is not the same as emulating them slowly enough to prove possession.**

⭐ **That convergence is worth recording: the registrar problem is severe enough that independent groups keep reinventing the same escape from it.**

### ⚠ And their route around the challenge-space bar has a cost we should name

**The reverse fuzzy extractor keeps the response off the wire, so a weak PUF suffices.** ⚠ **But it does so by making the verifier hold the enrolled response and do the reconstruction**, which means the verifier holds a secret per device. ⭐ **That is the Complex-PUF position in Rührmair's hierarchy: secret-free prover, secret-bearing verifier.** **It moves the secret rather than removing it, and for an insurance deployment that means a carrier holding per-device secrets for every insured phone.**

### The encrypt-under-a-physical-condition idea is the one to remember

⭐ **"A message that can only be decrypted under a specific physical condition"** is a different primitive from anything else in this cluster, and it is closer to a physical access-control mechanism than to provenance. ⚠ **1G is not proposing an application** per the standing method ruling. **Recorded because it is transferable and would otherwise be lost.**

## Open questions

1. ⛔ **What does the NATW 2019 attack paper say?** **Not located.** **UNBLOCKER: an IEEE Xplore lookup, or the C.I.C. supplying the PDF.** ⭐ **The corpus still holds no successful attack paper aimed at PUF sensors**, and this is the second time that gap has been named.
2. ~~⭐ **Has anyone demonstrated a PUF sensor above three-level resolution?**~~ ✅ **ANSWERED 12 September 2026 from [[sensopuf-2026]], read in full.** **Yes, to five levels**, across 25 to 65 degrees Celsius on a Spartan-3E FPGA, in the newest paper in this line. ⚠ **And the margin is three bits in 128 between adjacent levels**, with whole-range Hamming distances of 0.3 to 2.7 percent. **Nine years, three levels to five, on one scalar quantity.** ⭐ **The ceiling moved and the conclusion did not: the gap to an image is unchanged in kind.**
3. **Does the parameter-model idea in their challenge 2 exist anywhere as a built system?** ⚠ **If it does, it is a SIMPL sensor and would be the most important object in this cluster.**
4. **What secrets does the verifier hold, precisely, under the reverse fuzzy extractor?** **It decides whether this is deployable in a carrier relationship at all.**

## Child links to follow

- **puf-sensor-malicious-attacks-natw-2019.** ⛔ Open question 1, blocked. Forward reference: spawned but unwritten.
- ✅ **[[sensopuf-2026]].** PC-30, unblocked by a C.I.C.-supplied PDF and **written 12 September 2026.** Open question 2 answered there. ⭐ **It also confirms that the registrar and the secret-bearing verifier this node objects to both survive into the 2026 state of the art.**
- **reverse-fuzzy-extractor.** The primitive doing the work here, cited to two prior papers and not captured. Forward reference: spawned but unwritten.
