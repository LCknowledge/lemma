---
node: cmos-image-sensor-puf
cluster: sensor-roots
themes: [sensor-root-of-trust, capture-provenance, hardware-tee, anchor-vs-reach, indelible-positioning]
status: analyzed
title: "CMOS Image Sensor Based Physical Unclonable Function for Coherent Sensor-Level Authentication"
author: "Yuan Cao, Le Zhang, Siarhei S. Zalivaka, Chip-Hong Chang, Shoushun Chen (School of EEE, Nanyang Technological University)"
url: https://ieeexplore.ieee.org/document/7307261/
source_type: paper
date_published: 2015-11-01
date_captured: 2026-08-30
epistemic_status: "peer-reviewed primary source, IEEE Trans. Circuits and Systems I, 62(11), 2629-2640. Read in full from the author-deposited green open-access copy in NTU's institutional repository (dr.ntu.edu.sg/bitstream/10356/82927/1/); the IEEE version of record is paywalled and was not consulted. Results are silicon-measured across five fabricated dies, not simulation. The IEEE-gated status this corpus has carried since 11 July 2026 is now resolved. **⭐ Re-read in full on 10 September 2026 from the IEEE version of record, supplied by the C.I.C., against which the node was checked line by line. Everything previously recorded held: the 0.00026 percent area figure, the bypass-transistor mechanism, the hashed-image-feature LFSR seeding, the sensor-decoupling immunity, the enrolled-CRP registrar, and the weak-PUF classification are all confirmed verbatim. One omission was found and is repaired below: the paper names a prior-art family, including Rührmair Virtual Proofs of Reality, that the node did not carry.**"
relevance: "the decisive node for the sensor-roots cluster. Establishes in silicon that a PUF can be extracted from an ordinary CMOS imager at negligible cost, names the virtual-camera attack as its target application, and already specifies a scheme binding captured image content into the PUF challenge. Constrains what the hardware program may claim as novel, and its trust model is centralized and opposite to indelible's."
parents: [puf-sensor-securing-physical-measurements]
children: [cis-puf-sorting-attacks, cis-puf-2mpixel-postprocessing, image-sensor-puf-perceptual-hash, campuf-fixed-pattern-noise, puf-attack-literature, ruhrmair-virtual-proofs-of-reality, rosenfeld-sensor-pufs-2010, pappu-physical-one-way-functions]
cite_authors: Cao, Y., Zhang, L., Zalivaka, S. S., Chang, C.-H., & Chen, S.
cite_year: 2015
cite_date: 2015, November
cite_title: CMOS image sensor based physical unclonable function for coherent sensor-level authentication
cite_container: "IEEE Transactions on Circuits and Systems I: Regular Papers"
cite_publisher: Institute of Electrical and Electronics Engineers
cite_volume: 62(11)
cite_pages: 2629-2640
cite_doi: 10.1109/TCSI.2015.2476318
cite_identifier: IEEE 7307261
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# CMOS Image Sensor Based PUF for Coherent Sensor-Level Authentication (Cao et al., 2015)

## Summary

A CMOS image sensor is made into a physical unclonable function without adding a PUF to it. Each response bit is produced by comparing the **reset voltages of two pixels**, with the pixel pair selected by a digital challenge. The randomness is the dark signal non-uniformity component of fixed pattern noise, which is manufacturing variation in the pixel transistors. The imager is the PUF. No separate security block, no key in non-volatile memory, no optical coating, no extra mask steps.

Validated on a 64 x 64 array fabricated in 180 nm 3.3 V CMOS and measured across five dies. **Uniqueness 49.37 percent. Reliability 99.80 percent**, across supply variation of 3.0 to 3.6 V and temperature of 15 to 115 C. All NIST randomness tests passed.

This answers the question the sensor-roots cluster was opened to ask. The 2017 root node ([[puf-sensor-securing-physical-measurements]]) showed that sensing and cryptography can be made inseparable for scalar transducers. This shows the same thing for a camera, in fabricated silicon, and it was published in 2015.

## Key claims (with quotes)

**The thesis sentence, and it is ours.**

> "If the authentication is assured at the sensor level, the camera and its relatively large software stack would no longer need to be implicitly trusted."

**The modification to a commercial sensor is one transistor per column.** This is the finding with the most strategic weight in the node.

> "The only modification required from the commercial CMOS image sensor core is a switch transistor for bypassing the correlated double sampling (CDS) circuit. This makes it feasible to be implemented on existing cameras that use CMOS active pixel sensor."

The switch measures 460 nm by 350 nm, occupies 0.21 square microns, and the switches total **0.00026 percent of the sensor core area**. Total power overhead is 583.54 microwatts, of which 562.40 is the challenge-response generator and 21.12 the bypass transistors. The generator costs 194 LUTs and 23 registers on FPGA, or 63,540 square microns synthesized at 180 nm, and is a fixed cost regardless of array size.

**The device signature can be carried by the images themselves.**

> "As the PUF itself is a monolithic CMOS imager, its device signature can be spontaneously imbedded into the images it took... The images taken by the camera can also be directly encrypted or watermarked by the unique signature of the CMOS imager within the camera system."

**Binding runs in both directions, and this is the part that touches the hardware deck.** Section IV-F specifies the authentication scheme as:

> "either making the device signature a property of the image or vice versa."

Forward: the PUF response is used as an encryption key, or as a watermark embedded by the camera's processor, "to provide an undeniable proof that the image is taken by the camera." Reverse: **hashed image features are loaded as the LFSR seed** before the challenge is applied, so the response becomes a function of the image content. The features named are coarse ones, "abstracted edges, digitized histogram or the Eigen values of the face images," and the central monitor recovers the seed from the received image and checks that the response matches "exactly or close enough." The authors frame this as a replay defense: "the image feature can be deemed as a means to indirectly reconfigure the CRP space of the PUF to avoid replay (eavesdropping) attacks."

**It names our threat model, by product.** Section V-B is titled "Against Virtual Camera Attack" and cites Virtual Webcam, ManyCam and Magic Camera as tools that "stream a pre-recorded video to spoof the operating system into believing that the image is captured by the physical webcam in real time." The paper's answer is that the sensor and the authentication module are inseparable, so cloning a message authentication code out of EEPROM does not help the attacker.

**Entropy scales with resolution, and phone-scale sensors are enormous.** A 64 x 64 array yields log2(4096!) = 43,250 independent bits, or 10.56 bits per pixel, "more than 10 times that of cell based PUF." Extrapolated by the authors, an 8 megapixel phone camera offers roughly 1.72 x 10^8 independent challenge-response pairs.

**Classified as a weak PUF, and the authors argue that is a security property rather than a limitation.** One response bit per addressable pixel, reset voltages mutually independent so no additive linear model can be fitted, and direct challenge-response access restricted by an LFSR stream cipher whose seed and characteristic polynomial can both be reconfigured. Rekeying invalidates any pairs an attacker has already collected.

**Sensor decoupling does not work here**, because the challenge is a pair of digital pixel addresses rather than a measurement of incident light. That is the failure mode of the light-sensor PUF and SIMPL-camera designs it is compared against, and it is why those approaches need non-standard coatings that degrade image quality.

**Reliability is a tunable, not a constant.** The differential threshold Pth trades challenge-response space against stability: 88.00 percent at Pth = 0, 99.10 percent at Pth = 30, 99.80 percent at Pth = 80. Low Pth suits authentication protocols that tolerate fuzzy matching and never reuse a challenge; high Pth suits key generation.


### ⭐ The prior-art family this paper situates itself against, and one of them is a whole programme we do not have

**Added 10 September 2026 on re-reading the version of record.** The related-work section positions this design against three earlier lines of work, and **the node did not name them**. They matter because each one is an attempt at the thing we actually want, and each is rejected here for a stated reason.

* **[25] Pappu, *Physical One-Way Functions*, MIT PhD, 2001.** The foundational optical PUF, and the ancestor of everything in this family.
* **[24] Rosenfeld, Gavas and Karri, *Sensor Physical Unclonable Functions*, IEEE HOST 2010.** The light-sensor PUF. **It does mix the measured physical quantity into the response**, which is the property we are looking for, and that is exactly why Cao rejects it as vulnerable to sensor decoupling.
* **⭐⭐ [26] Rührmair et al., *Virtual Proofs of Reality and their Physical Implementation*.** **Virtual Proofs of destruction, of distance, and of temperature.** **This is a named research programme for cryptographically proving a physical fact about the world, without trusting the device reporting it**, and it is the closest thing in the literature to the problem the sensor-roots dive exists to solve. **It is not in this corpus at all.**
* **[27] Stutzmann, *Method for security purposes*, European patent.** The SIMPL construction behind the SIMPL camera.

**Why this list is the most useful thing in the paper for us.** Cao's design is deliberately *not* a proof of presence, and the related-work section explains what it rejected to get there. **The rejected branch is our branch.**

```refs
- key: ruhrmair-virtual-proofs-of-reality
  authors: Rührmair, U.
  title: Virtual proofs of reality and their physical implementation
  type: journal
  status: unverified
- key: rosenfeld-sensor-pufs-2010
  authors: Rosenfeld, K., Gavas, E., & Karri, R.
  year: 2010
  title: Sensor physical unclonable functions
  container: 2010 IEEE International Symposium on Hardware-Oriented Security and Trust (HOST)
  pages: 112-117
  publisher: Institute of Electrical and Electronics Engineers
  type: journal
  status: unverified
- key: pappu-physical-one-way-functions
  authors: Pappu, R. S.
  title: Physical one-way functions
  publisher: Massachusetts Institute of Technology
  type: report
  status: unverified
```

## Relevance to indelible

**1. The crux question is answered, and answered favorably.** This cluster was seeded to find out whether the "cryptographic processes and sensing are inseparable" result extends from scalar transducers to cameras. It does, it was demonstrated in silicon, and the cost is a bypass switch. Any future statement that in-sensor anchoring is speculative as a category is now wrong, and we should stop hedging it that way. What remains speculative is our specific construction.

**2. It corroborates the "two processes into one" framing with a number.** The retired-phrase rules leave exactly one sanctioned way to describe the sensor research, which is that two processes become one. This paper is the citation for it. The imaging function and the identity function share the same pixel array and the same readout path, and the marginal silicon cost of the second function is 0.00026 percent of the core.

**3. It constrains the deck's novelty claim, and the constraint makes the claim stronger.** The hardware deck asserts that Component 3, the bounded response window, "appears not to have been imported into content authenticity from the cryptographic literature." This paper does not falsify that. **It does falsify a weaker adjacent claim, that nobody has bound captured image content into a sensor-level challenge**, because Section IV-F does exactly that, in 2015. The precise position after this read is:

> Content-to-challenge binding at the sensor exists in the literature and has since 2015. **What no one has added is a bound on time.** Cao's scheme proves the image and the sensor go together. Nothing in it stops an adversary from computing a valid response at leisure, because no clock constrains the response. Distance bounding is the missing import, and it is missing specifically.

That is a narrower claim than the deck currently makes and it is much harder to knock down. It should replace the present wording before the Headwaters meeting.

**4. Its trust model is the inverse of ours, and the deck must say which half we take.** Cao's protocol requires an enrollment phase, a secure database of challenge-response pairs held by a trusted party, and a central monitoring system that performs the check. That is a registrar. indelible's stated invariant is that anyone re-derives the proof client-side with no backend in the path. We can adopt the primitive without adopting the protocol, but we cannot present this paper as validation of our architecture, only of our physics. **This is the most important qualification in this node.**

**5. It remains device authentication, and the honesty floor is unmoved.** The paper's own index terms say "Device authentication." Even with image-feature seeding, what is proven is that a particular sensor produced a particular file. Nothing here speaks to whether the scene was staged, or whether a monitor was photographed. Origin and integrity, still. The hardware-word-plus-truth-word rule is untouched by this source and should be restated wherever it is cited.

**6. Honest limits on the result itself, which travel with any citation of it.**

- **64 x 64 at 180 nm, in 2015.** Modern phone sensors are stacked back-illuminated devices at far finer nodes with far smaller pixels, where reset-voltage mismatch behaves differently. This paper does not establish that the numbers survive that move. [[cis-puf-2mpixel-postprocessing]] is the closest available scale test and reports its own figures.
- **It needs the raw reset voltage, read before correlated double sampling.** On a commercial sensor we do not control, that node is not exposed. This is a fabrication-level change at the sensor vendor. It is not firmware and it is not an app.
- **The modeling-attack resilience is contested downstream.** The 2021 follow-on work asserts that the extensive variant of this design "is vulnerable to modeling attacks with machine learning," which the 2015 paper denies for its weak configuration. A 2024 paper on sorting-attack-resilient protocols for CIS PUFs suggests the attack literature has moved since. Do not present the resilience claim as settled.
- **Prior art, and this is commercially material.** A 2015 peer-reviewed publication describing image-feature-seeded CIS PUF authentication is prior art against anything filed in that space. It reinforces the [[puf-sensor-ip-landscape]] finding that the imaging path is not fenced by the Cera patent, and it also means the commons cannot claim ground this paper already occupies. **For L1 and counsel, not for us to interpret.**

## Open questions

1. **Does the result hold at a modern process node and pixel pitch?** The whole feasibility argument rests on this and the paper cannot answer it.
2. **Can a bounded response window be added to an in-sensor PUF at all?** Nothing in this design times anything. This is the actual research question of the hardware program, now stated against a real baseline instead of against an empty field.
3. **Who fabricates?** The modification is trivial in area and impossible without a sensor vendor. That is a partnership question rather than an engineering one, and it belongs in the Headwaters conversation.
4. **What replaces the enrolled CRP database?** Our architecture forbids the registrar Cao's protocol assumes. Whether a public anchor can carry enrollment data without becoming a central point of trust is unresolved, and it is the interesting problem.
5. **Is the weak-PUF modeling resilience still true in 2026?** See the attack literature below.

## Child links to follow

- [[cis-puf-sorting-attacks]]: "Sorting Attacks Resilient Authentication Protocol for CMOS Image Sensor Based PUF" (2024). Implies sorting attacks against CIS PUFs exist. Highest priority child, because it bears directly on whether the resilience claim survives.
- [[cis-puf-2mpixel-postprocessing]]: "Area-Efficient Post-Processing Circuits for Physically Unclonable Function with 2-Mpixel CMOS Image Sensor," open access via PMC8470652. The scale test. Source-follower threshold mismatch, 128-bit responses, inter-die Hamming distance 50.0 percent, authentication error rate under 0.001 ppm. Partially captured through this read.
- [[image-sensor-puf-perceptual-hash]]: "Using image sensor PUF as root of trust for birthmarking of perceptual image hash." Directly the content-binding question, and probably the sharpest remaining test of what is novel.
- [[campuf-fixed-pattern-noise]]: CamPUF, fixed pattern noise as PUF, IEEE 8465908. Breadth.
- [[puf-attack-literature]]: already queued in the master map. This node raises its priority.
- [[ruhrmair-virtual-proofs-of-reality]]: **Virtual Proofs of destruction, distance and temperature.** ⭐⭐ **The highest-priority child link in this node as of 10 September 2026.** A named programme for proving a physical fact without trusting the reporting device, which is the sensor-roots problem stated in somebody else's words.
- [[rosenfeld-sensor-pufs-2010]]: the light-sensor PUF that **does** fold the measurement into the response, and is rejected here for exactly that reason. **The rejected branch is our branch.**
- [[pappu-physical-one-way-functions]]: Pappu's optical PUF, the ancestor of the whole family.
