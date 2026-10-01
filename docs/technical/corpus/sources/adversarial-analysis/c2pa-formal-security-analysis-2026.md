---
node: c2pa-formal-security-analysis-2026
cluster: adversarial-analysis
themes: [capture-provenance, threat-models, verification-rnd, indelible-positioning, anchor-vs-reach, regulatory, trust-in-function-not-org]
status: analyzed
title: "Verifying Provenance of Digital Media: Why the C2PA Specifications Fall Short"
author: "Enis Golaszewski, Neal Krawetz, Alan T. Sherman, Edward Zieglar, Sai K. Matukumalli, Roberto Yus, Carson L. Kegley, Michael Barthel, William Bowman, Bharg Barot, Kaur Kullman"
url: https://arxiv.org/abs/2604.24890
source_type: paper
date_published: 2026-04-23
date_captured: 2026-09-08
epistemic_status: "primary, READ IN FULL, 7 pages extracted from the arXiv PDF. **Affiliations are UMBC Cyber Defense Lab, Hacker Factor, and the National Security Agency.** arXiv preprint, not peer reviewed. **⚠ SUPERSEDED IN PART, 8 September 2026: this is the short non-technical whitepaper, and arXiv labels it as such.** The 33-page technical study behind it is [[c2pa-technical-study-full-2026]], carries a June 2026 revision, and **governs wherever the two differ.** Cite the technical study for mechanism and this one only for its framing. Its claims about specific validator behaviour are testable and we have not tested them."
relevance: "states the five security goals a provenance system must meet, which remains the most useful framework in the corpus, and reaches the verdict that C2PA achieves none of them. **⚠ That verdict is quoted correctly and reads more broadly than the mechanism supports: the formal model proves the claim signature sound, and the failures are the timestamp binding and the certificate layer.** See the correction recorded in place below. Our anchor tier meets the goals C2PA misses, which makes this a strong external validation of our architecture, and it equally sharpens what we may not claim."
parents: []
children: [c2pa-technical-study-full-2026]
cite_authors: Golaszewski, E., Krawetz, N., Sherman, A. T., Zieglar, E., & Matukumalli, S. K.
cite_year: 2026
cite_date: 2026, April 23
cite_title: "Verifying provenance of digital media: Why the C2PA specifications fall short"
cite_identifier: arXiv:2604.24890
cite_type: preprint
cite_status: ratified
cite_provenance: external
---

> **⚠ Superseded in part, 8 September 2026.** The full technical study is now read and filed as [[c2pa-technical-study-full-2026]]. **Where the two differ, the technical study governs**: it is 33 pages against 7, it carries a June 2026 revision, and it states the mechanism where this whitepaper states the conclusion. **One correction it forces on this node is recorded in place below.**

# Why the C2PA Specifications Fall Short (Golaszewski et al., April 2026)

## Summary

**The first comprehensive, independent security analysis of C2PA, including the first formal-methods analysis of its core protocols.** Its finding is unambiguous: the specifications and implementations **"do not achieve any of their claimed security goals or any of the essential security goals."** From UMBC's Cyber Defense Lab, Hacker Factor, and the NSA.

## Key claims (with quotes)

### The headline

> "We find that the current C2PA specifications fail to achieve their claimed security goals. Furthermore, they also fail to achieve key additional goals, which all such provenance systems require for trustworthy deployment. As a result, **C2PA may mislead users, platforms, and policymakers if relied upon prematurely.** C2PA is a promising idea, but **it should not yet be relied upon for high-stakes uses such as financial disclosures, journalism, or legal evidence.**"

### The distinction they draw, which we should adopt

> "**Provenance describes the history of a file, whereas authenticity concerns, for example, whether the content truthfully represents real-world events. C2PA provides provenance signals, not proof of authenticity.**"

And on the gap between that and the marketing: "misleading promotional materials and public statements by C2PA advocates have sometimes overstated what the technology delivers."

### The five goals, and this is the most useful framework in the corpus

**C2PA's own two claims:**
1. **Claim integrity:** validators can detect tampering of the Content Credentials
2. **Weak file integrity:** validators can detect if certain bits were modified, **"only outside the 'exclusion range'"**

**Three the authors say any provenance system must also meet:**
3. **Timestamp agreement:** claim generator and validator agree on the timestamp
4. **Validator consistency:** conforming validators sharing spec version and trust lists agree on validity
5. **Strong file integrity:** detect if **any** bits were modified, **including non-C2PA metadata**

**Their verdict on all five:** "the C2PA specifications and implementations **do not achieve any of their claimed security goals or any of the essential security goals.**"

And the diagnosis: "Although the underlying **cryptography** in C2PA is battle tested, its **integration** in the specifications is not and has failed our tests."

> **⚠ Correction, 8 September 2026, from the full technical study.** The verdict above is quoted correctly, and **reading it as "the protocol is broken" is wrong.** The technical study is precise about the mechanism: *"our formal-methods symbolic analysis proves strong agreement on a claim signature, but not on the signature's trusted timestamp."* **The claim-signature protocol is sound in the symbolic model.** What fails is the timestamp binding, and then the certificate layer, which is conditional: *"neither this tamper-evident property of claims, nor any of the security goals, holds because conforming validators accept revoked, malicious certificates."*
>
> **Anyone citing this in a room must be able to name which layer fails.** The cryptography is fine; the integration and the PKI operation are not, and the authors say so. **Repeating the headline without the mechanism does to this paper what Adobe did to the standard**, and a hostile reader will find the gap. See [[c2pa-technical-study-full-2026]] §2.

### The six findings

**1. Timestamps can be forged or altered.** "Nothing in the signed data references the timestamp, allowing removal and replacement without detection." Validators "display the date without noting that it may not be original."

**2. Revoked credentials are still accepted, and the Nikon case is their worked example.**

> "Using a Nikon Z6 III, Adam Horshack demonstrated how to use the camera to sign an AI image. In November 2025, Nikon revoked the camera's certificate. **Over six months later, Adobe Inspect reports the signature as valid, while Verifieddit reports it as invalid. Neither conforming validator reports the revocation.**"

And the design decision behind it: "the C2PA specifications **intentionally make checking for revoked certificates optional**, and when done, permit such checking only via the Online Certificate Status Protocol (OCSP), **expressly forbidding certificate revocation lists (CRLs)**." The authors note CRLs actually offer better privacy than OCSP.

**3. Different tools produce contradictory results.** "the same image can be labeled valid by one tool and invalid by another."

**4. Parts of files can be modified without detection, and the Pixel 10 Pro is their example.**

> "**Google's conforming Pixel 10 Pro camera places GPS information in an exclusion range, enabling an attacker to insert a false GPS location.** In this image taken by a Pixel 10 Pro, we modified the GPS location. The conforming Proofmode Verify validator does not detect our alteration and displays the false GPS location."

**5. Credentials expire and become unverifiable, and this one matters most to us.**

> "The image is part of the **Arizona Secretary of State's C2PA pilot program. It validated in January 2025, but fails to validate a year later** (e.g., by CAI's Verify and Adobe's Content Authenticity Inspect), **even though the file has not changed.**"

They tie it to statute: "incompatible with legal requirements for **election record retention (22 months under 52 U.S.C. §20701), financial records (25 months, 12 C.F.R. §1002.12), political ads (2 years, 47 C.F.R. §73.3526)**, and other archival needs."

**6. Certification does not ensure compliance.** "Certification is based largely on **self-reported compliance with no examination of the product's functionality or source code.** As a result, 'conforming' products do not necessarily comply with the specifications."

### Their recommendations, and the standard's response

Require strict revocation checking; bind timestamps securely to content; mandate validator consistency; **protect the entire file including non-C2PA metadata**; establish independent security audits; clarify public claims.

> "The Pixel 10 Pro and Version 2.3 (January 2026) of the specifications incorporated some of our suggestions. **Version 2.4 (April 2026) does not address any of our concerns.**"

## Relevance to indelible

### 1. Their five goals are the best available specification of what we must meet

**This framework should be adopted internally.** It is independent, it is from credentialed security researchers, and it is more rigorous than anything we have written ourselves.

**Measured against it, our anchor tier does well, and the reasons are structural rather than lucky:**

| Goal | C2PA, per the paper | indelible anchor tier |
|---|---|---|
| **Strong file integrity** (any bit, including metadata) | **Fails.** Exclusion ranges are unprotected by design | **Met.** SHA-256 over the exact stored bytes. There is no exclusion range |
| **Timestamp agreement** | **Fails.** Timestamp is detachable and unreferenced by signed data | **Met by construction.** The time is the chain's own record of the anchoring transaction, not a token attached to the file |
| **Validator consistency** | **Fails.** Same image, different verdicts across tools | **Met by construction.** Recomputing a hash admits no policy disagreement |
| **Revocation** | **Fails.** Optional by design, CRLs forbidden, Nikon proves it | **Not applicable.** There is no certificate to revoke |
| Expiry | **Fails.** Arizona pilot unverifiable within a year | **Not applicable.** A record does not expire |

**This is the strongest external validation of our architecture anywhere in the corpus.** It was not written about us, by people with no interest in us.

### 2. The Arizona finding is the argument, and it should go in the deck

**A government election-records pilot produced C2PA images that stopped validating within a year, with the file unchanged**, against statutory retention periods of 22 months to two years.

**That is our "the proof outlives us" claim, demonstrated as a failure, in a public-sector deployment, by independent researchers.** It is more persuasive than anything we could assert about ourselves, and it lands in exactly the register an insurance audience understands: **evidence you must keep for years, that stopped being checkable.**

### 3. The exclusion range is a specification flaw, not an implementation one, and it hits the Pixel again

**Google's Pixel 10 Pro puts GPS in an exclusion range**, so an attacker can insert a false location and a conforming validator displays it. **Combined with [[buchanan-c2pa-android-broken-2026]], the strongest C2PA implementation now has two independent published breaks: one against its attestation and one against its file coverage.**

**Our position is narrow and clean here: we hash the exact stored bytes. Nothing is excluded, so nothing can be altered inside an exclusion.** But note what we give up for that: **we cannot support redaction.** The paper acknowledges the exclusion range exists to allow privacy redaction and proposes a better mechanism using additional signatures. **If a carrier ever needs to redact GPS from an anchored capture, our design says the bytes change and the anchor fails. That is a real product constraint and it belongs on the roadmap, not in a claim.**

### 4. Revocation is now closed, and worse than we recorded

**Our Nikon node asked whether the revocation reached verifiers. It did not.** Six months after Nikon revoked, **Adobe Inspect still reported the signature valid.** And it is by design: revocation checking is **optional in the specification, CRLs are forbidden**, so the ecosystem cannot reliably propagate a revocation even when a manufacturer performs one.

**Update [[nikon-c2pa-certificate-revocation-2025]] accordingly.** The Nikon story is not "a vendor revoked and evidence died." It is worse: **the vendor revoked, the evidence kept validating, and holders of genuine photographs lost their credentials anyway.**

### 5. The discipline this imposes on us

**"C2PA provides provenance signals, not proof of authenticity."** The same sentence constrains us. **We prove that a specific file existed at a time and has not changed. We do not prove that what it depicts occurred.** Our claim law already says this and the analog hole makes it permanent.

**We should quote their distinction rather than invent our own**, because it comes from a source that has just been rigorous about everyone else.

**And a caution about how we use this paper.** It is devastating about C2PA and it is **not an endorsement of us.** Their recommendations are for fixing C2PA, not for replacing it. **Using their findings to attack a standard we are aligning to would be dishonest and would also be strategically stupid**, since C2PA improving is good for the market we want. **Cite them for the goals and the Arizona failure. Do not weaponise them.**

## Open questions

- ~~**The full technical study is referenced as "[2]" and this is the executive summary.** The longer paper should be found and read.~~ **CLOSED 8 September 2026.** It is not on arXiv: it is on IACR ePrint at `eprint.iacr.org/2026/804`, titled *Security Analysis of C2PA and its Implementation*. Read in full and filed as [[c2pa-technical-study-full-2026]].
- Have C2PA or Adobe responded publicly to this paper?
- Does version 2.5 or later address any of it? Version 2.4 did not.
- **Their proposed fix for timestamps, "signed timestamped assertions," is described but not detailed here.** It may be architecturally close to what we do and worth understanding.
- **Their proposed redaction mechanism using additional signatures** is directly relevant to the constraint in §3 above.
- Which validators did they test, beyond Adobe Inspect, CAI Verify, Verifieddit and ProofMode Verify?

## Child links to follow

- The full technical study behind this executive summary
- [[buchanan-c2pa-android-broken-2026]], the implementation-layer break
- [[krawetz-c2pa-trust-model-critique]], the same author's earlier trust-model argument
- PASAWG, the Provenance and Authenticity Standards Assessment Working Group
- Verifieddit and ProofMode Verify, validators we have not examined
