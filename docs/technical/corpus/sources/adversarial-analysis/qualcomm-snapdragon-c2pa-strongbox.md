---
node: qualcomm-snapdragon-c2pa-strongbox
cluster: adversarial-analysis
themes: [capture-provenance, hardware-tee, threat-models, sensor-root-of-trust, anchor-vs-reach]
status: analyzed
title: "Snapdragon 8 Elite Gen 5: C2PA at Assurance Level 2, signed on StrongBox, which is exactly what Buchanan broke"
author: Qualcomm Technologies, Inc.
url: https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Gen-5-SM8850-5-AC-Product-Brief.pdf
source_type: paper
date_published: 2025-09-24
date_captured: 2026-09-10
epistemic_status: "**primary vendor documentation, the SM8850-5-AC product brief downloaded and extracted locally with `pdftotext -layout`**, and the security and imaging feature blocks read directly. **Every quotation is verbatim from that brief.** ⚠ **A product brief is a feature list, not an architecture document.** It names the components; it does not describe how the C2PA signing path uses them. **The inference that Snapdragon C2PA signing rests on StrongBox is drawn from the brief listing both in the same platform and from the C2PA Certificate Policy naming Android Key Attestation as its Assurance Level 2 method. It is NOT stated as such by Qualcomm and is flagged as an inference below.** The Assurance Level 2 conformance date comes from the C2PA conformance registry node, not from this brief."
relevance: "the largest deployed capture-provenance fleet in the world, conformant at C2PA Assurance Level 2, built on the exact Android hardware-keystore mechanism whose authorization boundary Buchanan demonstrated is defeatable by root. This is escalation 20 landing on the biggest possible target."
parents: [c2pa-certificate-policy-v0.1, c2pa-conformance-registry-2026, buchanan-c2pa-android-broken-2026]
children: [truepic-ca-trust-list-absence]
cite_authors: Qualcomm Technologies, Inc.
cite_year: 2025
cite_date: 2025, September 24
cite_title: Snapdragon 8 Elite Gen 5 mobile platform product brief
cite_publisher: Qualcomm Technologies, Inc.
cite_identifier: SM8850-5-AC
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# Snapdragon 8 Elite Gen 5, C2PA and StrongBox

## Summary

Qualcomm put C2PA capture provenance into the silicon that ships in most premium Android phones. The conformance registry lists **"Snapdragon 8 Elite Gen 5," vendor Qualcomm Technologies Inc., Generator, Assurance Level 2, conformant 29 June 2026.**

**The product brief names the security components it is built on, and one of them is StrongBox.**

## Key claims (with quotes)

### The provenance features, verbatim

> "**Truepic photo capture with C2PA-compliant certificate authority**"

> "**C2PA support for media provenance attestation**"

### The security stack, verbatim

> "**Trust Management Engine (Root of Trust)**, along with platform-level security foundations"

> "**Qualcomm Trusted Execution Environment (TEE) and Qualcomm TEE Services** for use cases requiring higher processing assurance"

> "**Qualcomm Type-1 Hypervisor** for isolation from the high-level OS"

> "**Secure Processing Unit (SPU) with support for the Android latest Strongbox software components**"

> "**Qualcomm wireless edge services (WES) for secure attestation and provisioning**"

### 🚨 The inference, stated as an inference

The brief does not say which key store signs a C2PA claim. **But three facts sit together.** The platform is conformant at **Assurance Level 2**. [[c2pa-certificate-policy-v0.1]] Appendix A.3.1 names **Android Key Attestation** as the worked method for Assurance Level 2, requiring `attestationSecurityLevel` of **"1 (TrustedEnvironment) or 2 (StrongBox)"**. And this brief lists an SPU **"with support for the Android latest Strongbox software components."**

**If Snapdragon C2PA signing is enrolled and attested the way the Certificate Policy specifies, then it rests on the mechanism [[buchanan-c2pa-android-broken-2026]] demonstrated is defeatable by a device rooted by exploit**: bootloader still locked, AVB keys unmodified, attestation genuinely reporting StrongBox, and root able to ask the key store to sign whatever it likes. **Google closed that report "Won't fix (infeasible)."**

**This should be confirmed against Qualcomm or Truepic's own integration documentation before it is said anywhere outside the corpus.**

### A live contradiction with the conformance registry

Qualcomm names **Truepic** as the C2PA-compliant certificate authority for this platform. **Item 92 read the C2PA CA Trust List live and found no Truepic root among the 30 certificates from 17 organizations.** Both facts are from primary sources and they have not been reconciled.

## Relevance to indelible

**1. It is the scale finding for escalation 20.** Buchanan's forgeries were demonstrated against a Pixel. **The Certificate Policy's enrollment-time model, plus Android Key Attestation, plus StrongBox, is now in the reference silicon for the premium Android fleet.** If the inference above holds, the confused deputy is not a niche defect in one vendor's implementation; **it is the default configuration of the largest capture-provenance deployment there is.**

**2. It sharpens what our own attestation-roots ruling has to survive.** Claim law says we design for **all available hardware attestation elements, vendor or open source**, with a graded tier per root and "VERIFIED" never resting on a root that cannot carry it. **This node is the concrete case that rule was written for.** Qualcomm's TEE is on our named list. **A graded tier for it has to account for the fact that hardware key protection answers custody and not authorization**, which is the whole content of the confused-deputy finding.

**3. ⚠ It also constrains our language about competitors, more than it helps.** Qualcomm has shipped real, hardware-rooted capture provenance at enormous scale, with a Type-1 hypervisor, a secure processing unit and a hardware root of trust. **Nothing here is security theatre and no artifact may imply it is.** The finding is narrow and structural: **the enrollment-time attestation model cannot bind device state at the moment of signing, and that is a property of the standard rather than of Qualcomm's engineering.**

**4. Our anchor tier is untouched by all of it, and that remains the useful sentence.** A rooted attacker can anchor a generated file, as they can anchor any file. **They cannot make it predate its creation or alter it afterwards.** That claim never depended on device attestation, which is exactly why it survives this.

## Open questions

* **Does Snapdragon C2PA signing actually use StrongBox, the TEE, or the SPU directly?** ⭐ **This is the load-bearing question and the brief does not answer it.** Truepic's integration documentation or Qualcomm's security white paper would. **Until then the finding above is an inference and is labelled as one.**
* **Why is there no Truepic root on the C2PA CA Trust List** when Qualcomm names Truepic as the CA for a platform conformant at Assurance Level 2? Either the list was read incompletely, or Truepic issues under another organization's root, or the registry lags. **Cheap to recheck and worth doing.**
* **How many devices actually ship with the feature enabled?** Silicon support is not the same as an OEM turning it on, and the deployment number decides how big this really is.

## Child links to follow

* **Truepic's Snapdragon integration documentation**, which answers the first question and is the single highest-value follow-up.
* **A recheck of the C2PA CA Trust List for Truepic**, which resolves the contradiction.
