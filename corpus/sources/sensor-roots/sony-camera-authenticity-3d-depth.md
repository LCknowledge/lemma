---
node: sony-camera-authenticity-3d-depth
cluster: sensor-roots
themes: [sensor-root-of-trust, capture-provenance, anchor-vs-reach, threat-models, hardware-tee]
status: analyzed
title: "Sony Camera Authenticity Solution, 3D depth on a single light axis (authenticity.sony.net): a major manufacturer states the analog hole in its own marketing, then sells the countermeasure, and nobody outside Sony has tested it"
author: "Sony Corporation"
url: https://authenticity.sony.net/camera/en-us/
source_type: org-site
date_published: unknown
date_captured: 2026-09-12
epistemic_status: "**primary, the vendor's own product page, quoted verbatim rather than from press coverage or roundups.** ⚠ **This is marketing and specification copy, not a technical white paper or a security analysis.** **No page date is published, so `date_published` is `unknown` rather than guessed.** ⛔ **The mechanism producing the depth is described only as proprietary; Sony does not name it, and dual-pixel phase detection remains the obvious candidate and is UNCONFIRMED.** ⛔⛔ **No independent evaluation of the replay defense was located, which is the half of PC-7 that stays open.** **Supporting detail on supported bodies and the C2PA firmware timeline came from Sony's own Alpha Universe and pro.sony pages via search and was NOT read in full.** **Read for PC-7.**"
relevance: "PC-7 is the most RF-4-relevant open question in the corpus: whether anyone has built and tested a sensor-level defense against screen and print replay. Sony has built one and shipped it, states the problem in the same words our honesty floor uses, and claims the countermeasure works without any published independent test."
parents: [cmos-image-sensor-puf, apple-reference-image-2026]
children: [sony-image-validation-site, dual-pixel-phase-detection-depth]
cite_authors: Sony Corporation
cite_year: 2026
cite_title: "Camera Authenticity Solution"
cite_container: "Sony Corporation"
cite_publisher: Sony Corporation
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# Sony Camera Authenticity Solution: 3D depth on a single light axis

## Summary

**Sony sells the countermeasure to the attack our honesty floor says is permanent, and the page opens by conceding the attack.**

## Key claims (with quotes)

### 1. 🚨🚨 Sony states the analog hole, in its own product copy

> *"A digital signature alone cannot determine whether the captured image is of an actual 3D subject, or of an image or video projected on a high-definition monitor."*

⭐⭐⭐ **That is our permanent caveat, written by a camera manufacturer, on the page selling its authenticity product.** **The corpus already records the honesty floor stated in independent normative documents: IETF RFC 9943, Vermont 12 V.S.A. § 1913, a C2PA co-founder at Microsoft Research, Canon's own footnotes, and [[friedman-trustworthy-digital-camera-1993]]'s conclusion that *"it will always be possible to lie with a photograph."*** **Sony is another, and it is the most commercially motivated one yet: a vendor conceding the limit of signing in the sentence before it pitches the fix.**

### 2. The countermeasure, and the design property that matters

> *"By using cameras from Sony, both the image and the 3D depth information can be captured on the sensor along the single light axis, providing information of high authenticity."*

> *"By verifying 3D depth information, it is possible to verify that an actual real subject was shot."*

⭐⭐ **The single light axis is the load-bearing idea.** **Depth and image share one optical path and one sensor, so an attacker cannot easily feed a real scene to the depth channel and a fake one to the image channel.** 🚨 **That is precisely the DECOUPLING attack Cao uses to reject Rosenfeld's light-sensor PUF in [[cmos-image-sensor-puf]], answered by construction rather than by protocol.** **Same failure mode, same fix, arrived at independently by a manufacturer.**

⛔ **What Sony does NOT say is how the depth is produced.** **"Proprietary technology in the image sensor" is the whole disclosure.** ⚠ **Dual-pixel phase detection is the obvious candidate and this node does not assert it.**

### 3. The keys are in hardware, which carries a known consequence

> *"The keys used for digital signatures are securely held in the hardware chipset, providing a high level of security."*

⚠ **This is the same architecture escalation 20 is about.** **[[katz-tamper-proof-hardware-uc-2007]] and [[goyal-founding-crypto-tamper-proof-tokens-2010]] establish that in the formal model, possession of such a token is unrestricted authority to invoke it.** **Key protection answers custody and never answers authorization.** ⭐ **Sony's depth check is interesting precisely because it does not rest on the key: it constrains what the sensor will attest to, rather than who may ask it to attest.**

### 4. 🚨 The validation site makes claims we are forbidden to make, and binds time to a server

**The Image Validation Site is stated to confirm:**

> *"Image was shot on camera"; "Confirm real subject was captured (not photo of photo, not video of video)"; "Actual time of image capture based on server time"*

⛔ **"Confirm real subject was captured" is a scene-truth claim.** **Claim law forbids us that class of statement outright, and a vendor is making it in product copy.** ⚠ **We should expect a carrier who has read Sony's page to assume such claims are normal, and the honest response is to explain what our system does and does not establish rather than to match their language.**

⭐⭐ **And "actual time of image capture based on server time" is RF-6's problem answered by a network round trip to Sony.** **The corpus now holds three flagship capture-provenance deployments that depend on the vendor's servers: the Pixel 10's four-second signing gap, Apple's Private Cloud Compute in [[apple-reference-image-2026]], and Sony's validation site for time.** 🚨 **Nobody in this market has built capture provenance without a server in the loop.** **Our sponsorship proxy is the same family of dependency and the disclosure discipline should continue, now with the observation that it is universal rather than peculiar to us.**

## Relevance to indelible

⭐⭐⭐ **The most useful finding is the concession.** **When an artifact of ours says a signature cannot tell a real scene from a photograph of a screen, we are now able to cite Sony saying it first, on the page where they sell the alternative.** **That is stronger than saying it about ourselves, and it converts our honesty floor from an admission into an industry fact.**

🚨 **The second finding is a gap, and it is the half of PC-7 that stays open.** **Sony claims the depth check establishes a real subject was shot. No independent evaluation of that claim was located.** ⚠ **A vendor's untested claim about a replay defense is exactly the kind of thing that should not be repeated by us, in either direction: we may not cite it as evidence the problem is solved, and we may not assert it fails.**

⭐⭐ **The third is a design input for RF-4, and it is real.** **RF-4 catalogues candidate signals for detecting screen replay. Sony has a shipping answer built on depth captured through the same optical path as the image.** **RF-4(b) currently lists passive scene physics and RF-4(a) active probing; single-axis depth belongs in that frontier explicitly and is not there.** ⚠ **Not proposing an amendment: four canon amendments already stack unreviewed and adding a fifth is the problem the stack already demonstrates.** **Recorded for the joint review.**

⛔ **What may not be said:** that we detect screen replay, that depth sensing solves the analog hole, or that Sony's approach is broken. **The first is false, the second is unevaluated, and the third is unevidenced.**

## Open questions

1. ⛔ **Has anyone independently tested the depth check against a high-quality replay?** **This is PC-7's second half and nothing was found.** ⭐ **It is also a cheap experiment for somebody with an Alpha body and a good monitor**, which makes it a candidate for the device-test list that already holds carried-forward items 2 and 77. **UNBLOCKER: a Sony Alpha 1, 7S III, 7 IV or 9 III, a high-resolution display, and someone to run it.**
2. ⛔ **What produces the depth?** **Sony says proprietary and nothing else.** **UNBLOCKER: a Sony technical white paper, a patent, or a teardown.** ⚠ **Phase detection is a guess and must stay labelled as one.**
3. ⭐ **How far does single-axis depth generalise?** **A phone's main camera has phase-detection pixels already.** **Whether the same construction is available on commodity hardware, rather than on professional bodies, decides whether it is relevant to a claims deployment at all.**
4. ⚠ **What does the depth metadata cost in bytes, and does it survive the pipeline?** **It rides in C2PA metadata, which the corpus records as routinely stripped**, and Krawetz identifies payload size as the driver of stripping. **A replay defense that is stripped at intake defends nothing.**

## Child links to follow

- **sony-image-validation-site.** The verification endpoint and its claims, including server-based capture time. **Forward reference: spawned but unwritten.**
- **dual-pixel-phase-detection-depth.** The candidate mechanism, unconfirmed. **Forward reference: spawned but unwritten.**
