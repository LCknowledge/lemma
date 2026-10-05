---
node: matterport-trust-center
cluster: spatial-data-vendors
themes: [capture-provenance, trust-in-function-not-org]
status: analyzed
title: "Matterport, Trust Center (undated, read 4 October 2026): the leading consumer and commercial 3D-capture ('digital twin') platform describes its security as encryption, AWS hosting, single sign-on, SOC 2 audits and availability, and says nothing about the integrity or authenticity of captures; 'integrity' appears only in the confidentiality-integrity-availability sense"
author: "Matterport, Inc."
url: https://matterport.com/trust
source_type: org-site
date_published: 2026-10-04
date_captured: 2026-10-04
epistemic_status: "**A vendor's trust page, used as evidence of what is not said.** Read in full (1,130 words as extracted, fetched with curl; sha256 of the HTML begins `99c086cec96d0e51`). The page is undated; `date_published` is set to the read date. Searched for authentic, integr, tamper, provenance, checksum, hash, signature, signed, chain of custody, evidence, court and legal: **no hit in a capture-integrity sense** ('integrity' once, in 'confidentiality, integrity, and availability'; 'signed' only in 'designed' and 'Sign In'; 'legal' only in privacy and contract contexts). ⚠ **Absence on one page is not absence in the company**: Matterport may describe capture integrity elsewhere (product documentation, enterprise contracts); the claim is bounded to this page. Third-party marketing found in search describes Matterport scans used in legal proceedings as time-stamped; that is not Matterport's claim here and was not used. ⚠ No snapshot sought (Wayback 429 throughout)."
relevance: "PC-49, digital-twin and reality-capture vendors (Steward, 4 October). The most widely used general 3D-capture platform, used for property, insurance and legal documentation, set against the forensic scanners ([[faro-scan-digital-signature-hashing]], [[leica-rtc360-data-security-signing]]) that do sign captures."
parents: []
children: []
cite_authors: "Matterport"
cite_year: 2026
cite_title: "Trust center"
cite_publisher: "Matterport, Inc."
cite_url: "https://matterport.com/trust"
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# Matterport Trust Center

## Summary

**Matterport sells cameras and an app that turn walk-throughs of buildings into navigable 3D models it calls digital twins, hosted in its cloud.** Its Trust Center is the company's public statement of how it protects customer data. Read for one question: does it say anything about whether a capture can be shown to be authentic and unaltered?

## Key claims (with quotes)

**1. Security is described as confidentiality and availability.** *"Matterport uses TLS protocol with 256-bit AES encryption to protect data in transit."*; *"All data is encrypted at rest within the databases."*; single sign-on via SAML 2.0; annual SOC 2 audits *"against SOC2’s Trust Principles of Security, Availability and Confidentiality."*; redundancy, disaster recovery and backups.

**2. "Integrity" appears once, in the IT-security triad.** Its security measures *"are designed to prevent the unauthorized access to personal data, and to ensure the ongoing confidentiality, integrity, and availability of Matterport’s products and services."*

**3. Silence on capture integrity.** **The page says nothing about hashing or signing captures, verifying that a model is unaltered, provenance, or evidentiary use.** (Absence finding, bounded to this page; see `epistemic_status`.)

## Relevance to indelible

⭐ **Two different meanings of "trust" in one market.** Forensic scanner makers sell verifiability of the capture; the general digital-twin platform sells protection of the customer's data. **Both are called security; only the first speaks to whether a model can be relied on as a record** (our reading). Users who take a general-platform twin into a dispute rely on the platform's custody, not on anything they can check.

⛔ **What it is NOT evidence for.** Not evidence that Matterport models are unreliable; not evidence about Matterport's internal practices; not evidence about other Matterport documents.

**R-CON use (sources only).** *Shown:* Matterport's Trust Center describes encryption, hosting, SSO, SOC 2 and availability, and does not address capture integrity or authenticity.

## Open questions

- **Matterport product documentation** on time-stamping, export formats and any integrity features. Not read.
