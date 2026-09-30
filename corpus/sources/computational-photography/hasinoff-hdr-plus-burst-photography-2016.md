---
node: hasinoff-hdr-plus-burst-photography-2016
cluster: computational-photography
themes: [computational-photography, anchor-vs-reach, sensor-roots, capture-freshness, indelible-imagery]
status: analyzed
title: "Hasinoff et al., Burst photography for HDR and low-light imaging on mobile cameras (SIGGRAPH Asia 2016): the photograph is a merge of up to eight exposures onto an algorithmically chosen reference frame, and under zero shutter lag that frame can predate the shutter press"
author: "Samuel W. Hasinoff, Dillon Sharlet, Ryan Geiss, Andrew Adams, Jonathan T. Barron, Florian Kainz, Jiawen Chen, Marc Levoy (Google)"
url: https://static.googleusercontent.com/media/hdrplusdata.org/en//hdrplus.pdf
source_type: academic
date_published: 2016-11
date_captured: 2026-09-15
epistemic_status: "**Read in full from the authors' own hosted PDF and extracted locally with `pdftotext -enc UTF-8`, 723 lines.** ⚠ **RETRIEVAL NOTE: the file is 21 MB and exceeds the fetching tool's 10 MB limit, so it was downloaded directly with `curl` and extracted. No user agent was spoofed and no bot challenge was completed.** **Every quotation below was verified present in the extracted text.** ⚠ **Figures and the supplemental PDF were not read.** ⚠ **VERSION AND AGE: this is the 2016 paper describing the HDR+ pipeline as it then shipped. Ten years of pipeline development sit on top of it and are NOT covered here. It is the foundational description, not the current state of any shipping phone.**"
relevance: "Proposal A's threads 1, 2 and 4, and the definitional question underneath all of them. This is the single best entry point the proposal named, and it answers the capture-instant question precisely enough to constrain RF-6 and precisely enough to be quoted."
parents: []
children: []
cite_authors: "Hasinoff, S. W., Sharlet, D., Geiss, R., Adams, A., Barron, J. T., Kainz, F., Chen, J., & Levoy, M."
cite_year: 2016
cite_title: "Burst photography for high dynamic range and low-light imaging on mobile cameras"
cite_container: "ACM Transactions on Graphics"
cite_volume: "35(6)"
cite_type: journal
cite_status: ratified
cite_provenance: external
---

# Burst photography for HDR and low-light imaging

## Summary

**The pipeline, in the authors' own abstract:** *"a computational photography pipeline that captures, aligns, and merges a burst of frames to reduce noise and increase dynamic range."* **Constant exposure rather than bracketed, starting from *"Bayer raw frames rather than the demosaicked RGB (or YUV) frames produced by hardware Image Signal Processors"*, explicitly to *"circumvent the ISP's unwanted tone mapping and spatial denoising."***

**Bursts of up to eight frames. Up to 104 megapixels processed per output photograph.**

---

## 1. 🚨 Which instant is the capture instant, answered three ways and none of them is "when you pressed the button"

⭐ **BUCKET: this bears on `indelible.Imagery` directly, through RF-6 and provable capture freshness, and on Lemma open research, since RF-6 is a shared research frontier rather than a product feature.**

**(a) There IS a privileged frame, and the paper says what it does.** *"we choose the reference frame to be the sharpest frame in a subset of the burst, according to a simple metric based on gradients in the green channel of the raw input."* **And: *"Since this frame sets the composition for the photograph."***

⭐⭐ **The frame that becomes the photograph is selected by an algorithm, for sharpness, after the fact. Not by time, and not by the user.**

**(b) That selection introduces a variable, content-dependent delay.** The authors list among their own drawbacks *"our use of lucky imaging, which adds a variable delay, depending on which frame was chosen as the reference."*

🚨 **The gap between shutter press and the reference exposure is not a constant. It depends on what was in front of the lens.**

**(c) 🚨🚨 And under zero shutter lag, the exposure precedes the shutter press. Verbatim:**

> To avoid shutter lag, many mobile phones employ zero shutter lag (ZSL), in which the camera continuously captures full-resolution frames, stores them in a circular buffer, and responds to shutter press by selecting one image from this buffer to finish and store.

⭐⭐⭐ **In 2016, "many mobile phones" already did this. Under ZSL the stored photograph is chosen from frames captured BEFORE the user acted.**

⛔ **The consequence for RF-6 is direct and it is a constraint rather than a refutation. A freshness proof that binds a challenge to "the moment of capture" has to say which moment it means, and on a ZSL pipeline the candidate moments include ones that precede the challenge being issued.** ⚠ **HDR+ as described does NOT implement ZSL and says so; the authors name it as the approach they did not take. What is established is that the technique is widespread, not that any specific shipping pipeline uses it today.**

---

## 2. 🚨 The pipeline exists to destroy the signal PRNU depends on

⭐ **BUCKET: `indelible.Imagery`, on the reach tier and the PRNU fallback, and Lemma open research on sensor roots.**

**Verbatim:** *"The key premise of burst photography is that we can realize noise reduction by combining multiple observations of the scene over time."* **And:** *"Fusing a burst of images increases the signal-to-noise ratio, making aggressive spatial denoising unnecessary."*

⭐⭐⭐ **PRNU is a noise signature. Burst photography is a noise-suppression architecture. The entire purpose of the pipeline is to attenuate the thing PRNU measures**, and it does so by averaging observations across time and then applying a Wiener filter on top.

⚠ **This corpus already records that PRNU false-positive rates degrade by three to four orders of magnitude on off-nominal exposures, and that the 2008 authors name saturated and dark regions as their worst case.** **This node adds a different and more structural problem: the modern pipeline is not incidentally hostile to PRNU, it is deliberately and by design a noise-reduction machine.** ⛔ **No artifact of ours may present PRNU as a dependable fallback on modern smartphone imagery without naming this.**

⚠ **NOT established here: how much PRNU survives in practice on a current pipeline. That is an empirical question and PC-3's 2025-26 papers are the place it gets answered. This node establishes the mechanism, not the magnitude.**

---

## 3. What is actually being attested, which is the cluster's founding question

⭐ **BUCKET: this one is claim law and therefore ALL FOUR buckets, plus anything Lemma licenses.**

**Assembling the paper's own description: the output photograph is a merge of up to eight separate exposures, aligned by an FFT-based algorithm, combined through a hybrid 2D/3D Wiener filter, anchored to a reference frame chosen algorithmically for sharpness, with only a single patch merged from each alternate frame, deliberately bypassing the hardware ISP, and tone-mapped afterwards.**

⭐⭐⭐ **So the honest statement of what a phone photograph is: it corresponds to no single exposure, its composition is set by a frame an algorithm picked, and its pixels are a statistical combination of observations made at several different instants.**

**This constrains what anyone may claim, us included.** ⭐ **Our own claim survives intact and the reason is worth stating precisely: we claim that these exact stored bytes existed at a time and have not changed since. That claim is about the file, and it is true of a merged file exactly as it is true of a single exposure.** ⛔ **What we must never say, and what C2PA's phrase "captured by a camera" quietly implies, is that the bytes correspond to what the sensor received at an instant.** **Between photons and file sits a pipeline that fuses, selects and discards.**

⭐⭐ **PROPOSED FOR CLAIM LAW, not made:** **no artifact may describe an anchored file as a record of what the sensor saw, or of a moment.** **It is a record of a file.** **The pipeline between them is real, is standard, and is documented by the people who built it.**

---

## 4. One thing that cuts in our favour

⭐ **HDR+ deliberately bypasses the hardware ISP to get Bayer raw.** **That means the pipeline that produces the final file is SOFTWARE on the application processor, not fixed-function silicon.** ⚠ **Which is bad for anyone claiming a hardware-rooted path from sensor to file, and that includes the whole capture-attestation family this corpus documents.** ⭐ **It is neutral for us, because our anchor attaches to the stored bytes after all of it, and it is one more reason the anchor tier is the defensible one.**

## Connections

- **RF-6 in `canon/RESEARCH_FRONTIERS.md`**, which this constrains materially. ⚠ **Proposed, not made. The canon stack is already four deep.**
- **[[prnu-court-error-rates-off-nominal-2024]]** and **[[chen-fridrich-prnu-origin-integrity-2008]]**, which this gives a structural rather than statistical reason to worry about.
- **[[apple-reference-image-2026]]**, whose "signs every pixel it sees" sits on top of a pipeline of this kind.
- ⛔ **PC-3's 2025-26 papers on PRNU under modern pipelines: still the empirical half, still unread.**
