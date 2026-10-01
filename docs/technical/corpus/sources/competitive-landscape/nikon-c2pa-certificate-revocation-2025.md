---
node: nikon-c2pa-certificate-revocation-2025
cluster: competitive-landscape
themes: [capture-provenance, threat-models, trust-in-function-not-org, indelible-positioning, hardware-tee]
status: analyzed
title: "Nikon Z6 III C2PA Vulnerability, Service Suspension and Certificate Revocation"
author: C2PA Viewer, corroborated by PetaPixel, Digital Camera World, heise online and Nikon Rumors
url: https://c2paviewer.com/articles/nikon-cameras-c2pa
source_type: article
date_published: 2026-02-01
date_captured: 2026-09-07
cite_authors: C2PA Viewer
cite_year: 2026
cite_title: Nikon cameras C2PA support
cite_container: C2PA Viewer
cite_type: webpage
cite_status: agent-verified
epistemic_status: UPGRADED 7 September 2026. Nikon's own notice text has now been obtained, reproduced across Nikon Rumors and DPReview, and the vulnerability mechanism confirmed from DPReview forum reporting. Nikon issued the notice through the Nikon Imaging Cloud rather than a public nikon.com page, so there is no citable canonical URL and outlets reproducing it are the closest available primary. Timeline corroborated across six independent outlets. Safe to cite with the quotes below attributed to Nikon's notice.
relevance: the single best evidence that capture-time provenance anchored in a vendor's certificate authority is a different security model from ours, and a weaker one. It is the strongest available argument for adversarial verifiability and vendor survivability.
parents: [c2pa-capture-signing-landscape-2026]
children: []
---

# Nikon, the Z6 III C2PA failure (2025 to 2026)

## Summary

Nikon shipped C2PA provenance signing on the Z6 III in August 2025. Within eight days a photographer had defeated it. Within three weeks Nikon had **revoked every certificate it had ever issued**, retroactively invalidating every photograph the system had signed. As of early 2026 the service is still offline, and a complete fix is reported to require changes to the C2PA validation tools themselves rather than to Nikon's firmware alone.

## Key claims (with quotes)

**The timeline:**

| Date | Event |
|---|---|
| 27 Aug 2025 | Firmware 2.00 ships C2PA provenance recording via the new Nikon Authenticity Service |
| 4 Sep 2025 | A photographer, Horshack, discovers and publicly discloses the vulnerability |
| 5 Sep 2025 | Nikon suspends the service |
| 21 Sep 2025 | **Nikon revokes all C2PA certificates issued since launch** |
| Early 2026 | Service still suspended, no confirmed restoration date |

**The flaw, which is an ordinary camera feature and not an exotic attack:**

> "possible to combine frames from multiple sources, including frames from cameras not enrolled in the Nikon Authenticity Service, and produce a final JPEG that would pass Nikon's C2PA signature verification"

An attacker could

> "composite an unrelated or fabricated image into a Multiple Exposure sequence and produce a file bearing a valid Nikon C2PA signature"

while the manifest claimed authentic capture.

**Nikon's own notice, and this is the sentence to use rather than any paraphrase.** Customers holding affected images are told to

> "be advised that the authenticity credentials attached to these images are no longer valid and cannot be used as proof of provenance."

**That is the manufacturer telling photographers their genuine photographs can no longer serve as proof.** The scope:

> "The digital certificates issued and loaded onto cameras during the period between the service launch and its suspension will be invalidated."

And the open-ended resumption:

> "We will announce the resumption of the service on Nikon Imaging Cloud website once the issue has been resolved."

Nikon adds that it "takes this matter very seriously and is committed to preventing recurrence and restoring trust."

**The vulnerability mechanism, now precise.** It was the **Overlay option inside the multiple exposure feature**, found by a user posting as Horshack on the DPReview forums: overlaying a **non-C2PA image with a C2PA-certified image produced a result that was incorrectly approved as C2PA compliant.** In DPReview's phrasing, he "got the camera to sign an image it hadn't exactly taken."

**Why every certificate had to go, per the secondary analysis:**

> "there was no way to distinguish legitimate signed photos from potentially fraudulent ones. The entire corpus of Nikon-signed C2PA photos was compromised."

**And the fix is not Nikon's alone:**

> "a complete fix requires changes to C2PA validation tools, not just Nikon firmware"

because the specification

> "did not anticipate camera-level in-camera compositing modes like Multiple Exposure."

**Current state:** all previously issued certificates

> "will fail validation in compliant C2PA tools."

## Relevance to indelible

**This is the clearest real-world demonstration of the failure mode our architecture does not have, and we should use it carefully rather than gleefully.**

**The retroactive collapse is the whole point.** A photographer who took a genuine, properly signed photograph in August 2025 now holds a file that fails validation. **Nothing about that photograph changed. The issuer changed.** In a claims dispute, evidence whose validity depends on a vendor's continuing operation and continuing good standing is evidence that can be revoked out from under the party relying on it. **That is exactly the "vendor survivability" half of the standing correction in the S4 task file**, and it is no longer a hypothetical.

**It also validates the adversarial-verifiability framing.** Nikon's model requires the verifier to trust an issuer's certificate chain. Ours requires the verifier to recompute a hash against a public record. **A hash has no issuer who can withdraw it**, because nobody asserted anything: a commitment was recorded. When opposing counsel challenges a photograph, "is the certificate still valid" has a different character from "does the hash still match". **See the dependency correction below before phrasing this anywhere.**

**The honest concession we must make in the same breath.** C2PA is a good standard doing a hard job, our own roadmap includes C2PA alignment, and **our per-capture signing in the secure element is written and unit-tested but not deployed**. We are not entitled to claim we would have survived this specific attack, because our device-grade signal is currently self-reported by the capture client. **What we can say is narrower and still strong: our proof does not depend on an issuer remaining trustworthy, so a compromise at the issuer cannot retroactively invalidate an honest capture.**

**⚠ The objection that kills a careless version of this claim, raised by the C.I.C. on 7 September 2026.** *We still have a dependency: the distributed network.* **True.** Sui's history must remain available and unrewritten or our anchor cannot be checked, and its validators concentrate on a few cloud providers. **Never say "no dependency."** The defensible claim is that **an assertion can be revoked by the party who made it, while a record can only be lost**, and a record can be mirrored by anyone while standing-to-vouch cannot. **Authority cannot be replicated; data availability can.** Concede in the same breath that **our own sponsorship proxy is a service we run**, that ADR-011 designs it toward Seal threshold custody, and that it is designed rather than built.

**The constraint on how we say it.** Naming Nikon on a slide invites the reading that we are attacking a standards participant, and it pairs a hardware word with a truth word if phrased carelessly. **Frame it as a property of certificate-anchored designs generally, with Nikon as the worked example**, not as a competitor takedown.

## Open questions

- ~~Nikon's own notices have not been read.~~ **Closed 7 September 2026.** The notice text is captured above from two outlets reproducing it. **Nikon published it through the Nikon Imaging Cloud, not a public page**, so no canonical citable URL exists; cite it as Nikon's customer notice, September 2025, via DPReview and Nikon Rumors. **The original Horshack forum thread is still unread** and would be the last step to full primacy.
- Has the C2PA specification been amended since, and did the working group publish a response? If the standard has closed the gap, the argument weakens and we should know before a room tells us.
- Do Sony, Canon and Leica implementations share the compositing exposure, or is this specific to Nikon's Multiple Exposure handling?
- ~~What is the C2PA revocation model generally?~~ **ANSWERED 8 September and it is worse than this node assumed.** Per [[c2pa-formal-security-analysis-2026]], the C2PA specifications **intentionally make revocation checking optional**, permit it only via OCSP, and **expressly forbid certificate revocation lists.** The researchers tested this exact case: **"In November 2025, Nikon revoked the camera's certificate. Over six months later, Adobe Inspect reports the signature as valid, while Verifieddit reports it as invalid. Neither conforming validator reports the revocation."**

**So the Nikon story is not "a vendor revoked and the evidence died." It is worse.** The vendor revoked, **honest photographers lost their credentials, and the forgeries kept validating.** Both halves of that sentence should be used together or not at all.

## Child links to follow

- Nikon's primary service notice and the Horshack disclosure thread
- The C2PA specification's revocation and validation sections
- [[c2pa-capture-signing-landscape-2026]]
