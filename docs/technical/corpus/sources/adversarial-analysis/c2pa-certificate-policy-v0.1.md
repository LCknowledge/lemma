---
node: c2pa-certificate-policy-v0.1
cluster: adversarial-analysis
themes: [capture-provenance, hardware-tee, threat-models, anchor-vs-reach, trust-in-function-not-org]
status: analyzed
title: "C2PA Certificate Policy v0.1: the normative CA requirements, and where its assurance actually sits in time"
author: C2PA Technical Working Group Conformance Task Force
url: https://trufo.ai/tca/repository/c2pa-certificate-policy.pdf
source_type: paper
date_published: 2025-06-02
date_captured: 2026-09-10
epistemic_status: "**primary, normative policy text, read in full.** The 47-page PDF was downloaded and extracted locally with `pdftotext -layout`, because WebFetch returned only the first ~20 pages and reported the substantive sections as absent when they are present. **Sections 1 to 9 and Appendix A were read directly from the extraction**, including the full Assurance Level requirement tables and the Android Key Attestation guidance. Retrieved from Trufo's public CA repository, which hosts it; **the document is C2PA's, not Trufo's**, and carries C2PA's own OID."
relevance: "the normative document behind every C2PA Assurance Level claim, and it is where escalation 20 stops being an inference about Buchanan's attack and becomes a readable property of the standard. Bears directly on B2, on the forward-built attestation assumption, and on RF-6."
parents: [krawetz-c2pa-untrusted-certificates, c2pa-conformance-registry-2026, buchanan-c2pa-android-broken-2026]
children: [c2pa-certificate-policy-tsa-trust-list, trufo-c2pa-certificate-authority]
cite_authors: Coalition for Content Provenance and Authenticity
cite_year: 2025
cite_date: 2025, June 2
cite_title: C2PA certificate policy
cite_publisher: Coalition for Content Provenance and Authenticity
cite_identifier: OID 1.3.6.1.4.1.62558.1.1, version 0.1
cite_type: standard
cite_status: agent-verified
cite_provenance: external
---

# C2PA Certificate Policy v0.1

## Summary

The normative document that sets what a Certification Authority **SHALL** do before issuing a C2PA Claim Signing Certificate. Version 0.1, approved 2 June 2025, OID `1.3.6.1.4.1.62558.1.1`, administered by the Administering Authority on behalf of the C2PA Governing Authority. It is the document that decides what an Assurance Level means.

Certificates go only to instances of Generator Products that have passed the C2PA Conformance Program and appear on the Conforming Products List. A CA wanting to issue under the program **"MUST apply to the C2PA Governing Authority for inclusion on the C2PA Trust List."**

**The finding that matters is structural rather than any single clause: every Assurance Level 2 control is an enrollment-time check, and none of them is a signing-time control.**

## Key claims (with quotes)

### Assurance Level 1 requires almost nothing, in the document's own words

Appendix A.1 lists six security objectives. **Five of them read "No stipulation."** The only requirement is that the CA verify the enrolling entity is an instance of the Subscriber's Generator Product, **"through an authentication method commonly accepted for certificate enrollment (e.g. SCEP, EST, ACME, client certificates, etc.)."**

**O.2, protecting the confidentiality of the signing key: "No stipulation."** O.3, protecting the claim generator from exploit: no stipulation. O.4, protecting the asset from tampering at generation: no stipulation.

### Assurance Level 2 is entirely hardware attestation, and entirely at enrollment

Appendix A.2 requires the CA to validate **"verifiable, hardware-backed artifacts"** for each objective, and to refuse issuance if they are absent or wrong:

> "CA SHALL verify that the platform ... **has booted securely into authenticated software images** by requesting and validating verifiable artifacts backed by a hardware root of trust."

> "CA SHALL verify that the key pair ... is **generated and stored within a hardware-backed platform keystore service** or Key Management Service."

> "CA SHALL verify that the platform ... **has security patches no older than the latest patch** or version required to fix or otherwise mitigate any vulnerabilities with a CRITICAL or HIGH severity ratings in the NIST Common Vulnerability Scoring System ... **within 90 days of detection**."

**Every one of those verbs is the CA doing something at certificate enrollment.** The word "SHALL" attaches to the CA, never to the moment a claim is signed.

### The platform guidance names Android Key Attestation specifically

Appendix A.3.1 makes Android Key Attestation the worked method for AL2, with required values in the attestation extension `1.3.6.1.4.1.11129.2.1.17`:

* `attestationSecurityLevel`: **"1 (TrustedEnvironment) or 2 (StrongBox)"**
* `keyMintSecurityLevel`: the same
* `attestationChallenge`: **"Matches the value of the challenge issued by the CA"**
* the attested application package name must match the registered Generator Product

### 🚨 Why this is escalation 20 written into a standard

**A device rooted by exploit satisfies every requirement above.** Per [[buchanan-c2pa-android-broken-2026]]: the bootloader stays locked, the AVB keys stay unmodified, the key genuinely lives in StrongBox, the nonce genuinely round-trips, the package name genuinely matches, and the exploit works on **fully patched** devices, so the patch-currency control passes too.

**The CA does everything the policy requires, correctly, and issues a valid Assurance Level 2 certificate to a compromised device.** Root then asks the hardware keystore to sign whatever it likes.

**This is the confused deputy, and the policy has no clause that could catch it**, because it holds no control that operates at signing time. The patch-currency requirement is the sharpest illustration: **it encodes as a normative SHALL exactly the mitigation Google offered and Buchanan's exploit defeats.**

### The on-device Time-Stamping Authority, and an assurance asymmetry

§6.7 permits two forms of TSA. The requirements are not comparable.

**Backend TSA (§6.7.2):** signing keys **"SHALL be generated and stored within a secure cryptographic device ... assured to EAL 4 or higher in accordance with ISO/IEC 15408 ... or as meeting at least FIPS 140-2 level 3, FIPS 140-3 level 3."**

**On-Device TSA (§6.7.3), intended "for use on mobile/edge devices to support local time-stamping without requiring a network connection":**

> "The On-Device TSA application **SHALL run in a Trusted Execution Environment**"
> "TSU signing keys SHALL be generated and stored within a Trusted Execution Environment."

**No assurance level, no certification scheme, no equivalent of EAL 4.** The component that establishes **when** a claim was signed may sit in the same TEE whose authorization boundary Buchanan broke, held to a visibly lower bar than the backend that does the same job.

Two further clauses compound it. The on-device TSU need only **"synchronize its time at least once every 24 hours"**, and its trusted time source **"MAY be a Backend TSA on the C2PA TSA Trust List"**, so the chain of time can close inside the same trust list rather than reaching an independent authority. §6.7.1 does require traceability to **"a UTC(k) laboratory"** and a declared accuracy that **"SHOULD be of 1 second or better"**, with the TSU obliged to stop issuing if it drifts outside its declared accuracy.

### Revocation: OCSP required of the CA, CRLs explicitly not addressed

§4.10 lists eight circumstances in which the CA **SHALL** revoke, including **"Suspected or confirmed compromise of the Generator Product or attestation failure (for applicable assurance levels)"** and any Conforming Products List status **"that begins with revoked."**

§4.11: the CA **SHALL** provide OCSP responses. Then, in both §4.11 and §7.2:

> "This CP makes no stipulation about the use of certificate revocation lists (CRL)."

**The policy binds CAs and Subscribers. It places no obligation on a Relying Party to check anything.** That is the structural gap under Buchanan's observation that **"most C2PA verification tools do not check for revocation."** A validator that never queries OCSP is not violating this document, because this document never speaks to validators.

### Certificate lifetimes

Root CA **"Long-term (e.g. 20 years typical)"**; intermediates capped at **1827 days** and **5479 days** depending on profile; **Assurance Level 1 leaf: max 366 days; Assurance Level 2 leaf: max 90 days.**

The short AL2 leaf is a real mitigation and its logic is re-attestation cadence: a device re-enrolls quarterly and is re-checked. **It does not reach the confused deputy**, because within any 90-day window the compromised device holds a genuinely valid certificate.

### Key escrow

§4.13: **"Key escrow and recovery are NOT supported under this CP,"** and the Subscriber Agreement **SHALL** state the Subscriber is solely responsible for their private keys.

## Relevance to indelible

**1. It converts escalation 20 from an attack report into a property of the standard.** Until now our record has said Buchanan broke an implementation assumption. This document shows the assumption is **normative**: AL2 is defined as a set of enrollment-time hardware checks, and there is no clause anywhere that binds device state to signing time. **That is a stronger and more checkable statement, and it can be made from the standard's own text without relying on anyone's exploit.**

**2. It sharpens what our own B2 must not become.** Per the standing note to EE: the question is never *"can the key be extracted"* but *"what can root ask the signer to sign."* This policy answers the first question thoroughly and the second not at all. **If we build per-capture signing, a review that reproduces this document's structure reproduces its flaw.**

**3. It is the strongest available support for the anchor-versus-reach line, and it is not an attack on C2PA.** Our anchor claim is that these exact bytes existed at this time and are unchanged since. It rests on a public ledger the attacker does not control. **C2PA's equivalent claim about time may rest, under §6.7.3, on a TEE inside the signer's own device**, refreshed daily, optionally against a time source inside the same trust list. **Authority cannot be replicated; a record can be.** This is that argument with a section number attached.

**4. It bears on RF-6.** The frontier asks what can bind *when*. This document is the incumbent's answer, and reading it shows the answer is procedural rather than physical: traceability to a UTC(k) laboratory, a declared accuracy, and an obligation to stop when drift is detected. **Useful vocabulary, and a demonstration that the hard half stays hard.** It pairs with the Pixel 10 two-clock finding already delivered to 1B.

**5. A caution against a claim we could easily overreach into.** None of this makes C2PA's AL2 worthless, and no artifact may say so. **The enrollment checks are real and they raise attacker cost substantially.** The honest statement is narrow: assurance is established when the certificate is issued, and the standard has no mechanism to re-establish it at the moment of signing.

## Open questions

* **Has v0.1 been superseded?** This is the only version in the revision history, dated 2 June 2025, and it is over a year old against a standard that reached specification 2.4 in April 2026. **Whether the Conformance Task Force has responded to Buchanan is unknown and is worth one check.**
* **Does any conforming CA actually operate an On-Device TSA today?** The C2PA TSA Trust List would answer it. If none do, the §6.7.3 exposure is latent rather than live, and that difference matters before it is said in a room.
* **What does the C2PA Generator Product Security document require**, which A.2 references and which was not read here? It may hold signing-time obligations this document lacks. **Until it is read, the "no signing-time control" finding is scoped to this document only.**
* Does the Administering Authority publish audit outcomes under §8, and has any CA ever failed one?

## Child links to follow

* **C2PA Generator Product Security v0.1**, hosted alongside this at `trufo.ai/tca/repository/c2pa-generator-product-policy.pdf`. **The direct unblocker for the scoping caveat above.**
* **The C2PA TSA Trust List**, via the conformance explorer, to answer whether on-device TSAs exist in practice.
* **Trufo's own CP/CPS v2.2 (May 2026)**, which is a conforming CA's practice statement against this policy, item 93.
