---
node: project-dokaz-icc
cluster: verification-stack
themes: [capture-provenance, mission-kin]
status: analyzed
title: "Project Dokaz, Starling/Hala ICC evidentiary submission"
author: Starling Lab + Hala Systems
url: https://www.starlinglab.org/project-dokaz-ukraine-coalition/
source_type: article
date_published: "2022–2024 (ICC OTP submissions)"
date_captured: 2026-07-22
epistemic_status: secondary reporting + Starling org-site; the ICC OTP filing is publicly reported; admissibility/outcome details not fully captured here, verify before citing as "court-accepted."
relevance: the single strongest real-world proof that cryptographic capture-provenance can reach evidentiary weight, the closest precedent for indelible's legal-evidence vertical (the July 15 IP-attorney roundtable).
parents: [starling-lab]
children: [starling-lab, c2pa-content-credentials]
cite_authors: Starling Lab, & Hala Systems
cite_title: Project Dokaz
cite_publisher: Starling Lab for Data Integrity
cite_type: webpage
cite_status: ratified
cite_provenance: external
---

# Project Dokaz, Starling/Hala ICC evidentiary submission

## Summary

Project Dokaz is Starling Lab's collaboration with Hala Systems documenting Ukrainian war crimes with cryptographically authenticated capture, culminating in submissions to the Office of the Prosecutor (OTP) of the International Criminal Court. It is the clearest existing case of capture→store→verify provenance being marshaled as legal evidence rather than as a demo.

## Key claims (with quotes)

- "Starling Lab and our collaborator Hala Systems filed submissions to the Office of the Prosecutor (OTP) of the International Criminal Court" documenting Ukrainian war crimes.
- Method inherits Starling's Capture / Store / Verify: secured capture metadata (time, GPS, device), C2PA-standard metadata, distributed storage (IPFS/Filecoin), on-chain registration.

## Relevance to indelible

This node is the empirical answer to "does provenance ever actually matter in a courtroom?", yes, at the ICC. For indelible's legal-evidence vertical (surfaced by the July 15 IP-attorney roundtable), Dokaz is the precedent to study: what made the submission credible to a prosecutor, what evidentiary standards it had to meet (chain of custody, tamper-evidence, authentication), and where cryptographic provenance carried weight versus where human corroboration still did.

It also sets the honesty bar. Authenticated capture supports **admissibility and integrity**; it does not by itself establish the **truth of the depicted events**. indelible's legal claims should mirror that scope exactly, prove the record's origin and integrity, not the interpretation. Dokaz is the template both for what to claim and for the discipline of not overclaiming.

## Open questions

- What evidentiary standard did the OTP actually apply, and which cryptographic properties were load-bearing vs. ignored?
- Is there a documented ruling on admissibility, or is it still pre-adjudication? (Verify before citing as "court-accepted.")
- What does Dokaz imply for the roundtable's question of provenance under rules of evidence (authentication, hearsay, best-evidence)?

## Child links to follow (paused)

- Starling Lab, the parent framework → [[starling-lab]]
- C2PA, the metadata standard used → [[c2pa-content-credentials]]

---

## 🚨 RE-GROUNDED AGAINST THE PROJECT'S OWN PAGE, 21 September 2026 by S0. The correction WEAKENS our use of this node.

**Why this happened.** **The node cited `starlinglab.org/journalism/`, which is now a case-study index and carries none of the quoted text.** **The site was restructured; Project Dokaz has its own page and the `url` now points to it.** **The old URL is preserved here: `https://www.starlinglab.org/journalism/`.**

**What the project's own page states, read live on 21 September 2026 through a browser returning rendered page text:**

> Our team has submitted **two Article 15 complaints** to the International Criminal Court related to the destruction of schools, and filed several investigations to UN agencies related to breaches of the rights of children. **All investigations relied on open source intelligence (social media) using decentralized storage and blockchain registration.**

> We submit legal filings. We build evidentiary dossiers and file formal complaints with major judicial bodies, including the International Criminal Court (ICC) and UN special procedures

**And the dated timeline on that page:**

| Date | Entry | Named collaborators |
|---|---|---|
| May 2022 | *"OSINT dossier filed to the International Criminal Court"* | DRFLab + Starling Lab + Hala Systems |
| June 2022 | *"Field photographs captured and authenticated. Further corroborating previous ICC investigation, notably regarding munitions used."* | Guardian Project + Starling Lab + Hala Systems |

### ⛔ THREE CORRECTIONS, and all three cut against the way this node was being used

**1. They are Article 15 communications, which is a narrower thing than "evidence filed at the ICC".** **Article 15 of the Rome Statute lets any party send information to the Prosecutor inviting an investigation.** ⛔ **It is a request that the Prosecutor consider opening one, NOT evidence admitted in a proceeding.** **The node's earlier wording, "filed submissions to the Office of the Prosecutor", is not wrong and is far less precise than what the project itself says.**

**2. 🚨 THE ICC FILINGS RESTED ON OPEN-SOURCE INTELLIGENCE, NOT ON CAPTURE-TIME PROVENANCE.** **In their words, *"All investigations relied on open source intelligence (social media) using decentralized storage and blockchain registration."*** ⛔ **So what reached the ICC was social-media material preserved and registered after the fact, which is the deposition pattern, not the capture pattern.** ⭐ **This matters directly to us: it removes the reading that capture-time provenance has been marshaled at the ICC.**

**3. Authenticated field capture appears as CORROBORATION of a prior investigation, not as the basis of a filing.** **The June 2022 entry describes authenticated field photography *"further corroborating previous ICC investigation, notably regarding munitions used."*** **A supporting role, stated as such by the project.**

⭐⭐ **What survives, and it is still the strongest real-world deployment in this corpus:** **a civil-society coalition built evidentiary dossiers with decentralized storage and on-chain registration and filed them with the ICC and UN bodies.** ⛔ **What does NOT survive is any implication that capture-time provenance was the evidence, or that a court accepted it.** **No admissibility ruling is claimed anywhere on the page.**

⚠ **Snapshot owed and none exists for the new URL.** **The site is JavaScript-rendered and archives poorly: a fresh Wayback capture of the Starling home page on 21 September produced 355,566 bytes of HTML rendering to under 6,000 characters of text, with the framework wording absent.** **Expect the same here and be ready to record `cite_archived: unavailable` with that reason.**
