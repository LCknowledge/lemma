---
node: prnu-non-unique-artifacts-2025
cluster: computational-photography
themes: [computational-photography, anchor-vs-reach, sensor-roots, indelible-imagery, evidentiary]
status: analyzed
title: "Vázquez-Padín, Pérez-González and Martín-Del-Río (arXiv 2510.09509, October 2025): computational photography introduces Non-Unique Artifacts that cause FALSE POSITIVE attributions, and forensics researchers now question PRNU's continued role as the forensic standard"
author: "David Vázquez-Padín, Fernando Pérez-González, Alejandro Martín-Del-Río"
url: https://arxiv.org/pdf/2510.09509
source_type: academic
date_published: 2025-10-13
date_captured: 2026-09-15
epistemic_status: "**Read from the arXiv PDF, fetched and extracted locally with `pdftotext -enc UTF-8`, 615 lines.** **Every quotation below was verified present in the extracted text.** 🚨 **AND ONE WAS NOT: the fetching summarizer returned the quoted string \"two different devices of the same model can produce correlated fingerprints\" and it appears ZERO times in the paper. That is the SECOND fabricated quotation caught in this session.** **The real finding is stronger and more precise than the invention was.** ⚠ **Figures and data tables survive extraction poorly; the FPR and TPR figures below are read from prose referring to Fig. 3(b), not from the table itself.** ⚠ **arXiv preprint; no peer-reviewed venue version was located. The work is supported by Xunta de Galicia and the ERDF.**"
relevance: "Proposal A's thread 4, PRNU under modern pipelines. The HDR+ node establishes the mechanism, that burst photography is a noise-suppression architecture and PRNU is a noise signature. This supplies the measured consequence and it is worse than degradation: it is loss of UNIQUENESS, producing false positive attributions across every major smartphone vendor."
parents: [hasinoff-hdr-plus-burst-photography-2016]
children: []
cite_authors: "Vázquez-Padín, D., Pérez-González, F., & Martín-Del-Río, A."
cite_year: 2025
cite_title: "Diagonal artifacts in Samsung images: PRNU challenges and solutions"
cite_container: "arXiv"
cite_identifier: "arXiv:2510.09509"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# PRNU and Non-Unique Artifacts

## Summary

⭐ **BUCKET: `indelible.Imagery`, on the reach tier and on any PRNU fallback argument, and Lemma open research on sensor roots.**

**The paper's own framing of the state of the field, verbatim:**

> In image forensics, the de facto standard for verifying whether an image originates from a given camera is the sensor pattern noise known as Photo-Response Non-Uniformity (PRNU). Although PRNU has been successfully applied in forensic investigations, its reliability is increasingly challenged by advances in computational photography.

> More recently, a critical issue has emerged in modern smartphones: the loss of PRNU uniqueness. This results from sophisticated computational photography and AI-based enhancements, which introduce **Non-Unique Artifacts (NUAs) that can cause false positive attributions**. These phenomena **undermine the assumption of the PRNU as a unique identifier and raise significant concerns about its continued role as the forensic standard**.

---

## 1. 🚨 The failure mode is the dangerous one, and it is not degradation

⭐⭐⭐ **A degraded fingerprint fails to match. A NON-UNIQUE fingerprint matches the WRONG device.** **This is not PRNU getting weaker, it is PRNU getting confidently wrong.**

**The cause is stated plainly: computational photography and AI-based enhancement stamp shared, model-level patterns into images**, which is exactly what [[hasinoff-hdr-plus-burst-photography-2016]] describes as the ordinary operation of a modern pipeline. ⭐⭐ **The mechanism and the consequence now sit in the same cluster, from two independent sources nine years apart.**

---

## 2. It is documented across every major vendor, and the lineage is cited

**The paper's own literature trail:** Iuliani et al. *"questioned the long-assumed uniqueness of PRNU."* **For DSLRs, Butora and Bas showed *"that many false positives arise from software-specific patterns introduced by Adobe during raw image development."*** **For smartphones, Baracchi et al. opened the study of NUAs on *"the synthetic pattern embedded in Apple portrait-mode images"***, and **Albisani et al. *"identified NUAs in Samsung, Huawei, and Apple devices, while Bhat and Bianchi centered their analysis on Samsung, Huawei, and Xiaomi smartphones."***

⛔ **Samsung, Huawei, Apple, Xiaomi, and Adobe's raw developer on DSLRs.** **This is not one vendor's bug.** ⚠ **1G has read none of those cited papers and is recording the trail as this paper states it.**

⭐ **And the field's current practice is a workaround rather than a fix:** these approaches *"enable practitioners to flag NUA-affected images by either excluding them from reference fingerprint estimation or lowering confidence in their attribution."*

---

## 3. Raw works, and almost nobody has raw

**From the experiments:** *"using the raw fingerprint yields a False Positive Rate (FPR) of 0 at the recommended PCE threshold of 60, while the True Positive Rate (TPR) for SD06 stays at 0.94."*

⭐⭐ **Raw images bypass the pipeline and PRNU behaves.** ⛔ **And a claim photograph is not a raw image.** **It is a processed JPEG or HEIC from a consumer phone, produced by exactly the pipeline that introduces the artifacts.** ⚠ **The corpus already records that raw-capable PRO mode is unavailable on mid-range devices and unavailable in forensic cases without access to raw.**

---

## 3b. 🚨 AUDIT PASS, 16 September 2026: two of the six named papers were opened, and they CORRECT this node

**The C.I.C. asked on 16 September whether the cluster walks were complete where useful. This node was ranked the highest-risk item on that audit, because it drew a strong conclusion from ONE paper's account of six unopened ones. Two have now been opened and both change the picture.**

### ⭐⭐⭐ Iuliani, Fontani and Piva, *A leak in PRNU based source identification: Questioning fingerprint uniqueness* (IEEE Access), read from the arXiv PDF and extracted locally

**The scale is far larger than this node implied, and so is the device range. Verbatim:**

> we perform an extensive testing campaign on **over 33.000 Flickr images belonging to 45 smartphone and 25 DSLR camera models** released recently to determine how widespread the issue is and which is the plausible cause. Experiments highlight that **most brands, like Samsung, Huawei, Canon, Nikon, Fujifilm, Sigma, and Leica, are strongly affected by this issue.**

🚨 **CORRECTION TO THIS NODE: it is NOT confined to smartphones.** **This node's section 2 listed Samsung, Huawei, Apple and Xiaomi. The foundational study covers 70 camera models across both categories and names Canon, Nikon, Fujifilm, Sigma and Leica, which are DSLR and mirrorless bodies, including the camera makers whose C2PA implementations this corpus tracks.**

**And the cause is NOT pinned where this node implied. Verbatim:**

> We show that **the primary cause of high false alarm rates cannot be directly related to specific camera models, firmware, nor image contents.**

**Their own conclusion, and the register of it matters:**

> the effectiveness of PRNU based source identification on the most recent devices **must be reconsidered** in light of these results. Therefore, **this paper is intended as a call to action for the scientific community rather than a complete treatment of the subject.**

⚠ **They also note the stakes plainly: PRNU *"finds actual and wide use by law enforcement agencies worldwide."***

### 🚨🚨 Butora et al., *The Adobe Hidden Feature and its Impact on Sensor Attribution* (2024), and this is the one nobody would have guessed

**Verbatim:**

> after inspecting the EXIF metadata of the sources causing FP, we found out that they were related to the **Adobe Lightroom or Photoshop** softwares... all developments from raw images (or 16 bits per channel coded) to 8 bits-coded images also embed a **periodic 128 x 128 pattern very similar to a watermark**... **A discussion with Adobe representatives informed us that the company decided to add this pattern in order to induce dithering.**

🚨🚨🚨 **A major cause of false-positive camera attribution is a deliberate, undocumented periodic pattern added by DESKTOP EDITING SOFTWARE, for dithering.** **Two images that share no camera and no sensor can correlate because they share a developer.**

⛔ **THIS IS A CORRECTION TO THIS NODE'S MECHANISM CLAIM.** **Section 1 attributed non-unique artifacts to "computational photography and AI-based enhancement" stamping model-level patterns into images, and connected it to the burst pipeline in [[hasinoff-hdr-plus-burst-photography-2016]].** **That mechanism is real and is not the whole story. At least one major contributor sits entirely outside the camera, in post-processing software, and has nothing to do with computational photography at capture.**

⭐⭐ **The favourable half, recorded because it is real: the authors can REMOVE the pattern and thereby prevent the false positives.** **So this particular cause is fixable, which the computational-photography cause may not be.**

⭐⭐⭐ **And for us the corrected finding is BROADER, not narrower.** **The original statement was that modern smartphone pipelines degrade PRNU uniqueness. The corrected statement is that PRNU false attribution arises from MULTIPLE independent causes across the whole imaging chain, at capture and in post-processing, affecting phones and professional bodies alike, with the foundational study unable to pin a single cause.** ⛔ **A fallback whose failure modes are plural and not fully understood is weaker than one with a single characterised failure mode.**

### ⛔ FP-1 CLOSED 16 September: three of six read, three terminal-blocked with unblockers named

**The remaining papers were pursued and are ACCESS-BLOCKED, not skipped.**

| paper | state |
|---|---|
| **Iuliani, Fontani and Piva**, the foundational study | ✅ **READ from arXiv** |
| **Butora et al.**, the Adobe hidden feature | ✅ **READ from arXiv** |
| **Vázquez-Padín et al.**, this node's anchor | ✅ **READ from arXiv** |
| **Albisani, Iuliani and Piva**, *Checking PRNU Usability on Modern Devices*, ICASSP 2021 | ⛔ **IEEE Xplore only. The author's own institutional page lists it with NO PDF.** |
| **Baracchi et al.**, on the synthetic pattern in Apple portrait mode | ⛔ **Not located open** |
| **Bhat and Bianchi**, on Samsung, Huawei and Xiaomi | ⛔ **Not located open** |
| **Montibeller et al.**, *Shedding Light on some Leaks in PRNU-based Source Attribution*, IH&MMSec 2024 | ⛔ **ACM DL. An institutional-repository link was attempted and returned a 6 KB error page rather than the paper** |

⭐ **The three that were read are the three that matter most: the study that opened the question, the study that found the surprising cause, and the study this node is built on.** ⚠ **The three unread are confirmatory device-specific work, and the conclusion does not rest on any one of them.** **UNBLOCKER for all three: IEEE Xplore and ACM Digital Library access.**

---

## 4. What this does to our own arguments

🚨 **It closes a fallback we had been treating as available.** **This corpus records that PRNU answers a question our anchor cannot: which sensor produced an image carrying no anchor record at all.** **Most claim images will carry none, so that fallback mattered.** ⛔ **On modern smartphone output it is now documented to produce false positive attributions, and its own research community is asking whether it remains the forensic standard.**

⭐⭐⭐ **And it sharpens the harm argument the mission already names.** **This corpus records that in a claims context a false positive is a mechanism for wrongly doubting a genuine claim.** **NUA-driven false attribution is precisely that, arriving through the forensic technique a carrier or a court would most likely reach for.**

⛔ **PROPOSED FOR CLAIM LAW, extending the PRNU rule already proposed on 12 September, and NOT made.** **The existing proposal was that no artifact may cite a PRNU error rate without naming the exposure condition.** **This adds a second condition: no artifact may cite PRNU as a source-attribution fallback for smartphone imagery without naming the loss of uniqueness under computational photography.** **Exposure condition AND pipeline condition.**

⭐ **What survives for us, unchanged and worth restating:** **every PRNU error rate is conditional on what was photographed and now on how it was processed. No anchor error rate is conditional on either.** **A hash over exact stored bytes is equally decisive for a raw frame and a heavily processed one.**

## Connections

- **[[hasinoff-hdr-plus-burst-photography-2016]]**, the parent, which is the mechanism this paper measures the consequence of.
- **[[prnu-court-error-rates-off-nominal-2024]]** and **[[chen-fridrich-prnu-origin-integrity-2008]]**, which this joins: exposure condition, and now pipeline condition.
- **[[shipping-phone-semantic-processing-2023-2026]]**, the vendor behaviour that stamps the shared patterns in.
- ⛔ **Unread: Iuliani et al., Butora and Bas, Baracchi et al., Albisani et al., Bhat and Bianchi, Montibeller et al. The whole NUA literature, named here and not opened.**
