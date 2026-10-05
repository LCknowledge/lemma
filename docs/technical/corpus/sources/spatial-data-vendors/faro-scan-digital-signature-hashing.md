---
node: faro-scan-digital-signature-hashing
cluster: spatial-data-vendors
themes: [capture-provenance, anchor-vs-reach, trust-in-function-not-org]
status: analyzed
title: "FARO, Digital Signature and the Scan Verification Tool (2018 announcement; knowledge-base article, tool v2.2.0 of April 2022): forensic laser scanners hash every raw scan at capture by default (SHA-256) and, with newer firmware, sign it (RSA), verifiable with a free tool against a default FARO public key; the signature covers raw scans only and is removed when the processing software saves revisions, and the tool's manual check accepts a hash on its first five characters"
author: "FARO Technologies"
url: https://knowledge.faro.com/Hardware/Focus/Focus/FARO_Scan_Verification_Tool_-_Digital_Hashing
source_type: org-site
date_published: 2022-04-12
date_captured: 2026-10-04
epistemic_status: "**A vendor's own documentation: an interested party describing its own product.** Two sources read in full. (1) FARO Knowledge Base, 'FARO Scan Verification Tool - Digital Hashing' (undated page; the tool and manual listed as version 2.2.0 of 12 April 2022, which is used as `date_published`), fetched with curl and extracted locally (2,896 words with navigation; sha256 of the HTML begins `8475800f8fdeef91`). (2) FARO's press release of 6 November 2018, 'FARO announces DIGITAL SIGNATURE, new security feature for evidence', **as republished by the reseller Laserscanning Europe** with a source link to faro.com (669 words; sha256 of the HTML begins `0313fccb425d41e4`); FARO's own copy was not fetched. **Every quotation below was machine-checked against the local extractions.** ⚠ **The Scan Verification Tool and its manual were not downloaded or tested**; the claims are FARO's descriptions. ⚠ **No third-party snapshot sought** (Wayback 429 throughout the session). ⚠ US 12,278,908 ('Laser scanner configured to generate a digital chain of custody'), which a search engine listed under FARO, **is Leica Geosystems' patent**, not FARO's; see [[leica-rtc360-data-security-signing]]."
relevance: "PC-49, digital-twin and reality-capture vendors (Steward, 4 October). The forensic laser-scanner market is the one reality-capture segment that has shipped capture-time integrity. FARO is a market leader, and its documentation shows both what was built and where it stops."
parents: []
children: []
cite_authors: "FARO Technologies"
cite_year: 2022
cite_title: "FARO Scan Verification Tool - Digital hashing"
cite_container: "FARO Knowledge Base"
cite_url: "https://knowledge.faro.com/Hardware/Focus/Focus/FARO_Scan_Verification_Tool_-_Digital_Hashing"
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# FARO: Digital Signature and the Scan Verification Tool

## Summary

**FARO makes the Focus terrestrial laser scanners widely used by police for crime and crash scenes.** Since 2018 its scanners hash each raw scan at capture so that a later copy can be checked against it; newer firmware also signs scans. Read for one question: what exactly can a court or a defendant verify, and against whom?

## Key claims (with quotes)

**1. Hash at capture, by default.** *"FARO scanners automatically calculate a hash value for the data every time a scan is captured. This feature is enabled by default and no setup is required, so there is no way for a user to forget to hash the data."* Algorithm: *"FARO uses the SHA-2 hashing algorithm with a signature width of 256 bit."* Listed models include the Focus Premium, Focus Core, Focus S and M, ScanPlan and Freestyle 2.

**2. Signatures, with newer firmware.** *"With the latest firmware updates, FARO scanners now digitally sign scans to make it possible to detect if a scan has been modified after its creation."* Verification uses a FARO-supplied key: *"On startup, the default public key for RSA signature verification, installed together with the tool, is loaded."* A project lacking the file *"SHA256SUM"* is not signed; signing requires Focus firmware 6.3.0 or later and ScanPlan 2019.0 or later. ⚠ **Whether each scanner has its own key, or all share one FARO key, is not stated**; the default single public key is consistent with a vendor-wide key but does not prove it.

**3. The signature does not survive processing.** *"The Scan Verification Tool only compares the original, raw scan data. If the scan data is registered and filters applied in SCENE software, the SCENE project would have a different hash value."* And: *"SCENE removes the signatures when saving into the " revisions" folder."* *(Spacing inside the quotation marks is the source's.)* After processing, integrity rests on *"The revision history maintained by SCENE software"*, which is not described as signed.

**4. A weak manual check.** For manually entered hashes: *"If you clear the field or enter the first five correct values, the project will be marked as verified."* **Five hexadecimal characters is 20 bits; an empty field also passes.** The page adds that the report shows which characters were entered.

**5. Claims that overstate hashing.** *"Since no two electronic files can have the same hash value, it is like a secure signature or fingerprint for that data."* and *"Not only can the hash value be used to identify the specific data, it also guarantees the authenticity of the original data set."* ⚠ **Hash collisions exist in principle (they are infeasible to find for SHA-256, which is the true claim), and a hash alone shows a file is unchanged since the hash was taken, not who or what produced it** (general cryptographic knowledge, our addition). The 2018 release likewise describes hashing as *"encrypted security"* and a hashed scan as digitally *"signed"* in quotation marks, before real signatures shipped.

**6. The legal hook.** The page cites the 2017 amendment to US Federal Rule of Evidence 902, under which data copied from electronic devices are *"ordinarily authenticated by “hash value.”"* *(As quoted by FARO; the rule's text was not read here.)*

## Relevance to indelible

⭐⭐ **Capture-time integrity exists in reality capture, and stops at the first processing step.** FARO hashes and signs raw scans, but a court sees a registered, filtered, annotated model; the signature is removed when SCENE saves revisions (Key claim 3). **What reaches the courtroom is protected by a revision history, not by the capture signature** (our reading). This is the same break [[c2pa-content-credentials]] and the capture-provenance nodes keep meeting: a signature on the raw capture does not carry through edits.

⭐ **Verification is anchored in the vendor.** The tool checks signatures against a FARO public key shipped with FARO's tool (Key claim 2). That is a real improvement over hash-only schemes ([[skydio-evidence-integrity-claims-2025]]), and still a trust anchor in one company.

⭐ **Marketing language outruns the mechanism** (Key claims 4 and 5): "guarantees the authenticity", a five-character match, "encrypted security". For evidence, the words matter, because a court may take them at face value.

⛔ **What it is NOT evidence for.** Not a test of the tool. Not evidence about FARO's key management, which is undescribed. Not evidence that any court has accepted or rejected FARO verification.

**R-CON use (sources only, attributed).** *Said, by FARO:* raw scans are SHA-256 hashed at capture by default and, with newer firmware, RSA-signed, verifiable with a free tool against a default FARO public key; processed SCENE projects drop the signature.

## Open questions

- **Per-device or vendor-wide signing key.** Unstated.
- **The Scan Verification Tool manual** (v2.2.0). Not read.
- **Whether SCENE's revision history is itself signed or tamper-evident.** Unstated.

## Child links to follow

- NIJ / FTCoE, *Guidelines for the Use of Terrestrial LiDAR Scanners in Criminal Justice Applications* (cited by Leica).
- Federal Rule of Evidence 902(13)-(14), the 2017 amendments.
