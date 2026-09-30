---
node: c2pa-conformance-registry-2026
cluster: competitive-landscape
themes: [capture-provenance, hardware-tee, indelible-positioning, trust-in-function-not-org, regulatory, threat-models, applied-stack]
status: analyzed
title: "C2PA Conformance Explorer: the live Conforming Products List, CA Trust List and TSA Trust List"
author: "Coalition for Content Provenance and Authenticity"
url: https://spec.c2pa.org/conformance-explorer/
source_type: org-site
date_published: 2026-09-09
date_captured: 2026-09-09
epistemic_status: "**primary registry data, read live from the official explorer in a rendering browser on 9 September 2026, with the site's own filters driven directly.** The explorer states it serves 'the live versions of the C2PA Conforming Products List, C2PA Trust List, and C2PA TSA Trust List' and is 'Retrieved from the C2PA conformance-public repository.' **All three tabs read.** **Counts and filter results below are what the registry returned on that date and will drift.** The underlying JSON was not reachable through the GitHub API, so figures come from the rendered explorer. Individual product 'View Details' pages were not opened. *(This node initially omitted the TSA Trust List and was completed on 9 September after the C.I.C. challenged the omission. The TSA tab produced the node's most consequential finding, which is recorded in §4 below.)*"
relevance: converts several standing questions from inference to counted fact. Establishes how many products reach Assurance Level 2, that the revocation machinery has never once been used, that C2PA's trust list remains a parallel PKI separate from the CCADB store every browser ships, and **that the timestamping trust anchor is in most cases the same root as the claim-signing anchor**, which makes the RFC 3161 timestamp non-independent. Also adds Qualcomm as a Level 2 conforming generator, which no node previously recorded.
parents: [krawetz-c2pa-untrusted-certificates]
children: [trufo-c2pa-certificate-authority]
cite_authors: Coalition for Content Provenance and Authenticity
cite_title: C2PA conformance explorer
cite_publisher: Coalition for Content Provenance and Authenticity
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# The C2PA conformance registry, read live

## Summary

**The conformance program has grown into a real registry since Krawetz examined its predecessor in 2024**, with 200 product records, a curated 30-certificate CA trust list, a 22-certificate TSA trust list and defined revocation statuses. **Four findings fall out of reading it rather than reading about it.**

**Assurance Level 2 is still almost empty.** **Revocation has never been used, including after a published break of Level 2.** **The trust list is still a parallel PKI**, which is Krawetz's 2024 structural finding surviving into 2026 in a more formal shape.

**And the fourth is the one that matters most: the TSA trust list is built on the same roots as the CA trust list.** For most organizations, the entity whose signature is being timestamped controls the timestamping anchor. **The independent third-party time attestation that RFC 3161 exists to provide is, structurally, not independent.**

## Key claims (with quotes and counts)

### The registry, as the explorer describes itself

> "Browse, search, and filter the **live versions** of the C2PA Conforming Products List, C2PA Trust List, and C2PA TSA Trust List"

> "**Retrieved from the C2PA conformance-public repository.**"

**Scale: "Showing 176 products (from 200 matching records)"** across roughly 110 vendor organizations. Spec versions offered are **2.2 and 2.4 only**; program versions **0.1 and 0.2**.

### ⚠ Only six products reach Assurance Level 2

Filtering `assurance-level = Level 2`: **"Showing 6 products (from 8 matching records)."**

| Product | Vendor | Latest conformance |
|---|---|---|
| Stroma | UX Vision LLC | 16 Jul 2026 |
| **Snapdragon 8 Elite Gen 5** | **Qualcomm Technologies Inc.** | **29 Jun 2026** |
| VWFNDR MBL Android | Nuevo.Studio LLC | 18 Mar 2026 |
| **Pixel Camera** *(3 records)* | **Google LLC** | 16 Mar 2026 |
| GreenCheckmark, Android | Evergreen Labs | 6 Feb 2026 |
| DynamicSigner | EZDRM, Inc | 28 Aug 2025 |

**Everything else in the registry is Level 1, and the overwhelming majority are Level 1 generators.**

### ⚠ Revocation has never been used

The status filter defines four values: `conformant`, `revoked`, `revoked_eol`, **`revoked_vulnerability`**.

**All three revoked filters return "Showing 0 products (from 0 matching records)."**

### The trust list is 30 certificates from 17 organizations, and it is a parallel PKI

| Organizations holding roots or ICAs |
|---|
| Adobe, **Google**, **DigiCert**, **SSL Corporation**, Castlabs, Encypher, Irdeto, Verimago, Tauth Labs, Whole Earth Labs, **Trufo** |
| **Huawei, Xiaomi, vivo, TrustAsia, Snowball Technology, Huanyu Trust** |

**Every entry is a purpose-built C2PA root**, by its own name: "DigiCert ECC P384 **Root for C2PA** G1", "Google **C2PA** Root CA G3", "SSL.com **C2PA** ECC Root CA 2025", "Trufo **C2PA** Root CA (2025, ECC P384)", "vivo **Content Provenance and Authenticity** Root CA".

**Even the CCADB members built separate C2PA roots.** DigiCert and SSL.com are established public CAs and did not chain C2PA to their existing public roots.

### ⚠ The TSA Trust List: 22 certificates, 13 organizations, and the same roots

> "Showing 22 of 22 certificates."

**Organizations:** Castlabs, DigiCert, Encypher, Google, Huanyu Trust, Huawei, Irdeto, Snowball Technology, SSL Corporation, Tauth Labs, Trufo, TrustAsia, vivo.

**The structural fact is what the entries are.** The TSA list is not a separate set of independent timestamping authorities. **It is largely the same roots as the CA trust list, with timestamping intermediates hung beneath them:**

| Organization | Root, appearing in *both* lists | TSA intermediate under it |
|---|---|---|
| **Google** | `Google C2PA Root CA G3` | `Google C2PA Core Time-Stamping ICA G3`, **`Google C2PA Pixel Time-Stamping ICA G3`** |
| **DigiCert** | `DigiCert ECC P384 Root for C2PA G1`, `DigiCert RSA4096 Root for C2PA G1` | `DigiCert ECC P384 TSA ICA for C2PA G1`, `DigiCert RSA4096 TSA ICA for C2PA G1` |
| **Snowball** | `Snowball ECC P384 Root CA for C2PA G1` | `Snowball ECC P384 TSA ICA for C2PA G1` |
| **Encypher** | `Encypher C2PA Root CA 2026` | `Encypher C2PA TSA Issuing CA 2026` |
| Castlabs, Huanyu, Huawei, Irdeto, SSL.com, Tauth, Trufo, TrustAsia, vivo | root listed in both lists | *(root only, no separate TSA ICA shown)* |

**Four organizations hold CA roots but appear in no TSA list at all: Adobe, Verimago, Whole Earth Labs, Xiaomi.**

**Note `Google C2PA Pixel Time-Stamping ICA G3` specifically.** It is a Pixel-dedicated timestamping intermediate, under Google's own C2PA root.

### Who is absent, and it is as informative as who is present

**No camera manufacturer appears in either list.** No Leica, Nikon, Canon or Sony, in 200 product records or 30 certificates.

**No Truepic root appears in the trust list**, although Krawetz found `Truepic RootCA` in the 2024 CAI known-certificate list and Qualcomm's product brief names Truepic's CA as issuer of record for the Snapdragon fleet.

## Relevance to indelible

### 1. Krawetz's structural finding survives, in a better-governed form

**In July 2024 he found C2PA using an ad-hoc "known certificate list" announced on Discord.** In September 2026 it is a curated public registry with 30 certificates, named organizations, defined statuses and a public repository. **That is real institutional progress and should be credited.**

**But the substance of his criticism stands: this is still a parallel PKI.** Every root is C2PA-specific, and **the two entries from established public CAs are new C2PA-only roots rather than their CCADB-anchored ones.** A C2PA signature still does not chain to the trust store every browser and operating system already ships.

**Our position is unchanged and now easier to state precisely: we have no trust list because we have no issuer.** A hash comparison has nobody to admit and nobody to exclude.

### 2. ⚠ The revocation finding is the sharpest current fact in the whole adversarial thread

**The program defines a `revoked_vulnerability` status. Nothing has ever been revoked.**

Set that against what is on the record:

- **Nikon revoked every C2PA certificate it had issued**, September 2025.
- **Buchanan published working forgeries against Assurance Level 2**, the highest level defined, on 25 August 2026, with Google closing the report **"Won't fix (infeasible)."**
- **Pixel Camera remains listed CONFORMANT at Level 2**, latest conformance 16 March 2026.

**The mechanism exists, the triggering events have occurred, and the status has never been applied.** This is checkable by anyone in thirty seconds, which makes it far stronger than an argument.

**The honest framing, and it must not be overstated:** we do not know that anything *should* have been revoked. Conformance is a statement about a product's declared compliance, not about whether an attack exists against it, and C2PA may reasonably hold that a platform vulnerability is not a conformance failure. **What we can say is that the program has a vulnerability-revocation status it has never used.** Say that, and let the reader draw the inference.

### 3. 🚨 The timestamp is not independent, and this closes the circle on the whole revocation chain

**RFC 3161 exists so that a third party attests when something was signed.** The value of that attestation comes entirely from the timestamper being someone other than the signer.

**In C2PA's registry, for most organizations, it is not.** `Google C2PA Core Time-Stamping ICA G3` and `Google C2PA Pixel Time-Stamping ICA G3` both chain to `Google C2PA Root CA G3`, the same root that anchors Google's claim signing. **Google's Pixel signs the capture, and Google's TSA attests when.** DigiCert, Snowball and Encypher show the same pattern.

**Set this against what [[c2pa-spec-revocation-validation-2.3]] establishes from the normative text**, and the chain closes:

| Link | Established by |
|---|---|
| The attested timestamp is **not cryptographically bound** to the claim signature | UMBC formal analysis, finding 1 |
| Revocation is evaluated **against that attested time**, not against verification time | C2PA 2.3 §15.9.1 |
| **TSA certificate revocation is checked at neither signing nor validation** | C2PA 2.3, explicit |
| **The TSA anchor is the signer's own root** | **This registry** |
| The Pixel's TSA may be **on-device**, syncing to a trusted time source only every 24 hours | UMBC study §9.1 |

**So the value that determines whether a revoked certificate still validates is attested by an authority the signer controls, is never revocation-checked itself, and is not bound to the thing it timestamps.**

**Two disciplines on how we may use this.** It is a **structural** observation about trust topology, not a demonstrated attack; nobody has shown Google backdating anything, and a vendor operating its own TSA is a normal industry arrangement in code signing too. **And our own position is not perfectly clean either**: our time is the ledger's record of the anchoring transaction, which is stronger because no participant can set it, **but validators concentrate on a few cloud providers and claim law forbids us from saying we have "no dependency."** The defensible claim is a *different kind* of dependency, not the absence of one.

**The honest sentence: in C2PA the timestamp is attested by a party the signer controls; in our design it is a property of a public record no participant writes.** That is a real architectural difference and it is sayable without overclaiming.

### 4. Krawetz's DigiCert complaint is formalized rather than closed

**In July 2024 he found `DigiCert Trusted G4 RSA4096 SHA256 TimeStamping CA` on DigiCert's own page, absent from CCADB, and absent from every OS and browser trust store.**

**In September 2026 DigiCert has proper C2PA TSA intermediates**, `DigiCert ECC P384 TSA ICA for C2PA G1` and its RSA counterpart, listed in C2PA's registry. **That is a genuine improvement in visibility.**

**But they chain to `DigiCert ... Root for C2PA G1`, not to DigiCert's CCADB-anchored roots.** So the timestamp is now discoverable and still does not chain to the public trust store. **The gap moved from "undocumented" to "documented and deliberate."**

### 5. Qualcomm is now a Level 2 conforming generator, which no node recorded

**Tracker item 4 concluded that Qualcomm never states its TEE performs C2PA signing, and that must not be asserted.** That conclusion was correct on the product brief and remains the right discipline about the *TEE* specifically.

**But the registry now lists "Snapdragon 8 Elite Gen 5", vendor Qualcomm Technologies Inc., Generator, Assurance Level 2, conformant 29 June 2026.** That is a platform-level conformance in Qualcomm's own name, and it postdates the brief.

**Two consequences.** Our landscape material should stop describing the Pixel as the sole Level 2 smartphone path; the UMBC study said so in April 2026 and it is no longer current. **And the absence of a Truepic root from the trust list, alongside Qualcomm's own Level 2 listing, raises a real question about who actually issues for the Snapdragon fleet now.** That question is open, not answered.

### 6. The geography is worth noticing and is absent from our corpus

**Six of the seventeen trust-list organizations are Chinese: Huawei, Xiaomi, vivo, TrustAsia, Snowball Technology, Huanyu Trust.** Two of the three phone vendors in the registry (Xiaomi, vivo) are Chinese, and vivo holds both conforming products and its own root.

**No conclusion is drawn here.** It is recorded because our landscape material treats C2PA as an essentially Western standard, and the trust list does not support that framing. **Item 40, "non-US and non-European players generally, the thinnest part of the sweep," is partly answered by this list.**

### 7. Camera manufacturers are missing, and that complicates a claim we make

**Our material describes roughly seventeen camera bodies with capture-time signing, and treats camera makers as the established capture-provenance tier.** **None of them appear in this registry.**

**That does not mean their implementations are not real.** It may mean they predate the conformance program, or that they conform without listing, or that the C2PA Viewer aggregation our claim rests on counts devices rather than conforming products.

**But it does mean the two sources disagree, and ours is the weaker one.** [[c2pa-capture-signing-landscape-2026]] is already flagged as a tracker aggregation needing manufacturer confirmation. **This registry is a second reason to treat that device count carefully.**

## Open questions

- **Who issues certificates for the Snapdragon fleet now?** Truepic has no root in the trust list, and Qualcomm has its own Level 2 conformance.
- **Does any organization in the TSA list operate a TSA anchored somewhere other than its own C2PA root?** The rendered list shows roots and TSA intermediates but not full chains; **"View Details" pages were not opened and would settle it.** This is the one place the independence finding could be softened.
- **Why do Adobe, Verimago, Whole Earth Labs and Xiaomi hold CA roots but no TSA entry?** They either use another organization's TSA, or their manifests carry no trusted timestamp at all. **The second would be significant**, since the spec states manifests without timestamps "cease to be valid when the signing credential expires or becomes revoked."
- **Is the Pixel's on-device TSA the thing `Google C2PA Pixel Time-Stamping ICA G3` anchors?** The UMBC study describes an on-board Pixel TSA syncing to a trusted time source at least every 24 hours. **If so, the device attests its own capture time under its vendor's root.**
- **Why do no camera manufacturers appear?** Directly contradicts our device-count framing and needs resolving.
- **Do the "3 RECORDS" and "2 RECORDS" multi-record products** indicate version history, and does the registry retain superseded entries? Relevant to whether a revocation would even be visible.
- **What is the admission process and who reviews it?** The UMBC study found conformance is "based largely on self-reported compliance with no examination of the product's functionality or source code." **The registry does not show whether that changed.**
- **Snapshot the underlying JSON.** These counts drift, and the GitHub API was unreachable during this capture. **A dated snapshot would make the revocation finding permanently citable.**

## Child links to follow

- [[trufo-c2pa-certificate-authority]], which holds a trust-list root and is unexamined
- [[krawetz-c2pa-untrusted-certificates]], the 2024 census this updates
- [[c2pa-spec-revocation-validation-2.3]], the normative revocation text
- [[buchanan-c2pa-android-broken-2026]], the Level 2 break that produced no revocation
- [[silicon-layer-capture-provenance]], the Truepic and Qualcomm framing this complicates
- [[c2pa-capture-signing-landscape-2026]], the device count this sits against
