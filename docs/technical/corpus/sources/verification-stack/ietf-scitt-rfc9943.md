---
node: ietf-scitt-rfc9943
cluster: verification-stack
themes: [anchor-vs-reach, capture-provenance, applied-stack, trust-in-function-not-org, regulatory]
status: analyzed
title: "RFC 9943, An Architecture for Trustworthy and Transparent Digital Supply Chains (IETF SCITT, Standards Track, June 2026): a standardized offline-verifiable inclusion receipt, our honesty floor written into a normative RFC, and a trust anchor that is not what we hoped"
author: "Henk Birkholz (Fraunhofer SIT), Antoine Delignat-Lavaud and Cedric Fournet (Microsoft), Yogesh Deshpande (ARM), Steve Lasker. Internet Engineering Task Force"
url: https://www.rfc-editor.org/rfc/rfc9943.txt
source_type: paper
date_published: 2026-06-01
date_captured: 2026-09-11
epistemic_status: "**primary, normative, IETF Standards Track, published, read from the authoritative rfc-editor.org plain text** (76,117 bytes, 9,450 words). **Read directly: the abstract and status, the full table of contents, Section 4 defining transparency, Section 7.1 on validation, Section 8 privacy considerations, and Section 9.2 and 9.3 on accuracy of statements and issuer participation.** ⚠ **NOT read line by line: Section 2's software-supply-chain use cases, Section 5's architecture detail, Section 6's signed-statement encoding and examples, Section 9.4 to 9.7, and the IANA registrations.** ⚠ **RFC 9942, which defines the Verifiable Data Structure abstraction this document builds on, was NOT read**, and it is the document that would settle whether a ledger-anchored Merkle proof can be a registered VDS."
relevance: "the strongest non-sensor candidate in the queue, because a standardized inclusion receipt that verifies offline may let a carrier verify us without integrating with us. Reading it confirms that property exists and finds the trust anchor underneath it, which changes what we may claim."
parents: [datatrails-cai-showcase-2023]
children: [rfc9942-verifiable-data-structures, rfc9162-certificate-transparency]
cite_authors: Birkholz, H., Delignat-Lavaud, A., Fournet, C., Deshpande, Y., & Lasker, S.
cite_year: 2026
cite_title: "An architecture for trustworthy and transparent digital supply chains (RFC 9943)"
cite_container: RFC Editor, Internet Engineering Task Force
cite_publisher: IETF
cite_identifier: "RFC 9943, Standards Track, ISSN 2070-1721"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# RFC 9943: IETF SCITT

## Summary

**A published Standards Track RFC, June 2026, defining an architecture for making signed statements transparent.** An Issuer signs a Statement. A Transparency Service registers it in a Verifiable Data Structure and returns a **Receipt**, which is an inclusion proof. **A Signed Statement plus a Receipt is a Transparent Statement.**

**It is explicitly a generalization of Certificate Transparency**, and it is designed for software supply chains with a stated ambition to extend to *"advanced manufacturing or food supply."*

⭐ **Queued as the strongest non-sensor candidate in the walk, on the hypothesis that a standardized receipt could let a carrier verify us without integrating with us. The hypothesis is half right, and the other half is the finding.**

## Key claims (with quotes)

### 1. ⭐⭐⭐ The property we came for: receipts verify offline

> *"A Receipt is a signature over one or more VDP that a Signed Statement is registered in the VDS. **It is universally verifiable without online access to the TS.**"*

**And a relying party may verify shallowly, on purpose:**

> *"A Relying Party MAY decide to verify only a single Receipt that is acceptable to them and **not check the signature on the Signed Statement or Receipts that rely on VDSs they do not understand**."*

### 2. 🚨 And the trust anchor underneath it, which is not trustless

> *"A Relying Party **MUST trust the verification key or certificate and the associated identity of at least one Issuer of a Receipt.**"*

**That is a normative MUST.** ⚠ **SCITT does not remove the need for a trusted party; it standardizes the interface to one.**

### 3. ⭐⭐⭐ Our honesty floor, in a normative RFC

> *"Issuers can make false Statements either intentionally or unintentionally; **registering a Statement only proves it was produced by an Issuer**."*

**And the framing in Section 4:** *"Transparency does not prevent dishonest or compromised Issuers, but it holds them accountable."*

### 4. ⚠ The absence problem, and SCITT's answer is one we cannot use

> *"Issuers can refuse to register their Statements with a TS or selectively submit some but not all the Statements they issue. **It is important for Relying Parties not to accept Signed Statements for which they cannot discover Receipts issued by a TS they trust.**"*

**The prescribed policy is to reject anything without a receipt.**

### 5. Privacy: the Transparency Service is a trusted party, and metadata leaks

> *"The TS is trusted with the confidentiality of the Signed Statements presented for Registration."*

⚠ **And an acknowledged leak:** *"By analyzing the relationship between data stored in the TS and data stored in Adjacent Services, it is possible to perform metadata analysis, which could reveal the order in which artifacts were built, signed, and uploaded."*

**A mitigation is named:** TSs *"can leverage VDSs that only retain cryptographic metadata (e.g., a hash) rather than the complete Signed Statement."*

### 6. It is deliberately VDS-agnostic

> *"SCITT supports multiple VDSs, as defined in [RFC9942]."*

**And implementations may secure the log however they like:** *"a combination of trusted hardware, consensus protocols, and cryptographic evidence."*

## Relevance to indelible

**All analysis in this section is 1G's.**

### ⭐⭐ The adoption hypothesis survives, in a narrower form than the tracker hoped

**The tracker's hope was that a standardized receipt might let a carrier verify us without integrating with us.** **The offline-verifiability property is real and normative**, and the permission to verify one receipt without understanding the underlying VDS is explicitly granted. ⭐ **So a carrier's existing SCITT-aware tooling could in principle consume a receipt from us without knowing anything about Sui.**

⚠ **But the MUST in Section 7.1 says they have to trust the Receipt issuer's identity and key.** **That means becoming a Transparency Service somebody chooses to trust, which is an organizational and commercial problem, not a cryptographic one.** ⭐ **The honest formulation: SCITT could remove the integration burden and it does not remove the trust-establishment burden.** **Those are different problems and we have been conflating them.**

### 🚨 And this is the structure our own corpus criticizes, so we must not praise it selectively

**A relying party trusting at least one Receipt issuer, chosen from a set, is a PKI.** ⚠ **Our corpus records the C2PA trust list as a parallel PKI where even DigiCert and SSL.com built separate C2PA-only roots, and treats that as a weakness.** **SCITT has the same shape.**

⭐ **The distinction we can actually defend is unchanged and is now easier to state: a SCITT receipt is an assertion by a Transparency Service that it registered something. Our anchor is a content hash in a public ledger with no issuer whose identity anyone must trust.** ⚠ **Claim law already forbids saying we have no dependency: we depend on Sui's history remaining available and unrewritten. The difference is the kind of dependency, and SCITT is a clean example of the other kind.**

### ⭐⭐⭐ The fourth normative instance of our honesty floor

**"Registering a Statement only proves it was produced by an Issuer."** **The corpus now holds four independent statements of the same limit, all in documents written by people who never heard of us:**

1. **Vermont 12 V.S.A. § 1913**, presuming ledger records authentic while excluding *"the truthfulness, validity, or legal status of the contents."*
2. **A C2PA co-founder at Microsoft Research**, that a validated manifest shows the media is unchanged since the manifest was created but *"the assertions in the manifest are not necessarily accurate."*
3. **Canon's own footnotes**, disclaiming both the capture time and the recorded photographer.
4. **This RFC**, Standards Track, June 2026.

⭐ **That is no longer a rhetorical position we adopted. It is the settled position of every serious body that has written the sentence down.** **S4 should have this for the differentiation slide and it is stronger than the single Microsoft quote currently earmarked for it.**

### ⚠ The absence problem gets worse here, not better

**SCITT tells relying parties to reject statements without receipts.** ⭐ **That works because a software supply chain can mandate participation.** ⚠ **Insurance cannot.** **Most claim imagery will always arrive with no record of any kind**, and our corpus already records the danger: absence must never read as evidence of inauthenticity, or we cause the exact harm the mission names.

⚠ **So SCITT's participation policy is actively wrong for our vertical, and if a carrier adopted SCITT thinking it applied to claim photography, it would produce that harm.** **Worth saying plainly if the standard ever comes up in an insurance room.**

### For `veracity`, and it belongs to others

⭐ **A standard is the kind of thing a certification mark attaches to.** **A published Standards Track RFC with an IANA-registered media type is a much firmer thing to certify conformance against than a specification in motion.** ⚠ **1G has no standing on mark strategy and is recording the observation for L1 and whoever holds `veracity`, not advising on it.**

## Open questions

1. ⭐⭐⭐ **Can a ledger-anchored Merkle proof be a registered Verifiable Data Structure under RFC 9942?** ⛔ **RFC 9942 was not read and this is the question that decides whether SCITT is a route for us at all.** **Highest-value single follow-up from this node.**
2. **What does it take to be a Transparency Service a carrier trusts?** **An organizational question, and it is where the real cost sits.**
3. **Does any insurance or claims system use SCITT today?** ⛔ **Unknown. The RFC's use cases are entirely software supply chain.**
4. **How does a SCITT receipt compare in size and verification cost to a Sui inclusion proof?** **Not addressed here and it matters for the enterprise batching economics.**

## Child links to follow

- **rfc9942-verifiable-data-structures.** ⭐⭐⭐ Open question 1. Forward reference: spawned but unwritten.
- **rfc9162-certificate-transparency.** SCITT is a generalization of CT and the corpus holds nothing on CT itself. Forward reference: spawned but unwritten.
