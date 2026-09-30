---
node: oyama-cis-puf-optee-tampering-2024
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, hardware-tee, capture-provenance]
status: analyzed
title: "Implementation of an Image Tampering Detection System with a CMOS Image Sensor PUF and OP-TEE (Oyama, Hagizaki, Okura and Fujino, Sensors 2024): sensor-PUF plus TEE tamper detection, built and demonstrated, and it authenticates the cable rather than the scene"
author: "Tatsuya Oyama, Manami Hagizaki, Shunsuke Okura and Takeshi Fujino (Ritsumeikan University)"
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11598512/
source_type: paper
date_published: 2024-11-05
date_captured: 2026-09-12
epistemic_status: "**primary, peer-reviewed, open access, read in full from the PubMed Central full text via a rendering browser.** **Read directly and in full: the abstract, the complete introduction with its three-threat model, the proposed countermeasure system, the CIS-PUF readout modes, the reverse fuzzy extractor key sharing, the HMAC and SHA3-512 implementation including the memory argument, the experimental configuration with its four stated deviations from the design, the verification results, the reliability evaluation, and the summary with its four items of future work.** ⚠ **The figures are images and were NOT read; every quantity below comes from the body text.** ⚠ **MDPI returned 403 to a fetcher and the PMC CDN PDF path 404s; the rendering browser is the sanctioned route for exactly this and was used.** 🚨 **ATTRIBUTION CORRECTION: PTM-5 recorded this as *Yoshimura / Yamada and Okura et al.* The authors are Oyama, Hagizaki, Okura and Fujino.** **Okura is right and the rest was wrong. Same class of defect as the PC-29 misattribution caught on 11 September, and PTM-6's attribution should now be treated as unverified too.**"
relevance: "it is the closest thing in the corpus to our own architecture implemented at the sensor: a CMOS image sensor PUF generating a key, a hash computed over the image as it is read out, and verification inside a TEE. What it authenticates, who can verify it, and which adversary it was built against are all different from ours, and each difference is instructive."
parents: [cmos-image-sensor-puf, gao-puf-sensor-unreliability-2017, sensopuf-2026]
children: [cis-puf-2mpixel-postprocessing, image-sensor-puf-perceptual-hash, reverse-fuzzy-extractor, puf-sensor-malicious-attacks-natw-2019]
cite_authors: Oyama, T., Hagizaki, M., Okura, S., & Fujino, T.
cite_year: 2024
cite_title: "Implementation of an image tampering detection system with a CMOS image sensor PUF and OP-TEE"
cite_container: Sensors
cite_publisher: MDPI
cite_volume: 24
cite_pages: "7121"
cite_doi: 10.3390/s24227121
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Image tampering detection with a CMOS image sensor PUF and OP-TEE

## Summary

**Somebody built the sensor-level version of our architecture and demonstrated it working.** A CMOS image sensor PUF generates a key from pixel variation, a message authentication code is computed over the captured frame as it streams out of the sensor, and the MAC is verified inside the secure world of OP-TEE on the host. Tampering is detected.

🚨 **And it answers a different question from ours, in three specific ways that matter more than the resemblance.** **It authenticates the link between a sensor and its own host, against an attacker on the cable, for the benefit of the device's owner.** **We authenticate a record to a stranger, against the device's owner.**

## Key claims (with quotes)

### 1. 🚨 The threat model is the bus, not the scene, and the device owner is not the adversary

**Their three threats are an attacker who physically taps the MIPI interface between sensor and host, malware on the host that manipulates images or skips verification, and malware that steals keys or AI parameters.** The motivating attack is a backdoor against an image classifier:

> *"an attack in which an adversary manipulates the image data that an image sensor sends to the host device. By physically accessing the image sensor interface, the adversary can tamper with the image data and affect the AI classification results."*

⭐ **The whole system exists to protect the owner of the host from someone interfering between their own sensor and their own processor.** ⚠ **In insurance the claimant owns both ends.** **Nothing here is aimed at a holder who wants the record to say something false, and the paper never claims otherwise.**

### 2. 🚨 It is a MAC, so no third party can ever verify it. This is the decisive difference

**Stated plainly by the authors:**

> *"The calculation of the MAC value requires the key that is shared between the sender and receiver, and a third party without the key cannot generate or verify the MAC value."*

🚨 **A MAC is symmetric. A carrier receiving a claim photograph is a third party.** **This design cannot produce evidence for anyone outside the device, by construction, and that is not a gap in their work: it is the correct choice for their threat model and the wrong one for ours.**

⭐⭐ **Recorded as the cleanest statement in the corpus of why our anchor is shaped the way it is.** **Symmetric authentication answers "was this altered in transit between two parties who already share a secret." Public verifiability answers "can a stranger check this." Only the second is an insurance claim.**

### 3. ⭐⭐⭐ Hashing the frame as it streams out is practical, and the number is small

**They could not store a frame on the sensor, so they hash it incrementally:**

> *"We proposed a method of calculating the MAC value without storing the full image data on the CIS by sequentially inputting pixel data equivalent to the number of bits into the input block of the HASH function. The proposed method reduces the additional memory on the CIS from 3Mbits to 576bits, which is equivalent to one input block of the HASH function."*

**SHA3-512 was chosen specifically because it keeps up with pixel readout where SHA-2 does not:** *"SHA2-512 requires twice as many clocks per input bit as SHA3-512."* **With 10 bits per pixel per clock, 57 pixels fill a 576-bit block and the Keccak round has 26 idle clocks before the next block arrives.**

⭐ **This is a real, transferable engineering result and it is the most directly useful thing in the paper.** **Computing a content hash at the sensor, in real time, in 576 bits of state, is demonstrated rather than assumed.** **Our architecture hashes the exact stored bytes; this is evidence that doing it one layer lower is not fanciful.** ⚠ **It does not follow that it should be done there, and 1G is proposing nothing, per the standing method ruling.**

### 4. ⚠ The registrar is here too, and it is the sixth instance in this cluster

> *"the initial response R of the CIS-PUF to a specific challenge C is stored in the secure storage in the TEE of the host device."*

**Every power-on regenerates a noisy response, and a reverse fuzzy extractor plus fresh helper data reconciles it against the stored enrollment.**

⭐ **One difference is worth naming precisely, because it is the most favorable variant this cluster has seen:** **the enrolled response lives on the host device beside the sensor, not in a remote verifier's database.** **The registrar is local.** ⚠ **That works because the host is the verifier. The moment the verifier is a carrier, the enrollment has to live somewhere the carrier can reach, and the problem returns in full.**

### 5. The reliability numbers, with the authors' own caveat

**CIS-PUF response error rate 0.0162, corrected with a Reed-Muller (32,6) code that fixes up to 7 bits in 32. 22 blocks give a 704-bit response and a 512-bit key.** **Across 132,000 regenerations the largest observed error in any block was 4 bits.**

**And their own limit, which is the sentence to quote if this is ever cited:**

> *"Since these experimental results were obtained in a single evaluation environment, it is necessary to conduct evaluations in various environments for a sufficient discussion of reliability, which will be an issue to be addressed in the future."*

⚠ **One environment.** **The same caution the whole cluster carries.**

### 6. What was NOT built, stated by the authors themselves

**Four deviations from their own design are listed in Section 3, and they matter to any claim about this being deployed:**

*   **The MAC and helper-data computation ran on an FPGA beside the sensor, not on the sensor die.** The CIS-PUF chip *"will be implemented on a CIS-PUF chip in the future."*
*   **Sensor and host were connected by USB in the normal world, not by a MIPI through the secure world**, so the very interface the threat model is about was not the one used.
*   **No AI processing was performed.**
*   **Remote attestation is explicitly out of scope**, and it is the piece that would let a third party verify the host was running what it claims.

⚠ **So the demonstration validates the MAC path against Threat 1 only, by the authors' own account.** **It is a working prototype of a subsystem, not a shipped sensor.**

### 7. It builds directly on nodes this corpus already holds

**Reference [17] is Cao et al. 2015, which is [[cmos-image-sensor-puf]].** **Reference [18] is Zheng, Cao and Chang's PUF-based data-device hash, and they distinguish themselves from it on a point worth keeping:**

> *"that system was validated against a dataset that had already been captured by another image sensor. Our novelty is that the MAC was calculated in real time using the same CIS-PUF as that of the image captured by the image sensor."*

⭐ **The perceptual-hash work was validated on somebody else's photographs. This one was not.** **That is a real methodological improvement and it is the kind of distinction the full-text rule exists to surface.**

## Relevance to indelible

⭐⭐ **The most important thing this paper does for us is remove an unknown.** **PTM-5 was filed with the note that if someone has already implemented sensor-PUF-plus-TEE tamper detection, it is directly relevant to RF-3, to escalation 20 and to L1. Somebody has, and the answer to all three is narrower than the framing suggested.**

**On RF-3 and the capture path:** **the streaming-hash result is genuinely useful and the MAC architecture is not.** **Hashing a frame at readout in 576 bits of state is demonstrated. Authenticating it with a symmetric key shared with one host is the opposite of what we need.**

**On escalation 20:** ⚠ **this design does not escape the confused deputy and does not try.** **The key lives in the sensor and the host, both of which the owner possesses.** **A holder who controls both ends can obtain a valid MAC over any frame the sensor will produce, including one of a screen.** **It is the same boundary [[sensopuf-2026]] hits from the protocol side and [[katz-tamper-proof-hardware-uc-2007]] from the formal side.**

**On L1 and prior art:** ⚠ **1G has no standing on patentability and has not attempted it.** ⭐ **What is reportable is that a Japanese university group has been publishing CMOS image sensor PUF work since 2017, has a fabricated test chip, and has now published a working image-authenticity system on top of it, with a stated intention to integrate the whole thing onto a CIS-PUF chip.** **That is an active research programme in the exact space, and its 2015 ancestor is already flagged in this corpus as constraining our novelty claim.**

⛔ **What may not be said:** that sensor-level image authentication is unbuilt, unexplored, or ours. **It is built, by a named group, and published in 2024.** ⭐ **What survives is the same distinction that survived the Adobe finding: what is anchored, and who can check it.** **They MAC an image to one host. We anchor a content hash to a public record any stranger can read.**

## Open questions

1. ⭐⭐ **What would this system look like with a signature instead of a MAC?** **The authors chose symmetric because their verifier is the host.** **Whether a CIS-PUF key can drive an asymmetric signature at readout speed is the question that decides whether this line can ever produce third-party-verifiable evidence, and the paper does not ask it.**
2. ⭐ **Does the streaming-hash technique survive a real MIPI and a real image pipeline?** **They hashed raw sensor output over USB.** **Our own hash is over exact stored bytes after encoding, and everything between sensor and file changes those bytes.** **An engineering question for 1A and 1B and the reason the two hashes are not the same object.**
3. **What is in PTM-6, and is its attribution also wrong?** **PTM-5's author list was wrong in this file's own record; PTM-6 was captured in the same pass from the same search.** **Treat it as unverified until opened.**
4. **What do the figures show?** ⚠ **Figures 17 to 20 carry the response, helper-data and error-distribution results and were not read.** **UNBLOCKER: the MDPI PDF, which 403s a fetcher, or the figure images.**

## Child links to follow

- **cis-puf-2mpixel-postprocessing.** Reference [10], Okura et al.'s 2-Mpixel CIS with device authentication, already forward-referenced by [[cmos-image-sensor-puf]] and still unwritten.
- **image-sensor-puf-perceptual-hash.** Reference [18], Zheng, Cao and Chang, IEEE TIFS 2019, **which this paper explicitly improves on.** Already forward-referenced and still unwritten. ⭐ **Its value rose: we now have a named methodological criticism of it from the group that works next to it.**
- **reverse-fuzzy-extractor.** Van Herrewege et al., FC 2012, reference [11]. **The primitive doing the key-sharing work in both this paper and [[gao-puf-sensor-unreliability-2017]], named twice now and still uncaptured.**
- **puf-sensor-malicious-attacks-natw-2019.** Still the cluster's missing attack paper, named here for the third time.
