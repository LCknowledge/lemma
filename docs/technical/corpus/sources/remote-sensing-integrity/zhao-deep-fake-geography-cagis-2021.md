---
node: zhao-deep-fake-geography-cagis-2021
cluster: remote-sensing-integrity
themes: [earth-observation, remote-sensing, capture-provenance]
status: analyzed
title: "Zhao et al., Cartography and Geographic Information Science 2021: a CycleGAN turned a plain street basemap of Tacoma into satellite images with Seattle's or Beijing's landscape that the authors could not tell from real by eye; a classifier on colour, texture and frequency features caught them with F1 0.953, but only for that one generator, whole-image fakes and three cities, and the authors call a universal detector 'perhaps a mission impossible'"
author: "Bo Zhao (University of Washington), Shaozeng Zhang (Oregon State University), Chunxue Xu (Oregon State University), Yifan Sun (University of Washington), Chengbin Deng (Binghamton University)"
url: https://doi.org/10.1080/15230406.2021.1910075
source_type: paper
date_published: 2021-04-21
date_captured: 2026-10-04
epistemic_status: "**Peer-reviewed (Cartography and Geographic Information Science 48(4), 338-352; DOI 10.1080/15230406.2021.1910075). Read in full from a Steward-supplied PDF, 16 pages**: the Taylor & Francis published version (cover page, journal pagination, © 2021 Cartography and Geographic Information Society). Extracted locally with pypdf (8,971 words; sha256 of the PDF begins `3e5e74594c3d33cf`). Figures were not read (they do not extract); Tables 1-3 were. **Every quotation below was machine-checked against the extracted text** (whitespace- and ligature-tolerant matching). ⚠ **Small, self-made test**: the fakes are the authors' own, from one GAN (CycleGAN), at one zoom level, for one target city, with landscape borrowed from two others. ⚠ **The NGA claim the paper opens with rests on a Defense One news article (Tucker, 2019), not on an NGA document.** ⚠ **An internal inconsistency**: the text says *'21 out of 25 features'* were significant, while Table 1 and the method describe 26 features and Table 2 lists 26, 21 of them marked significant. `date_published` is the online date on the cover page; the issue is 2021."
relevance: "PC-47 (a Steward unblock, supplied 4 October). A study that generates whole satellite images with a generative model and tests a detector against them, and an early academic statement that Earth-observation imagery can be faked convincingly. Its limits bound how far any detection claim about satellite imagery can be pushed."
parents: []
children: []
cite_authors: "Zhao, B., Zhang, S., Xu, C., Sun, Y., & Deng, C."
cite_year: 2021
cite_title: "Deep fake geography? When geospatial data encounter Artificial Intelligence"
cite_container: "Cartography and Geographic Information Science"
cite_volume: "48"
cite_issue: "4"
cite_pages: "338-352"
cite_doi: "10.1080/15230406.2021.1910075"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Deep Fake Geography? When Geospatial Data Encounter Artificial Intelligence

## Summary

**Geographers making, then trying to catch, fake satellite images.** The authors trained a CycleGAN (a model that learns to translate one kind of image into another) on pairs of plain street maps and satellite tiles from Seattle and Beijing, then fed it Tacoma's street map. **The output looked like satellite imagery of Tacoma with a landscape Tacoma does not have.** They then built a detector from 26 hand-chosen image features and a support vector machine, and placed the work in a longer history of maps that lie.

**Why they made their own fakes:** *"Due to the often-sensitive nature of deep fake satellite imagery in similar settings as such, we could not get convenient and safe access to existing deep fake satellite images for this study and publication."* And their stated intent: *"It has never been our objective to show how to fake satellite images"*.

## Key claims (with quotes)

**1. The fakes fooled the authors.** *"With our own eyes, it was nearly impossible to tell whether the simulated satellite image (see the epoch 200 in Figure 3) was authentic or fake."* Their conclusion on generation: *"Overall, the above experiment demonstrates that satellite imagery can be faked by CycleGAN."* They are measured about quality: *"The simulated satellite imagery is not perfect yet, but it looks authentic and uncovers the potential of the algorithms in falsifying satellite images that cannot be easily identified by humans."*

**2. But the fakes are statistically different.** Fakes were less colourful, dimmer, sharper-edged and more uneven in texture, and showed the *"periodic replications of spectra"* seen in GAN images elsewhere. The best detector, using all feature types, *"achieved a F1 score more than 0.95 when taking all salient features into consideration in an independent test set."* Frequency features alone were least reliable: *"when the model labels a satellite image as fake, it is only 73% reliable."*

**3. The limits, as the authors list them.** Only Tacoma as the target; *"if this approach is applied to fake satellite images that are generated by other GAN models (e.g. pix2pix, styleGAN), its performance may decline."* Whole images only: *"it is still a challenge to detect whether an image contains both authentic and fake landscape features, or even to delineate which landscape in an image is fake or not."* And on generality: *"A universal approach is perhaps a mission impossible anyways due to the complexity of the landscape features in the real world and the diversity of deep fake approaches."*

**4. Where the paper says the concern came from.** It cites a U.S. National Geospatial-Intelligence Agency official as having *"openly unveiled that AI was used to manipulate scenes and pixels to create artifacts on satellite images for malicious purposes (Tucker, 2019)"*. ⚠ **Tucker (2019) is a Defense One article**, so this is the paper's report of a news report, not a primary.

**5. The dilemma the authors end on.** Fakes may push us to *"verify the trustworthiness of every piece of geospatial data"*, which *"could be so far beyond inconvenient that we would feel helpless and anxious"*. Their answer is not more detection everywhere: *"it is encouraged to cultivate a critical geospatial data literacy instead of anxiously implementing the detection all the time."*

## Relevance to indelible

⭐⭐ **Detection is a race the detector names as unwinnable.** The authors built a detector that works, and in the same paper say it may fail on the next generator, cannot localize a partial fake, and that a universal detector is *"perhaps a mission impossible"*. **That is the argument for provenance over detection, made by people building a detector.** It sits beside [[horvath-satellite-manipulation-detection-cvprw-2019]] and [[mansourifar-gan-object-removal-satellite-2023]], which detect splices and removals with the same kind of caveat.

⭐ **And the paper's own remedy is human, not technical.** "Critical geospatial data literacy" is a call for readers who ask where an image came from. A record of where an image came from is what would let them answer.

⛔ **What it is NOT evidence for.** Not that fake satellite imagery has been used in a real incident (the paper had no access to any and cites only a news report); not detection of partial or locally edited fakes; not performance against modern diffusion models, which postdate it.

**R-CON use (sources only).** *Shown:* a 2021 GAN produced satellite-style images of a real city with a landscape it does not have, which the authors could not tell apart by eye; a feature-based detector caught that one generator's fakes at F1 0.953. *Said:* a universal detector is "perhaps a mission impossible"; critical data literacy matters more than constant detection. *Left open:* partial fakes, other generators, any documented real-world use.

## Open questions

- 🔎 **"21 out of 25 features" versus 26 features** in the paper's own tables and method. Probably a typo; recorded so nobody quotes "25".
- **The Defense One article (Tucker, 2019)** was read on 4 October 2026: see [[tucker-deepfake-earth-defense-one-2019]]. The claim is an NGA official's spoken remark at a Defense One-hosted summit, with no evidence offered; no NGA primary was found. **It must not be cited as an NGA finding.**
- The data and code (figshare) were not opened.

## Child links to follow

- Tucker, P. (2019). *The newest AI-enabled weapon: 'Deep-faking' photos of the earth.* Defense One.
- Markuse, P. (2019). *It's a faaaake... — Or not?* Sentinel Hub on Medium. The fake-fire satellite image the paper cites.
- Yerzhanuly, *Deepfake Geography: Detecting AI-Generated Satellite Images* (arXiv:2511.17766), read 3 October and not noded (tracker PC-47).
