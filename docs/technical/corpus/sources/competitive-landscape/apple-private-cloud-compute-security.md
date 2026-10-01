---
node: apple-private-cloud-compute-security
cluster: competitive-landscape
themes: [capture-provenance, hardware-tee, attested-computation, trust-in-function-not-org, unforgeability-vs-surveillance]
status: analyzed
title: "Apple Private Cloud Compute: what its privacy guarantee actually says, how far it can be checked, and the June 2026 change that moved it onto Google Cloud"
author: Apple Inc.
url: https://security.apple.com/documentation/private-cloud-compute/
source_type: org-site
date_published: 2026-06-08
date_captured: 2026-09-10
epistemic_status: "**primary vendor documentation, read in a rendering browser. Scope stated precisely because it is partial.** Read in full: the PCC Security Guide's landing page, including the verbatim statements of all five core requirements and the complete topic map of the guide, and the Apple Security Research blog index carrying the June 2024, October 2024 and **8 June 2026** PCC announcements in full. **NOT read: the individual guide chapters** (Stateless Computation, Non-Targetability, Attested Request Handling, Media Decoding and the rest), **the published source code, or the Virtual Research Environment.** Every quotation below is from a page that was opened. **The claim that the guarantee is checkable is Apple's, and this node does not verify it.**"
relevance: "Apple Reference Image creates its signature server-side in PCC at capture time, which makes PCC a capture-time dependency on one vendor's service rather than a verification-time one. This is where Apple's privacy claim can be read precisely, and the reading changes what the claim is."
parents: [apple-reference-image-ari]
children: [apple-reference-image-signing-flow]
cite_authors: Apple Inc.
cite_year: 2026
cite_title: Private Cloud Compute security guide
cite_publisher: Apple Inc.
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# Apple Private Cloud Compute

## Summary

Item 49 asked where Apple's "doesn't see the actual photo" claim could actually be checked. **Read at the source, that is not quite the claim Apple makes**, and the difference matters.

PCC's guarantee is about **access and retention**, not about non-receipt. Apple also does something no other party in this landscape does: it publishes source code for security-critical components and ships a Virtual Research Environment so outsiders can run the stack. **And on 8 June 2026 PCC stopped being confined to Apple's own data centers.**

## Key claims (with quotes)

### The five core requirements, verbatim

> "**Stateless computation on personal user data:** PCC must use the personal user data that it receives exclusively for the purpose of fulfilling the user's request. **User data must not be accessible after the response is returned to the user.**"

> "**Enforceable guarantees:** It must be possible to constrain and analyze all the components that critically contribute to the guarantees of the overall PCC system."

> "**No privileged runtime access:** PCC must not contain privileged interfaces that might enable Apple site reliability staff to bypass PCC privacy guarantees."

> "**Non-targetability:** An attacker should not be able to attempt to compromise personal data that belongs to specific, targeted PCC users without attempting a broad compromise of the entire PCC system."

> "**Verifiable transparency:** Security researchers need to be able to verify, with a high degree of confidence, that our privacy and security guarantees for PCC match our public promises."

**Note what the first one concedes in its own wording: "the personal user data that it receives."** PCC receives the data. The guarantee is that it is used only for the request and is not accessible afterwards.

The 2024 announcement puts it as **"personal user data sent to PCC isn't accessible to anyone other than the user, not even to Apple."** **Sent to. Not accessible.** That is a strong claim about access control and a different claim from not seeing.

### The guide's own topic list confirms images are decoded server-side

> "**Media Decoding:** A dedicated PCC worker **decodes untrusted compressed video and images into pixel buffers**, isolated from the workflows that consume them."

Alongside **Visual Lookup**, **Visual Generation** ("PCC runs the Apple Diffusion Model to generate images") and **Embedding Generation**.

**So the honest reading of item 49's question: the photo is decoded inside PCC.** Apple's protection is architectural isolation, non-retention and non-targetability, not the absence of the image from their infrastructure.

### ⭐ The verifiability apparatus is real, and it is more than anyone else in this landscape offers

> "we're making it possible for researchers to inspect and verify PCC's security and privacy guarantees by releasing tools and resources including a comprehensive PCC Security Guide, **the software binaries and source code of key PCC components**, and, in a first for any Apple platform, a **Virtual Research Environment, which allows anyone to install and test the PCC software on a Mac with Apple silicon.**"

The guide also documents **Release Transparency**, a **transparency log**, and **attestation bundles** whose contents and validation are specified in an appendix.

**This deserves saying plainly: it is a serious, checkable transparency programme**, and it is closer in spirit to our own re-derivation argument than anything else in the competitive corpus.

### 🚨 And on 8 June 2026, PCC left Apple's data centers

> "today we're expanding Private Cloud Compute (PCC) **beyond Apple's data centers**... we are collaborating with **Google and NVIDIA to run new Apple Intelligence workloads on Google Cloud Platform**, extending our industry-leading PCC privacy commitments to **third-party data centers for the first time.**"

## Relevance to indelible

**1. It reframes what Apple Reference Image depends on.** ARI's signature is created by PCC at capture time. **That is a capture-time dependency on a vendor service**, and since June 2026 that service may execute on Google Cloud Platform hardware. **An ARI-signed photograph therefore depends on Apple's service being reachable, being honest, and now on a third party's data center as well.**

**Our anchor tier depends on Sui's history remaining available and unrewritten.** ⚠ **Per binding claim law we do not get to call this a "no dependency" contrast.** The defensible distinction is the one already written down: **an assertion can be revoked by the party who made it, while a record can only be lost, and a record can be mirrored by anyone while standing-to-vouch cannot.** ARI is an assertion by Apple; ours is a record. **Say it that way or not at all.**

**2. ⚠ It removes a lazy line before anyone uses it.** It would be easy, and wrong, to say Apple sends your photo to the cloud. **Apple's stated architecture is stateless, non-targetable, isolated and unusually open to inspection.** An artifact attacking it on privacy would be attacking the best-documented privacy engineering in the landscape and would deserve the correction it got. **The accurate observation is narrower: ARI's proof is manufactured by a service, so it inherits that service's availability and governance, and Apple's own privacy design is not the weak point.**

**3. It sets a bar on verifiability that we should measure ourselves against rather than dismiss.** Published source for security-critical components, a research environment anyone can run, a transparency log, attestation. **Our claim that anyone re-derives the proof client-side is stronger in kind, because it needs no permission and no vendor at all.** But Apple has shipped a great deal of checkable apparatus around a much larger system, and **the honest comparison is between what each side actually lets an outsider check, not between our best sentence and their worst.**

**4. On the standard fragmenting.** ARI is not C2PA. Together with the corpus's existing finding that Apple is absent from C2PA, this is a second major capture-provenance scheme with its own trust root, its own verifier and now its own multi-vendor cloud footprint.

## Open questions

* **Does ARI send the photograph to PCC, or only capture telemetry?** ⭐ **This is the load-bearing question and it is not answered here.** The ARI node records telemetry; the PCC guide documents a media-decoding worker. **Which path ARI takes decides whether the image leaves the device at capture**, and no artifact may assert either way until it is settled.
* **Do the new Google Cloud Platform nodes appear in the same transparency log and attestation chain?** The announcement says the commitments extend; whether the verification apparatus extends with them is the thing to check.
* **Has any external researcher published findings from the Virtual Research Environment?** Apple's claim is that the guarantees are checkable. **Whether anyone has actually checked them is a different fact**, and it is the one that matters for how much weight to give the programme.
* Is there a published PCC threat model, and how does it treat a malicious operator with physical possession? **That adversary is out of scope in every design the corpus has read so far.**

## Child links to follow

* **The ARI signing flow specifically**, which resolves the first open question and is the highest-value follow-up in this node.
* **The 8 June 2026 "Expanding Private Cloud Compute" post in full**, read here only as its blog-index summary.
* **Independent security research using the PCC Virtual Research Environment**, if any exists.
