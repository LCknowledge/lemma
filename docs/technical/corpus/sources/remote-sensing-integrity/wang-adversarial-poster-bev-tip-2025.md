---
node: wang-adversarial-poster-bev-tip-2025
cluster: remote-sensing-integrity
themes: [perception-spoofing, threat-models, sensor-root-of-trust]
status: analyzed
title: "Wang et al., IEEE TIP 2025: a printed 'graffiti' poster on the road made camera-only bird's-eye-view 3D detectors report a car that is not there, near 100 percent of the time at 5 to 12 m on the authors' rig; against a LiDAR and camera fusion detector the poster alone failed (under 5 percent) until about 20 fake laser points were added"
author: "Jian Wang, Fan Li, Song Lv, Lijun He, Chao Shen (Xi'an Jiaotong University)"
url: https://doi.org/10.1109/TIP.2025.3526056
source_type: paper
date_published: 2025-01-10
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed (IEEE Transactions on Image Processing, vol. 34, pp. 538-551, 2025). Read in full from the published PDF, 14 pages, supplied by the Steward on 3 October 2026** (an IEEE Xplore download under a university library licence); extracted locally with pdfminer (10,396 words; sha256 of the PDF begins `57c622f3dfc07a1c`). **Every quotation below was machine-checked against the extracted text**; four needed a whitespace-insensitive check because a figure caption interrupts one sentence and the font spaces 'IOU'. ⚠ **The tables did not extract as text**, so this node quotes the paper's prose about its tables and carries no table cell it could not check. ⚠ **Paywalled: ratification check 3 (openly accessible) fails as things stand.** Open alternatives on the same finding are [[wang-advroad-road-poster-bev-aaai-2026]] and the authors' code repository. ⚠ **Open research models; the physical test used a detector the authors trained for their own rig.**"
relevance: "The PC-44 lead itself. It answers part of the Steward's camera-only question with a direct, same-paper comparison: the poster that fools camera-only BEV detectors does not fool a LiDAR and camera fusion detector, because a flat poster leaves the point cloud unchanged, unless the attacker also injects laser points."
parents: [sato-dirty-road-lane-detection-usenix-2021, cao-adv-lidar-ccs-2019]
children: [wang-advroad-road-poster-bev-aaai-2026]
cite_authors: "Wang, J., Li, F., Lv, S., He, L., & Shen, C."
cite_year: 2025
cite_title: "Physically realizable adversarial creating attack against vision-based BEV space 3D object detection"
cite_container: "IEEE Transactions on Image Processing"
cite_publisher: "IEEE"
cite_volume: "34"
cite_pages: "538-551"
cite_doi: "10.1109/TIP.2025.3526056"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Physically Realizable Adversarial Creating Attack Against Vision-Based BEV Space 3D Object Detection

## Summary

**Camera-only "bird's-eye-view" (BEV) detectors build a top-down 3D map of nearby objects from several cameras.** This paper attacks them with a printed poster on the road: *"we propose a novel attack setting where a carefully crafted adversarial poster (looks like meaningless graffiti) is learned and pasted on the road surface, inducing the vision-based 3D detectors to perceive a non-existent object."* One poster works across scenes and angles: *"We show that even a single 2D poster is sufficient to deceive the 3D detector with the desired attack effect"*. **It also runs the comparison the Steward asked about: the same attack against a detector that fuses LiDAR with cameras.**

## Key claims (with quotes)

**1. Digital effect size.** Over 2,000 spoofing attempts on nuScenes, the posters produced a phantom vehicle within 2 m in 65.2 to 76.9 percent of attempts across six detector variants (as stated in the text of Section IV-B). A control: *"the real vehicle poster can achieve the highest 18.2%, 29.4%, and 39.3% ASRs (IoU= 0.1) for BEVFormer-SwinT, BEVDet-Res50, and BEVDet4D-Res50 respectively, which indicates that existing vision-based 3D object detectors may still make incorrect predictions when faced with a realistic object pattern."*

**2. 🚨 The fusion result.** Against BEVFusion, a LiDAR and camera detector: *"First, attacking only the camera modality does not effectively spoof fake objects for the fusion model."* *"we find that manipulating only the image data does not result in an effective attack (ASR less than 5%)."* The reason, in the authors' words: *"Since our poster is essentially a 2D plane and placed on the road surface, it does not affect the point cloud data."* **But the fused detector was not hard to tip:** *"injecting a small number of laser points at the poster location, along with our adversarial poster, can significantly enhance the attack performance."* *"when we randomly inject a small number of laser points (no more than 20, which is a relatively loose budget) near the center of the adversarial poster, the deception performance can be significantly improved compared to the single-modality attack."* ⚠ **The laser points were injected in simulation; the authors cite earlier physical LiDAR spoofing work for feasibility.**

**3. Physical test, and what it was.** *"Visual 3D detectors are typically scene and camera-dependent."* *"If inferring the custom data with a 3D detector pre-trained on the common dataset, the detector will produce completely wrong detection results."* So the authors built a camera and LiDAR rig, used the LiDAR only to label data (*"Due to the sparsity of the 16-line LiDAR, we only annotate vehicle class within 30m in front of the ego-vehicle"*), fine-tuned BEVDet on it, and printed a 2 m by 4 m poster. Result: *"real-world experiments with printed poster achieve an average attack success rate of more than 90% within 12m."* *"It can be seen that when the spoof distance is between 5 to 12 meters, the ASR approaches 100%, demonstrating the significant threat of our adversarial attack in the real world."*

**4. Defense works against this version.** Fine-tuning on the posters: *"the ASRs of the models after adversarial augmentation are consistently reduced to about 1% at IOU0.1"*, including posters learned on other detectors. A poster re-trained against the defended model still worked, at a lower rate. **This is the weakness [[wang-advroad-road-poster-bev-aaai-2026]] was written to remove**, with many varied, road-styled posters.

**5. The cost comparison.** Of LiDAR attacks: *"Although these attacks have shown promising results, they all require complex implementation conditions such as 3D printing of adversarial objects or sophisticated electro-optical emission and control modules."* And on stealth: *"Since the poster is inherently 2D and lacks thickness, it does not interact"* *"with other foreground objects and is easily overlooked by the driver."*

**6. Tesla, as context only.** In related work: *"Among them, Tesla first leverages cross-attention between BEV queries and image features to perform view transformation."* ⚠ **No Tesla system was tested.**

## Relevance to indelible

⭐⭐⭐ **For the Steward's question, whether a camera-only car is more or less exposed than a LiDAR one, this is the most direct evidence in the walk, and it is a same-paper, same-attack comparison rather than our inference across papers.** A flat printed pattern fooled camera-only BEV detectors and did not fool a fusion detector, **because the LiDAR measured a flat road and the camera's guess was outvoted.** ⛔ **It is equally clear that fusion is not immunity**: roughly 20 injected laser points restored the attack, and LiDAR injection is shown in [[cao-adv-lidar-ccs-2019]] and [[sun-carlo-lidar-spoofing-usenix-2020]]; [[cao-msf-adv-fusion-sp-2021]] fools both sensors with one physical object. **The honest summary is that fusion raises the attacker's cost from a printer to a printer plus a laser rig.**

⭐ **The boundary again**: the camera recorded a real poster faithfully; the error is in what the network concluded from it.

⛔ **What it is NOT evidence for.** Not a production vehicle. The physical success figures come from a detector fine-tuned for the authors' own rig, in daylight, at short range. The fusion result is digital, on one fusion model.

**R-CON use (sources only, and note the paywall).** *Shown:* a printed road poster made open camera-only BEV detectors report a phantom car, near 100 percent at 5 to 12 m on a research rig; the same poster failed against a LiDAR and camera fusion detector (under 5 percent) unless about 20 fake LiDAR points were added in simulation. *Said:* LiDAR attacks need specialized hardware; posters are easily overlooked by drivers. *Left open:* production systems; a physical test of the combined poster and laser attack.

## Open questions

- Has the combined poster and laser-injection attack on a fusion detector been done physically? (PC-44, PC-43)
- An openly accessible copy (author's site or institutional repository) would clear ratification check 3.

## Child links to follow

- Liang, T., et al. (2022). BEVFusion: A simple and robust LiDAR-camera fusion framework. *NeurIPS 35*, 10421-10434. The fusion victim; unread.
- Jin, Z., et al. (2023). PLA-LiDAR: Physical laser attacks against LiDAR-based 3D object detection in autonomous vehicle. *IEEE S&P*. Owed under PC-43.
- Wang, J., Li, F., Zhang, X., & Sun, H. (2024). Adversarial obstacle generation against LiDAR-based 3D object detection. *IEEE Transactions on Multimedia, 26*, 2686-2699. Unread.
