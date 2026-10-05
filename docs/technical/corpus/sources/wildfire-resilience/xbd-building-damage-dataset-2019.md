---
node: xbd-building-damage-dataset-2019
cluster: wildfire-resilience
themes: [earth-observation, remote-sensing, model-supply-chain, evidentiary]
status: analyzed
title: "Gupta et al., xBD: A Dataset for Assessing Building Damage from Satellite Imagery (arXiv 1911.09296, 2019): the public training set behind automated post-disaster damage assessment, 19 disasters including five wildfire events, built from vendor open-data imagery whose post-event pixels were shifted to fit the labels, with a damage scale its authors say 'is not meant as an authoritative damage assessment rating' and a baseline that scored 0.0094 F1 on major damage"
author: "Ritwik Gupta, Richard Hosfelt, Sandra Sajeev, Nirav Patel, Bryce Goodman, Jigar Doshi, Eric Heim, Howie Choset, Matthew Gaston (Carnegie Mellon University SEI, Defense Innovation Unit, CrowdAI)"
url: https://arxiv.org/abs/1911.09296
source_type: paper
date_published: 2019-11-21
date_captured: 2026-10-04
epistemic_status: "**Dataset paper, arXiv v1 (21 November 2019), read in full** (9 pages, extracted with pdfminer, 4,859 words; sha256 of the PDF begins `b55bf1a19309dc23`). **Every quotation was machine-checked against the extraction.** Figures and Table 4 (the scale's descriptions) do not extract and were not read. ⚠ **Venue:** the arXiv version is the 'finalized report'; R1 has not opened a CVPR Workshops proceedings version and does not cite one. ⚠ **Author order differs between the PDF and the arXiv listing**; the PDF's order is used. A fixed arXiv version, so no web snapshot is needed."
relevance: "PC-54, the R-CON wildfire walk (topic 1, post-fire intelligence). xBD is the reference dataset for automated building-damage assessment from satellite imagery, built with CAL FIRE, FEMA, NASA and the California Air National Guard; any 'AI damage assessment' claim at R-CON is likely to trace to models trained or scored on it."
parents: [calfire-dins-damage-inspection-database]
children: []
cite_authors: "Gupta, R., Hosfelt, R., Sajeev, S., Patel, N., Goodman, B., Doshi, J., Heim, E., Choset, H., & Gaston, M."
cite_year: 2019
cite_title: "xBD: A dataset for assessing building damage from satellite imagery"
cite_container: "arXiv"
cite_identifier: "arXiv:1911.09296"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Gupta et al.: xBD, a dataset for assessing building damage from satellite imagery (2019)

## Summary

**xBD pairs before-and-after satellite images of 19 disasters with hand-drawn building outlines, each labeled on a four-level damage scale**, so that computer-vision models can learn to assess damage remotely. It was built for the Defense Innovation Unit's xView 2 challenge, with disaster-response agencies. Five of its events are wildfires (Santa Rosa, Carr, Woolsey, Pinery, Portugal). Read for two questions: **where do its images and labels come from, and how much can a model trained on it be trusted?**

## Key claims (with quotes)

**1. Why it exists.** *"Current response strategies require in-person damage assessments within 24-48 hours of a disaster. Massive potential exists for using aerial imagery combined with computer vision algorithms to assess damage and reduce the potential danger to human life."* Agencies label coarsely: *"Many analysis centers simply label buildings as “damaged” or “undamaged” to reduce the amount of expert man-hours needed for assessment"*.

**2. The imagery is a vendor's open-data release.** *"xBD was sourced from the Maxar/DigitalGlobe Open Data Program"*, which *"releases imagery for sudden onset major crisis events."* Eight further events were added by asking: *"We partnered with Maxar and the National Geospatial-Intelligence Agency to activate specific areas of interest (AOIs) from Tier 3 for inclusion in the Open Data Program."* *"All imagery is available in three-band RGB formats."* One processing step is not disclosed: *"Maxar uses a proprietary pansharpening algorithm whose resulting GSD is not reported in the Open Data Program metadata."* **The paper describes no check of the imagery's integrity or provenance beyond its source** (our reading of the full text).

**3. The post-event images were moved to fit the labels.** *"As part of the data finalization process for each disaster event, we processed the post-disaster imagery to shift the image pixels slightly."* Outlines drawn on the before-image drifted on the after-image, so *"The corresponding UTM (Universal Transverse Mercator) shift was then applied to all post-disaster images within that disaster event uniformly."* *"Since this was a coordinate system-level translation, polygons were not shifted, nor was any change made to the pre-disaster imagery."* **A documented, uniform re-registration; the released post-event images are therefore not the vendor's georeferencing** (our reading).

**4. The scale is explicitly not authoritative.** *"This scale is not meant as an authoritative damage assessment rating."* Its descriptions *"have been generalized to handle the wide variety of disasters present in xBD, which can result in some amount of label noise."* *"Thus, the Joint Damage Scale cannot accommodate the degree of precision that a scale meant for in-person, human assessment provides."*

**5. Labels were checked by sampling.** Annotators classified, a review round followed, and *"sets of annotations were randomly sampled and reviewed by experts from the California Air National Guard, NASA, and FEMA to validate whether the damage classifications were accurate. These experts found that approximately 2-3% of the annotations had been mislabeled. The mislabeled images were subsequently corrected by the experts themselves."* **The 2-3% is a rate in the sample; the error rate in unsampled annotations is not reported** (our reading).

**6. The task is hard and the classes are lopsided.** *"No damage,” “minor damage,” “major damage,” and “destroyed” are composed of 313,033, 36,860, 29,904, and 31,560 polygons respectively."* The baseline: *"we attained an overall weighted F1 score of 0.2654."* Per class (Table 3), F1 was 0.6631 for no damage, 0.1435 minor, **0.0094 major**, 0.4657 destroyed. The authors: *"“minor” and “major” damage classes also have minute visual differences, and we expect most models to incur high confusion between these two classes."* (These four classes and 14,011 "unclassified" sum to 425,368, exactly half the 850,736 polygons reported, consistent with each building being counted in both images; our arithmetic, not stated in the paper.)

**7. A holdout against gaming.** *"The holdout set is purposefully not released during the duration of the challenge and is meant to be used as a private evaluation set to counter any challenge-specific gaming."*

## Relevance to indelible

⭐⭐ **The reference dataset for automated damage assessment inherits whatever the imagery vendor delivered, and then alters it.** Its pixels come from a vendor open-data program with an undisclosed pansharpening step, and its post-event images were re-registered by the dataset makers (Key claims 2 and 3). **Nothing in the paper lets a user check that an image in xBD is the one Maxar captured** (our reading). Read beside [[planet-imagery-product-specifications-2023]] and [[airbus-pleiades-imagery-user-guide-2021]]: the providers document no integrity check either.

⭐⭐ **"AI damage assessment" means a judgment trained on other judgments.** The labels are annotators' calls on a scale its authors call non-authoritative, checked by sampling; the baseline barely separates minor from major damage (Key claims 4 to 6). **For a post-fire claim, the provenance of the label matters as much as the provenance of the image.**

⭐ **Movement 2 of part 2** (processing that interprets): the adversarial work on aerial classifiers ([[du-physical-attacks-aerial-detector-wacv-2022]], [[xu-universal-adversarial-remote-sensing-tgrs-2022]]) applies to models of exactly this kind (our reading; not tested on xBD in any source read).

⛔ **What it is NOT evidence for.** Not evidence of manipulated imagery in xBD. Not evidence about later models trained on it, which score far above the baseline (none read here).

**R-CON use (sources only).** *Said, by Gupta et al. (2019):* xBD holds 850,736 building annotations across 19 disasters, from Maxar's open-data imagery, on a four-level scale "not meant as an authoritative damage assessment rating"; expert sampling found 2-3% of sampled labels wrong. *Shown by its baseline:* weighted F1 0.2654, and 0.0094 on major damage.

## Open questions

- **Has anyone tested damage-assessment models trained on xBD against manipulated or generated post-event imagery?**
- **What does the CVPR Workshops version say**, if it differs from arXiv v1?
- **How close do current models get to CAL FIRE's DINS labels** on the same California fires ([[calfire-dins-damage-inspection-database]])?

## Child links to follow

- The xView 2 challenge results and the winning models (DIU).
- Maxar Open Data Program terms, for what the imagery's provenance metadata includes.
