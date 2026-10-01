---
node: puf-sensor-commodity-devices
cluster: sensor-roots
themes: [sensor-root-of-trust, capture-provenance, hardware-tee, anchor-vs-reach]
status: analyzed
title: "Intrinsic Physical Unclonable Function (PUF) Sensors in Commodity Devices"
author: Shuai Chen, Bing Li (Southeast University); Yuan Cao (Hohai University)
url: https://www.mdpi.com/1424-8220/19/11/2428 (Sensors 2019, 19, 2428; open access; PMC6603541)
source_type: paper
date_published: 2019-05-28
date_captured: 2026-07-11
epistemic_status: peer-reviewed, open access. FULL TEXT read (PDF supplied by C.I.C.; text extracted locally). Survey + preliminary experimental results on Raspberry Pi.
relevance: supplies the TAXONOMY that resolves the identity-vs-integrity question, and documents the CMOS image-sensor PUF line (Cao et al.) that is the decisive branch for indelible's B3
parents: [puf-sensor-securing-physical-measurements]
children: [cao-cmos-image-sensor-puf, tang-sensorpufs-pressure]
cite_authors: Chen, S., Li, B., & Cao, Y.
cite_year: 2019
cite_date: 2019, May 28
cite_title: Intrinsic physical unclonable function (PUF) sensors in commodity devices
cite_container: Sensors
cite_publisher: MDPI
cite_volume: 19(11)
cite_pages: 2428
cite_doi: 10.3390/s19112428
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Intrinsic PUF Sensors in Commodity Devices

## Summary

Surveys and **categorizes** PUF sensors, then addresses the deployment obstacle that most PUF sensors "need a dedicated circuit" hard to implement in commercial off-the-shelf devices. Contributes an **intrinsic DRAM PUF-based sensor requiring no hardware modification**, demonstrated on Raspberry Pi, and configures it in a DRAM PUF key-generation scheme.

## Key claims (with quotes)

**The taxonomy (the load-bearing contribution for us), two distinct categories:**

1. **PUF-protected sensor** (their Figure 1): the PUF and the sensor are *separate*; the PUF supplies a key/signature that authenticates the sensor's data. "the micro-controller just accepts the sensed data that passed the verification process." The PUF provides **identity and key material**, not the measurement.
2. **PUF-based sensor** (their Figure 2): the PUF *itself* senses, evaluating environmental parameters "based on the environment-dependent-behavior of the PUF." Here the **measurement modulates the cryptographic response** (the [[puf-sensor-securing-physical-measurements]] construction).

**The CMOS image-sensor line (Cao et al., their ref [35]):**
- "Cao et al. extracted some PUF features from the CMOS image sensor to improve the image sensor **as a trusted entity**."
- Mechanism: "**Each pixel can generate a 1-bit PUF response based on the fixed pattern noise resulting from manufacturing variations.**"
- Result: "each image sensor can generate a unique and reliable signature for the pictures **using the hash function**."
- Deployability: "This design can be implemented on the **existing CMOS image sensors without a dedicated circuit**."
- Application: a "PUF-based perceptual image hash scheme to carry out the **image content birth certification**."

Also catalogued: Tang/Karri/Rajendran "SensorPUFs" for pressure measurement; the general point that PUF unreliability under temperature and supply-voltage variation is the exploitable sensing channel.

## Relevance to indelible

**This paper resolves the identity-versus-integrity question I flagged as decisive, and the answer is nuanced.**

The taxonomy maps exactly onto indelible's anchor/reach distinction:
- A **PUF-protected sensor** proves *which device* produced a signature (identity), then binds it to content by hashing. Strong, but the binding is cryptographic-after-the-fact, so the injection gap depends on *where* the hash is computed and whether the OS can reach in between.
- A **PUF-based sensor** makes the measurement itself part of the cryptographic response, which is the categorical property that closes the injection gap by construction.

**Cao's CMOS image-sensor PUF falls in the first category.** Fixed pattern noise is a *static manufacturing fingerprint*, not a scene-dependent response. So it establishes "this sensor exists and this picture is bound to it by hash," which is a genuine strengthening of B3, but it does **not** by itself prove the photons struck that sensor: an adversary who knows the FPN pattern could in principle synthesize it into a fabricated image. In indelible's vocabulary, **FPN-identity is closer to a robust/reach signal than a crisp anchor**, unless the extraction and binding happen inside sensor hardware the OS cannot reach.

**The genuinely exciting findings, held honestly:**
1. **"Without a dedicated circuit" on existing CMOS image sensors.** This is the accessibility answer in its strongest available form: image-sensor PUF extraction may be possible on hardware already in people's hands, which speaks directly to B1 (integrity vs inclusion) and to §6's vendor-independence goal, since FPN is manufacturing physics, not a vendor attestation authority.
2. **"Image content birth certification"** is, almost word for word, indelible's own framing arrived at independently by a hardware-security group in 2016. That is a mission-kin signal and a citation worth keeping.
3. The DRAM-PUF-on-Raspberry-Pi result confirms commodity intrinsic PUF sensing is real, though it senses temperature and voltage, not images, so it is directional rather than directly applicable.

## Open questions

- **The crux, now sharpened:** can an image-sensor PUF be made *scene-dependent* (category 2) rather than static-fingerprint (category 1)? That is the difference between raising the injection bar and closing the gap. → this is the RF-6 hard part.
- Where is the FPN extracted and hashed, and can that path be placed beyond OS reach on a phone, or does it require in-sensor silicon?
- FPN is also the basis of classical **camera forensics** (sensor-pattern-noise identification), a mature literature with known attacks including fingerprint copy-attacks. Does that literature already bound what FPN-based authentication can promise?

## Child links to follow

- Cao et al., CMOS image-sensor PUF + perceptual image hash / birth certification (2016 AsianHOST) → [[cao-cmos-image-sensor-puf]] **(the decisive primary source)**
- Tang, Karri, Rajendran, "Securing pressure measurements using SensorPUFs" (ISCAS 2016) → [[tang-sensorpufs-pressure]]
- Sensor-pattern-noise camera forensics + copy-attack literature (queued; bounds the FPN claim)
