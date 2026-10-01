---
node: krawetz-pixel-glitter-milk-disclosure
cluster: adversarial-analysis
themes: [capture-provenance, hardware-tee, threat-models, anchor-vs-reach, indelible-positioning, sensor-root-of-trust]
status: analyzed
title: "C2PA and Pixel Glitter Milk (Neal Krawetz, Hacker Factor, August 2026)"
author: "Neal Krawetz (Hacker Factor)"
url: https://hackerfactor.com/blog/index.php?/archives/1102-C2PA-and-Pixel-Glitter-Milk.html
source_type: article
date_published: 2026-08-25
date_captured: 2026-09-10
cite_authors: Krawetz, N.
cite_year: 2026
cite_date: 2026, August 25
cite_title: C2PA and Pixel glitter milk
cite_container: The Hacker Factor Blog
cite_type: webpage
cite_status: agent-verified
epistemic_status: "primary, **read via a rendering browser; the first roughly 11,000 characters captured, covering the forgery demonstration, the disclosure history and the full vulnerability description.** ⚠ **The tail is unread.** Published **the same day as Buchanan's own write-up**, and it is the coordinating researcher's account of the same disclosure rather than an independent finding. **He is deliberately vague on the root step 'because I don't want to enable bad actors', so the exploit detail here is partial by the author's choice.** The Google representative's November 2025 statement is Krawetz's paraphrase of a meeting, not a quotation from Google."
relevance: "the disclosure history behind escalation 20, and it changes what we know in three ways: Google was warned in November 2025 and rebutted with a category error, the mechanism has a formal name (confused deputy), and Google's on-device trusted timestamp signs forgeries faithfully."
parents: [buchanan-c2pa-android-broken-2026, pasawg-umbc-working-group, pixel-10-c2pa-titan-m2]
children: []
---

# Glitter Milk: the disclosure behind escalation 20, and the sentence Google said in the room

## Summary

**A fabricated news story about unicorn cows, illustrated with an AI-generated photograph that Adobe Inspect and CAI Verify both report as a genuine Pixel 10 Pro capture** with a Google-issued certificate, a valid chain to the C2PA trust list, and a real signed timestamp.

**Krawetz's own framing: "It's a forgery. The picture is AI generated and the news article is fiction, but Google's signatures are real."**

**This is the coordinating account behind the Buchanan finding already in this cluster**, published the same day, and it adds three things that node does not have.

## Key claims (with quotes)

### What validates, and where

The image carries C2PA metadata saying "Created by Pixel Camera," with a 1024x768 preview. Everything "is consistent with a real photo from a Google Pixel camera."

> "This picture has **a valid X.509 certificate chain that traces back to the C2PA-managed trust list.** The certificate is issued by Google for the Pixel cameras. **To my knowledge, nobody can forge this signature; this was really signed by a Google Pixel camera.**"

**Adobe's Inspect service** "reports that this is a legitimate photo from a Pixel Camera, recorded on May 25, 2026." **CAI Verify** reports "captured media," from Google LLC, "Conformant," with a verified timestamp.

### ⭐⭐ The signed timestamp is genuine, and it timestamps a lie

> "The cryptographic signature includes a signed timestamp. The timestamp is dated **'2026-05-25 17:04:19 GMT'** and the signer is Google. **Again, I cannot forge this signed timestamp; this is real.**"

**Google's on-device trusted clock, the offline TSA their security blog presents as a durability feature, faithfully timestamps the forgery.**

### ⭐⭐⭐ The disclosure history, and the sentence that matters most

**September 2025:** Google's Pixel 10 C2PA announcement, quoted in full including the Assurance Level 2 and offline-timestamp claims.

**November 2025:** "PASAWG, one of my coworkers (Shawn), and I reported to representatives from Google and C2PA about a potential problem... we theorized that **someone with root on the device could sign any picture as if it were from the camera.**"

> "While the C2PA representative listened to the concerns, **the Google representative was adamant that this type of attack was not possible. In particular, the signing keys are stored in a secure chip and cannot be extracted, and the Android architecture prevents unauthorized applications from accessing the keys.**"

**May 2026:** Buchanan contacted him having implemented it. **25 August 2026:** published, 90 days after vendor notification, per responsible disclosure.

### The two-minute proof

Krawetz set a challenge rather than trusting the claim: he generated a unicorn-cow image in ChatGPT, **stripped its C2PA manifest**, re-encoded to JPEG, **copied metadata from a real Pixel 10**, and deliberately left artifacts, a wrong EXIF date and the camera model **"Pixel 10 Pro Totally Legit."**

> "**Two minutes later (not kidding), retr0id sent the signed forgery back to me.** That two minutes includes receiving the image from me, transferring it to the Google Pixel for signing, signing it, and zipping it up to send back... **This means that it's mostly an automated exploit.**"

> "the forgery (excluding my intentional artifacts) is **indistinguishable from a real photo. C2PA's metadata provides no reliable assurance of provenance or authenticity.**"

### ⭐⭐⭐ The mechanism has a formal name

> "The C2PA signing keys are in a subsystem called 'StrongBox'... **The keys go in and never come out.** You need a special program in the Trusted Execution Environment (TEE) to access the keys."

> "**Step 2: Sign your data.** Find the program that signs the C2PA metadata using the protected keys. Use the program to sign anything. **This is a Confused Deputy attack.** When using Android's secured environment, only the TEE program can submit data to be signed, but **the root user can provide any data to the signing program. Fixing this part of the problem requires redesigning the entire Android security model. In other words, there is no easy patch.**"

### On getting root, and why it will not be closed

The hardware route is "a well-known chip-based approach," and "**the underlying methodology has been around for at least a decade. Moreover, preventing this attack vector requires completely redesigning the hardware architecture.**"

> "During the 90-day responsible disclosure waiting period, **two other software-only exploits came out that also granted root access.** It doesn't matter that these software exploits have been patched; **a malicious attacker won't patch their system and can gain root access on their own device.**"

### Independent convergence

> "I had been contacted by other researchers who thought that they found the same theoretical flaw. **One in Canada, one in the US, and one in the UK**; this shows that other people are thinking the same way. **(And just because I didn't list any state-sponsored threat actors doesn't mean they are not also evaluating this vulnerability.)**"

## Relevance to indelible

### 1. ⭐⭐⭐ "Confused deputy" is the name we should be using

**It is the established security term for exactly this: a privileged component performing an action on behalf of a caller who should not be permitted to request it.** The deputy is not compromised; it is confused about who is asking.

**This is precise, citable, and it retires a lot of hand-waving.** The mechanism is not "hardware security is broken." **It is that hardware key protection answers custody and never answered authorization**, and the formal name for the gap is a confused deputy.

**Use it.** It travels better than any phrasing of our own, it is neutral rather than accusatory, and it makes the boundary obvious to a technical reader in three words.

### 2. ⭐⭐ Google was told a year ago and answered with a category error, in the room

**This is the single most consequential paragraph for escalation 20.**

PASAWG and Krawetz described the attack in **November 2025**. The recorded Google response was that **the keys cannot be extracted** and that **Android prevents unauthorized applications from accessing them.**

**Both statements are true. Neither is responsive.** The attack never needed to extract a key or to be an unauthorized application: it asks the authorized signing path to sign attacker-supplied bytes. **The rebuttal is about custody; the attack is about authorization.**

**Why this matters to us rather than being schadenfreude.** It is evidence that **this specific confusion is easy for competent people to make**, made by the vendor with the most at stake, in a meeting convened to discuss it. **Any B2 design review of ours must be structured so that the same answer cannot pass**, and the question to ask is not "can the key be extracted" but **"what exactly can root ask the signer to sign, and how would anyone downstream know."**

**Recorded with a caveat: this is Krawetz's account of a meeting, not a Google statement.** It should not be quoted as Google's words in any external artifact.

### 3. Google's trusted timestamp signs forgeries, which bounds a mechanism RF-6 was interested in

**The Pixel offline TSA looked genuinely useful when [[pixel-10-c2pa-titan-m2]] was read: a hardware-isolated clock, synchronized while online, issuing signed timestamps at shutter press with no connectivity.**

**This shows what it is worth in the presence of root: the timestamp is real, correct, and attached to a fabrication.** A trusted clock that certifies *when a lie was signed* is doing its job perfectly and delivering nothing.

**The lesson for RF-6, and it is a sharpening rather than a discouragement:** a time attestation is only as good as the binding between the clock and the thing being timed. **Our anchor's binding is that the bytes are in the block. Nobody has to vouch for anything, which is why root does not reach it.** A device-held trusted clock has to vouch, and a confused deputy will make it vouch for anything.

### 4. The 90-day window closing with two fresh root exploits is the durability argument

**Between notification and publication, two software-only root exploits appeared and were patched.** Krawetz's point is the one that matters: **an attacker does not patch their own device.**

**Combined with "preventing this attack vector requires completely redesigning the hardware architecture" and "there is no easy patch," the honest forecast is that this does not get fixed on current hardware.** That is directly load-bearing for the half of escalation 20 that asks whether B2 is worth building, and it should reach EE.

### 5. Three independent researchers reached the same theory before anyone implemented it

**Canada, US, UK, plus PASAWG, plus Buchanan.** The flaw was not obscure. **It was visible to everyone who looked carefully at the architecture and invisible to everyone who read the marketing.**

**That is the argument for reading primaries**, and it is also a caution: **our own architecture deserves the same treatment from people who did not design it.** PASAWG's existence, and the fact that Krawetz attends as "a guest and resource," is a concrete route to that. **The gap that the [[pasawg-umbc-working-group]] node flagged, that C2PA has an independent formal analysis and we have none, now has a plausible address attached to it.**

### 6. It connects two of our load-bearing sources into one thread

**Krawetz is a regular PASAWG attendee.** The corpus treated the Krawetz critique and the UMBC formal analysis as independent confirmations of each other. **They are not fully independent, and we should stop describing them as though they were.**

**This does not weaken either.** PASAWG's formal methods are a different instrument from Krawetz's empirical work, and Buchanan is genuinely independent of both. **But "three independent sources" should become "two research programs and one independent implementer, with one person moving between them."** That is still strong and it is accurate.

## Open questions

- **The tail of this post is unread**, from the "As an aside" paragraph onward.
- **Who is "Shawn"?** Named as a coworker and co-reporter. **The [[pasawg-umbc-working-group]] node records that no participants are named on their site; this is one name.**
- **Did Google respond after publication?** The post covers up to disclosure; a Google statement would matter, especially given the "Won't fix (infeasible)" bounty closure Buchanan reported.
- **What did the C2PA representative do after November 2025?** They "listened," unlike Google. Whether the specification or conformance program changed in response is a question for tracker item 95.
- **Does the C2PA trust list still include the Google Pixel certificate?** If a forgery chain traces to the managed trust list, revocation is the obvious response and revocation is the thing Nikon showed is catastrophic.

## Sources referenced in this node

```refs
- key: google-pixel-c2pa-announcement-2025
  authors: Lynch, E., & Hanna, S.
  year: 2025
  date: 2025, September 10
  title: How Pixel and Android are bringing a new level of trust to your images with C2PA Content Credentials
  container: Google
  type: webpage
  status: agent-verified
  url: https://blog.google/security/pixel-android-trusted-images-c2pa-content-credentials/
```

## Child links to follow

- The unread tail of this post
- Any Google response published after 25 August 2026
- [[buchanan-c2pa-android-broken-2026]], the implementer's own account of the same work
- [[pasawg-umbc-working-group]], now connected to Krawetz by attendance
- [[pixel-10-c2pa-titan-m2]], whose offline TSA this bounds
