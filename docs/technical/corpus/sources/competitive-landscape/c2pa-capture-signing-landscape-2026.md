---
node: c2pa-capture-signing-landscape-2026
cluster: competitive-landscape
themes: [capture-provenance, applied-stack, hardware-tee, sensor-root-of-trust, indelible-positioning]
status: captured
title: "C2PA capture-time signing in shipping hardware, 2026"
author: "Multiple: C2PA Viewer, Lumethic, AttestTrail, SoftwareSeni, DIY Photography, Wikipedia (Content Credentials)"
url: https://c2paviewer.com/supported-devices
source_type: article
date_published: 2026-01-01
date_captured: 2026-09-07
cite_authors: C2PA Viewer
cite_year: 2026
cite_title: Supported devices
cite_container: C2PA Viewer
cite_type: webpage
cite_status: agent-verified
epistemic_status: secondary aggregation across several tracker sites, cross-checked for agreement on the headline facts. Several of these sites are SEO-driven affiliate or tool-marketing properties and none is authoritative. Device counts and firmware states must be confirmed against manufacturer documentation before any of this is stated publicly.
relevance: this is the category boundary. Capture-time signing is no longer only Truepic's; it now ships in professional camera bodies and in at least one mainstream phone by default. Our differentiation cannot rest on being the only ones who sign at capture, because we are not.
parents: []
children: [nikon-c2pa-certificate-revocation-2025]
---

# Capture-time signing in shipping hardware (2026)

## Summary

Capture-time provenance has crossed from a single vendor's product into the device layer. Roughly **17 camera bodies across Leica, Sony, Canon and Nikon sign at capture in 2026**, and the **Google Pixel 10 signs every photograph by default** using hardware-backed keys. **This is the most important competitive fact in the corpus and it is not in the deck.**

## Key claims (with quotes)

**Scale, per the trackers:**

> "17 cameras from Leica, Sony, Canon and Nikon sign photos at capture in 2026, plus the Pixel 10."

**Leica** shipped first; several M11 and SL2 bodies support it out of the box.

**Sony** added it to the Alpha 1 II and Alpha 9 III, with firmware rolling out to older bodies.

**Nikon** shipped on the Z6 III in August 2025, then suspended the service and revoked all certificates. See [[nikon-c2pa-certificate-revocation-2025]]. Not restored as of May 2026.

**Canon** launched the Canon Authenticity Imaging System, described as a C2PA-compliant end-to-end service, in May 2026.

**The consumer milestone, and the one that should worry us most:**

> "The consumer milestone is the Google Pixel 10. It uses hardware-backed keys via the Titan M2 chip and on-device timestamping via the Tensor G5, signing every photo by default, not just AI-edited images. First mainstream smartphone to do this at scale."

**Samsung Galaxy S25** supports C2PA only for AI-edited images, not for all captures.

**The limitation that is currently in our favor:**

> "Within each manufacturer's lineup, C2PA is currently limited to high-end professional bodies. The feature is positioned as a professional capability, not a consumer default."

## Relevance to indelible

**The claim "we prove origin and integrity at the moment of capture" no longer distinguishes us on its own.** A Pixel 10 does that, by default, with a hardware-backed key in a Titan M2, which is a stronger device story than our current self-reported device grade. **Any differentiation slide built on being first or being alone at capture time will be wrong in the room, and someone in an insurance audience will own a Pixel 10.**

**Three places where the category has not gone, and these are where the argument now lives.**

**One, the verifier's position.** C2PA validation asks whether a manifest's certificate chain is trusted. That places the verifier in a relationship with an issuer. Our verification is a hash recomputation against a public record, so **the party disputing the claim can check it without asking anyone's permission and without the issuer still existing.** The Nikon revocation is the worked example of the difference.

**Two, the workflow the buyer actually has.** Capture-time signing in a camera body serves photojournalism. **A claims adjuster and a policyholder do not use a Leica M11.** They use whatever phone the claimant already owns, on a first notice of loss, and the carrier needs the artifact to survive into litigation years later. Device-layer C2PA does not currently reach that workflow except on a Pixel 10.

**Three, confidentiality.** C2PA attaches a manifest to the file and travels with the file. Our public record carries **the fingerprint and never the photograph**, with the image encrypted by default and access set at capture. In insurance the evidence is frequently personal, medical or a private residence, and a provenance model that requires publishing the artifact to prove the artifact is a different product.

**The concession to make explicitly.** C2PA is a good standard, we are aligning to it on the roadmap, and the device makers adopting it are enlarging the market we sell into rather than closing it. **A room that hears us treat C2PA as a rival will trust us less, not more.**

## Open questions

- **Every fact here needs a manufacturer-documentation check before public use.** These are tracker sites, several of them affiliate properties. The Pixel 10 claim in particular is load-bearing and must be confirmed against Google's own documentation.
- Does the Pixel 10 signature survive ordinary sharing paths, or is it stripped by messaging apps and carrier ingestion portals? **If it is stripped in transit, the workflow gap is much larger than it looks and that is directly our argument.**
- What is the C2PA trust list governance, who can be added or removed, and on what terms?
- Does any C2PA implementation offer proof without disclosure, or does the manifest always travel with the asset?
- What does Canon's May 2026 "end-to-end service" include beyond signing, and does it create a hosted dependency of the kind Nikon's failure exposed?

## Child links to follow

- Google's Pixel 10 Content Credentials documentation, primary
- C2PA specification: trust lists, revocation, validation
- Canon Authenticity Imaging System, primary
- Truepic, the software-side incumbent, not yet captured as a node
