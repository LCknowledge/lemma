---
node: skydio-evidence-integrity-claims-2025
cluster: spatial-data-vendors
themes: [capture-provenance, trust-in-function-not-org, anchor-vs-reach]
status: analyzed
title: "Skydio, Security Trust Center and CJIS 6.0 post (2025): the US drone maker for police and public safety claims each capture is SHA-256 hashed 'at the point of capture and verified in Skydio Cloud, ensuring a courtroom-defensible chain of custody'; the pages describe a hash checked by the vendor, not a device signature anyone else can verify, and most of what they describe is encryption, which protects secrecy, not authenticity"
author: "Skydio, Inc."
url: https://www.skydio.com/security-trust-center
source_type: org-site
date_published: 2025-09-08
date_captured: 2026-10-04
epistemic_status: "**A vendor's own marketing and trust pages: an interested party describing its own products.** Two pages read in full: the Security Trust Center (undated; 1,295 words as extracted) and the blog post 'How Skydio Exceeds CJIS 6.0 Compliance for Public Safety Drone Operations' (dated 8 September 2025; 1,138 words), fetched with curl and extracted locally (sha256 prefixes of the HTML: Trust Center `d0ee7bb9e09f6796`, blog post `853fd8b6e581b2ac`, DFR Command `a3ed8af60c796790`). A third page, DFR Command, was read for its single chain-of-custody sentence. `date_published` is the blog post's date. **Every quotation below was machine-checked against the local extraction.** ⚠ **Third-party snapshots exist but are not qualified**: Wayback captures 20261002163323 (Trust Center) and 20261002163335 (blog post) were found through the availability API, but fetching them returned HTTP 429, so the qualifying test (searching the snapshot for the quoted text) was not run. **`cite_archived` stays empty until it is.** ⚠ Nothing here is independently verified; the FIPS certificate number (#5006) is checkable at NIST and was not checked."
relevance: "PC-49. A drone maker that markets evidentiary integrity explicitly, to police, which makes it the right test of what such a claim means in practice. Pairs with [[dji-drone-security-white-paper-v3-1-2025]], which makes no such claim for recorded media."
parents: []
children: []
cite_authors: "Skydio"
cite_year: 2025
cite_title: "How Skydio exceeds CJIS 6.0 compliance for public safety drone operations"
cite_container: "Skydio blog"
cite_url: "https://www.skydio.com/blog/skydio-cjis-compliance"
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# Skydio: Security Trust Center and CJIS 6.0 Compliance Post (2025)

## Summary

**Skydio, a US maker of autonomous drones sold heavily to police ("drone as first responder") and defense, describes how it protects drone video used as evidence.** CJIS is the FBI's Criminal Justice Information Services security policy, which governs systems holding criminal-justice data. Read for one question: what exactly is claimed about the integrity of what the drone captures, and who can check it?

## Key claims (with quotes)

**1. Hash at capture, verified by the vendor.** Trust Center: *"Evidence Integrity — Each capture is hashed with SHA256 at the point of capture and verified in Skydio Cloud, ensuring a courtroom-defensible chain of custody."* The blog post, describing work with agencies such as the NYPD: *"we built enhancements such as SHA256 hashing at the point of capture and integrity verification in Skydio Cloud. These capabilities deliver cryptographic chain-of-custody transparency that helps ensure evidentiary defensibility if footage is challenged in court."* *(Em dashes are the source's.)*

**2. Hand-off to an evidence system.** *"This includes workflows like concatenated SHA256 uploads to Axon Evidence, ensuring data integrity across every evidence transfer."* (blog). DFR Command: *"Flight media uploads automatically into supported digital evidence-management systems such as Axon Evidence, with a clear chain of custody."*

**3. Most of the security described is encryption.** FIPS 140-3 validated encryption *"across all data states: in transit, at rest, and during processing"*; SD-card encryption with keys held off the drone; TPM key storage in the dock (blog). Firmware updates are signed: *"all firmware/software updates are digitally signed and verified before installation."* (Trust Center).

**4. Independent review is of compliance, not of the evidence claim.** The CJIS controls were assessed by a FedRAMP-accredited third-party assessor; the blog notes that *"CJIS 6.0 remains a self-attestation framework"*.

## Relevance to indelible

⭐⭐ **A hash is not a signature, and "verified in Skydio Cloud" means verified by Skydio.** A SHA-256 hash taken at capture lets someone detect later changes **only if they can trust the hash value itself**. The pages do not say the hash is signed with a key held in the drone, published to a party outside Skydio, or checkable by a defendant or court without going through Skydio's cloud. **As described, the chain of custody runs through the vendor**: it proves that the file Skydio holds matches the hash Skydio recorded (our reading of Key claim 1). That is a real improvement over no hash, and it is the anchor-versus-reach problem in its plainest form.

⭐ **The marketing word is "courtroom-defensible"; the mechanism is not described in enough detail to test.** The pages do not say what is hashed (the encoded file, the sensor output, the telemetry), whether the drone's position data is authenticated, or how the hash would survive a spoofed GNSS fix ([[kerns-uav-capture-gps-spoofing-jfr-2014]]). **Silent, in the pages read:** device signatures, C2PA or any open format, third-party verification, and sensor-level authenticity.

⭐ **Encryption is the bulk of the offer.** As with DJI, most of what is described protects data from being read, not from being misrepresented.

⛔ **What it is NOT evidence for.** Not evidence that Skydio's system is weak or strong in practice: the pages describe it too thinly to judge. Not evidence about any court's acceptance of Skydio footage.

**R-CON use (sources only, attributed).** *Said, by Skydio (2025):* captures are SHA-256 hashed at the point of capture and verified in Skydio Cloud, described as a "courtroom-defensible chain of custody". *Not said, in the pages read:* that the hash is signed by the device or verifiable by anyone other than Skydio.

## Open questions

- **Skydio's technical documentation** for the hashing workflow, if public: what is hashed, where the hash is stored, whether it is signed.
- **Qualify the two Wayback captures** (Steward unblock; HTTP 429 here).
- **NIST CMVP certificate #5006**, to confirm the FIPS claim.

## Child links to follow

- Axon Evidence's own documentation of hash verification on ingest.
