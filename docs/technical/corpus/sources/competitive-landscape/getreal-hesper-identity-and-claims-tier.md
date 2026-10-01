---
node: getreal-hesper-identity-and-claims-tier
cluster: competitive-landscape
themes: [market-demand, insurance-economics, threat-models, indelible-positioning, capture-provenance]
status: analyzed
title: "GetReal Security and Hesper AI: the identity layer and the claims-investigation layer, and neither is where we thought"
author: GetReal Security; Hesper AI (Pankaj Dhariwal and Nitish Badu), profiled by Y Combinator
url: https://getrealsecurity.com
source_type: org-site
date_published: 2026-09-10
date_captured: 2026-09-10
epistemic_status: "**primary vendor material, both read in a rendering browser.** GetReal's homepage read in full, including the nine named analysis layers, its statistics with attributions, and its use cases. Hesper AI read from **its Y Combinator company profile, which is a primary listing**, plus its holding page at `hesper.ai`. ⚠ **`hesper.ai` is a different company**, an HR AI product, and the operating domain is `gethesperai.com`, **which was not read**. **Two searches failed to find Hesper before a third located it**, which is recorded below because the first two nearly produced a false 'no such company' finding. **Vendor statistics are self-reported or attributed by the vendor to Gartner, and none was verified against a primary Gartner document.**"
relevance: "item 20 filed these as vendor nodes. Neither is a media-forensics competitor. GetReal is the clearest instance of the real-time identity vein the C.I.C. opened on 8 September, and Hesper AI is an AI claims investigator working the exact buyer indelible.Imagery sells to."
parents: [detection-tier-vendors-2026, verisk-identity-fraud-2025]
children: [gethesperai-product-detail]
cite_title: GetReal Security and Hesper AI vendor profiles
cite_type: webpage
cite_status: agent-verified
cite_provenance: composite
---

# GetReal Security and Hesper AI

## Summary

Item 20 listed these as two vendors to profile. **Neither turned out to be a media-forensics competitor, and each lands on a different open thread of ours.**

## Key claims (with quotes)

### GetReal Security: zero-trust at the human layer

> "Bring **zero-trust security to the human layer** and easily stop deepfakes, imposter candidates, fraud and insider threats before the damage is done."

> "GetReal is the only **multimodal identity defense** to verify the authenticity of people in files and **real-time digital interactions**."

Three products: multimodal deepfake detection across video, voice and image **files and real-time streams**; **real-time identity authentication** during live calls, "correlating biometric, behavioral, and context signals"; and real-time policy enforcement. Plus an "Identity Threat Graph."

**⭐ Their differentiator claim is a nine-layer stack, and one of the layers reads C2PA:**

> "**Content Credential Analysis.** We scan the content to verify authenticity, origin, and edits by identifying embedded signatures, watermarks, or **C2PA credentials**."

Alongside Pixel, Physical, **Provenance**, Semantic, Human Signals, Biometric, Behavioral and Environmental analysis.

> "Unlike legacy, **AI-only black box detection methods**, GetReal combines cybersecurity and digital content forensics expertise."

**Their stated figures**, with attributions as printed:

* **"62% of organizations have experienced a deepfake attack in the past 12 months."** Source given as Gartner.
* **"41% of enterprises surveyed by GetReal unknowingly hired a physical imposter."** Their own study.
* **"25% of all job applicants by 2028 will be fake."** Source given as Gartner.

### Hesper AI: an AI claims investigator, in our buyer

**Y Combinator Fall 2026, founded 2026, two people, New York City.** Tagged **INSURANCE, FRAUD DETECTION, AI.** Operating domain `gethesperai.com`.

> "Hesper AI builds AI agents that investigate **P&C insurance claims end to end.**"

> "Hesper's agents read the claim file, **detect tampered documents**, verify facts, check coverage, flag inconsistencies, and produce an **audit-ready case file** in minutes, so insurers can **check every claim.**"

> "We work with **Claims and SIU orgs at Carriers, MGAs and TPAs**."

Founders are both ex-Nanonets (YC W17), one having scaled that company's revenue to $4M ARR.

## Relevance to indelible

**1. GetReal is the identity vein, already existing and funded.** The C.I.C. opened real-time identity and communication-modality verification as a live vein on 8 September and withdrew the framing that the detection tier is "not our market." **GetReal is that vein built as a product**: identity defense at the human layer, across files and live streams. **It sits closer to `indelible.Systems` than to `indelible.Imagery`** and should be read by whoever picks that thread up.

**2. ⭐ A detection vendor consumes C2PA as one signal among nine, and that is how a provenance signal is actually used.** Not as an answer, as an input. **This is directly relevant to how a carrier would consume our anchor**: not as a verdict but as one strong, cheap, deterministic input in a stack that otherwise runs on probabilistic models. **That is a better sales posture than positioning against the stack**, and it matches ADR-008's ladder, where the anchor answers one question crisply and says nothing about the rest.

**3. ⚠ Hesper AI is in our beachhead and is worth watching, without alarm.** Two people, founded this year, working Claims and SIU at carriers, MGAs and TPAs, promising to "check every claim." **They detect tampered documents; we prove origin and integrity of a capture.** Those are different mechanisms aimed at the same buyer and the same budget line. **No artifact should treat them as a competitor on the evidence available**, which is a YC listing, and their actual product was not read.

**The more useful observation is about the market rather than the company:** a YC batch is funding an AI claims investigator for P&C in 2026. **The buyer is real and other people can see it.**

**4. ⚠ A figure worth handing to S4, carefully.** GetReal prints **62% of organizations experiencing a deepfake attack in 12 months, attributed to Gartner.** Blocker 4b records that our deck's 43% figure is the audio-call subset while any-deepfake is 62%. **This is a second sighting of 62%, which is corroboration of the number's existence, not of its provenance.** Claim law is explicit that a reference list is not a citation. **The figure still resolves to a Gartner primary nobody here has opened, and item 69 is blocked precisely on Gartner access.** Do not promote it on this basis.

## Open questions

* **What does `gethesperai.com` actually claim?** The operating site was not read, and the YC listing is a summary written for investors. **That is the first thing to fix if this thread is picked up.**
* **Does Hesper touch image or video provenance at all, or only documents?** "Detect tampered documents" may or may not extend to claim photographs, and that decides whether they are adjacent or overlapping.
* **Who is behind GetReal?** Their material stresses "digital content forensics expertise" and cites a documentary on the Sadiq Khan voice attack. **Founder and advisor identities were not checked and may connect to the academic forensics community already in this corpus.**
* Are GetReal's Gartner attributions to a document we could obtain, or to the same bot-gated pages that block item 69?

## Child links to follow

* **`gethesperai.com`**, the operating product site, unread and the cheapest high-value follow-up here.
* **GetReal's leadership and research provenance**, which may link this node to the Farid and PASAWG cluster.
