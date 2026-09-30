---
node: magnet-medex-forensics-tier
cluster: competitive-landscape
themes: [capture-provenance, threat-models, indelible-positioning, anchor-vs-reach]
status: analyzed
title: "Magnet Forensics and Medex, and the consolidation of the forensic-examiner tier"
author: "Magnet Forensics; corroborated by Forensic Focus and Police1"
url: https://www.magnetforensics.com/news/magnet-forensics-acquires-medex-forensics-strengthening-video-evidence-integrity-with-detection-of-deepfakes-and-generative-ai/
source_type: org-site
date_published: 2024-08-19
date_captured: 2026-09-07
epistemic_status: "primary press release, read in full. **It corrected a secondary source on a basic fact:** search coverage placed the acquisition in January 2026; Magnet's own release dates it 19 August 2024, and the primary wins. Capability descriptions are the vendor's own. Cellebrite was searched for a comparable media-authentication capability and none was found, which is recorded as not-found rather than as absence."
relevance: "completes the forensic-examiner tier that the Amped node opened, and establishes a pattern rather than a single data point: the serious court-facing forensics vendors do not mention C2PA at all."
parents: [amped-authenticate-forensics-tier]
children: []
cite_authors: Magnet Forensics
cite_year: 2024
cite_date: 2024, August 19
cite_title: Magnet Forensics acquires Medex Forensics, strengthening video evidence capabilities
cite_publisher: Magnet Forensics
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# Magnet, Medex, and what the forensics tier does not talk about

## Summary

**The forensic-examiner tier has consolidated.** Magnet Forensics acquired Medex Forensics on **19 August 2024**, folding video authentication into a broader digital-investigation platform used by law enforcement. Medex, founded 2021 in Madison, Wisconsin, built a patented file-structure approach to video authentication. **Neither Magnet's release nor Amped's product pages mention C2PA anywhere.**

## Key claims (with quotes)

**What Medex does technically.** Its Video Authentication Platform inspects a video file to "identify the camera that created it, identify any software that was used to edit it, and report modifications that were made to the file." The method works at the binary level: training covers "how digital video files are constructed at a binary level, manual file decoding to gain deep insight into file metadata."

**Adam Belsher, CEO, Magnet Forensics:**

> "Video evidence is everywhere in digital investigations and proving the authenticity of that evidence is crucial."

**Brandon Epstein, Chief Forensic Officer, Medex:**

> "At Medex, our goal has always been to reveal the truth in digital evidence."

**Where it is used:** "child exploitation video production cases," validating "body-worn camera videos for court," and disproving "disinformation videos."

**Why Magnet bought it:** to address deepfakes and generative AI as obstacles in criminal investigations, "enabling agencies to validate evidence and ensure cases remain defensible in court."

**C2PA or content provenance standards: not mentioned.**

## Relevance to indelible

**The pattern is now a pattern, and it is worth stating carefully.** Two serious, court-facing forensic vendors, **Amped Software and Magnet/Medex**, describe their capabilities in detail and **neither mentions C2PA, Content Credentials, or capture-time provenance at all.** One silence is nothing. Two independent silences from the vendors whose output actually goes in front of judges is a signal.

**Two readings, and we should hold both rather than pick the flattering one.** Either capture-time provenance has not reached the examiner's bench, in which case **the tier that decides disputes is not yet equipped to evaluate the thing every device maker is now shipping**, and that is a gap worth naming. Or these vendors see provenance as orthogonal to their job, which is reasoning about files that arrive with no provenance at all. **Both readings favour anchoring, and neither should be asserted as their position without asking them.**

**Medex's method is the sharpest available contrast to ours.** It reconstructs history **from the file's own structure**: which camera, which editing software, what was modified. That is genuinely powerful and it is entirely **inferential and post hoc**. It reads the artifact for traces of its past.

**We do not infer the past. We recorded it.** The distinction to use in a room: *a forensic examiner reconstructs what probably happened to a file; we published what did happen to it, at the moment it happened, where anyone can check.* **Their method degrades as editing tools get better at leaving no traces. Ours does not, because it never depended on traces.**

**But the honest limit, and it is the same one as Amped.** Medex answers questions we cannot: which camera model, which software touched it, what specifically changed. **A carrier holding an unanchored photograph still needs this tier and always will**, because most images in the world will never have been anchored. **We do not replace forensics. We remove the need for it in the cases where capture was anchored**, which is a much smaller and much more defensible claim.

**Consolidation matters commercially.** Magnet is a platform used across law enforcement, and video authentication is now a feature inside it rather than a standalone purchase. **The same shape as Verisk absorbing media forensics into ClaimSearch.** In both tiers, authentication is becoming a feature of the system the buyer already runs. **That is the distribution pattern we are up against in every tier, and it is the argument for integrating rather than competing.**

## Open questions

- **Does Magnet or Medex read C2PA manifests today?** Not mentioned is not the same as not supported. **Ask before characterising their position.**
- **Cellebrite's media-authentication capability was searched for and not found.** That is a gap in this node, not a finding about Cellebrite.
- What is Medex's patented method precisely, and is the patent readable? **A patent is a primary source and would say exactly what the technique is.**
- Has file-structure video authentication been tested under Daubert? This connects to item 9, already routed to L0.
- ⚠ **A figure encountered while searching and NOT used:** "detected deepfake cases surged from 500,000 to 8 million between 2023 and 2025." Secondary aggregator, no primary, no definition of "detected case." **Quarantine unless traced.**

## Child links to follow

- Medex's patent filings, primary and readable
- Cellebrite's media authentication capability, still unsearched successfully
- Whether any forensics vendor has publicly stated a C2PA position
- [[amped-authenticate-forensics-tier]]
