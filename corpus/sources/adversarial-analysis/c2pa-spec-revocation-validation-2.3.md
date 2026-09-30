---
node: c2pa-spec-revocation-validation-2.3
cluster: adversarial-analysis
themes: [capture-provenance, threat-models, verification-rnd, anchor-vs-reach, indelible-positioning, trust-in-function-not-org, regulatory]
status: analyzed
title: "C2PA Technical Specification 2.3, sections 14.5.2 and 15.9: certificate revocation and validation"
author: "Coalition for Content Provenance and Authenticity"
url: https://spec.c2pa.org/specifications/specifications/2.3/specs/C2PA_Specification.html
source_type: paper
date_published: 2026-01-01
date_captured: 2026-09-09
epistemic_status: "**primary, normative specification text, read directly from the live 2.3 specification in a rendering browser.** WebFetch truncates this document; section text was extracted from the DOM by id. **Sections read in full: 14.5.2 Certificate Revocation, 15.9 Validate the Credential Revocation Information, 15.9.1 Determining revocation through OCSP responses, 10.3.2.5 Time-stamps, and the TSA revocation clause.** Latest changelog entry December 2025. The rest of the 248-page specification was NOT read. This is the authoritative statement of what C2PA requires, as distinct from what any analysis says it requires."
relevance: "settles the revocation question with primary text rather than secondary reporting. Confirms CRLs remain forbidden, shows the specification was tightened after the UMBC disclosures, and identifies the surviving hole precisely: revocation is evaluated against the claimed signing time, and the timestamp that supplies that time is neither bound to the signature nor backed by a revocation-checked authority."
parents: [c2pa-technical-study-full-2026]
children: []
cite_authors: Coalition for Content Provenance and Authenticity
cite_year: 2026
cite_title: C2PA technical specification, version 2.3
cite_publisher: Coalition for Content Provenance and Authenticity
cite_identifier: C2PA 2.3
cite_type: standard
cite_status: agent-verified
cite_provenance: external
---

# C2PA 2.3, revocation and validation, read from the specification

## Summary

**Read to answer one question: does C2PA actually require revocation checking, and did that change after the UMBC disclosures?**

**Answer: it changed, it is now `shall` rather than optional, and the hole survives in a different place.** The specification does not fail to check revocation. It checks revocation **as of the moment the content claims to have been signed**, which is a different and much weaker property than checking it now.

## Key claims (with quotes)

### CRLs are still forbidden, and the stated reason is not privacy

> "A claim generator **shall not** use Certificate Revocation Lists (CRLs, RFC 5280)."

The justification given in the specification is operational:

> "Using CRLs requires downloading the entire list of revoked certificates for each Certificate Authority encountered, which can be time-consuming. Although a CRL could be included in the same way an OCSP response is stapled, the potential size of a CRL relative to an OCSP response also makes this undesirable."

**Note the divergence from the UMBC account.** The formal analysis attributes the CRL prohibition to a privacy tradeoff and argues CRLs would be the better privacy choice. **The specification itself gives bandwidth and latency as the reason.** Both can be true, and the specification's own text is the citable one.

### Revocation checking is now mandatory in form

> "The validator **shall** attempt to discover the revocation status of the signer's certificate and all CA certificates that are part of the trust chain."

**This is materially stronger than the 2.2 language the UMBC team analyzed**, and the changelog carries an entry reading "Clarified certificate revocation handling." **Credit where due: the specification moved.**

### 🚨 But three clauses give the strength back

**One, absence of a revocation method means "not revoked":**

> "If a certificate does not support revocation status, or the certificate issuer did not provide a method to query its revocation status, **the validator shall treat the credential as not revoked.**"

That is fail-open, and it is normative.

**Two, the fresh online check is at the validator's discretion:**

> "If no revocation information was found in the C2PA Manifest Store, and the validator is online, **and the validator desires to verify the revocation status** for the certificate, then the validator shall attempt to determine the revocation status..."

**"and the validator desires to" is the optionality the UMBC paper flagged in 2.2, relocated into a conditional clause rather than removed.** A conforming validator that never desires to check is still conforming.

**Three, and this is the load-bearing one: revocation is evaluated at signing time, not at verification time.**

Section 15.9.1 establishes that a stapled OCSP response proves **"that the relevant certificate was not revoked at the time of signing,"** conditioned on the claim signature having "an attested time provided by a valid signed time-stamp."

And explicitly, for a response that says **revoked**, the signature still passes when:

> "The manifest has a valid time-stamp, and the attested time falls within the (thisUpdate,nextUpdate) interval of the response, and **The revocationTime in the response is after the attested time-stamp.**"

**So a revoked certificate validates indefinitely for any content whose attested time precedes the revocation.**

### 🚨 The Time Stamping Authority is never revocation-checked at all

> "This document does not require that the revocation status of a Time Stamping Authority's certificate be captured at signing time **nor validated at validation time.**"

**The TSA supplies the attested time on which the entire revocation determination depends, and its own revocation status is checked at neither end.**

### Timestamps are what make a manifest durable

> "Claim generators are encouraged to obtain and include time-stamps to ensure their manifests will remain valid. As described in Chapter 15, Validation, **manifests without time-stamps cease to be valid when the signing credential expires or becomes revoked.**"

## Relevance to indelible

### 1. The complete attack chain, assembled from primary sources

**No single source states this. It falls out of the specification read against the UMBC findings, and every link is now sourced to primary text.**

| Step | Established by |
|---|---|
| 1. The attested time-stamp is **not cryptographically bound** to the claim signature, and can be removed or substituted undetected | [[c2pa-technical-study-full-2026]], finding 1, from formal analysis |
| 2. Backdating a signature is **trivial with command-line tools** | [[krawetz-c2pa-trust-model-critique]], comment of 19 Feb 2024, with a follow-up post documenting the method |
| 3. Revocation is evaluated **against that attested time**, and a revoked certificate passes if `revocationTime` is after it | **C2PA 2.3 §15.9.1, normative text above** |
| 4. The TSA whose certificate supplies the attested time is **never revocation-checked** | **C2PA 2.3, normative text above** |
| 5. A certificate with no revocation method is **treated as not revoked** | **C2PA 2.3 §15.9, normative text above** |

**Conclusion: revocation in C2PA cannot retroactively invalidate content signed with a compromised key, because the attacker controls the time the check is performed against.** That is exactly the Nikon outcome, and it is now explained by the specification rather than attributed to lazy validators.

**This is the most defensible version of the revocation argument we have**, because every step cites either normative specification text or a formal analysis, and none of it depends on characterising anyone's intent.

### 2. Be fair about the design, because the fairness is what makes the criticism land

**Evaluating revocation at signing time is a legitimate and standard choice.** It is how code signing works: you do not want every previously signed binary to break when a certificate rotates. **C2PA is not being careless here, it is making the same tradeoff the software-signing world made.**

**The problem is that the tradeoff assumes the attested time is trustworthy, and in C2PA it is not.** Code signing binds the timestamp into the signature and checks the TSA. C2PA does neither. **So it inherited the design without the precondition that makes the design safe.**

**Say it that way.** "They chose a reasonable model and did not implement the part that makes it sound" is both more accurate and more credible than "revocation is broken."

### 3. What this means for our own claim, stated precisely

**We have no certificate, so we have no revocation problem.** That is true and it is also cheap to say. **The sharper statement is about what time means in each system.**

In C2PA, the time is **an assertion carried with the file**, supplied by an authority whose own status is unchecked, and not bound to what it timestamps. In our design, the time is **the ledger's own record of when the anchoring transaction was included**, which no participant asserts and none can backdate.

**This is exactly the distinction RF-6 is built on**, and it now has primary-source support: the failure mode RF-6 exists to avoid is not hypothetical, it is normative in the dominant standard.

**The honest limit still applies and must travel with it.** Our anchor gives "no earlier than the beacon, no later than the anchoring transaction." **It does not give "captured at T," and RF-6 says the tight bound is research-grade.** We are better on this axis and we are not finished on it.

### 4. A caution for any future interoperability work

If C2PA interoperability ever reaches our roadmap, **§14.5.2 forbids CRLs at the generator and §15.9 makes fresh checking discretionary.** Any claim we made about a C2PA-compatible path would inherit those properties. **That is a design constraint to record now, not to discover later.**

## Open questions

- **Does 2.4 (April 2026) change any of this?** The UMBC team says 2.4 "does not resolve any of our concerns," but they were writing about their seven findings, not specifically about §15.9's structure. **The 2.4 text should be read directly.**
- **What does a validator actually do in practice?** Specification text and implementation are different things, and the UMBC team found CAI's validator does not check revocation by default. **Verifieddit and ProofMode Verify remain unexamined** (tracker item 90).
- **Is there any C2PA mechanism that binds the timestamp into the signed payload?** Their recommendation 1 asks for exactly that. If a later version adopts it, most of the chain above closes.
- **How does the 30-year TSA root ceiling interact with signing-time evaluation?** A manifest can be valid at its attested time and unverifiable because the root expired. Those are different failure modes and both are live.
- The remaining 240-odd pages of the specification are unread. **This node covers revocation and validation only.**

## Child links to follow

- [[c2pa-technical-study-full-2026]], the formal analysis this was read against
- [[krawetz-c2pa-trust-model-critique]], the backdating claim
- [[krawetz-save-the-date-backdating]], the backdating method, still unread
- [[nikon-c2pa-certificate-revocation-2025]], the case this specification text explains
- C2PA Specification 2.4, unread
