---
node: eykholt-robust-physical-attacks-cvpr-2018
cluster: remote-sensing-integrity
themes: [perception-spoofing, threat-models]
status: analyzed
title: "Eykholt et al., Robust Physical-World Attacks on Deep Learning Visual Classification (CVPR 2018): black and white stickers styled as graffiti made a stop-sign classifier read 'Speed Limit 45' in 84.8% of frames from a moving car; the founding physical attack the camera literature builds on, against research classifiers, not a car"
author: "Kevin Eykholt, Ivan Evtimov, Earlence Fernandes, Bo Li, Amir Rahmati, Chaowei Xiao, Atul Prakash, Tadayoshi Kohno, Dawn Song (University of Michigan, University of Washington, UC Berkeley, Samsung Research America and Stony Brook)"
url: https://arxiv.org/pdf/1707.08945
source_type: paper
date_published: 2018-06
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (CVPR 2018, pp. 1625-1634, DOI 10.1109/CVPR.2018.00175, confirmed through Crossref). Read in full from arXiv v5 (10 April 2018), marked \"This paper appears at CVPR 2018\", 11 pages**, extracted locally with pdfminer (7,638 words; sha256 of the PDF begins `fe6aba8e6913df2e`). **Every quotation below was machine-checked against the extracted text.** ⚠ **The targets are classifiers the authors built (LISA-CNN, GTSRB-CNN) on manually cropped sign images**, not a vehicle's detection pipeline; the \"drive-by\" test was a smartphone on a car at 0 to 20 mph, frames classified offline. White-box only."
relevance: "The root reference for physical camera attacks: the reason every later paper in PC-44 exists. Its result is real and is also the kind [[shen-sok-semantic-ai-security-ad-2022]] warns about: strong against a classifier, untested against a car. Its threat model sentence is the plainest statement of why perception attacks matter."
parents: [shen-sok-semantic-ai-security-ad-2022, nassi-phantom-of-the-adas-2020]
children: []
cite_authors: "Eykholt, K., Evtimov, I., Fernandes, E., Li, B., Rahmati, A., Xiao, C., Prakash, A., Kohno, T., & Song, D."
cite_year: 2018
cite_title: "Robust physical-world attacks on deep learning visual classification"
cite_container: "2018 IEEE/CVF Conference on Computer Vision and Pattern Recognition"
cite_publisher: "IEEE"
cite_pages: "1625-1634"
cite_doi: "10.1109/CVPR.2018.00175"
cite_identifier: "arXiv:1707.08945"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Robust Physical-World Attacks on Deep Learning Visual Classification

## Summary

**The paper that made "stickers on a stop sign" a security result.** The authors optimized perturbations that survive changes in distance, angle and lighting, printed them as black-and-white stickers shaped like graffiti, and put them on a real stop sign: *"With a perturbation in the form of only black and white stickers, we attack a real stop sign, causing targeted misclassification in 100% of the images obtained in lab settings, and in 84.8% of the captured video frames obtained on a moving vehicle (field test) for the target classifier."*

## Key claims (with quotes)

1. **The threat model, in one sentence.** *"A reasonable threat model for transportation is that an attacker might not have control over a vehicle's systems, but is able to modify the objects in the physical world that a vehicle might depend on to make crucial safety decisions."*
2. **Hidden in plain sight.** *"We designed our perturbations to resemble graffiti, a relatively common form of vandalism."*
3. **Their conclusion for defenders.** *"This implies that future defenses should not rely on physical sources of noise as protection against physical adversarial examples."*
4. **Scope, stated by the authors.** *"In this work, we focus on classifiers to demonstrate the physical attack effectiveness and to highlight their security vulnerability in the real world. Attacking detectors are out of the scope of this paper"*. The drive-by test: *"For our experiments, we use a smartphone camera mounted on a car."* And: *"Evaluating RP2 in a black-box setting is an open question."*

## Relevance to indelible

⭐ **Item 1 is the cleanest statement of the class of problem in the whole walk**: the attacker never touches the car, only the world it reads. **That is what makes perception an integrity problem and not only a robustness one.**

⚠ **For R-CON, cite it as the origin, not as evidence about cars.** [[shen-sok-semantic-ai-security-ad-2022]] reproduced this attack in simulation and found it caused **no** stop-sign violations once tracking was in the loop. **The two together are the honest picture**: a striking classifier result that did not translate into vehicle behavior in the later system-level test.

⛔ **Not evidence about any vehicle**; research classifiers, manual crops, offline analysis.

**R-CON use (sources only).** *Shown:* graffiti-like stickers made a stop-sign classifier output "Speed Limit 45" in 84.8% of drive-by frames. *Said:* the attacker need only modify objects a vehicle relies on. *Left open:* detectors, black-box attacks and vehicle-level effect, the last since tested and found weak by [[shen-sok-semantic-ai-security-ad-2022]].
