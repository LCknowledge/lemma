---
node: detection-tier-vendors-2026
cluster: competitive-landscape
themes: [market-demand, indelible-positioning, anchor-vs-reach, threat-models]
status: analyzed
title: "The detection tier in 2026: Reality Defender, Sensity, Hive, and what the tier is actually for"
author: "Reality Defender, Sensity AI, Hive AI; plus PR Newswire and Biometric Update coverage"
url: https://www.realitydefender.com/platform/technology
source_type: org-site
date_published: 2026-06-01
date_captured: 2026-09-08
epistemic_status: "secondary and vendor-marketing mix, gathered by search rather than by reading each vendor's documentation end to end. **Vendor accuracy claims are self-reported and unaudited.** Hive's pricing is publicly listed and is the only public per-unit price found anywhere in this landscape. Reality Defender's Gartner designation is from a PR Newswire release, not from Gartner directly. **This node fills the tier that [[deepfake-detection-vendors]] left as a category, and it is deliberately shallower than the vendor-specific nodes elsewhere in this cluster, because the tier's shape matters more to us than any single vendor.**"
relevance: establishes where the named detection vendors actually operate. None is insurance-specific and none touches capture, but their centre of gravity, real-time identity across communication modalities, is a strategically relevant adjacency rather than a dismissible one. **Framing corrected by the C.I.C. on 8 September; see the note in Relevance.**
parents: [deepfake-detection-vendors]
children: []
cite_title: "The detection tier in 2026: Reality Defender, Sensity and Hive"
cite_type: webpage
cite_status: agent-verified
cite_provenance: composite
---

# The detection tier, 2026

## Summary

**The best-known deepfake detection vendors are not in the claims-imagery workflow, and they are not irrelevant to us either.** Their centre of gravity is **real-time identity across communication modalities**: impersonation on calls, injection attacks against biometric KYC, content moderation at platform scale. **None is insurance-specific, none acts before submission, and none anchors anything.** But voice, video call, document and claim photograph are **the same trust problem in four modalities**, and this tier maps where buyers are already paying for it. See the C.I.C. correction at §1b.

## Key claims (with quotes)

### Reality Defender

Positions as "the enterprise deepfake detection company, with a **detection-only, multimodal platform** that identifies AI-generated voice, video, and images in real time inside the workflows where enterprise decisions get made."

**Real Suite** comprises **RealAPI** (developer SDKs), **RealCall** (real-time voice deepfake detection for call centres and telephony), and **RealMeeting** (Zoom and Microsoft Teams plugins).

Named a **Market Shaper in the Gartner Emerging Market Quadrant for Deepfake Detection, Startup Vendors**, June 2026. Also integrated into the **ZeroFox** platform in June 2026. Its named flagship use case is financial services: "one of the world's largest financial institutions protects its high-net-worth clients from AI-driven impersonation attempts."

### Sensity AI

Detects and blocks "AI-generated faces and voice manipulation **in real time**, protecting both **live video calls and automated biometric checks from injection attacks** and impersonation attempts."

Sectors: "law enforcement, KYC vendors, cybersecurity firms, and digital forensics companies." Offers **cloud and on-premise** deployment for "organizations with strict data policies." **Pricing is custom, with no published self-serve tier.**

### Hive AI

A content-moderation platform bundling "AI-generated content detection with visual moderation, text safety, deepfake detection, and audio analysis under one API." Customers include "dating apps, marketplaces, social platforms, and even government and defense clients."

**Hive Detect for Enterprises** (2026) adds "a streamlined, drag-and-drop workflow" so teams can verify authenticity "without using an API."

**Their published pricing is the only public per-unit price in this landscape:**

| Service | Price |
|---|---|
| AI image and deepfake detection | **$6.00 per 1,000 requests** |
| AI video detection | $6.00 per 1,000 frames |
| AI audio classification | $10.00 per hour |
| Text moderation | $0.50 per 1,000 requests |

Developer plan is per-request with $50 in free credits; enterprise requires sales contact.

**A self-reported benchmark:** 88 percent accuracy on voice deepfakes "across 600 audio clips from 8 TTS systems and 4 voice cloning frameworks."

## Relevance to indelible

### 1. They are not competing for the claims-imagery buyer today, and the deck should say so precisely

**The narrow, defensible statement:** none of these vendors is insurance-specific, none acts before submission, and none anchors anything. **In the claim-imagery workflow the competitor is Verisk**, whose Digital Media Forensics is purpose-built for it. The deck names detection vendors as our competitors and should instead place them in their own tier.

### 1b. ⚠ Correction, C.I.C., 8 September 2026, and it matters

**An earlier version of this node dismissed real-time identity and communication-modality detection as "not our market." That framing was too narrow and is withdrawn.**

**The C.I.C.'s position, recorded:** real-time identity by way of deepfake detection **in other data types for communication and the like is of active interest**, and is **highly relevant to all industries.** It is not to be discarded.

**And the reasoning holds up.** Voice on a call, a face in a video meeting, a document at onboarding and a photograph in a claim are **the same trust problem in four modalities.** The question in each is whether what arrives came from the source it claims. **Detection answers it probabilistically after the fact in all four. Proof of origin at capture answers it in principle in all four**, and our architecture is not intrinsically limited to still imagery: the anchor is over bytes, whatever the bytes represent.

**What this changes practically:**

- **These vendors are a modality map, not a dismissal.** RealCall for telephony, RealMeeting for Zoom and Teams, Sensity on live video and biometric injection, Hive on audio: **they show where the market has already agreed the problem is urgent, and where buyers are already paying.**
- **The insurance beachhead is a starting modality, not the boundary of the thesis.** `indelible.Systems` already exists as the sibling venture for AI constraint and verification, and communication-channel authenticity sits closer to it than to `indelible.Imagery`.
- **This is a roadmap and architecture vein, not a near-term artifact claim.** The same discipline applies as to identity: **no current artifact may imply we do real-time communication verification.** We ship imagery capture today.

**Recorded here rather than acted on**, because the near-term deck is an insurance imagery deck and widening it would weaken it. **The vein is live and belongs on the roadmap.**

### 2. "Detection-only" is Reality Defender's own word and it is a useful boundary

They describe themselves as **detection-only**. That is a clean, honest self-description and it means **there is no overlap to argue about.** We should treat it as they state it and not manufacture a contest.

### 3. Hive's pricing is a useful benchmark, with one caveat that must travel with it

**$6.00 per 1,000 image requests is $0.006 per image.** Our infrastructure cost is **$0.0416 per capture** at rung 1 of the margin ladder.

**The caveat is the whole comparison, so it must never be quoted without it.** Hive analyses an image and discards it. **We store the artifact on Walrus and anchor it on Sui, permanently.** One is a computation, the other is storage plus a permanent record. **A per-image comparison between them is apples to oranges, and anyone who quotes "detection costs a seventh of what they charge" without saying so is misleading the room.**

**What it does legitimately establish:** a per-image price point exists in this market, buyers are used to seeing one, and ours is in the same order of magnitude rather than a different world. That is reassuring and worth knowing.

### 4. Sensity's on-premise option is a signal about our own buyer

Sensity offers on-premise deployment for "organizations with strict data policies." **Insurance carriers are exactly such organisations**, and claim imagery is exactly such data.

**This is worth taking seriously rather than dismissing.** A carrier that will not send claim photographs to a vendor's cloud is a carrier that will ask us where the image goes. **Our answer is genuinely strong: sovereign mode encrypts on device before storage and the public record carries only the fingerprint.** But the question will be asked in procurement, and we should expect it in the form "where does the image live," not "is it encrypted."

### 5. The confidence figures in the corpus now have a texture

Hive self-reports 88 percent on voice against a 600-clip benchmark. The Verisk study reports insurers at **32 percent very confident on deepfakes.** **The gap between a vendor's benchmark accuracy and a buyer's operational confidence is the tier's real problem**, and it is not solved by a better model.

## Open questions

- **Hesper AI** was named on the 2026 detection shortlist and is still uncaptured.
- **GetReal Security** appeared in a three-way comparison with Reality Defender and Sensity and was not on our list at all. Uncaptured.
- Does any of these three sell into insurance claims specifically? **Nothing found suggests so, but none was asked.**
- Reality Defender's Gartner designation came via a press release. **The Gartner Emerging Market Quadrant itself has not been seen**, and it would show the full vendor set, which would be more useful than any single vendor page.
- Hive's 88 percent voice benchmark is self-reported against a self-selected corpus. **No independent evaluation of any vendor in this tier has been located.**

## Child links to follow

- The **Gartner Emerging Market Quadrant for Deepfake Detection**, which would enumerate the tier properly
- Hesper AI and GetReal Security
- [[deepfake-detection-vendors]], the category node this deepens
- [[verisk-digital-media-forensics]], the vendor actually in our beachhead
