---
node: mei-robustness-remote-sensing-survey-benchmark-2023
cluster: remote-sensing-integrity
themes: [remote-sensing, earth-observation, perception-spoofing, threat-models]
status: analyzed
title: "Mei et al., 2023 (preprint): a survey and benchmark of how deep-learning classifiers and object detectors for aerial and satellite imagery hold up under noise and adversarial attack; every 'physical' attack it surveys or runs is a printed patch, and its own physical test is a 1:400 scale model photographed on the ground, not imagery from orbit; the background-patch method by five of its own six authors comes out strongest"
author: "Shaohui Mei, Jiawei Lian, Xiaofei Wang, Yuru Su, Mingyang Ma (Northwestern Polytechnical University, Xi'an); Lap-Pui Chau (Hong Kong Polytechnic University)"
url: https://arxiv.org/abs/2306.12111
source_type: paper
date_published: 2023-09-15
date_captured: 2026-10-04
epistemic_status: "**Preprint (arXiv:2306.12111 v2, 15 September 2023; v1 21 June 2023), in an IEEE journal template; no journal publication is recorded on the arXiv page.** Read from the arXiv PDF, 36 pages (46,121 words with references; sha256 of the PDF begins `7d5a8a5592120552`). **Introduction, the remote-sensing survey (Section II-C), benchmark design (III), experiment prose (IV), discussion (V) and conclusion read in full. The general computer-vision survey (II-B) read at prose level; its attack-classification tables and the result heat-maps of Figs. 19-34 were not read cell by cell.** **Every quotation below was machine-checked against the extracted text.** ⚠ **Self-evaluation**: the benchmark's strongest physical attack, CBA, is by five of the six authors (Lian, Wang, Su, Ma and Mei, per the paper's reference [74]), and the paper describes its performance as 'remarkable superiority'. ⚠ The physical experiment is 'scaled at a 1:400 proportion' with 18 aircraft; how the scene was imaged is in figures that were not read."
relevance: "PC-46. The broadest single source in the corpus on adversarial attacks against Earth-observation imagery analysis, and the one that bounds the walk's open question: it lists every physical attack it found on aerial and satellite detectors as printed patches, tested on the ground or at drone altitude, with none imaged from orbit."
parents: [du-physical-attacks-aerial-detector-wacv-2022, czaja-adversarial-examples-remote-sensing-2018, xu-universal-adversarial-remote-sensing-tgrs-2022]
children: []
cite_authors: "Mei, S., Lian, J., Wang, X., Su, Y., Ma, M., & Chau, L.-P."
cite_year: 2023
cite_title: "A comprehensive study on the robustness of image classification and object detection in remote sensing: Surveying and benchmarking"
cite_container: "arXiv"
cite_identifier: "arXiv:2306.12111"
cite_doi: "10.48550/arXiv.2306.12111"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# A Comprehensive Study on the Robustness of Image Classification and Object Detection in Remote Sensing: Surveying and Benchmarking

## Summary

**Deep-learning models now read most aerial and satellite imagery: they classify scenes and find aircraft, ships and tanks.** This paper surveys how such models can be fooled, deliberately (adversarial attacks) or by ordinary noise such as rain and sensor grain, then benchmarks 23 classifiers and 20 detectors against both. It describes itself as *"the first comprehensive review and benchmarking of the robustness of different tasks in optical RS."*

**Its distinction between two kinds of attack is the one that matters here:** *"Digital attacks involve manipulating image pixel values in the digital domain after capturing an image using an imaging device. On the other hand, physical attacks involve tampering with the target to be disturbed before image capture."*

## Key claims (with quotes)

**1. Most remote-sensing attacks are digital.** *"The majority of attacks against RS imagery classifiers stem from the field of CV, thus most of the existing research focuses on digital attacks."* Its own table of remote-sensing classification attacks lists sixteen, all digital.

**2. The physical ones are patches.** For object detection, the physical attacks surveyed are printed patches or patterns: universal patches for multi-scale objects, patches on or beside aircraft, and the authors' own background patch. Their summary of the field: *"These elaborated adversarial patches are printed and affixed to the surfaces of targeted objects through painting or pasting techniques"*. And on cost: *"the application of patch-based perturbations in the physical realm is accompanied by significant costs and time requirements."*

**3. Their own physical test is a scale model.** *"For physical attacks, we conducted experiments scaled at a 1:400 proportion to verify the attack performance in the physical world."* They recorded *"the average confidence of 18 aircraft"* across 20 detectors.

**4. Background, not target.** The method that worked best physically does not touch the target: *"CBA exhibits a notable physical attack effect, causing a significant number of detectors to fail in detecting any objects in real-world scenarios"*. Their discussion generalizes it: *"intelligent recognition systems based on DNNs can be easily deceived solely by manipulating the background features of the target, even without distorting the target itself at all."* ⚠ CBA is by five of this paper's six authors.

**5. Ordinary noise matters too.** For detectors, *"random noise and salt-pepper noise exert the most significant impact on aerial detectors"*, while rain, snow and fog had less effect. Larger models were generally more robust, with exceptions the authors put down to overfitting.

**6. Transformers resist transfer better.** *"Transformers, such as Swin Transformer and ViT, exhibit a higher level of resilience compared to CNNs when facing various adversarial attacks, particularly in black-box scenarios."*

**7. The gap the authors name.** *"The majority of existing research primarily concentrates on theoretical analyzes of adversarial attacks and their transferability in the digital domain, rendering them ineffective when confronted with real-world physical applications."*

## Relevance to indelible

⭐⭐ **It bounds the orbital question, as far as one survey can.** The walk has been asking whether anyone has shown a physical attack on satellite image analysis, imaged from orbit. **This survey's physical attacks on aerial detectors are printed patches tested at ground or model scale; none is described as imaged from a satellite.** That is consistent with what the walk found in [[du-physical-attacks-aerial-detector-wacv-2022]] (drone and balcony altitude only). **It is evidence of absence in one 2023 survey, not proof of absence.**

⭐ **Digital attacks need no physical access, only the pixels.** Most of the attacks surveyed change the image after capture. For imagery that passes through many hands between sensor and analyst, **the threat this survey documents most is to the file, not the scene**, which is where capture provenance applies.

⛔ **What it is NOT evidence for.** Not an attack on any operational satellite system; not peer-reviewed as far as the arXiv record shows; not an independent evaluation of CBA.

**R-CON use (sources only).** *Shown:* across 23 classifiers and 20 detectors for aerial imagery, both adversarial and ordinary noise degrade performance; a printed background patch defeated many detectors in a 1:400 scale-model test. *Said:* most remote-sensing attack research is digital; physical attacks are patches with real cost. *Left open:* any physical attack imaged from orbit; independent evaluation of the authors' own method.

## Open questions

- **Was it published?** The arXiv record shows no journal reference as of 4 October 2026.
- **How the 1:400 scene was imaged** (camera, angle, distance) is in Fig. 18, which was not read from the extraction.
- **Chen et al., ICGNC 2022 proceedings** ([258] in the paper; the survey's table lists it as 2023) is described as a patch attack on *"satellite RS detection"* in both domains; whether its physical test involved satellite imaging is unknown. Worth opening.

## Child links to follow

- Lian, J., Wang, X., Su, Y., Ma, M., & Mei, S. (2023). *CBA: Contextual background attack against optical aerial detection in the physical world.* IEEE TGRS 61 ([74] in the paper).
- Lian, J., Mei, S., Zhang, S., & Ma, M. (2022). *Benchmarking adversarial patch against aerial detection.* IEEE TGRS 60 ([73]; the AP-PA method).
- Chen, Z., Xue, W., Tian, W., Li, A., & Zhang, H. *Attacking satellite remote sensing detection using saliency constrained adversarial patch.* Proceedings of the 2022 International Conference on Guidance, Navigation and Control ([258]).
- Code and noised datasets: github.com/wangxiaofei2022/Robustness-Evaluation.
