---
node: leica-rtc360-data-security-signing
cluster: spatial-data-vendors
themes: [capture-provenance, anchor-vs-reach, trust-in-function-not-org]
status: analyzed
title: "Leica Geosystems, RTC360 Data Security (2023 onward) and US Patent 12,278,908 (2025): the forensic laser scanner hashes every scan with SHA3-256 and signs the job 'with an authentic device signature', verified in Leica's own processing software; the patent describes a chain of signatures from scanner to aggregator to editor, but its first claim places the scanner's private key off the scanner, in an off-system service that signs hashes the scanner sends"
author: "Leica Geosystems (product pages; Peter Glück, Product Manager); patent inventors Gregory Charles Walsh and Daniel Marty, assignee Leica Geosystems AG"
url: https://leica-geosystems.com/en-us/industries/public-safety-security-and-forensics/solutions/software-for-public-safety/data-security
source_type: org-site
date_published: 2023-01-01
date_captured: 2026-10-04
epistemic_status: "**Vendor documentation plus a granted patent; the patent shows a design Leica claims, not what ships.** (1) Leica 'Data Security' page, (2) 'Expert Insight: Peter Glueck. The RTC360's Data Security and the lifecycle of a court case', (3) 'The Data Security Workflow' tutorial, and (4) the public-safety software page: **leica-geosystems.com refused direct connections from this environment, so all four were read through the r.jina.ai reader, which returns page text verbatim** (sha256 of the reader output: data-security page `7a3f11e545bc53c5`, Glück article `323d1a6c0cfae325`, workflow `b4a45417cdd56f40`, software page `46e1965ec91ab4b7`); this is our copy via a third-party fetcher, not a snapshot. The pages are undated; the workflow tutorial names 'Cyclone REGISTER 360 PLUS version 2023', so `date_published` is set to 2023 as an approximation. (5) **US 12,278,908 B2**, 'Laser scanner configured to generate a digital chain of custody', filed 19 August 2022, granted 15 April 2025, read from Google Patents (sha256 of the HTML begins `89614abee0e570a6`): abstract, description and claims 1 to 5 read in full; claims 6 to 17 not read. **Every quotation below was machine-checked against the local extractions.** ⚠ The Leica white paper on data security (behind a registration form) and the videos were not read."
relevance: "PC-49, digital-twin and reality-capture vendors (Steward, 4 October). The most developed capture-to-court signing design in the corpus from a scanner maker, and the clearest case of a vendor deciding where the device's key lives."
parents: []
children: []
cite_authors: "Leica Geosystems"
cite_year: 2023
cite_title: "Data security: Digital signature to authenticate laser scanning data in Cyclone REGISTER 360 PLUS"
cite_publisher: "Leica Geosystems"
cite_url: "https://leica-geosystems.com/en-us/industries/public-safety-security-and-forensics/solutions/software-for-public-safety/data-security"
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# Leica Geosystems: RTC360 Data Security, and US Patent 12,278,908

## Summary

**Leica's RTC360 is a terrestrial laser scanner sold to police and fire investigators; Cyclone REGISTER 360 PLUS is its office software for combining scans into a 3D model.** Since its 2023 software release, Leica offers a "Data Security" feature that hashes and signs scan jobs in the field and verifies them on import. Leica also holds a patent on a fuller design, a chain of signatures through every processing step. Read for: what is signed, by which key, where that key lives, and who can verify.

## Key claims (with quotes)

**1. What ships: hash every scan, sign the job.** The feature has *"two main components"*: *"Initiate an independent, unique hash (an alphanumeric string) of every scan or piece of data added to the job."* and *"Allow users to “sign” or “hash” the job with an authentic device signature (Public Private Key) upon completion."* *"The hashing is done with the SHA3-256 protocol, allowing for easy verification of the hash values with open-source apps for transparency."* Adding scans after signing *"would require the user to re-sign the files."*

**2. Verification is in Leica's software.** *"REGISTER 360 PLUS provides built-in verification and reporting."* The hash can be recomputed by anyone: *"Each scan signature can be independently verified by hashing the file with any SHA3-256 hash generator."* ⚠ **That sentence checks a hash, not a signature.** No open signature-verification path or published key is described in the pages read.

**3. The credential is installed from the office software.** The tutorial's step 2: *"Connect your scanner to Leica Cyclone REGISTER 360 PLUS to install your Digital Signature"*; the feature *"must be installed on the RTC360 by connecting to Cyclone REGISTER 360 PLUS"*. Where the private key is generated and held is not stated.

**4. What it is said to prove.** The product manager: the workflow *"enables prosecutors to easily argue and demonstrate that the same data shown in court **is** the original data taken in the field"*. *(Bold is the source's, rendered as markdown.)* ⚠ **What it can show is that imported raw files match what was signed**; whether the processed model shown in court can be traced back to them is not described for the shipping product.

**5. Claims that overstate.** *"Another way is to encrypt the digital files so that data integrity can be verified and authenticated in a court of law."* (encryption does not provide integrity verification by itself; our addition), and *"Our Data Security protocol has proven to be the best practice for digital evidence handling."* (no evidence given). The Glück article repeats the collision overstatement: the hash *"creates a digital fingerprint that cannot be applied to two distinct files"*.

**6. The patent's design: a chain of signatures.** US 12,278,908 describes a scanner with *"a first private key that uniquely corresponds to the laser scanner"*, a scan-data aggregator that verifies the scanner's signature and signs the combined data with its own key, and editors that sign their changes: *"the signed dataset 235 may be a nested file that includes preserved versions of past data object and digital signature revisions made by other users"*. Public keys may be carried in X.509 certificates checked against a root certificate. The aggregator need not keep the raw scans, only a verification report and a link.

**7. But claim 1 keeps the scanner's key off the scanner.** Claim 1 requires that *"the first private key corresponding to the laser scanner is located in an off-system data storage and is not stored locally on the laser scanner"* and that *"the first digital signature is generated by and received from a computer system associated with the off-system data storage that digitally signs hashes provided by the laser scanner using the first private key."* The description frames this service as a *"digital notary service"* with multi-factor log-in that records who signed and when. **As claimed, a valid signature shows that a hash was submitted to the notary under that scanner's identity; it does not show that the scanner's hardware computed the hash** (our reading).

## Relevance to indelible

⭐⭐ **The design question is where the device's key lives, and the patent answers "not in the device."** A key held in a cloud notary gives an accountable log of who signed what and when, which a key in the device does not. It also means the signature attests to an account and a submission, not to a measurement made by a specific piece of hardware. **The two properties pull against each other, and this patent chose the account** (our reading of Key claim 7). Compare [[skydio-evidence-integrity-claims-2025]] (vendor cloud verifies a hash) and [[dji-drone-security-white-paper-v3-1-2025]] (device keys protect the vendor's control path, not recorded media).

⭐ **A chain through processing is designed, not yet shown shipping.** Unlike FARO ([[faro-scan-digital-signature-hashing]]), whose signature is stripped at processing, Leica's patent describes signatures nested through aggregation and editing (Key claim 6). **The product pages describe only field signing and import verification**; whether the chained design ships is not shown in the sources read.

⭐ **The verifier is the vendor's software.** Anyone can recompute a SHA3-256 hash; verifying the signature runs through Leica's software (Key claim 2).

⛔ **What it is NOT evidence for.** Not evidence of how the shipping product manages keys. Not evidence that the patent's claims are implemented. Not an independent assessment.

**R-CON use (sources only, attributed).** *Said, by Leica:* RTC360 scans are SHA3-256 hashed and the job signed with a device signature, verified in Cyclone REGISTER 360 PLUS. *Patent (Leica, 2025):* a chain of signatures from scanner to aggregator to editor, with the scanner's private key held in an off-system notary service.

## Open questions

- **Where the shipping RTC360's signing key is generated and stored.** Unstated.
- **Leica's data-security white paper** (registration required). Unread.
- **Patent claims 6 to 17**, and the European and Chinese family members (EP4325771A1, CN117592115A). Unread.

## Child links to follow

- NIJ / FTCoE, *Guidelines for the Use of Terrestrial LiDAR Scanners in Criminal Justice Applications*.
