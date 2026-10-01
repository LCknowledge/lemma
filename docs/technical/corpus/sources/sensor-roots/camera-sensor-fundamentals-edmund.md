---
node: camera-sensor-fundamentals-edmund
cluster: sensor-roots
themes: [sensor-root-of-trust, capture-provenance, applied-stack]
status: analyzed
title: "Imaging Electronics 101: Understanding Camera Sensors for Machine Vision Applications (Edmund Optics)"
author: Edmund Optics
url: https://www.edmundoptics.com/knowledge-center/application-notes/imaging/understanding-camera-sensors-for-machine-vision-applications/
source_type: article
date_published: unknown
date_captured: 2026-09-11
epistemic_status: "**vendor technical reference, read in a rendering browser** because the host returns HTTP 403 to fetchers. **Read directly: the Sensor Construction section in full, both CCD and CMOS, the alternative-materials section, and the Sensor Features section covering pixels, quantum efficiency, pixel size and sensor size.** ⚠ **NOT read: the Spectral Properties section**, which the page's own navigation lists as its third part; the page repeats its navigation chrome heavily and the budget went to the first two sections. **This is an optics vendor's educational note, not a peer-reviewed source, and no figure from it should be load-bearing in an artifact.** It is captured as grounding vocabulary for a cluster that had none. **The page carries no publication date, recorded as unknown rather than guessed.**"
relevance: "the sensor-roots cluster had read cryptographers writing about sensors and no sensor engineering at all. This is the baseline vocabulary. It also states, from the imaging side and as a defect, the exact property the PUF literature harvests as key material."
parents: [cmos-image-sensor-puf]
children: [prnu-sensor-noise-forensics, global-vs-rolling-shutter-provenance]
cite_authors: Edmund Optics
cite_title: "Imaging electronics 101: Understanding camera sensors for machine vision applications"
cite_publisher: Edmund Optics
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# Camera sensor fundamentals

## Summary

An optics vendor's introduction to image sensors: CCD versus CMOS construction, pixel structure, quantum efficiency, and sensor formats. **Captured because this cluster has been reading cryptography about sensors without holding a single source on how sensors actually work.**

**One passage in it is worth the whole node**, and it is an inversion we should have anticipated.

## Key claims (with quotes)

### ⭐⭐ The imaging industry calls our key material a defect

On CMOS:

> "In a CMOS sensor, the charge from the photosensitive pixel is converted to a voltage at the pixel site... Each site is essentially **a photodiode and three transistors**, performing the functions of resetting or activating the pixel, amplification and charge conversion, and selection or multiplexing. This leads to the high speed of CMOS sensors, but also low sensitivity as well as **high fixed-pattern noise due to fabrication inconsistencies in the multiple charge to voltage conversion circuits**."

On CCD:

> "**Since each charge packet sees the same voltage conversion, the CCD is very uniform across its photosensitive sites.**"

**Read those two together.** CMOS has high fixed-pattern noise because each pixel has its own conversion circuit and those circuits differ. CCD has low fixed-pattern noise because every charge packet passes through **one** conversion. **Fixed-pattern noise, specifically its dark-signal non-uniformity component, is precisely the entropy [[cmos-image-sensor-puf]] harvests to build a PUF out of an imager.**

> **The property that makes CMOS a worse imager is the property that makes it a viable unclonable function. An optics vendor writes it in a defects column; a hardware-security group writes it in a contributions column. Same physics, opposite sign.**

### Shutter architecture is a design choice with a transistor cost

> "The multiplexing configuration of a CMOS sensor is often coupled with an **electronic rolling shutter**; although, **with additional transistors at the pixel site, a global shutter can be accomplished** wherein all pixels are exposed simultaneously and then readout sequentially."

### Baseline numbers for the cluster

* **Quantum efficiency**, the probability an incident photon yields a photo-electron: *"Typical values of quantum efficiency for solid-state imagers are in the range of **30 - 60%**"*, and it varies with wavelength.
* **Pixel size**: *"Common pixel sizes are between **3 - 10μm**."*
* **Blooming**: charge spilling to neighbouring sites at full well, *"placing an upper limit on the useful dynamic range."* CMOS handles high light without blooming; CCD does not.
* **Microlenses** raise CCD fill factor but *"increase the angular sensitivity for incoming light rays, requiring that they hit the sensor near normal incidence."*
* **Beyond silicon**: **InGaAs** photodiodes for short-wave infrared, roughly 0.9 to 1.7 μm, generally in a CMOS architecture; **microbolometer arrays** for thermal, 7 to 14 μm, where each pixel is a resistance that changes with temperature.
* And a supply-chain note: *"Although there are many camera manufacturers, **the majority of sensors are produced by only a handful of companies**."*

## Relevance to indelible

**1. It supplies the vocabulary this cluster was missing, and vocabulary is not a small thing.** Every node here so far has been cryptographers describing sensors. **Dark signal non-uniformity, fill factor, full well, blooming, quantum efficiency, rolling versus global shutter are the terms any conversation with a sensor vendor will be conducted in**, and [[cmos-image-sensor-puf]]'s open question 3 is precisely that we need a sensor vendor.

**2. ⭐ The CCD-versus-CMOS uniformity contrast is a real design consequence and it arrived unlooked-for.** If fixed-pattern noise is the entropy source, **then sensor architectures are not interchangeable for our purposes, and the direction of improvement in imaging runs against us.** Manufacturers work to suppress fixed-pattern noise. **Cao's design has to switch off the correlated double sampling that suppresses it, which is exactly why it needs a bypass transistor per column.** **An imager that got better at being an imager would be a worse PUF.** *(Noted as an observation arising from the reading, not pursued; the walk is not finished and first-principles work is a joint decision.)*

**3. The microbolometer and InGaAs mention widens the build envelope the C.I.C. asked to have mapped.** Thermal and SWIR sensors have different physics, different manufacturers and different variation structures. **Whether any of them is a better or worse root of trust is completely unexamined**, and the envelope question was explicitly to map rather than choose.

**4. ⚠ And a caution on the node's own weight.** This is vendor educational material with no date and no peer review. **Its figures are typical values, not measurements, and nothing here belongs in an external artifact.** It earns its place as orientation.

## Open questions

1. **What is the actual magnitude and stability of fixed-pattern noise in a current phone sensor**, at a modern process node and pixel pitch? [[cmos-image-sensor-puf]] worked at **180 nm**, and its own first open question is whether the result survives modern geometry. **This note gives typical pixel sizes of 3 to 10 μm without saying what happens to variation as pitch shrinks.**
2. **Does on-sensor processing destroy the signal before anyone outside can see it?** Modern phone sensors correct fixed-pattern noise in hardware. **If correction happens before any accessible readout, a software-only approach on commodity hardware may be dead on arrival, which would be a decisive finding for the build-envelope question.**
3. **Rolling versus global shutter: does the timing structure of the readout carry usable information?** RF-4 already names rolling-shutter banding against display refresh as a candidate liveness signal. **This note confirms the architectural basis for it.**
4. **What did the Spectral Properties section say**, and does spectral response vary sensor to sensor in a way that adds entropy? **Unread and cheap to close.**

## Child links to follow

- **PRNU and sensor-noise forensics**, already queued at PC-1 to PC-4, which is the same physical signal used for a different purpose by a different field.
- **A current sensor datasheet**, ideally for a shipping phone sensor, to replace typical values with real ones.
- **The Spectral Properties section** of this same note, unread.
