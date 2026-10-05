---
node: czaja-adversarial-examples-remote-sensing-2018
cluster: remote-sensing-integrity
themes: [earth-observation, perception-spoofing, remote-sensing]
status: analyzed
title: "Czaja et al. (Johns Hopkins APL, 2018): the first study the authors knew of on adversarial examples for satellite image classification; digital patches sized from image metadata induced misclassification across repeat satellite passes, with the authors noting physical validation was still needed"
author: "Wojciech Czaja (University of Maryland); Neil Fendley, Michael Pekala, Christopher Ratto, I-Jeng Wang (Johns Hopkins University Applied Physics Laboratory)"
url: https://arxiv.org/abs/1805.10997
source_type: paper
date_published: 2018-05-28
date_captured: 2026-10-03
epistemic_status: "**Read in full from the arXiv version (28 May 2018), 14 pages**, extracted locally with pdfminer (6,071 words; sha256 of the PDF begins `5d54c52871fa2461`). **Every quotation below was machine-checked against the extracted text.** ⚠ **Version caution:** a short paper with this title appeared at ACM SIGSPATIAL 2018 (pp. 408-411, per the citation in [[du-physical-attacks-aerial-detector-wacv-2022]]); the four-page published version was not read and may differ from the 14-page arXiv text. ⚠ **Digital only**, white-box, one classifier on the fMoW dataset. Findings only, per the Steward's direction."
relevance: "PC-46's starting point in the literature: it frames what is different about attacking satellite analysis (scale, revisits, atmosphere, metadata) and is the paper later work cites as first."
parents: [xu-universal-adversarial-remote-sensing-tgrs-2022]
children: [du-physical-attacks-aerial-detector-wacv-2022]
cite_authors: "Czaja, W., Fendley, N., Pekala, M., Ratto, C., & Wang, I.-J."
cite_year: 2018
cite_title: "Adversarial examples in remote sensing"
cite_container: "arXiv"
cite_identifier: "arXiv:1805.10997"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Adversarial Examples in Remote Sensing

## Summary

**The first paper, by its authors' account, on adversarial examples for satellite imagery**: *"As far as the authors are aware, this work presents the first study of AE for satellite imagery in the visible spectrum."* The motive: *"As the proliferation of satellite imagers continues to increase, automation will be required to process the volumes of data that are expected and thus may be vulnerable to AE."* The experiments are digital, but designed with physical constraints in mind: *"While our experiments to date are purely digital, our problem setup explicitly incorporates a number of practical considerations that a real-world attacker would need to take into account when mounting a physical attack."*

## Key claims (with quotes)

**1. What makes remote sensing different.** *"Unlike natural imagery, remote sensing data are geolocated (each pixel can be associated a corresponding latitude and longitude) and are quality-controlled."* Scale limits what is plausible: *"Approaches that subtly perturb entire images are implausible; instead, a practical AE will likely be restricted to perturbing a few regions of modest physical dimension."* Revisits matter: an attack has to work across repeated passes over a changing scene.

**2. Result, cautiously stated.** *"it may be possible to induce errors in state-of-the-art whole image classifiers for satellite imagery."*

**3. Limit.** *"Finally, there is an obvious need to validate digital experiments physically."*

## Relevance to indelible

⭐ **The metadata point cuts both ways.** Satellite imagery carries rich, geolocated metadata (ground sample distance, sun angle, revisit dates). The authors use it to make attacks more realistic; the same metadata is what a provenance record would bind to the image. **That second use is our observation.**

⛔ **What it is NOT evidence for.** Not physical; white-box; one classifier; the published short version was not read.

**R-CON use (sources only, citing the arXiv version).** *Shown, digitally:* patches sized from satellite metadata induced misclassification across repeat passes in a white-box setting. *Said:* automation of satellite analysis creates exposure; physical validation is needed. *Left open:* physical attacks from orbit.
