---
node: quantum-cryptography-iot-survey-2025
cluster: sensor-roots
themes: [sensor-root-of-trust, verification-rnd, threat-models, decentralized-substrate, applied-stack]
status: analyzed
title: "Quantum Cryptography for Securing the Internet of Things: a survey, read for QRNG on-device entropy and the post-quantum migration"
author: "Suman Pant (School of Engineering and Technology, Shri Guru Ram Rai University) and G. D. Makkar (School of Science and Technology, Swami Rama Himalayan University), Dehradun, India"
url: https://ieeexplore.ieee.org/
source_type: paper
date_published: 2025-01-01
date_captured: 2026-09-10
epistemic_status: "**peer-reviewed conference survey, 2025 5th International Conference on Internet of Things: Smart Innovation and Usages (IoT-SIU), IEEE**, read from the version of record supplied by the C.I.C. and extracted locally with `pdftotext -layout`. ⚠ **It is a SURVEY, so every technical claim in it is a claim about somebody else's work and is second-hand by construction.** **Read directly: the abstract, the introduction and its two-strategy framing, the comparison table, the QKD deployment discussion, the QRNG section and the quantum authentication section.** **Nothing in it is treated as a primary result**, and the specific findings below are recorded as what the survey reports rather than as established fact. **The DOI was not captured cleanly from the extraction and is therefore not recorded rather than guessed.**"
relevance: "read for the post-quantum and quantum-RNG half of the sensor-roots brief. Its value to us is narrow and specific: chip-scale quantum random number generation is a real on-device component, and the survey states an assumption about physical access that is false in our threat model."
parents: []
children: [qrng-chip-scale-primary, nist-pqc-standards-fips]
cite_authors: Pant, S., & Makkar, G. D.
cite_year: 2025
cite_title: "Quantum cryptography for securing the Internet of Things: A comprehensive literature survey"
cite_container: 2025 5th International Conference on Internet of Things, Smart Innovation and Usages (IoT-SIU)
cite_publisher: Institute of Electrical and Electronics Engineers
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Quantum cryptography for securing the IoT

## Summary

A survey of quantum and post-quantum approaches to securing resource-constrained devices. **Two strategies are distinguished cleanly and the distinction is the useful part**: quantum cryptography, which uses physics and needs quantum hardware, and post-quantum cryptography, which is classical mathematics deployable by software update.

**Read for the sensor-roots brief's quantum and post-quantum thread. Two things in it matter to us and the rest is background.**

## Key claims (with quotes)

### The two strategies, and why PQC is the deployable one

> "quantum cryptography ... uses the laws of quantum physics to encrypt the communications in such a way that it cannot be decrypted even with an unlimited computing power."

> "The second is post-quantum cryptography (PQC), which is new classical algorithms thought to be resistant to quantum computer attacks. **PQC does not need quantum hardware**, in contrast to quantum cryptography. It may be applied to traditional devices though it frequently has an increased cost in computation."

> "**Standardized PQC can be deployed via software updates on legacy IoT nodes**, enabling scalable and quantum-safe security within current constraints."

The survey names **CRYSTALS-Kyber** (key encapsulation) and **CRYSTALS-Dilithium** (signatures) as the lattice-based finalists from the NIST competition, and dates the first NIST PQC announcement to **2022**.

The threat is stated conventionally: Shor's algorithm against RSA and elliptic curve, and **Grover's algorithm halving symmetric strength, so "AES-128 becomes 64-bit strong."**

### ⭐ Quantum random number generation is a standalone chip, not a network

> "Unlike general QKD, **QRNG does not require two-party communication. It can be a standalone chip that feeds randomness into IoT cryptographic operations.** Modern QRNG chips have been developed that are compact and could be integrated into IoT hardware, for example, **Toshiba and ID Quantique offer USB-stick QRNGs.**"

The physical basis given is **"measuring the noise of a quantum vacuum or radioactive decay to produce truly random bits."**

### 🚨 The assumption that is false for us, stated plainly

Reporting Bhatt et al., on QRNG-derived per-device keys:

> "the **only way to obtain such a key would be to physically access the device, which is often impractical.**"

### Quantum plus ledger, as a reported architecture

The survey describes a hybrid in which satellite-distributed QKD keys feed lightweight symmetric ciphers such as **ASCON**, while **"the encrypted data is simultaneously recorded on a blockchain"** for **"end-to-end authenticity and integrity"**. It notes such implementations are **"still in early stages."**

## Relevance to indelible

**1. 🚨 The physical-access assumption is the fourth independent instance of the same blind spot.** Vronicle scopes out the adversary with physical possession. SynthID scopes robustness to adversaries with limited information and constrained compute. The C2PA Certificate Policy checks the device only at enrollment. **And here, an entire security argument rests on physical access being "often impractical."**

> **In insurance the claimant owns the device. Every one of these four literatures assumes our adversary away. That is now a documented pattern rather than an impression, and it is the strongest single justification for the sensor-roots dive.**

**2. QRNG is a real, purchasable component and it matters to RF-4 specifically.** RF-4's beacon challenge requires an unpredictable illumination pattern that an attacker could not have known in advance. **The quality of that unpredictability is the whole mechanism.** A chip-scale quantum entropy source is a concrete answer to where it comes from, and the survey establishes that such chips exist commercially. ⚠ **It does not establish that any of them are in a phone**, and no artifact may imply we have one.

**3. Post-quantum migration is a roadmap item for the signing path, and this survey is not the source for it.** The useful fact is structural: **PQC is deployable by software update, quantum cryptography is not.** **The authoritative source is the NIST standards themselves** (the FIPS series for ML-KEM and ML-DSA), and this survey names the algorithms under their competition names rather than their standard names. **Cite NIST, not this.**

**4. ⚠ A caution about the whole genre.** This is a survey published at a regional IoT conference, and its technical claims are second-hand. **It is a map of where to look, not a source to quote.** Its value here was finding the QRNG thread and the physical-access assumption. **Anything load-bearing must be traced to the primary**, which is exactly the discipline the corpus exists to enforce.

## Open questions

1. **Is there a chip-scale QRNG in any shipping smartphone, or is this all discrete modules and USB sticks?** ⭐ **The load-bearing question for RF-4, and the survey does not answer it.**
2. **What entropy source do current mobile SoCs actually use**, and is it good enough for a beacon challenge without quantum hardware? **A conventional hardware RNG may well be sufficient, and assuming otherwise would be the kind of unnecessary exoticism that makes a design unbuildable.**
3. **Which NIST PQC standards are final, under which FIPS numbers, and what are the signature sizes on a mobile budget?** Signature size matters for anything anchored per capture.
4. Does the "QKD plus blockchain" hybrid it describes exist anywhere in deployment, or only in proposals? **Relevant as a fifth instance of ledger-anchored integrity if real.**

## Child links to follow

- **A primary source on chip-scale QRNG**, ideally a device datasheet or a fabrication paper rather than a survey. **Answers open question 1.**
- **The NIST post-quantum standards themselves**, by FIPS number, which is the citable source for anything we say about PQC.
- **Bhatt et al.**, cited here for the per-device QRNG key proposal and the physical-access assumption.
