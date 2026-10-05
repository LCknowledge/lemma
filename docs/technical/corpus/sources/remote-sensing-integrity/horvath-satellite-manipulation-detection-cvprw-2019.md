---
node: horvath-satellite-manipulation-detection-cvprw-2019
cluster: remote-sensing-integrity
themes: [earth-observation, capture-provenance, remote-sensing]
status: analyzed
title: "Horváth et al., CVPR Workshops 2019 (DARPA-funded): satellite images can be forged as easily as any other image, general forensic tools work poorly on them, and blind detection of unknown edits remains unresolved; the authors note watermarking only helps if inserted at acquisition by a trusted source"
author: "János Horváth, David Güera, Sri Kalyan Yarlagadda, Fengqing Maggie Zhu, Edward J. Delp (Purdue University); Paolo Bestagini, Stefano Tubaro (Politecnico di Milano)"
url: https://openaccess.thecvf.com/content_CVPRW_2019/papers/Media%20Forensics/Horvath_Anomaly-Based_Manipulation_Detection_in_Satellite_Images_CVPRW_2019_paper.pdf
source_type: paper
date_published: 2019-06
date_captured: 2026-10-03
epistemic_status: "**Peer-reviewed workshop paper (IEEE/CVF CVPR Workshops 2019, Media Forensics workshop; pages 62-70 as printed on the open-access copy). Read in full from the CVF open-access PDF, 10 pages**, extracted locally with pdfminer (5,437 words; sha256 of the PDF begins `8d232f4212357a61`). **Every quotation below was machine-checked against the extracted text.** ⚠ **A detection method evaluated on 230 Landsat 8 images with synthetic splices**; its accuracy figures do not transfer to other sensors without testing, as the authors say. ⚠ The MH17 and Diwali examples are cited by the authors to a newspaper and a website; not primaries in this node. Research sponsored by DARPA and AFRL."
relevance: "PC-47's statement of the problem from the forensics side, and the clearest line in the walk on why provenance must start at capture: a watermark added later proves nothing about the original."
parents: [xu-universal-adversarial-remote-sensing-tgrs-2022]
children: [mansourifar-gan-object-removal-satellite-2023]
cite_authors: "Horváth, J., Güera, D., Yarlagadda, S. K., Bestagini, P., Zhu, F. M., Tubaro, S., & Delp, E. J."
cite_year: 2019
cite_title: "Anomaly-based manipulation detection in satellite images"
cite_container: "Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops"
cite_publisher: "IEEE/CVF"
cite_pages: "62-70"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Anomaly-Based Manipulation Detection in Satellite Images

## Summary

**The starting claim:** *"The integrity of these type of images cannot longer be assumed, due to availability of sophisticated classical and machine learning based image manipulation tools."* *"These images can be forged as easily as any other image."* The authors build a detector that learns what untouched satellite images look like and flags patches that do not fit, without needing examples of forgeries.

## Key claims (with quotes)

**1. Real-world cases, as cited by the authors.** *"Recent examples of satellite images that were manipulated include those of the shot down Malaysia Airlines Flight 17 [7] and nighttime flyovers of India during the Diwali festivity [8]."* ⚠ Their sources are a New York Times report and a website; the underlying investigations are not read here.

**2. General forensics does not transfer.** *"However, many state-of-the-art forensic methods are not efficient if blindly applied to overhead image analysis"*, because satellite processing (orthorectification, multispectral correction, different compression) differs from consumer cameras. *"It remains an unresolved issue to verify the authenticity of overhead images without prior knowledge of the expected manipulations."*

**3. 🚨 On watermarking.** *"While methods using watermarks for assessing an image’s integrity are certainly effective, they are rendered useless if the watermark is not inserted at image acquisition time by a trusted source."*

**4. Result, bounded.** *"the method proposed in the paper outperforms all previous work by a large margin in small to medium sized forgeries."*, on one Landsat 8 dataset with synthetic splices.

## Relevance to indelible

⭐⭐⭐ **Finding 3 is a forensic research group stating, unprompted, the premise of capture-time provenance**: integrity marks are worth something only if applied at acquisition by a trusted party. **It sits directly beside [[euspa-galileo-osnma-info-note-2021]]**, where the satellite-navigation operator draws the same boundary for position data. Two unrelated fields, one principle; the pairing is ours.

⭐ **Finding 2 bounds the alternative.** Without capture-time marks, detection after the fact depends on knowing the sensor's processing, and blind detection was, in 2019, unresolved.

⛔ **What it is NOT evidence for.** Not the MH17 or Diwali cases themselves; not detection performance on other sensors.

**R-CON use (sources only).** *Said:* satellite images can be forged as easily as other images; general forensic tools work poorly on them; blind verification is unresolved; watermarks help only if inserted at acquisition by a trusted source. *Shown:* an anomaly detector found small-to-medium splices in Landsat 8 test images better than prior methods. *Left open:* generalization to other sensors and to AI-generated content.

## Open questions

- The primary investigations behind the MH17 satellite-image claim (the authors cite a 2016 New York Times report). A primary-source read is owed before any R-CON use of the example. (PC-47)
- Ding et al. (2024), *Forensic research of satellite images forgery: a comprehensive survey*, *Artificial Intelligence Review*, 57, 253: a newer survey, queued. (PC-47)
