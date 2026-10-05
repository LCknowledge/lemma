---
node: mansourifar-gan-object-removal-satellite-2023
cluster: remote-sensing-integrity
themes: [earth-observation, capture-provenance, remote-sensing]
status: analyzed
title: "Mansourifar and Simske (preprint, 2023): objects removed from high-resolution satellite images with a generative model trained on a single image; two simple detectors failed to tell the edited images from originals, partly because removal makes an image simpler, not stranger"
author: "Hadi Mansourifar, Steven J. Simske (Colorado State University)"
url: https://arxiv.org/abs/2301.11726
source_type: paper
date_published: 2023-01
date_captured: 2026-10-03
epistemic_status: "**Preprint, not peer-reviewed (arXiv:2301.11726; no venue stated). Read in full, 6 pages**, extracted locally with pdfminer (3,671 words; sha256 of the PDF begins `879ff8ce9ba35f0c`). **Every quotation below was machine-checked against the extracted text.** ⚠ **Small study**: a dataset of 162 forged and 266 pristine training images, and two simple detectors (a ten-layer CNN and a fine-tuned MobileNetV2). **The failure of these detectors does not show that capable forensic methods would fail.** ⚠ Findings only, per the Steward's direction of 3 October 2026."
relevance: "PC-47's evidence on removal rather than insertion: hiding something in a satellite image may leave fewer statistical traces than adding something, which cuts against anomaly-based detection such as [[horvath-satellite-manipulation-detection-cvprw-2019]]."
parents: [horvath-satellite-manipulation-detection-cvprw-2019]
children: []
cite_authors: "Mansourifar, H., & Simske, S. J."
cite_year: 2023
cite_title: "GAN-based object removal in high-resolution satellite images"
cite_container: "arXiv"
cite_identifier: "arXiv:2301.11726"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# GAN-Based Object Removal in High-Resolution Satellite Images

## Summary

**The motive, in the authors' words:** *"Satellite images often contain a significant level of sensitive data compared to ground-view images. That is why satellite images are more likely to be intentionally manipulated to hide specific objects and structures."* The paper removes objects from satellite images using a generative model trained on one image, releases the edited images as a dataset, and tests whether simple detectors can find them.

## Key claims (with quotes)

**1. Detection failed in this test.** *"we demonstrate that distinguishing the collected forged images from authentic (original) images is highly challenging for fake image detector models."* *"The ROC curves of both models show their failure to distinguish the collected forged images from pristine instances"*.

**2. Why removal is hard to flag.** *"In many manipulated images, the anomaly score is lower than for the original images, since removing the objects may lead to lower entropy."*

**3. Scale.** *"The collected dataset contains 162 forged images and 266 pristine images as training data."*

## Relevance to indelible

⭐ **The removal point is the useful one.** Anomaly detectors look for something that does not belong; an erased object leaves a plausible, simpler patch. **That strengthens the case made in [[horvath-satellite-manipulation-detection-cvprw-2019]] for integrity evidence created at capture rather than inferred afterward.** The inference is ours.

⛔ **What it is NOT evidence for.** Not a peer-reviewed result; small dataset; weak detectors. Use only as an illustration, flagged as a preprint.

**R-CON use (sources only, flagged as a preprint).** *Shown, in a small study:* objects removed from satellite images by a generative model were not distinguished from originals by two simple detectors. *Said:* removal can lower the anomaly signal detectors rely on. *Left open:* stronger detectors; larger datasets.
