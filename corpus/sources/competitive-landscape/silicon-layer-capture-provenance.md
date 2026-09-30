---
node: silicon-layer-capture-provenance
cluster: competitive-landscape
themes: [capture-provenance, hardware-tee, sensor-root-of-trust, applied-stack, indelible-positioning, mission-kin]
status: analyzed
title: "Capture provenance moves into the silicon: Qualcomm and Truepic, Samsung, Google"
author: "Truepic, Qualcomm, Samsung; secondary corroboration from C2PA trackers and TechCrunch"
url: https://www.truepic.com/blog/qualcomm-embeds-truepics-secure-media-library-as-feature-in-snapdragon-8-elite-gen-5
source_type: org-site
date_published: 2025-09-24
date_captured: 2026-09-07
cite_authors: Truepic
cite_year: 2025
cite_date: 2025, September 24
cite_title: Qualcomm embeds Truepic's secure media library in Snapdragon 8 Elite Gen 5
cite_container: Truepic
cite_type: webpage
cite_status: agent-verified
epistemic_status: "the Truepic and Qualcomm announcement is primary and read in full. The Samsung coverage contradiction was RESOLVED 7 September 2026 against the stronger claim: the S25 signs AI-edited photos only, on convergent reporting from three outlets; Samsung's own newsroom statement was not located. The claim that Qualcomm's TEE performs the C2PA signing remains secondary only, absent from the Truepic release, and is still open."
relevance: this supersedes the framing in [[truepic-numbers]], which treats Truepic as a centralized-PKI software vendor. Truepic is now embedded in the chipset. The device layer is consolidating into silicon, and that changes both the competitive picture and where alignment is possible.
parents: [c2pa-capture-signing-landscape-2026]
children: []
---

# Capture provenance in the silicon

## Summary

**Truepic stopped being a software vendor.** On 24 September 2025 Qualcomm pre-embedded Truepic's C2PA media library into the **Snapdragon 8 Elite Gen 5**, under a five-year collaboration. Samsung's Galaxy S25 had already shipped C2PA in February 2025 using the Snapdragon 8 Elite's secure processing unit. Google's Pixel 10 does the same in its own silicon. **Three of the largest mobile platforms now sign at capture inside hardware, and the corpus's existing picture of Truepic is out of date.**

## Key claims (with quotes)

**Truepic and Qualcomm, 24 September 2025.** Jeffrey McGregor, CEO of Truepic:

> "With the Snapdragon 8 Elite Gen 5 pre-embedding Truepic's library, this capability will reach unprecedented scale, bringing Content Credentials to billions of devices worldwide."

Asaf Shen, Senior Director of Product Management, Qualcomm Technologies:

> "This is a significant step in our commitment to responsible AI by enhancing digital content authenticity and transparency."

**What is embedded:** Truepic's media library for signing and reading C2PA-compliant content, on the Snapdragon 8 Elite Gen 5 platform, under **"a five-year collaboration between Truepic and Qualcomm Technologies."** Media is "cryptographically signed at the point of capture, and later verified."

**Where the signing happens, answered 7 September 2026 from Qualcomm's own Snapdragon 8 Elite Gen 5 product brief (87-93124-1 Rev B), text extracted from the PDF.** The brief lists these as **separate platform features and never links them:**

Under Camera: **"Truepic photo capture with C2PA-compliant certificate authority"**
Under Security: **"C2PA support for media provenance attestation"**, alongside **"Trust Management Engine (Root of Trust)"**, **"Qualcomm Trusted Execution Environment (TEE) and Qualcomm TEE Services for use cases requiring higher processing assurance"**, a **"Type-1 Hypervisor for isolation from the high-level OS"**, a **"Secure Processing Unit (SPU) with support for the Android latest Strongbox software components"**, and **"wireless edge services (WES) for secure attestation and provisioning."**

**⚠ So the secondary claim that the TEE performs the C2PA signing is NOT confirmed by the primary.** Qualcomm's own document says both exist on the platform. It does not say one does the other. **Plausible, unstated, and it must not be asserted.**

**But the brief answers a different question we had flagged as open, and the answer matters more.** The issuer of record is named: **"Truepic photo capture with C2PA-compliant certificate authority."** The Snapdragon capture path runs through **Truepic's CA.** So chipset-level signing across this fleet still has **a single corporate issuer**, and the Nikon-class revocation exposure applies to it with Truepic in Nikon's position.

**Samsung Galaxy S25**, announced at Unpacked 22 January 2025, on sale 7 February 2025, **the first Android phone to ship C2PA.** It uses "the Qualcomm Snapdragon 8 Elite's secure processing unit for key storage and signing." Manifest assertions include `c2pa.created`, device model and a timestamp.

**⚠ RESOLVED 7 September 2026, and the weight of evidence went against the stronger claim. The Galaxy S25 signs AI-edited photos only.** TechCrunch, Android Authority and PetaPixel all report that **only images edited with Galaxy AI receive credentials and a watermark, while unedited camera photos carry nothing.** Five Galaxy AI tools trigger it: Generative Edit, Sketch to Image, Portrait Studio, Drawing Assist, AI Sticker. **The single tracker claiming the secure processing unit "signs native camera captures in the background" is not corroborated anywhere and should be treated as wrong.** Samsung's own newsroom statement was not located; this rests on convergent reporting from the Unpacked announcement.

**And PetaPixel names the design problem in its headline: "Samsung's Image Authenticity Approach is Backward."** Samsung marks what the AI touched. **It does not authenticate what the camera saw.** That is precisely the labelling-the-synthetic versus establishing-the-authentic distinction, made by a photography publication rather than by us.

## Relevance to indelible

**The competitive fact: our nearest neighbour just acquired distribution we cannot match.** [[truepic-numbers]] frames Truepic as the centralized-PKI enterprise incumbent, correctly for 2024. In 2026 Truepic's signing library ships **inside the chipset** of a large share of premium Android devices, with a five-year commitment from the vendor that makes them. "Billions of devices" is marketing, but the direction is not.

**Combined with the Pixel 10 in Google's own silicon, capture provenance is consolidating into three places we do not control:** Qualcomm's TEE, Google's Titan M2 and Tensor G5, and the camera makers' hosted certificate services. **A differentiation slide that treats capture-time signing as our territory is describing 2023.**

**Where this leaves our claim, stated honestly.** Not on being the only ones who sign at capture. On four narrower things that the silicon layer does not do: **the proof survives the file being stripped, because it was never on the file** (see [[c2pa-reach-and-survival-gaps]]); **verification requires no trust list**, only a public record; **verification requires no disclosure of the image**; and **the record is not an assertion any party can revoke**, subject to the dependency correction in [[nikon-c2pa-certificate-revocation-2025]].

### The alignment case, which is the more interesting half

**The C.I.C. asked where hardware players are alignment opportunities rather than competitors. The silicon layer is the strongest case in the landscape, for a structural reason: their weakness and our weakness are opposite.**

**They have a hardware root of trust and no durable binding.** Qualcomm's TEE, Titan M2 with StrongBox at Common Criteria AVA_VAN.5, and Samsung's SPU all produce an excellent signature over an artifact whose manifest is then stripped by the first upload pipeline it meets. **The strongest key in the world signing a manifest that does not survive to the adjuster is a solved problem attached to an unsolved one.**

**We have a durable, issuer-free binding and no hardware root of trust.** Our anchor cannot be stripped and needs no trust list, and our **device grade is self-reported by the capture client.** Per-capture secure-element signing is written, unit-tested and **not deployed.**

**So the composition is obvious and it is worth proposing publicly rather than only building privately:** a hardware-attested signature at capture, **anchored to a public record that does not depend on the signer's continuing good standing.** The TEE answers "did this come off real silicon." The anchor answers "is this still checkable in five years when the issuer is gone and the metadata is stripped." **Neither answers the other's question and both are needed.**

This is what ADR-009 already commits to: **express our proof as C2PA, adding the decentralized anchor C2PA lacks.** The silicon layer makes that alignment more valuable, not less, because the signature it produces is genuinely good and genuinely fragile in transit.

**The public-interest framing the C.I.C. asked for is real here and not a courtesy.** Every implementer signing at capture enlarges the set of media that can be checked at all. **We should say publicly that we want the silicon layer to succeed**, and that our contribution is the durability and independence layer beneath it. A room hears that as confidence. It also happens to be true.

## Open questions

- ~~Does Qualcomm's TEE perform the signing?~~ **Answered 7 September from the product brief: NOT STATED.** Both features are listed separately and never linked. Only a Qualcomm or Truepic engineering statement would settle it, and **it must not be asserted meanwhile.**
- ~~Does the Galaxy S25 sign all native captures or only AI edits?~~ **RESOLVED 7 September: AI-edited only.** Samsung's own newsroom statement still not located and would make it primary.
- Is Truepic's embedded library a default-on capability or one an OEM must enable? **"Pre-embedded as a feature" is ambiguous and the answer decides real-world coverage.**
- ~~Who is the issuer of record?~~ **Answered: Truepic's certificate authority, named in Qualcomm's own brief.** It therefore inherits the Nikon revocation exposure across the Snapdragon fleet. **What remains open is Truepic's revocation model**, and whether it can revoke one certificate without invalidating a corpus.
- Is there a route to a technical conversation with Truepic or Qualcomm about anchoring? **This is a business-development question the C.I.C. should see, not an S4 one.**

## Child links to follow

- Qualcomm Snapdragon 8 Elite Gen 5 platform documentation, primary
- Samsung's own statement on S25 C2PA coverage
- Truepic's NIST response (`downloads.regulations.gov/NIST-2024-0001-0032`), an unread policy primary
- [[truepic-numbers]], whose framing this node supersedes
- [[pixel-10-c2pa-titan-m2]]
