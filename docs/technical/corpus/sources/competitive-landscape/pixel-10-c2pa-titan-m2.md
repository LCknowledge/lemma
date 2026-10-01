---
node: pixel-10-c2pa-titan-m2
cluster: competitive-landscape
themes: [capture-provenance, hardware-tee, sensor-root-of-trust, indelible-positioning, threat-models, unforgeability-vs-surveillance]
status: analyzed
title: "How Pixel and Android are bringing a new level of trust to your images with C2PA Content Credentials"
author: "Eric Lynch and Sherif Hanna, Google"
url: https://blog.google/security/pixel-android-trusted-images-c2pa-content-credentials/
source_type: org-site
date_published: 2025-09-10
date_captured: 2026-09-07
cite_authors: Lynch, E., & Hanna, S.
cite_year: 2025
cite_date: 2025, September 10
cite_title: How Pixel and Android are bringing a new level of trust to your images with C2PA Content Credentials
cite_container: Google
cite_type: webpage
cite_status: agent-verified
epistemic_status: "primary source, the manufacturer's own security blog, **read in full twice: 7 September, and again on 9 September via a rendering browser as tracker item 44.** The second read recovered five items the first missed, including Google's own statement that claim security is 'fundamentally dependent on the integrity of the application and the OS'. **Tracker item 44 asked for Pixel 10 Content Credentials DEVELOPER documentation beyond this blog. No such artifact exists**: Google points developers at generic Android Key Attestation and StrongBox APIs, checked on developer.android.com and source.android.com, which carry no C2PA-specific guidance. Authoritative on design intent and claimed certifications. The Common Criteria and C2PA Conformance claims are checkable against third-party registries and have NOT been independently checked here. **⚠ This field previously ended 'No adversarial evaluation of this implementation has been found.' That was true when written on 7 September and false by 8 September**, when [[buchanan-c2pa-android-broken-2026]] was captured: working forgeries against this exact implementation. **The stale line is corrected rather than deleted, because a frontmatter claim that outlives its truth is authored by us and a reader has no reason to doubt it.**"
relevance: the strongest capture-provenance implementation in existence, shipping free by default on a mainstream consumer phone. It directly narrows two of the four differentiators in SYNTHESIS-04 and it must be understood precisely rather than waved at.
parents: [c2pa-capture-signing-landscape-2026]
children: []
---

# Pixel 10, C2PA in Titan M2 and Tensor G5

## Summary

**This is the competitor node that should worry us most, and it deserves to be read carefully rather than dismissed.** Google ships C2PA Content Credentials on every Pixel Camera JPEG by default, with signing keys in a Common Criteria certified secure element, an on-device offline timestamping authority, and a per-image certificate design that defeats cross-image linkage. It holds **Assurance Level 2, the highest the C2PA Conformance Program currently defines.**

## Key claims (with quotes)

**The conformance level:**

> "Assurance Level 2, the highest security rating currently defined by the C2PA Conformance Program"

and this level is "currently only possible on the Android platform" for mobile applications.

**Where the keys live:**

> "generated and stored using Android StrongBox in the Titan M2 security chip"

Titan M2 holds **Common Criteria PP.0084 AVA_VAN.5 certification**, which is resistance to key extraction and tampering at the highest attack-potential rating in that scheme.

**What Tensor G5 contributes:** Device Identifier Composition Engine (DICE) support, and it powers

> "an on-device, offline TSA"

with "a trusted clock in a secure environment, completely isolated" from user-controlled systems.

**Timestamping, and this is the part that answers Nikon:**

> "cryptographically-signed time-stamps the moment you press the shutter, no connection required"

ensuring the proof remains

> "verifiable and trusted after its certificate expires"

**The privacy design, and it is genuinely good:**

> "each key and certificate is used to sign exactly one image. No two images ever share the same public key."

so images cannot be linked to each other or to a user.

**Coverage:** "any JPEG photo capture" from Pixel Camera, plus Google Photos re-signing on edit, AI or otherwise.

**What the post does not address:** whether credentials survive sharing, upload, re-encoding or deliberate stripping. **Silence, not a denial.**

### ⭐ Re-read in full 9 September as tracker item 44, and one sentence was missed the first time

**It is the most important sentence in the post and it is Google stating the limitation Buchanan later exploited:**

> "Achieving Assurance Level 2 requires verifiable, difficult-to-forge evidence. Google has built an end-to-end system on Pixel 10 devices that verifies several key attributes. **However, the security of any claim is fundamentally dependent on the integrity of the application and the OS, an integrity that relies on both being kept current with the latest security patches.**"

**Google wrote the caveat in September 2025 and named patch currency as the mitigation. Buchanan's one-click root exploit works on fully patched Pixels** (CVE-2026-43499, his claim), **and Google declined to fix it.** So the stated dependency is real and the stated mitigation does not hold.

**A second precision that was blurred in the original capture.** Titan M2 is "Common Criteria PP.0084 AVA_VAN.5 certified, meaning that it is **strongly resistant to extracting or tampering with** the cryptographic keys stored in it." **The certification is about extraction and tampering. It says nothing about unauthorized use of a key that stays put**, which is exactly Buchanan's attack. Android's own developer documentation uses the same framing: keys "cannot be exported or cloned." **The industry's security vocabulary here is consistently about custody, and the attack is about authorization.**

**Third, what Key Attestation actually attests, in Google's own enumeration:** a genuine physical device via DICE and Remote Key Provisioning; that it "booted securely into a Play Protect Certified version of Android"; "how recently the operating system, bootloader, and system software and firmware were patched"; the package name and signing certificate of the requesting app; and that the key was created inside StrongBox. **Every item is established at boot or at key enrollment. None is established at the moment of capture.**

**Fourth, and it is useful to us rather than against us.** Google explicitly rejects the AI-versus-not-AI framing, citing the **"implied truth effect"**: "if only synthetic content is labeled as 'AI', then users falsely believe unlabeled content is 'not AI'." Their stated alternative is categorizing content as **"i) media that comes with verifiable proof of how it was made or ii) media that doesn't."**

> **That is our framing, arrived at independently by the largest implementer in the field.** It is a strong citation for why we are not a detection company, and it comes from a C2PA steering committee member rather than from us.

**Fifth, an architectural cost the original capture did not draw out.** The one-and-done certificate strategy means **each key and certificate signs exactly one image**, which requires a certificate enrollment per photo from a **Google-operated C2PA Certification Authority**. Privately designed, genuinely, with a no-logging policy. **But every Pixel credential traces to a certificate Google issued**, which is the opposite of a no-backend design, and it is the honest comparison to make rather than the security one.

**Google also concedes AL2 is not the end state:** "We are working with C2PA to help define future assurance levels that will **push protections even deeper into hardware.**" **That is the same conclusion Vronicle and Buchanan reach from opposite directions.** See [[vronicle-tee-video-provenance]].

## ⚠ SUPERSEDED IN PART, 8 September 2026

**The security premise of this implementation was publicly falsified two weeks after this node's source was written.** David Buchanan published working C2PA forgeries against **this exact implementation**, chosen because it is the strongest: an AI-generated image reported by C2PA as an unedited Pixel Camera photograph. **Google closed the report "Won't fix (infeasible)."**

**Everything below about Titan M2, StrongBox and Assurance Level 2 remains factually accurate.** What changes is what those facts support. **Hardware key protection protects the key, not the meaning of the signature:** a device rooted by exploit passes attestation, and root can ask StrongBox to sign arbitrary bytes.

**Read [[buchanan-c2pa-android-broken-2026]] before using anything in this node**, especially the section below claiming this is "a hardware root of trust and ours is neither yet." That comparison is no longer the right one.

## Relevance to indelible

**Two of the four differentiators in [[SYNTHESIS-04]] narrow because of this node, and pretending otherwise would be exactly the overclaim the honesty floor forbids.**

**Differentiator 1, "no issuer to outlive", narrows but survives.** Google engineered around **certificate expiry** with an offline on-device TSA. That is a real answer to one failure mode. **It is not an answer to revocation.** Nikon's corpus died because a compromised chain was withdrawn, not because certificates aged out. Validation of a Pixel image still requires a verifier who trusts Google's root and consults a C2PA trust list. **Our verification consults no list and trusts no root**: it recomputes a hash against a public record. The claim must now be stated at that precision or not at all.

**Differentiator 4, "proof without publishing", narrows substantially.** One-and-done certificates mean Google solved **linkability**, which is a real privacy achievement we should credit out loud. **It does not solve disclosure.** The manifest travels attached to the image, so verifying a Pixel photograph means handing someone the photograph. Our record carries the fingerprint and never the image, with the image encrypted at capture. **The distinction is now "we do not require disclosure to verify", not "we are the private one".**

**Differentiators 2 and 3 are untouched.** The verifier still needs a trust list rather than arithmetic, and Google's post is silent on stripping while OpenAI, a C2PA Steering Committee member, states plainly that metadata "can be stripped, lost through uploads and downloads." See [[openai-content-provenance-2026]].

**On device attestation we are simply behind, and claim law already knows it.** Titan M2 with StrongBox and AVA_VAN.5 is a hardware root of trust. **Our device grade is self-reported by the capture client**, and our per-capture secure-element signing is written and unit-tested but not deployed. **We must never imply parity here.** The forward-built deliverables ruling assumes TEE and TEEPIN attestation land before presentation; **this node is the reason that marker cannot be allowed to slip quietly.**

**The reach argument survives on numbers, not on principle.** A policyholder holding a Pixel 10 gets signed captures free. But Pixel is a low single-digit share of US smartphones, iPhone dominates the claimant population, and **a carrier cannot deploy a handset fleet to its policyholders.** What a carrier can deploy is an application. **Our reach argument is now about installed base and control, and it should be made that way rather than as a claim about capability.**

## Open questions

- **Do Pixel Content Credentials survive a carrier intake portal?** Upload, resize, re-encode. This is the single highest-value unanswered question in the cluster and it is empirically testable: capture on a Pixel 10, push it through a real claims portal, and check the manifest. **That is an experiment, not a search.**
- Is the Assurance Level 2 conformance listing publicly verifiable in the C2PA registry, and is the Titan M2 Common Criteria certificate checkable? **Neither has been confirmed here.**
- What does Pixel do on revocation, as distinct from expiry? If Google ever had to revoke, does the one-and-done design contain the blast radius to a single image? **If it does, that is a genuinely better answer than Nikon's and it weakens our argument further. We should know.**
- Does iOS have any equivalent, and is Apple in the C2PA Conformance Program? **Not searched yet, and it matters more than Pixel does for the US claimant population.**

## Child links to follow

- The C2PA Conformance Program registry listing for Pixel Camera
- Apple and iOS C2PA status, uncaptured
- An empirical test of manifest survival through a claims intake pipeline
- [[openai-content-provenance-2026]], on stripping
