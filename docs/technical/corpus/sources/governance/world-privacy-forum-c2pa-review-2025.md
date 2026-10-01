---
node: world-privacy-forum-c2pa-review-2025
cluster: governance
themes: [unforgeability-vs-surveillance, capture-provenance, public-goods-governance, regulatory, anchor-vs-reach]
status: analyzed
title: "Privacy, Identity and Trust in C2PA (Kaye and Dixon, World Privacy Forum, 3 September 2025): the civil-society critique of provenance metadata, and why it lands differently on a ledger anchor that cannot be stripped"
author: "Kate Kaye and Pam Dixon (World Privacy Forum)"
url: https://worldprivacyforum.org/posts/privacy-identity-and-trust-in-c2pa/
source_type: article
date_published: 2025-09-03
date_captured: 2026-09-12
epistemic_status: "**secondary-to-primary: a civil-society technical review of a standard, read from the publisher's own page.** **Read directly: the findings on identity assertions and the Creator Assertions Working Group, the privacy risks quoted from C2PA's own documentation, trust-list governance, tracking and linkability, redaction limits, and the stated technical limitations.** ⚠ **The full report PDF was NOT obtained; this is the publisher's own summary page of their report, which is a step removed from the report itself and is labelled as such.** ⚠ **Quotations below are as rendered on that page.** ✅ **The application to our own architecture in the Relevance section was checked against our SOURCE CODE, not assumed: `contracts/sui/sources/indelible_blob.move` and `sovereign_blob.move` were read for the on-chain record structure.** **Read for PC-19.**"
relevance: "PC-19 flagged this as a source class the corpus has none of: civil society, against vendors, academics, a lone researcher and a standards body. Its central critique is that provenance metadata is a tracking surface, and that critique applies to us in a sharper form because a ledger record cannot be stripped."
parents: [c2pa-soft-binding-recovery-guidance, our-verifier-network-exposure]
children: [cawg-identity-assertions, wpf-c2pa-full-report-pdf]
cite_authors: Kaye, K., & Dixon, P.
cite_year: 2025
cite_date: "2025, September 3"
cite_title: "Privacy, identity and trust in C2PA: A technical review and analysis of the C2PA digital media provenance framework"
cite_container: "World Privacy Forum"
cite_publisher: "World Privacy Forum"
cite_type: report
cite_status: ratified
cite_provenance: external
---

# The privacy critique of provenance

## Summary

**Every other critic in this corpus attacks C2PA's security. This one attacks what happens when it works.**

⭐ **The argument: a provenance manifest is a record about a person attached to a file, and the better it travels the better it tracks.**

## Key claims (with quotes)

### 1. 🚨 The persecution scenario, and it is C2PA's own risk register talking

**The review quotes C2PA's documentation acknowledging that** *"C2PA Claim Generators may automatically add information to manifests that may be sensitive"* **and the potential for** *"inadvertent disclosure of information"* **and human rights violations.**

**The concrete case:**

> *"In some countries, governments may issue digital certificates to all citizens. These certificates could potentially be used to sign C2PA manifests...to enforce suppression of speech or persecute journalists."*

⭐⭐ **A system that proves who made a photograph is, in a different jurisdiction, a system that proves who was there.** **The corpus has recorded the same duality nowhere else, and it belongs in the honest account of what capture provenance is.**

### 2. Tracking and linkability are the mechanism

**Manifests carry** *"GPS latitude, longitude, altitude, dates and timestamps"* **plus software and hardware details, which the review says allows identification across multiple assets through embedded identifiers.**

**And human rights researchers are quoted warning that adoption increases** *"the threat of persecution through metadata, which can contain information identifying a specific smartphone and its owner."*

### 3. ⚠ Redaction is partial by design

**Some assertions can be redacted, but** *"action-oriented assertions"* **cannot, because they are** *"essential information in understanding the history of an asset."* **And redactions themselves must be marked, which can reveal what was hidden.**

⭐ **A provenance record is a history, and a history with a hole in it is still a statement about the hole.**

### 4. Identity was moved rather than removed

**C2PA removed "identified humans" metadata in version 2.0, January 2024, and relocated identity work to the Creator Assertions Working Group**, which develops identity specifications using third-party *"Identity Claims Aggregators."*

> *"A variety of private third-party and government identity systems could be used in conjunction with identity assertions"*

⚠ **Directly relevant to blocker 17, the identity roadmap vein.** **The C.I.C.'s framing is that insurers will want identity solved separately and there is a capability that joins the two where useful, holding to privacy, security, ownership and governance.** 🚨 **This report is the cautionary literature for exactly that work, and it should be read before any identity design is drawn rather than after.**

### 5. Trust-list governance is opaque, which the corpus already suspected

> *"The criteria used for inclusion on these lists...have not been made public."*

**A conformance program opened in June 2025 without publicly available testing criteria or management details.** ⭐ **This corroborates, from an independent and adversarial reader, what the corpus recorded from Krawetz: a trust list curated by one party and announced on a private Discord.**

**They also state flatly that C2PA** *"does not deter bad actors"* **and is** *"vulnerable to hacking"*, **and that specifications and actual deployments differ significantly.**

## Relevance to indelible

### ⭐⭐⭐ The half that favours us: we put zero bytes in the file

**The entire tracking critique above is a critique of metadata travelling with an asset.** **Our anchor puts nothing in the file.** **A photograph we anchor carries no GPS, no device identifier, no manifest and no signature: the record lives elsewhere and the file is unchanged.** ⭐ **A stripped file and an anchored file are byte-identical, so there is nothing in the artifact to persecute anybody with.**

### 🚨🚨 The half that is worse for us, and it was checked in our own code rather than assumed

**A C2PA manifest can be stripped. A ledger record cannot.** **Whatever we put on chain is public, permanent and globally queryable by anyone, forever.**

**Read from `contracts/sui/sources/indelible_blob.move`, the `Capture` object carries:** `gps_latitude`, `gps_longitude`, `gps_altitude`, `gps_accuracy`, `is_rtk`, `accel_x`, `accel_y`, `accel_z`, `compass_heading`, `session_id`, `capture_type`, `teepin_public_key`, `provenance_grade`, `forensic_score`, `timestamp` **and** `creator: address`. **The `CaptureRecorded` event broadcasts capture id, blob id, content hash, creator address, timestamp and device grade.**

⛔ **So in the standard path we publish, permanently and in the clear, the exact field set the World Privacy Forum identifies as the tracking surface: precise location, device identifier, timestamps and motion data, linked by a stable account address.** ⚠ **C2PA's version of this can at least be removed by re-saving the file. Ours cannot be removed by anyone, including the person it describes.**

✅ **And the correction that checking produced, which materially changes the picture.** **`sovereign_blob.move`'s `SovereignBlob` object carries only** `creator`, `nonce`, `encrypted_blob_id`, `content_hash` **and** `timestamp`. **No GPS, no sensor data, no device key.** ⭐ **Sovereign mode is not only content encryption; it is a materially smaller on-chain disclosure.** **Claim law records that sovereign mode is on by default, which means the default path is the better one.** ⚠ **1G had assumed the metadata was published either way and was wrong; the code says otherwise.**

⚠ **What survives in BOTH paths is `creator: address`.** **A stable account address links every capture made by one account, permanently, publicly, and trivially queryable.** **That is the linkability critique in its purest form and encryption does not touch it.**

### What this means for what we may say

⛔ **No artifact may present our architecture as privacy-preserving without naming what goes on chain.** **"Encrypted on device before storage" is true and is not the whole disclosure story.**
⭐ **What may be said, and it is strong:** **we put nothing in the file, so the artifact itself carries no tracking surface**, and **sovereign mode, which is the default, publishes materially less than the standard path.**
🚨 **What goes to 1D and the C.I.C. as a question rather than a finding:** **whether a permanent public record keyed to a stable creator address is compatible with the Constitution's self-custody value, and whether the standard non-sovereign path should exist at all in a claims deployment.**

## Open questions

1. ⛔ **The full report PDF was not obtained.** **UNBLOCKER: the report itself from the World Privacy Forum.** ⚠ **Everything above is from the publisher's summary page and should be re-verified against the report before any external citation.**
2. 🚨 **Is the standard `Capture` path ever used in a deployment, or is sovereign always on?** **Claim law says sovereign is on by default. Default is not always.** **A question for 1A, 1B and 1D, and it determines whether the exposure above is theoretical or live.**
3. ⭐⭐ **Can the creator address be unlinkable per capture?** **A fresh address per capture, or a stealth-address construction, would break the linkage that survives encryption.** ⚠ **1G is not proposing a design, per the standing method ruling, and notes it would interact with how a carrier establishes that two captures came from the same claimant, which may be a property the product WANTS.** **That tension is the real question.**
4. ⭐ **What does CAWG's identity specification actually say?** **It is where C2PA moved identity, and blocker 17 makes identity a live vein for us.** **Not held.**

## Child links to follow

- **cawg-identity-assertions.** The Creator Assertions Working Group's identity specifications and the Identity Claims Aggregator concept. **Named, not read.** **Forward reference: spawned but unwritten.**
- **wpf-c2pa-full-report-pdf.** The underlying report. ⛔ **Not obtained.**
