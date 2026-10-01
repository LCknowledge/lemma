---
node: trufo-c2pa-certificate-authority
cluster: adversarial-analysis
themes: [capture-provenance, hardware-tee, trust-in-function-not-org, threat-models]
status: analyzed
title: "Trufo Certificate Authority: a working C2PA CA read through its own CP/CPS"
author: Trufo Inc.
url: https://trufo.ai/tca/repository/cpcps-current.pdf
source_type: paper
date_published: 2026-05-08
date_captured: 2026-09-10
epistemic_status: "**primary, the CA's own combined Certificate Policy and Certification Practice Statement, read in full.** Version 2.2, May 2026, downloaded from Trufo's public repository and extracted locally with `pdftotext -layout` (57pp). Sections 1 to 9 and the revision history read directly. **The repository index was also read**, enumerating the CP/CPS and its two archived versions, the MSA, the Subscriber Agreement, the OV and PV application forms, and the two C2PA program documents Trufo hosts. **Not read: the MSA, the Subscriber Agreement, the two application forms, and Trufo's product pages.** Nothing here is from secondary coverage."
relevance: "the only conforming C2PA certificate authority in the corpus, and the practical answer to how a CA actually meets the C2PA Certificate Policy. Its Level 1 practice and its choice not to run an on-device TSA both bear on escalation 20."
parents: [krawetz-c2pa-untrusted-certificates, c2pa-certificate-policy-v0.1]
children: [c2pa-tsa-trust-list-membership]
cite_authors: Trufo Inc.
cite_year: 2026
cite_date: 2026, May 8
cite_title: Trufo certificate policy and certification practices statement
cite_publisher: Trufo Inc.
cite_identifier: Version 2.2, OID 1.3.6.1.4.1.62524.1.1
cite_type: standard
cite_status: agent-verified
cite_provenance: external
---

# Trufo Certificate Authority

## Summary

Trufo Inc. operates the Trufo Certificate Authority (TCA), a certificate authority built specifically for content provenance rather than for the web. Its combined CP/CPS reached **version 2.2 on 8 May 2026**, from an initial publication on 23 October 2024, and it is structured to RFC 3647 under Trufo's own IANA enterprise OID arc `1.3.6.1.4.1.62524`.

It is the corpus's first look at how the [[c2pa-certificate-policy-v0.1]] requirements are met by somebody actually issuing certificates. **The most useful findings are what Trufo does at Assurance Level 1, and what it has chosen not to build at all.**

## Key claims (with quotes)

### It is a purpose-built provenance CA and says so

> "While the TCA does not provide WebPKI services, the TCA intends to meet CAB Forum requirements as they are relevant to the trust ecosystem of digital content provenance."

**This is Krawetz's structural finding stated by a CA in its own words.** The C2PA trust world is a parallel PKI: Trufo aims at the CAB Forum baseline requirements, the EV guidelines and the code-signing guidelines **as reference points**, while operating outside the trust store any browser ships. It corroborates item 92 from the issuer's side rather than the registry's.

The declared services are:

> "C2PA/CAWG Root CA Trust · C2PA Claim Signing Issuance (Level 1 and Level 2) · C2PA Timestamping · CAWG Identity Issuance · OCSP Responders · HSM Key Management"

The CP/CPS states conformance against **"C2PA Certificate Policy v0.1 (2025-06-02)"**, **"C2PA Generator Product Security v0.1"**, and **"CAWG (pending trust model)"**.

### ⭐ Assurance Level 1 validation is an attestation letter, not a technical check

For Level 1 generator products, product validation is:

> "collection of an **attestation by an authorized representative** that (i) the product has passed the C2PA conformance program and the CPL record is accurate, (ii) the product implementation is **faithful to the security architecture documentation** submitted to the C2PA program, and (iii) the product satisfies applicable C2PA Level 1 security and correctness requirements."

**A signed statement by the applicant about their own product.** That is the honest operational meaning of Level 1, and it matches the policy exactly: [[c2pa-certificate-policy-v0.1]] Appendix A.1 reads *"No stipulation"* for five of its six security objectives. **The CA is not being lax; there is nothing in the policy for it to check.**

Level 2 is materially different and requires evidence:

> "For Level 2 generator products, generator product validation additionally requires evidence required by the applicable C2PA Level 2 requirements, including **device-attestation evidence** and evidence that key generation and key protection controls satisfy the applicable **hardware-protected environment requirements**."

### Key protection is graded by level and by deployment shape

> "Level 1 Server: software keystore with encryption at rest. · Level 1 Distributed: software keystore with encryption at rest. · **Level 1 Edge: use of a secure enclave or Trusted Execution Environment (TEE) is recommended.** · Level 2 Server: FIPS 140-2 Level 2 HSM required. · Level 2 Distributed: FIPS 140-2 Level 2 or a secure enclave required. · **Level 2 Edge: secure enclave or TEE with attestation required.**"

**Note the verb change at Level 1 Edge: "recommended."** A Level 1 claim signed on a phone may hold its signing key in a software keystore, and the certificate carries no signal distinguishing that from one that used the enclave.

### ⭐ Trufo runs a backend TSA and does not offer an on-device one

> "TCA's TSA implementation follows RFC 3161 and uses **FIPS 140-2 Level 3 cryptographic modules** for TSA signing operations."

Time handling is the disciplined version: traceable to UTC, a declared accuracy, and

> "If detected drift exceeds the declared accuracy threshold, **timestamp issuance is halted** until the time source is restored to within acceptable bounds."

**§6.8 describes no On-Device TSA.** That partially answers the open question left on [[c2pa-certificate-policy-v0.1]]: the policy permits an on-device TSA running in a TEE with no stated assurance level, and **this CA has not built one.** The exposure is permitted rather than, on this evidence, deployed. **One CA is not the ecosystem, so this narrows the question rather than closing it.**

Trufo does allow delegation, and holds delegates to the same bar:

> "Where TSA operations are delegated, delegated TSA operators are required to meet the same technical requirements described in this section."

### Infrastructure and key custody

The Root CA key is **P-384**, generated in a documented ceremony, held in HSMs **"via AWS Cloud,"** with **"CA key material does not leave the HSM"** and dual-control roles requiring MFA for both initiation and approval of Root CA signing. The Root issues a **Root-delegated OCSP responder leaf**, so leaf and CA status responses are signed by different responders. Version 2.2's changelog is an **"OCSP responder P-256/SHA-256 algorithm clarification."**

## Relevance to indelible

**1. It grounds a claim we should make carefully and can now make precisely.** We may say that C2PA's Level 1, as implemented by a conforming CA, rests on a self-attestation letter from the applicant about their own product. **That is sourced to the CA's own practice statement, not to a critic.** It is the sort of statement that survives a hostile room.

**2. It is a fair-minded counterweight and should be used as one.** Trufo's TSA practice is genuinely rigorous: FIPS 140-2 Level 3, declared accuracy, halt-on-drift, delegation held to the same bar. **No artifact may use this node to imply C2PA CAs are careless.** The finding is about where the standard places assurance, not about the diligence of the people implementing it.

**3. It confirms the parallel-PKI structure from the issuer's side.** A C2PA signature does not chain to the store every browser ships, and the CA states the boundary itself. This matters to how a carrier's IT organization would actually validate anything.

**4. A note for our own architecture, not a criticism of theirs.** The CA's root key lives in cloud HSMs. **Our own dependency language applies symmetrically here:** we do not get to call this centralization while describing our sponsorship proxy as anything other than a service we run. The defensible distinction is unchanged and is about revocability of authority versus availability of a record.

## Open questions

* **Is Trufo on the C2PA CA Trust List?** Item 92 counted 30 certificates from 17 organizations and this node does not resolve whether Trufo is among them. **A CA can publish a conforming CP/CPS without being listed**, and the difference decides whether its certificates validate in conforming tools. Checkable in one pass against the conformance explorer.
* **Is Trufo on the TSA Trust List**, and does any listed TSA operate the on-device form the policy permits?
* **What do the Subscriber Agreement and MSA say about liability for a mis-issued certificate?** Not read here. §9.6 to §9.8 in the CP/CPS carry representations, disclaimers and limitations that were skimmed rather than analyzed.
* **How many subscribers does TCA actually have?** A CA with a rigorous policy and no issuance is a different fact about the ecosystem than a busy one.

## Child links to follow

* **The C2PA CA Trust List and TSA Trust List**, via the conformance explorer, which answers the first two questions above together and is cheap.
* **C2PA Generator Product Security v0.1**, referenced by both this document and the certificate policy, and still unread. **It is the outstanding scoping caveat on the escalation 20 finding.**
