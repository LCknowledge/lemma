---
node: c2pa-spec-revocation-validation-2.4
cluster: adversarial-analysis
themes: [capture-provenance, threat-models, anchor-vs-reach, unforgeability-vs-surveillance]
status: analyzed
title: "C2PA Specification 2.4, sections 14.5.2 and 15.9: revocation checking is optional by design, and unavailable revocation reads as not revoked"
author: Coalition for Content Provenance and Authenticity
url: https://spec.c2pa.org/specifications/specifications/2.4/specs/C2PA_Specification.html
source_type: paper
date_published: 2026-04-01
date_captured: 2026-09-10
epistemic_status: "**primary, normative specification text, read directly.** The live 2.4 specification HTML was downloaded whole (1.04 MB), stripped to text locally and read at the sections in question, because WebFetch truncates this document and the same problem is recorded on the 2.3 node. **Sections 14.5.2, 15.9, 15.9.1 and 15.9.2 read in full**, plus the certificate-status assertion text at §5494 of the extraction. **Not read: the remainder of the specification.** The scope here is deliberately the revocation and validation path, which is what item 95 asked for."
relevance: "settles whether specification 2.4 repaired the revocation weaknesses UMBC identified, and it supplies the mechanism behind Buchanan's observation that most validators do not check revocation. Also contains the closest external precedent for a verifier-privacy problem we have in our own architecture."
parents: [c2pa-spec-revocation-validation-2.3, c2pa-technical-study-full-2026, krawetz-c2pa-untrusted-certificates]
children: []
cite_authors: Coalition for Content Provenance and Authenticity
cite_year: 2026
cite_title: C2PA technical specification, version 2.4
cite_publisher: Coalition for Content Provenance and Authenticity
cite_identifier: C2PA 2.4
cite_type: standard
cite_status: agent-verified
cite_provenance: external
---

# C2PA Specification 2.4, revocation and validation

## Summary

Item 95 asked whether specification 2.4 changes the revocation and validation structure that UMBC criticized. **Read directly: it does not.** The mechanism in 2.4 is the same one described on [[c2pa-spec-revocation-validation-2.3]], and reading it in full surfaces three properties that are stronger findings than "unchanged."

**Revocation checking is optional by design, with a stated privacy rationale. A certificate with no revocation mechanism is defined as not revoked. And revocation is judged against the time the signature claims, not the time of reading.**

## Key claims (with quotes)

### ⭐⭐ A certificate that cannot be checked is treated as good

§15.9, in the validator's process for the signer's certificate:

> "If a certificate does not support revocation status, or the certificate issuer did not provide a method to query its revocation status, **the validator shall treat the credential as not revoked.**"

**This is fail-open, written as a `shall`.** The absence of a revocation mechanism produces the same validation outcome as a checked-and-good certificate.

### ⭐⭐ The online check is optional, and the specification says why

§15.9.2:

> "Querying the credential status method **can reveal to an observer the identity of the asset being validated, and so this query is optional.**"

> "If the validator chooses not to perform an online OCSP check, it shall issue a `signingCredential.ocsp.skipped` **informational** code."

**Buchanan's observation that "most C2PA verification tools do not check for revocation" is therefore not a report of sloppy implementations.** It is conforming behavior. A validator that skips the check emits an informational code, not a warning and not a failure, and the manifest still validates.

**The reasoning is real and it is a genuine trade.** An online status query tells the responder which asset is being checked. C2PA resolved that tension in favour of the viewer's privacy, and the cost is that revocation is advisory.

### Revocation is evaluated against attested time, not present time

§15.9.1 requires, for a stapled response to establish non-revocation:

> "The claim signature has an **attested time** provided by a valid signed time-stamp."

and that the attested time falls before `thisUpdate` or inside the `thisUpdate` to `nextUpdate` interval. §15.9.2 repeats it for online checks, and adds the case where a certificate **is** revoked but the signature still passes:

> "The `revocationTime` in the response is **after** the attested time-stamp."

**A signature made before the revocation remains valid after it.** That is ordinary PKI practice for signing certificates and it is defensible on its own terms. **It becomes load-bearing only when combined with the time-stamp exposure recorded on [[c2pa-certificate-policy-v0.1]]:** the certificate policy permits an on-device TSA whose signing key sits in a TEE with no stated assurance level, and it is that TSA that supplies the attested time this clause depends on.

### CRLs are forbidden, and the reason is operational

§14.5.2:

> "The claim generator **shall not** use Certificate Revocation Lists (CRLs, RFC 5280)."

> "Using CRLs requires downloading the entire list of revoked certificates for each Certificate Authority encountered, which can be time-consuming."

This closes a loop with the certificate policy, which says twice that it **"makes no stipulation about the use of CRLs."** The policy is silent and the specification prohibits, so the ecosystem is OCSP-only by construction.

### The stapling design, and what it means for offline validation

Claim generators **should** query OCSP before signing and staple the response into the `rVals` unprotected header, a CBOR adaptation of JAdES §5.3.5.2. Later manifests may add certificate status assertions. A validator uses stapled responses first and goes online only if none satisfies the conditions.

**The practical consequence: an offline validator's revocation knowledge is whatever the signer chose to staple at signing time.** For our purposes that is a useful contrast rather than a criticism, and it should be stated as one.

### One drafting detail worth carrying

> "Validators shall check the `revocationReason` of any revoked response to disambiguate the `removedFromCRL` case from an actual revocation."

A revoked status does not always mean revoked. Anyone reasoning about C2PA revocation rates from tooling output needs this.

## Relevance to indelible

**1. It answers item 95 cleanly and narrows a claim we were entitled to make loosely.** UMBC's finding survives into 2.4 unrepaired. **But the sharper and more defensible statement is not "C2PA revocation is broken."** It is that **C2PA made revocation optional deliberately, to protect the viewer's privacy, and accepted advisory revocation as the price.** That is a design trade with a stated reason, and describing it as a defect would be the kind of uncharitable reading that loses a technical room.

**2. ⭐ It is the closest external precedent for a problem we have, and we must not pretend otherwise.** On 9 September this role found that our own verification claim was too clean: a client must read the chain from somewhere, and a default public RPC provider sees which anchor is queried. That finding went to 1D. **C2PA reached the identical tension between verification and verifier privacy, wrote it into a normative specification, and resolved it by making the check optional.**

**The honest framing for any artifact: this is a shared, structural problem in verifiable-provenance systems, and the two architectures resolve it differently.** They made the privacy-preserving choice at the cost of the check. Our anchor tier keeps the check mandatory and inherits the observation problem instead. **Neither is free, ours is not obviously better, and claiming otherwise invites exactly the correction we would deserve.**

**3. It sharpens the fail-closed argument without needing an attack.** ADR-008's ladder is fail-closed: an assertion we cannot substantiate does not get made. §15.9 defines the opposite for one specific case, where a credential with no revocation mechanism **shall** be treated as not revoked. **That is a concrete, section-numbered contrast between two design philosophies**, and it is more useful in a room than any adversarial finding, because nobody has to be wrong for it to be true.

**4. It compounds the Nikon revocation finding.** Nikon revoked every certificate it ever issued. Combined with optional checking and fail-open handling, **Nikon-signed forgeries may still validate in common tools**, which was already recorded and is now traceable to the clauses that permit it.

## Open questions

* **Did any part of 2.4 change from 2.3 in this area at all?** The specification carries no changelog section in the document itself, and `specVersion` is explicitly **"purely informational"**, with validators told not to change logic based on it. **A diff of 2.3 against 2.4 would settle it and was not run here**, so "unchanged" is a reading of the mechanism rather than a verified textual diff.
* **How many conforming validators actually perform the online check?** The conformance program tests products, and whether it tests this behavior is unknown.
* Does any deployed tool surface `signingCredential.ocsp.skipped` to a human reader, or is it swallowed as informational? **That decides whether a viewer can tell the difference between checked and unchecked.**

## Child links to follow

* **A 2.3 versus 2.4 textual diff** of §14.5.2 and §15.9, which converts this node's central reading into a verified fact.
* **The C2PA conformance test suite**, to learn whether validator revocation behavior is tested at all.
