---
node: buchanan-c2pa-android-broken-2026
cluster: competitive-landscape
themes: [capture-provenance, hardware-tee, threat-models, sensor-root-of-trust, indelible-positioning, anchor-vs-reach, trust-in-function-not-org]
status: analyzed
title: "C2PA Cameras Do Not Survive Contact With Reality (David Buchanan, retr0id)"
author: "David Buchanan (retr0id)"
url: https://www.da.vidbuchanan.co.uk/blog/android-c2pa.html
source_type: article
date_published: 2026-08-25
date_captured: 2026-09-08
cite_authors: Buchanan, D.
cite_year: 2026
cite_date: 2026, August 25
cite_title: C2PA cameras do not survive contact with reality
cite_container: da.vidbuchanan.co.uk
cite_type: webpage
cite_status: agent-verified
epistemic_status: "primary, READ IN FULL in a rendering browser. Independent security research by a well-known researcher, coordinated-disclosed 90+ days before publication, with working proof-of-concept forgeries published, a public PoC gist, and a named tool (`keystork`). **Google confirmed the finding by paying a $7,500 bounty while closing the report 'Won't fix (infeasible)'** which is unusually strong corroboration. Claims about specific device models are the author's and untested by us. **This is the most consequential technical source in this cluster and it cuts at our own roadmap, not only at competitors.**"
relevance: falsifies the security premise of device-layer C2PA on Android, including the Pixel 10 implementation this corpus previously described as stronger than ours. It also vindicates our claim law and puts the forward-built attestation ruling in immediate danger.
parents: [pixel-10-c2pa-titan-m2]
children: []
---

# Buchanan: C2PA on Android is broken and cannot realistically be patched

## Summary

**A working AI-generated image that C2PA reports as an unedited photograph straight out of Pixel Camera.** And a video that YouTube labelled "captured with a camera." The author attacked the strongest implementation deliberately, and Google closed his report **"Won't fix (infeasible)"** while paying him a bounty.

## Key claims (with quotes)

### The argument, in his own structure

> "C2PA camera apps on the Android platform rely on Key Attestation and/or Google Play Integrity, to prevent users from tampering with the app to sign arbitrary files (as opposed to data from the device's image sensor). **Being able to sign arbitrary files breaks C2PA's trust model.** Root privilege escalation exploits break Android's Key Attestation security model, and Play Integrity likewise. Android devices can be rooted via low-cost hardware fault injection attacks. Hardware vulnerabilities in existing devices cannot be patched... **Therefore, C2PA on the Android platform is broken, in a way that cannot be realistically patched.**"

**He states plainly why he chose Pixel:** quoting Google's own Assurance Level 2 claim, "i.e. **I'm attacking the 'strongest' implementation, just to make a point.**"

### Why hardware key protection does not save it, and this is the crux

Attestation checks whether the bootloader is locked, whether AVB keys are the vendor's, and whether the device has the latest security update. Rooting by *unlocking the bootloader* is caught. **Rooting by exploit is not:**

> "if you root a device via an exploit, the attestation mechanism has no reliable way to 'notice'. The bootloader is still locked, the AVB keys are unmodified, and the device is still running whatever security update it booted with initially. **Now Google's servers will happily provision keys to a compromised device.**"

And then the sentence that matters most:

> "The C2PA keys are still protected by hardware security, inside StrongBox (in Titan M2, on newer Pixel devices). This does stop an attacker from pulling out the keys, even with root. **However, an attacker does not need the raw key material! As root, they can ask StrongBox to use these keys to sign whatever data they like**, and produce C2PA forgeries (or decrypt your Signal inbox, among other bad things)."

**Hardware key protection protects the key. It does not protect the meaning of the signature.**

### What exists in the wild

> "one-click root exploits exist in-the-wild for fully-patched Google Pixel devices (via **CVE-2026-43499**)"

Tooling: **Root My Pixel** for the root, then his own **`keystork`**, a client/server tool allowing "arbitrary operations against the KeyStore API, while impersonating any installed app." A public "sign any image" PoC gist against Pixel Camera. Tested on **Pixel 8a and 9a**.

**An aside he makes, which is damning about prioritisation:** Meta patched CVE-2026-43499 on Quest headsets "near the start of the month, to stop people from cheating in VR video games. **It's absolutely bonkers to me that Google has not issued a patch for even their flagship Pixel devices yet.**"

### Google's response

> "Google chose to award me a $7500 bounty... 'While hardware glitching and side channel attacks are out of scope for our bug bounty program, our security team found your findings valuable'"

and closed the report with status **"Won't fix (infeasible)."** His conclusion:

> "**The most obvious (to me) C2PA attack vector is out of scope for Google's VRP. Thus, the VRP does not meaningfully protect Android C2PA implementations.**"

### Why it will not be fixed

> "fixing C2PA on Android is going to involve **completely rearchitecting the software stack. The entire image processing pipeline, including all the fancy AI stuff, would need to run inside a secure enclave with strong hardware memory protection.**"

> "It just doesn't make sense to do all that rearchitecting, **when you still can't stop 'picture of screen' style attacks.**"

### Breadth, and it is not Pixel-specific

> "there are several other 'C2PA Camera' apps on Android. All those I've investigated rely on either Key Attestation or Play Integrity for their security. **They are all broken in the same way**, except they're not exclusive to Google Pixel devices. This means you don't need to root a Pixel device, **you can pick the cheapest and most vulnerable device in the whole Android ecosystem** to run your exploit on."

He points at the C2PA conformant-products list: "All that include `Android_KeyAttestation` or `Google_PlayIntegrity` in their `attestationMethods` list are likely vulnerable."

### One mitigation that does work, and two further findings

**Samsung's RKP** (Real-time Kernel Protection), using an EL2 hypervisor, defeats his current PTE bit-flip strategy on Samsung devices. He has alternate strategies planned but unimplemented.

**A private key disclosure vulnerability**, reported and patched by Google within a day. And the detail that follows it:

> "I assume Google has revoked this particular key by now... However **most C2PA verification tools do not check for revocation.**"

**On Apple:** their rumoured provenance solution "doesn't exist yet," and he suspects "their vertical integration will give them a significant advantage, which might shift the lowest-hanging-fruit attacks into the optical domain (taking pictures of screens, etc.)"

**Prior art in the critique:** he credits **Dr. Neal Krawetz of Hacker Factor**, who "has been sounding the alarm about it for years," and the **Provenance and Authenticity Standards Assessment Working Group (PASAWG)**.

## Relevance to indelible

### 1. It corrects this corpus, and I should say so plainly

**[[pixel-10-c2pa-titan-m2]] describes the Pixel implementation as "a hardware root of trust and a privacy design, and ours is neither yet," and says we must never imply parity.** That framing was right about our own limits and **wrong about the strength of theirs.** Assurance Level 2 does not mean what a reader would assume: **the key is safe and the claim it signs is not.**

**The correct comparison is not "they have hardware attestation and we do not."** It is that **device attestation on Android does not currently support the conclusion anyone draws from it**, on any implementation, including the best one.

### 2. It applies to us, and this is the part to be sober about

**Our roadmap includes per-capture signing in the secure element. If we deploy it on Android, we inherit this attack exactly.** A rooted device can ask StrongBox or the TEE to sign whatever bytes it likes. **Our TEEPIN session-bind signature has the same exposure.**

**We must not read this as a competitor's problem. It is a property of the platform we build on.**

### 3. But it does not touch the anchor tier, and the reason is precise

**C2PA's claim is "this image came from this camera sensor." That is the claim the attack destroys.**

**Our anchor-tier claim is narrower: these exact bytes existed at this time and have not changed since.** That claim never depended on device attestation, so **root does not touch it.** A rooted attacker can anchor a generated image, exactly as they can anchor any file. **What they cannot do is make it predate its own creation, or alter it afterwards without the hash failing.**

**So the attack destroys attestation-of-origin. It does not destroy proof-of-existence-and-integrity.** That distinction is the whole of our anchor tier and it holds.

### 4. Claim law was right, and this is empirical vindication of a rule that felt fussy

Claim law already forbids: *signing at the sensor chip level · hardware-verified provenance · a certified hardware device · attested at capture*. And: **"watch for any phrase pairing a hardware word with a truth word."** It already records that **device grade is self-reported by the capture client, not independently attested.**

**Every one of those prohibitions is now empirically justified rather than merely cautious.** The organisations that made the hardware-word-plus-truth-word claim are the ones with forged demos on the public internet.

**We should not be triumphant about this.** The same discipline that protects us also constrains what we may ever claim about our own secure-element work.

### 5. ⚠ The forward-built ruling is in immediate danger

**`SPRINT_STATUS.md` records that deliverables are being written on the assumption that "TEE and TEEPIN per-capture attestation" lands before presentation.** The safeguard is that no claim ships until cleared against verified deployment state.

**This research says that class of attestation, on Android, is broken in a way its own vendor has declined to fix.** If an artifact ships claiming hardware-attested capture, **we would be making precisely the claim a security researcher has publicly falsified, on our own platform, with working forgeries online.**

**Escalated. This is not S4's call.** But no artifact S4 owns will carry a hardware-attestation claim until EE and the C.I.C. have ruled.

### 6. "Most C2PA verification tools do not check for revocation" closes a loop

Nikon revoked every certificate it ever issued. **If most verifiers do not check revocation, then Nikon-signed forgeries may still validate in common tools**, and the revocation that was supposed to contain the damage did not reach the verifiers. **See [[nikon-c2pa-certificate-revocation-2025]]. The two findings together are worse than either alone.**

### 7. The analog hole is now the ecosystem's own argument

**"You still can't stop 'picture of screen' style attacks"** is Buchanan's reason the rearchitecting is not worth doing. Our own claim law already states the analog hole is permanent and that saying so is the most credible thing on the page. **A security researcher independently reaching the same conclusion is worth citing when we state our own limit.**

## Open questions

- ~~Does this attack chain apply to iOS?~~ **Closed 8 September, as far as it can be.** It cannot apply yet, because there is nothing to attack: Apple Reference Image has not shipped. Buchanan's own expectation is that **"their vertical integration will give them a significant advantage, which might shift the lowest-hanging-fruit attacks into the optical domain (taking pictures of screens, etc.)"** So the honest statement is **not "iOS is safe" but "iOS is unproven and structurally better placed."** Re-open when ARI ships. See [[apple-reference-image-ari]].
- ~~Does Samsung's RKP mitigation change the picture?~~ **Closed 8 September, and the answer is narrower than it first looks.** RKP defeats **his current hardware fault-injection strategy only.** Samsung's EL2 hypervisor prevents overwriting page-table entries even when he can flip bits by glitching. **It says nothing about the software root path**, which he describes as having "stole my thunder" because exploits are more convenient when they exist. He also has "several plans for alternate strategies," one of which "should work even in the presence of hardware memory encryption." **So RKP raises the cost of one path on one vendor. It is not a fix, and the Snapdragon and Truepic path is not established as safe by it.**
- **What does the C2PA conformant-products list actually contain?** The conformance explorer at `spec.c2pa.org/conformance-explorer/` did not render its data to a fetcher. **It would tell us exactly which implementations declare the vulnerable attestation methods.**
- **Dr. Neal Krawetz / Hacker Factor** has apparently been publishing this critique for years and is entirely absent from our corpus. **Significant gap.**
- **PASAWG**, the Provenance and Authenticity Standards Assessment Working Group, is likewise uncaptured.
- Has C2PA the organisation responded publicly?

## Child links to follow

- **Neal Krawetz / Hacker Factor** on C2PA, years of critique, uncaptured
- **PASAWG**
- The C2PA conformance explorer JSON, for the attestationMethods field
- Buchanan's earlier work, "Can You Get Root With Only a Cigarette Lighter?"
- [[pixel-10-c2pa-titan-m2]] and [[nikon-c2pa-certificate-revocation-2025]], both of which this revises
