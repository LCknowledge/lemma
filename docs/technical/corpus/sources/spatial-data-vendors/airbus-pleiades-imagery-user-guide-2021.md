---
node: airbus-pleiades-imagery-user-guide-2021
cluster: spatial-data-vendors
themes: [earth-observation, capture-provenance, remote-sensing]
status: analyzed
title: "Airbus Defence and Space, Pléiades Imagery User Guide (2021) and OneAtlas Imagery and Data Processing white paper (2026): satellite imagery is delivered by FTP, DVD, hard drive, flash drive or stream with rich processing-lineage metadata, but neither document mentions a checksum, hash, signature or any means to verify that a delivered image is the one Airbus produced; Airbus's own lineage file warns that 'Downstream steps might not be documented'"
author: "Airbus Defence and Space"
url: https://storage.googleapis.com/p-ssp-iep-prod-8ff-strapi-uploads/210415_Airbus_Pleiades_Imagery_user_guide_be12b8f35b/210415_Airbus_Pleiades_Imagery_user_guide_be12b8f35b.pdf
source_type: org-site
date_published: 2021-04-15
date_captured: 2026-10-04
epistemic_status: "**A vendor's own product documentation: an interested party describing its own product.** Two PDFs linked from Airbus's resource center (space-solutions.airbus.com/resource-center/) and hosted on its content storage, fetched with curl: (1) *Pléiades Imagery User Guide* (114 pages; sha256 begins `ee8cf2d1b798e886`); **no date is printed in the document; the date used is the one in Airbus's own file name ('210415')**; (2) *OneAtlas Imagery and Data Processing* white paper (6 pages; `30f7a6a9bc372686`), file name dated 29 June 2026, no printed date. **Scoped read of the user guide, per the Steward's ruling of 4 October:** the organization page, Chapter 4 (Product delivery) in full, and Appendix A (DIMAP V2 file format) sections A.1 and A.2.3 (lineage, ground source, height source and processing metadata); the rest was searched, not read. The white paper was read in full. **Absence claims rest on full-text search of both documents with two extractors (pypdf and pdfminer, per the session-5 lesson that pypdf can drop text)** for checksum, md5, sha, hash, signature, signed, authentic, tamper, integrity, provenance, falsif, manipulat and watermark; every hit was a false positive ('designed', 'an agreement signed', 'spectral signatures', 'manipulate ... for a given large AOI'). **Every quotation was machine-checked against the pdfminer extraction.** The Pléiades Neo user guide is behind a contact form on Airbus's site and was not read. Fixed PDFs, so no web snapshot is needed."
relevance: "PC-49, Earth-observation providers (owed since session 5: Vantor and Airbus). Airbus is one of the two largest commercial very-high-resolution optical providers. Read beside [[planet-imagery-product-specifications-2023]]: neither provider documents any way for a buyer, or a court, to check that an image is unaltered."
parents: [planet-imagery-product-specifications-2023]
children: []
cite_authors: "Airbus Defence and Space"
cite_year: 2021
cite_title: "Pléiades imagery user guide"
cite_publisher: "Airbus Defence and Space"
cite_url: "https://storage.googleapis.com/p-ssp-iep-prod-8ff-strapi-uploads/210415_Airbus_Pleiades_Imagery_user_guide_be12b8f35b/210415_Airbus_Pleiades_Imagery_user_guide_be12b8f35b.pdf"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# Airbus: Pléiades Imagery User Guide (2021) and OneAtlas white paper (2026)

## Summary

**Airbus Defence and Space sells very-high-resolution optical satellite imagery from its Pléiades, Pléiades Neo and SPOT satellites.** The user guide is the customer manual for Pléiades products: ordering, delivery and the DIMAP V2 file format. The white paper describes the cloud processing chain behind its OneAtlas platform. Read for one question: what can a buyer check about an image they receive?

## Key claims (with quotes)

**1. Delivery by many channels, with no integrity check described.** *"There are various delivery methods to choose from: FTP, DVD, Hard Drive, or Flash Drive."* Streaming is also offered. *"Pléiades products are delivered in DIMAP V2 format."* The delivery note is descriptive: *"In the delivery PDF file, you will find general technical information of the product such as acquisition angles, band information, coordinate system, and histograms."* **Neither document names a checksum, hash or signature for any delivered file** (see `epistemic_status`). The support path for a suspect image is a help desk, for users who *"think your image does not look right"*.

**2. Rich lineage, explicitly incomplete.** The DIMAP V2 product includes a lineage directory and a processing metadata file, which *"describes the processing steps and the ground image processing parameters (GIPP) files activated during the process from the archiving system to standard level production. Downstream steps might not be documented."* Ground and height source files record the reference data used to "reset" image location; a ground source file *"is not supplied for products with no reset applied (native location of the sensor data)."*

**3. A long processing chain, now in the cloud.** *"Airbus redesigned its ground segment, moving Pléiades Neo, Pléiades and SPOT optical image archiving and processing to the cloud."* and *"This essentially connects the satellites directly to the cloud where raw imagery is ready for real-time processing of orders placed from anywhere in the world."* Streamed views are processed on the fly: *"When OneAtlas customers stream data via WMS/WMTS image scenes online, they are seeing On-the-Fly Orthos, which means basic orthorectification has been applied to the raw data files in real time."* One option is lossy by design: of the display product, *"This conversion is non-reversible."*

## Relevance to indelible

⭐⭐ **Lineage is documented; integrity is not.** Airbus records which processing steps and reference data produced an image (Key claim 2), which is more provenance than most vendors in this cluster give. **But the lineage is unsigned metadata delivered beside the image, it admits that downstream steps may be missing, and nothing binds it to the pixels** (our reading). A buyer can read what Airbus says happened; they cannot check it.

⭐ **Every delivered image is already processed, and the processing is real-time and cloud-based** (Key claim 3). For a satellite image used as evidence of a building, a ship or a burned village, **the question is not whether it was processed but whether anyone can verify what was done**; Airbus's documents give no mechanism. With Planet ([[planet-imagery-product-specifications-2023]]) and the satellite-forgery literature ([[zhao-deep-fake-geography-cagis-2021]], [[ding-satellite-image-forgery-forensics-survey-air-2024]]), this extends the corpus finding that **no major EO provider documents signed imagery**, now on two providers' primaries rather than searches.

⛔ **What it is NOT evidence for.** Not evidence that Airbus's internal systems lack integrity controls; only that the customer documentation read describes none. Not the Pléiades Neo user guide (gated), the DIMAP V2 specification itself, or Airbus's API documentation.

**R-CON use (sources only, attributed).** *Said, by Airbus's Pléiades Imagery User Guide:* products are delivered by FTP, DVD, hard drive or flash drive in DIMAP V2, with a processing lineage file in which "Downstream steps might not be documented". *Our reading:* neither Airbus document read describes a checksum, hash or signature on delivered imagery.

## Open questions

- **The Pléiades Neo user guide** (gated behind a contact form). Unread.
- **The DIMAP V2 specification and the OneAtlas API**: do they carry checksums for downloads? Not read.
- **Vantor (formerly Maxar)**: its *Delivery and Platform Usage Policy* (v C10-01-25) was read and says nothing on integrity; its product specifications are available only by email request and were dropped (see tracker PC-49).

## Child links to follow

- Airbus, *Pléiades Neo User Guide* (gated).
- Airbus OneAtlas API documentation.

```refs
- key: airbus-oneatlas-imagery-data-processing-2026
  authors: Airbus Defence and Space
  title: OneAtlas imagery and data processing: Optical satellite image processing in the cloud
  year: 2026
  url: https://storage.googleapis.com/p-ssp-iep-prod-8ff-strapi-uploads/Airbus_One_Atlas_White_Paper_29_06_2026_low02_ae76bc6a41/Airbus_One_Atlas_White_Paper_29_06_2026_low02_ae76bc6a41.pdf
  type: report
  status: agent-verified
```
