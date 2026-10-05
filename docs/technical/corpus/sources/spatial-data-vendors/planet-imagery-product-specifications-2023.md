---
node: planet-imagery-product-specifications-2023
cluster: spatial-data-vendors
themes: [earth-observation, capture-provenance, remote-sensing]
status: analyzed
title: "Planet, Imagery Product Specifications (December 2023), with the Data API reference: a 92-page specification of the PlanetScope and SkySat products that never mentions checksums, hashes, signatures, authenticity, provenance or tamper evidence; the API reference lists an undescribed md5_digest field for asset types"
author: "Planet Labs PBC"
url: https://earth.esa.int/eogateway/documents/d/earth-online/planet-combined-imagery-product-specs
source_type: report
date_published: 2023-12-01
date_captured: 2026-10-04
epistemic_status: "**Two vendor documents, used mainly as evidence of what is not said.** (1) *Planet Imagery Product Specifications*, dated December 2023 on its cover, 92 pages, the copy hosted on ESA's Earth Online gateway (Planet is an ESA Third Party Mission); extracted with pypdf (23,413 words; sha256 of the PDF begins `71c88f1c038aaa0d`). `date_published` is set to the first of the cover month. **Read in its structure (contents, overview, metadata and product-attribute sections) and searched in full** for checksum, MD5, SHA, hash, authentic, integrity, tamper, signature, signed by, provenance, chain of custody, verif and crypt: **no hit in an integrity sense** (seven 'integr' hits are all 'integration'; 'unsigned' appears only as a data type). (2) The Planet Data API reference (docs.planet.com, fetched 4 October; sha256 of the HTML begins `df0b66c72e32e3cb`), searched for md5, checksum, digest and integrity. ⚠ **Absence in two documents is not absence in the company**: Planet may describe integrity measures elsewhere (contracts, delivery systems, other docs); the claim here is bounded to these documents. ⚠ The Data API reference has a Wayback capture (20260920021704), unqualified (HTTP 429); the specification is a fixed PDF. Earlier searches for any Earth-observation provider (Planet, Maxar/Vantor, Airbus) announcing signed or C2PA-credentialed imagery found none; per tracker rule, two failed searches are not evidence of absence, which is why this node rests on Planet's own documents."
relevance: "PC-49, the Earth-observation half. Satellite imagery is the reference investigators use to check other images, and is widely treated as hard to fake. This node records that one of the two largest commercial providers' product specification offers a buyer no way to verify that an image is authentic or unaltered."
parents: []
children: []
cite_authors: "Planet Labs PBC"
cite_year: 2023
cite_title: "Planet imagery product specifications"
cite_publisher: "Planet Labs PBC"
cite_url: "https://earth.esa.int/eogateway/documents/d/earth-online/planet-combined-imagery-product-specs"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# Planet Imagery Product Specifications (December 2023), with the Data API Reference

## Summary

**Planet operates the largest fleet of Earth-imaging satellites (PlanetScope) and a high-resolution fleet (SkySat).** Its product specification describes the satellites, sensors, processing levels, file formats and metadata of every product a customer can buy. Read for one question: does the buyer get any means to verify that an image is authentic and unaltered?

## Key claims (with quotes)

**1. The specification's scope.** Its contents run from *"SATELLITE CONSTELLATION AND SENSOR OVERVIEW"* through processing, product attributes and metadata for PlanetScope and SkySat products (contents, PDF p. 2; section 2 begins on PDF p. 11). Metadata describes acquisition and processing (time, geometry, sensor, cloud cover), the facts an analyst needs to use an image.

**2. Silence on integrity.** **The specification contains no checksum, hash, digital signature, authenticity statement, provenance record or tamper-evidence mechanism.** A full-text search of the extraction finds none of those terms in any integrity sense (see `epistemic_status` for the exact terms). **This is an absence finding, bounded to this document.**

**3. One undescribed digest field in the API.** The Data API reference's response samples for listing and getting asset types include a field *"md5_digest"* with type "string"; the pages read do not say what it is a digest of or how a customer should use it. ⚠ **MD5 detects accidental corruption, but it is no longer considered collision-resistant, and a digest served by the same party that serves the file cannot show the file is authentic** (general cryptographic knowledge, our addition).

## Relevance to indelible

⭐⭐ **The reference layer has no seal.** Investigators verify ground photos and claims against satellite imagery because it is "hard to fake" ([[npr-google-earth-ai-satellite-images-2026]], quoting Bellingcat). **This specification shows that for one major provider, that trust rests on the provider's reputation and the difficulty of building a satellite, not on anything a recipient can check**: no signature on the image, no published hash, no provenance record (our reading of Key claims 2 and 3). Once an image leaves the provider, a copy carries no proof of where it came from.

⭐ **Consistent with the forgery literature.** [[zhao-deep-fake-geography-cagis-2021]] and [[ding-satellite-image-forgery-forensics-survey-air-2024]] treat fake satellite imagery as a detection problem after the fact; this node is the other half of why: nothing at the source makes authenticity checkable.

⛔ **What it is NOT evidence for.** Not evidence that Planet has no integrity controls internally or in delivery; not evidence about Maxar/Vantor, Airbus or others (unread). Not evidence that any Planet image has been faked.

**R-CON use (sources only).** *Shown:* Planet's December 2023 product specification describes its imagery products without any checksum, signature, authenticity or provenance mechanism; its API reference lists an undescribed `md5_digest` field. *Not shown:* anything about other providers.

## Open questions

- **Maxar/Vantor and Airbus product documentation**, read the same way, to see whether the silence is industry-wide.
- **What `md5_digest` covers**, from Planet's narrative docs or support.
- **Whether any EO provider signs imagery** (C2PA or otherwise). Not found in searches on 4 October.

## Child links to follow

- Vantor (formerly Maxar) product and delivery documentation.
