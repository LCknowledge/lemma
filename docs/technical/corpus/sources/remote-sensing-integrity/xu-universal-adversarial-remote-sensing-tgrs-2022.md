---
node: xu-universal-adversarial-remote-sensing-tgrs-2022
cluster: remote-sensing-integrity
themes: [earth-observation, perception-spoofing, remote-sensing]
status: analyzed
title: "Xu and Ghamisi, IEEE TGRS 2022: imperceptibly altered aerial and satellite images, made without access to the target model, fooled most tested scene-classification and land-cover segmentation networks, with accuracy drops above 70 points in many cases; digital only"
author: "Yonghao Xu (Institute of Advanced Research in Artificial Intelligence, Vienna); Pedram Ghamisi (IARAI; Helmholtz-Zentrum Dresden-Rossendorf)"
url: https://arxiv.org/abs/2202.07054
source_type: paper
date_published: 2022
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (IEEE Transactions on Geoscience and Remote Sensing, vol. 60, pp. 1-15, 2022; DOI 10.1109/TGRS.2022.3156392, per the arXiv record). Read in full from the arXiv version, 15 pages**, extracted locally with pdfminer (11,638 words; sha256 of the PDF begins `58d29f93b65d1062`); numeric tables read for substance, not quoted. **Every quotation below was machine-checked against the extracted text.** ⚠ **Digital perturbations of image files, not physical objects.** Four public benchmark datasets (UC Merced, AID, Vaihingen, Zurich Summer), including QuickBird satellite imagery. ⚠ Findings only, per the Steward's direction of 3 October 2026."
relevance: "PC-46's digital evidence: altering the image file itself, rather than the scene, misleads earth-observation analysis networks, and does so without knowing which network is used. This is the image-integrity half of the problem, where content provenance applies directly."
parents: [du-physical-attacks-aerial-detector-wacv-2022]
children: []
cite_authors: "Xu, Y., & Ghamisi, P."
cite_year: 2022
cite_title: "Universal adversarial examples in remote sensing: Methodology and benchmark"
cite_container: "IEEE Transactions on Geoscience and Remote Sensing"
cite_publisher: "IEEE"
cite_volume: "60"
cite_pages: "1-15"
cite_doi: "10.1109/TGRS.2022.3156392"
cite_identifier: "arXiv:2202.07054"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Universal Adversarial Examples in Remote Sensing: Methodology and Benchmark

## Summary

**Earth-observation analysis (labeling scenes, mapping land cover) runs on neural networks.** Earlier attacks on them assumed the attacker knew the network: *"So far, existing research on adversarial attacks in the geoscience and remote sensing field mainly focuses on white-box attacks"*, yet *"However, in real-world scenarios, it is usually impossible to obtain detailed information about the deployed network"*. This paper shows that small changes to an image, made without that knowledge, still mislead most networks: *"we systematically analyze the universal adversarial examples in remote sensing data for the first time, without any knowledge from the victim model."* The lineage: *"Czaja et al. first revealed that adversarial examples also exist in the satellite remote sensing image classification task"*.

## Key claims (with quotes)

**1. Result.** *"the proposed methods can generate transferable adversarial examples that deceive most of the state-of-the-art deep neural networks in both scene classification and semantic segmentation tasks with high success rates."* For scene classification, *"The OA gap between the clean set and adversarial set can reach more than 70 percentage points in many cases."*

**2. Invisible to people.** *"the generated adversarial images may look very similar to the original clean images to a human observer, despite their ability to seriously fool different deep neural networks"*.

**3. What resisted.** *"the networks with deeper architectures generally possess stronger resistance against the black-box adversarial attack."* And *"networks that can make use of global context information show stronger resistance towards adversarial attacks for the semantic segmentation task"*.

**4. A public benchmark.** The altered images were released as a dataset (UAE-RS) for testing defenses.

## Relevance to indelible

⭐⭐ **This is where PC-46 meets content provenance directly.** Du et al. ([[du-physical-attacks-aerial-detector-wacv-2022]]) alter the scene; here the image file is altered after capture, invisibly to a human, and an automated land-cover or scene label changes. **A signed capture record would show the file was modified; it would not, by itself, show the analysis of an unmodified file is right.** Both halves matter for environmental monitoring (PC-48). The pairing is ours.

⛔ **What it is NOT evidence for.** Not attacks on operational EO pipelines; benchmark datasets; digital only.

**R-CON use (sources only).** *Shown:* imperceptible alterations to aerial and satellite images, made without knowing the target network, misled most tested scene-classification and land-cover segmentation networks, often cutting accuracy by more than 70 points. *Said:* deeper and context-aware networks resisted better. *Left open:* operational systems; detection of altered images.

## Open questions

- Mei et al. (2023), *A comprehensive study on the robustness of image classification and object detection in remote sensing* (arXiv:2306.12111; a journal version appears to be DOI 10.34133/remotesensing.0219, not yet checked), is a 43,000-word survey and benchmark, fetched and queued for a full read. (PC-46)
