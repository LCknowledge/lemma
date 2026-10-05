---
node: buildingsmart-ifc-digital-application-authentication-2025
cluster: spatial-data-vendors
themes: [capture-provenance, anchor-vs-reach, trust-in-function-not-org]
status: analyzed
title: "buildingSMART International, IFC Validation Service, Digital Application Authentication (released 28 May 2025): software vendors sign the IFC building-model files their tools export, with certificates published in a public GitHub repository and signatures that can accumulate (vendor, then design firm, then the Validation Service); its stated purpose is narrow, to prove which tool produced a file, and it says nothing about whether a model matches the built world; revocation is not yet in place"
author: "buildingSMART International (IFC Validation Service team)"
url: https://buildingsmart.github.io/validate/ref/index.html
source_type: org-site
date_published: 2025-05-28
date_captured: 2026-10-04
epistemic_status: "**A standards body's own technical documentation.** Two sources read in full. (1) The Validation Service reference documentation, section 'Digital Application Authentication' (buildingsmart.github.io/validate/ref/index.html; fetched with curl, 2,527 words; sha256 of the HTML begins `3f7a0a33312a7591`). (2) The Validation Service page on buildingsmart.org, including its FAQ entry on the feature (**read through the r.jina.ai reader because the site returned HTTP 403 to direct requests**; sha256 of the reader output begins `6b6817893516b8d3`). `date_published` is the feature's stated first release (Validation Service v0.7.6, 28 May 2025). **Every quotation below was machine-checked against the local extractions.** ⚠ **The certificate repository was not inspected**, so how many vendors have actually enrolled is unknown. ⚠ The demonstration video was not watched. ⚠ No snapshot sought (Wayback 429 throughout)."
relevance: "PC-49, AEC and BIM digital twins (Steward, 4 October). IFC is the open, ISO-standardised format for exchanging building information models; this is the AEC industry's first standards-body framework for signing those files, and the closest thing in the corpus to an industry-wide signing scheme for a class of digital twin."
parents: []
children: []
cite_authors: "buildingSMART International"
cite_year: 2025
cite_title: "IFC Validation Service reference: Digital application authentication"
cite_publisher: "buildingSMART International"
cite_url: "https://buildingsmart.github.io/validate/ref/index.html"
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# buildingSMART IFC Validation Service: Digital Application Authentication (2025)

## Summary

**IFC (Industry Foundation Classes, ISO 16739-1) is the open file format architects, engineers and builders use to exchange building information models (BIM), the data behind an AEC "digital twin".** buildingSMART International maintains IFC and runs a Validation Service that checks whether files conform. In 2025 it added Digital Application Authentication: vendors sign the IFC files their software exports. Read for: what a signature proves, who holds the keys, and what it leaves out.

## Key claims (with quotes)

**1. Why: plain text is easy to alter, and hashing does not show origin.** IFC files *"are serialised as plain text, which, while beneficial for accessibility, makes them highly susceptible to unintentional or intentional modification."* And: *"While simple hashing can detect if a file has been changed, it does not confirm the origin of the file."*

**2. The narrow purpose.** *"The primary, and sole, purpose of integrating digital authentication support into the IFC Validation Service is to address concerns regarding file integrity and authenticity."* Authenticity is defined as: *"verifies that an IFC file truly originates from the software tool and vendor it claims to be from."* The principal driver is fair assessment of software: *"This prevents misjudgment of software tools during automated assessments."*

**3. Cumulative signatures as a chain of custody.** *"This allows for a chain of custody, where a file might first be signed by the software vendor, then by an architectural firm, and subsequently by the buildingSMART Validation Service to attest to its compliance or checks."* And: *"removing an earlier signature in a sequence will invalidate all subsequent signatures."*

**4. Keys: vendors hold private keys; buildingSMART publishes certificates.** buildingSMART *"will host a GitHub repository ( buildingsmart-certificates/validation-service-vendor-certificates ) where vendors can submit their public certificates."* *(Spacing is the source's.)* *"Vendors will be responsible for generating and maintaining their private keys"*. Signatures use CMS (PKCS #7), carried in a comment block after the file's end marker so the file stays standard-compliant.

**5. Strict: any re-save breaks the signature.** *"if a user opens an IFC file in a text editor and re-saves it, potentially altering the content, the breaking of the signature is considered an acceptable indication of tampering."* Only line endings are ignored.

**6. Revocation is not yet in place.** *"In the event of a private key leak, the ability to “unauthorise” or revoke the key is crucial. buildingSMART aims to establish procedures for this, akin to a Certificate Authority."*

**7. Trust model stated plainly.** buildingSMART can *"reasonably assume — under a framework of trusted keys and good-faith use — that the files used for the Scorecard assessments originate from the claimed tool and have not been tampered with."* *(Em dashes are the source's.)*

## Relevance to indelible

⭐⭐ **The AEC industry has a signing framework, and it signs the software, not the world.** A valid signature shows a file came unaltered from a given tool (Key claim 2). **It says nothing about whether the model represents the building as designed, built or scanned**, and nothing about who entered the data; the optional firm signature (Key claim 3) attests that a firm handled the file, not that its content is true (our reading). This is the anchor-versus-reach problem in AEC form: the cryptography is sound; what it anchors is narrow.

⭐ **An open trust list, with the classic gap.** Publishing certificates in a public repository (Key claim 4) is more open than any vendor scheme in this cluster ([[faro-scan-digital-signature-hashing]], [[leica-rtc360-data-security-signing]]). But with revocation still an aim (Key claim 6), a leaked vendor key cannot yet be withdrawn, which is the failure mode the C2PA nodes document for content credentials ([[c2pa-spec-revocation-validation-2.4]]).

⭐ **Strictness cuts both ways.** Breaking on any re-save (Key claim 5) makes tampering visible, and also means every legitimate edit in a design workflow ends the original signature; continuity then depends on each later party signing.

⛔ **What it is NOT evidence for.** Not evidence of uptake: the number of enrolled vendors is unknown. Not a claim about model accuracy or as-built correspondence.

**R-CON use (sources only).** *Said, by buildingSMART (2025):* vendors can sign exported IFC files; signatures prove the file came unaltered from the claimed tool; certificates are published in a public repository; signatures can accumulate; revocation procedures are not yet established.

## Open questions

- **Which vendors have enrolled** (the certificate repository). Not inspected.
- **Whether any CDE platform or authority requires signed IFC.** Not found.

## Child links to follow

- buildingSMART certificate repository, `buildingsmart-certificates/validation-service-vendor-certificates`.
- ISO 10303-21:2016, whose signature section the comment block imitates.
