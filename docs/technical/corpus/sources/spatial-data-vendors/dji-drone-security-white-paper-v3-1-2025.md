---
node: dji-drone-security-white-paper-v3-1-2025
cluster: spatial-data-vendors
themes: [capture-provenance, gnss, trust-in-function-not-org, threat-models]
status: analyzed
title: "DJI Drone Security White Paper v3.1 (2025): signs and verifies what DJI sends to the drone (firmware, the no-fly-zone database, unlock certificates, and GNSS data on its way from the GNSS module to the flight controller), but describes what the drone records, its flight logs, photos and video, as encrypted or optionally access-protected, never as signed"
author: "DJI (SZ DJI Technology Co., Ltd.)"
url: https://www.dji.com/trust-center/resource/white-paper
source_type: report
date_published: 2025-06-13
date_captured: 2026-10-04
epistemic_status: "**A vendor's own security white paper: an interested party describing its own products.** Version 3.1, 79 pages, PDF linked from DJI's Trust Center page and served from DJI's CDN; `date_published` is the PDF's creation date (13 June 2025), consistent with press coverage of a June 2025 release. **Scoped read, per the Steward's ruling of 4 October:** the front matter and contents (pp. 1-5), the firmware-security section (pp. 15-17), the data-types table and data walkthrough (pp. 29-31), the DJI Terra section (p. 42) and the geofence section (pp. 61-62), plus a full-text search of the extraction for signing, integrity, tamper, authenticity, hash, watermark, provenance, GNSS, photo, video and metadata. Extracted twice: pypdf (14,263 words) and pdfminer (17,025 words once the PDF's U+FEFF word separators are read as spaces; pypdf silently dropped the runs of text that use them). sha256 of the PDF begins `49534f863d6efc79`. **Absence claims rest on a search of the complete pdfminer text**, paragraph by paragraph, for any passage mentioning photos, video, media or flight logs together with signing, hashing, integrity, tampering, watermarking or authenticity: the only hit says TrustZone is used to encrypt flight logs. **Every quotation below was machine-checked against the extracted text and pinpointed to its page.** ⚠ **Nothing here is independently verified**: these are DJI's statements of design. A Wayback capture of the PDF exists (20260205165158) but was not fetched (HTTP 429); a PDF is a fixed document, so the local extraction carries the quotations."
relevance: "PC-49. The largest civilian drone maker's own statement of what it protects. It answers the PC-49 question directly for drones: integrity protection is applied to the vendor's control of the aircraft, not to the evidence the aircraft produces."
parents: []
children: []
cite_authors: "DJI"
cite_year: 2025
cite_title: "DJI drone security white paper (Version 3.1)"
cite_publisher: "SZ DJI Technology Co., Ltd."
cite_url: "https://www.dji.com/trust-center/resource/white-paper"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# DJI Drone Security White Paper, Version 3.1 (2025)

## Summary

**DJI's description of the security of its drones, apps and cloud services**, published on its Trust Center. Its stated purpose: *"This paper outlines key systems in our drones and the security measures DJI has implemented to bolster security, enhance privacy controls, and protect the integrity of user data."* (p. 2). Read for one question: what does DJI cryptographically protect, and what does it leave unprotected?

## Key claims (with quotes)

**1. What DJI sends to the drone is signed.** Firmware: *"For every step in the boot process, the firmware is encrypted and signed by DJI to ensure its"* confidentiality and integrity (p. 15), with a secure boot chain (pp. 15-16); update packages: *"The firmware is encrypted and signed by DJI"* (p. 30). The no-fly-zone (GEO Zone) database: *"The GEO Zone database is protected using a combination of encryption and signing."* (p. 30), and *"DJI signs the database to ensure the integrity of corresponding information."* (p. 61). Unlock certificates are signed and verified against the aircraft's position and serial number (p. 62).

**2. GNSS data is signed, inside the aircraft.** *"The GNSS information sent from the GNSS module is signed to prevent man-in-the-middle attacks and GNSS module replacement."* (p. 61), and *"The latest flight control functions perform signature verification in a trusted execution environment"* (p. 61). ⚠ **What this protects is the wire between the drone's own GNSS receiver and its flight controller**, against a swapped module or an interposed device. **It does not and cannot authenticate the satellite signals the receiver hears**: a spoofed GNSS signal (see [[kerns-uav-capture-gps-spoofing-jfr-2014]]) would be received, signed and accepted. The paper does not claim otherwise; press summaries that say "all GNSS data is signed" are easy to over-read (our reading).

**3. What the drone records is encrypted or access-protected, not described as signed.** In the paper's own table of drone data types (pp. 29-30): flight logs (*"Sensor data, GNSS information, and user control data during flight"*) are encrypted on export or on the SD card; for photos and video, *"If media data encryption function is enabled, a secure code is required to access media data."* (p. 30). **No row of the table, and no passage anywhere in the paper (complete-text search, see `epistemic_status`), describes flight logs, photos or video as signed, hashed or otherwise integrity-protected for later verification.** The one integrity-adjacent mention of recorded data is that TrustZone *encrypts* flight logs (p. 12). DJI FlightHub 2, its cloud fleet service, lists *watermarking* among its data-management measures (p. 56) without saying what is watermarked or why. Encryption keeps outsiders from reading the data; it does not let a third party check that a given photo or log came unaltered from a given aircraft.

**4. Photogrammetry stays local.** For DJI Terra, its 3D-reconstruction software: *"source data - such as photos, videos, LiDAR point clouds, and location information—stays on the device and is never uploaded to DJI servers."* (p. 42). A privacy and sovereignty claim; the section read says nothing about the integrity or provenance of reconstructions. *(The em dash is the source's.)*

## Relevance to indelible

⭐⭐ **Integrity flows one way.** DJI signs what it sends to the aircraft (its rules, its code, its geofence) and verifies it in a trusted execution environment, so the technology for device-bound signing is present on the aircraft. **It is applied to the vendor's control of the drone, not to the evidence the drone produces.** For anyone who must later rely on a DJI photo, video or flight log, the white paper offers confidentiality, not verifiability (our reading of Key claims 1 to 3).

⭐ **A signed GNSS message is not an authenticated position.** Key claim 2 is a useful case for the threat model: a signature on data from the receiver proves the receiver sent it, not that the sky told the truth. Pairs with [[euspa-galileo-osnma-info-note-2021]], which is signal-level authentication.

⛔ **What it is NOT evidence for.** Not evidence of how the systems actually behave: a vendor's description, unaudited here. Not evidence that DJI media is unsigned in every product: the claim is that DJI's own security white paper does not say it is.

**R-CON use (sources only).** *Said, by DJI (2025):* firmware, the GEO Zone database and unlock certificates are signed; GNSS data from the module is signed and verified in a TEE; flight logs are encrypted, media optionally access-protected. *Not said, anywhere in the paper:* any signing or integrity protection of recorded media or logs.

## Open questions

- **What FlightHub 2's "watermarking" is** (p. 56). Unstated.
- **Independent audits the paper cites.** Not read.

## Child links to follow

- DJI's Trust Center audit reports, if public.
