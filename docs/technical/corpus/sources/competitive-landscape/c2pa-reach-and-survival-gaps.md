---
node: c2pa-reach-and-survival-gaps
cluster: competitive-landscape
themes: [capture-provenance, applied-stack, threat-models, indelible-positioning, anchor-vs-reach]
status: analyzed
title: "Where device C2PA does not reach, and where it does not survive"
author: "Multiple: platform-behavior reporting, C2PA device trackers, Wikipedia Content Credentials, contentauth GitHub"
url: https://aimetadataremover.org/blog/does-instagram-keep-c2pa/
source_type: article
date_published: 2026-01-01
date_captured: 2026-09-07
epistemic_status: secondary aggregation across several sources, several of them tool-marketing properties with an interest in the stripping story being true. **The stripping claim is corroborated by OpenAI's own primary statement and is safe to rely on directionally. The specific per-platform list has NOT been tested by us and should be, because it is cheap to test and we would look foolish being wrong about it.** The iOS absence is an argument from silence across multiple 2026 device lists, which is weaker than a Apple statement and must be described that way.
relevance: the two gaps that decide whether device-layer C2PA actually competes with us in an insurance workflow. One is about which phones have it; the other is about whether the proof survives the trip to the carrier.
parents: [pixel-10-c2pa-titan-m2]
children: []
cite_title: Where device C2PA does not reach, and where it does not survive
cite_type: webpage
cite_status: agent-verified
cite_provenance: composite
---

# The reach gap and the survival gap

## Summary

Device-layer C2PA looks formidable in a specification and much smaller in a claims pipeline. **Two gaps decide it.** The phone most US claimants actually hold appears to have no native support at all, and the manifests that do get created are **systematically stripped** by the platforms media travels through.

## Key claims (with quotes)

### The survival gap, and it is the stronger of the two

> "Instagram, Twitter/X, LinkedIn, TikTok, and Facebook all systematically remove C2PA manifests during upload processing."

**The mechanism, and this is the sentence to understand:**

> "The platform parses the manifest at upload time, stores what it learned in its own database, shows a label or a credentials panel on the post, and serves you a re-encoded file without the metadata intact."

So the consequence:

> "If you upload a photo with intact Content Credentials to Instagram, Instagram can show a label based on the metadata it read at upload, but if another user then downloads that same photo from Instagram, the signed, verifiable metadata is gone."

**Why it is structural rather than a bug:** "Recompression, format conversion, thumbnail generation are structural consequences of how upload pipelines work."

**Corroborated by a C2PA Steering Committee member.** OpenAI, primary: metadata "can be stripped, lost through uploads and downloads, or broken by transformations like file format changes, resizing, or screenshots." See [[openai-content-provenance-2026]].

**The proposed fix is research, not product:** C2PA-affiliated researchers including Collomosse are working on invisible watermarks and "perceptual fingerprints" designed to survive stripping, but this "remains active research, not a finished, widely deployed solution in 2026."

### The reach gap

**Apple does not appear in any 2026 native C2PA device list.** Samsung's Galaxy S25 signs only AI-edited photos. The Pixel 10 signs everything. **iPhone appears nowhere**, and what exists for iOS is a `c2pa-ios` example app from the Content Authenticity Initiative's own GitHub plus a third-party App Store utility, which is a developer library and an add-on, not a platform default.

**⚠ No longer an argument from silence. Answered 7 September 2026 and it is stronger than the silence suggested.** Apple has **no native C2PA support as of iPhone 17 and iOS 26**, has made **no public commitment to the standard**, and **nothing in its camera pipeline writes Content Credentials**, while over 500 companies have joined C2PA. Apple appears to be building its own **Apple Reference Image**, off by default and in a separate capture mode. See [[apple-reference-image-ari]], **which is a beta-strings node and must be labelled as such.**

**The consequence for this node: the default iPhone capture carries nothing today and, on current evidence, will still carry nothing after iOS 27.**

**C2PA is at version 2.4, released April 2026.**

## Relevance to indelible

**Together these two gaps are the reach-and-survival argument, and they are more persuasive than anything about our own architecture.**

**The survival gap is the one to lead with, because it is structural and it applies to every implementation including the best one.** Google can put a key in a Common Criteria certified secure element, sign in the image pipeline, and timestamp offline, and **none of that matters if the artifact arrives at the carrier through a pipeline that re-encodes it.** The provenance did not fail cryptographically. It was simply not there any more.

**The platform behavior is the precise analogy for a claims intake portal**, and we should say it that way: the platform reads the manifest, keeps what it learned **in its own database**, and hands on a file with nothing in it. **That is provenance held by the intermediary rather than by the evidence.** Which is exactly the position an insurer, a reinsurer or opposing counsel should not accept, and it is the shape of dependency the whole architecture exists to avoid.

**Our record is not attached to the file, so there is nothing on the file to strip.** The fingerprint is published separately and the file can be stripped bare and still resolve, **provided the bytes are unchanged.** That proviso is real and we carry it honestly: **a re-encode breaks our check too.** The difference is that a stripped manifest leaves nothing to conclude, while a failed hash fails loudly and the original still verifies for whoever holds it. **We prove a specific file, not a resemblance.**

**The reach gap changes the sizing of the device threat, if it holds.** If iPhone has no native C2PA, then the majority of US claimants cannot produce a device-signed capture at all, no matter what Leica, Sony, Canon and Google ship. **And a carrier cannot issue handsets to its policyholders. It can issue an application.** That is the honest form of the reach argument: installed base and control, not capability.

**The counter-pressure to watch.** If durable watermarking or perceptual fingerprinting matures out of research, the survival gap narrows. Collomosse's line of work is the thing to track, and **it is being done by the standard's own people, which means they know this is the weakness.**

## Open questions

- **Test it rather than cite it.** Push a Pixel 10 capture through a real carrier intake portal and through the platforms named above, and record what survives. **This is a half-day experiment and it converts a secondary claim into our own primary evidence.** It is the single highest-value unclaimed fact in the cluster.
- **Confirm Apple's position from Apple**, not from an absence in tracker lists.
- What share of US insurance claim photographs originate on iPhone? That number sizes the reach gap and we do not have it.
- Does any carrier intake portal preserve original bytes rather than re-encoding? **If some do, the survival gap is narrower than it looks and we should know which.**
- Collomosse et al. on durable credentials, IEEE Computer Graphics and Applications. Not read.

## Child links to follow

- Collomosse et al., durable content credentials, IEEE CG&A
- *The Birthmark Standard: Privacy-Preserving Photo Authentication via Hardware Roots of Trust and Consortium Blockchain*, arXiv 2602.04933. **Architecturally very close to ours and unread.**
- *Editing Away the Evidence: Diffusion-Based Image Manipulation and the Failure Modes of Robust Watermarking*, arXiv 2603.12949
- Apple's C2PA position, primary
- An empirical stripping test, run by us
