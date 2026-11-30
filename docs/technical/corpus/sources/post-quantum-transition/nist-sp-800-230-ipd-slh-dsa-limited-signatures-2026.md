---
node: nist-sp-800-230-ipd-slh-dsa-limited-signatures-2026
cluster: post-quantum-transition
themes: [post-quantum, standards-bodies, anchor-vs-reach]
status: analyzed
title: "NIST SP 800-230 (initial public draft, 13 April 2026), Additional SLH-DSA Parameter Sets for Limited-Signature Use Cases: six hash-based parameter sets with signatures of 3,856, 7,752 and 14,944 bytes, half or less of FIPS 205's smallest, bought with a hard limit of 2^24 signatures per key; for sign-once, verify-many uses; still a draft"
author: "Quynh Dang, Dustin Moody (NIST)"
url: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-230.ipd.pdf
source_type: standard
date_published: 2026-04-13
date_captured: 2026-11-25
epistemic_status: "**Primary, NIST's own PDF (doi 10.6028/NIST.SP.800-230.ipd), fetched 25 November 2026 (sha256 prefix 62d092f787a1f792), 12 pages, read in full** (note to reviewers, sections 1 to 3, references, acronyms). **Status from the CSRC page, fetched the same day:** published 04/13/2026, comments closed 12 June 2026, a planning note of 1 July 2026 that the comments are available; no final listed. **It is a draft: its parameter sets are not approved until a final is published**, although its own text says it approves them. The extraction renders 2^24 as '224' and doubles spaces; quotations are checked with whitespace folded. Quotations machine-checked."
relevance: "Proposal G: whether a hash-based seal can be small enough for an anchor. For a seal applied once per batch or checkpoint, 2^24 signatures is a large budget."
parents: [nist-fips-205-slh-dsa-2024]
children: []
cite_authors: "Dang, Q., & Moody, D."
cite_year: 2026
cite_title: "Additional SLH-DSA parameter sets for limited-signature use cases (Initial Public Draft)"
cite_container: "NIST Special Publication (SP) 800-230 ipd"
cite_publisher: "National Institute of Standards and Technology"
cite_url: "https://doi.org/10.6028/NIST.SP.800-230.ipd"
cite_identifier: "NIST SP 800-230 ipd"
cite_doi: "10.6028/NIST.SP.800-230.ipd"
cite_type: standard
cite_status: agent-verified
cite_provenance: external
---

# SP 800-230 (draft): smaller hash-based signatures for keys that sign little

## Summary

**A draft extension of FIPS 205 that trades signature count for size.** Six new SLH-DSA parameter sets (SHA2 or SHAKE at security categories 1, 3 and 5) limit each key to 2^24 (about 16.8 million) signatures, against FIPS 205's 2^64.
- **Signatures: 3,856, 7,752 and 14,944 bytes** (categories 1, 3, 5), against FIPS 205's smallest of 7,856, 16,224 and 29,792.
- **Faster verification, slower signing**: made for "sign-once, verify-many".
- **The limit is absolute.** If an application cannot guarantee it, these sets must not be used.
- **Still a draft** as of 25 November 2026 (comments closed June 2026).

## Key claims (with quotes)

**1. Why.** FIPS 205's *"smallest signature sizes for security levels 1, 3, and 5 in the standard are 7, 856, 16, 224, and 29, 792 bytes, respectively."* For firmware, software and certificates *"those signature sizes and/or their associated verification times are highly undesirable."*

**2. What it trades.** The improvements *"are made possible by establishing a lower limit of 224 signatures per signing key."* (2^24; the exponent extracted flat.) And: *"these parameters are best suited for ”sign-once, verify-many” and other scenarios in which the computational cost of signing is less critical than the efficiency of the verification on end-user devices."*

**3. The sizes.** Table 1: SLH-DSA-SHA2/SHAKE-128-24, 32-byte public key, 3,856-byte signature, category 1; -192-24, 48 and 7,752, category 3; -256-24, 64 and 14,944, category 5.

**4. The limit is a hard requirement.** *"To maintain the intended security strength, it is a strict requirement that no more than 224 signatures are generated using a single signing key."* The evaluation must count *"the number of physical or virtual devices that share the same signing key, the maximum potential speed of each signing operation, the projected frequency of signature generation across all devices, and the total anticipated operational lifespan of the key."* And: *"If an application’s requirements or operational controls cannot guarantee that the 224 signature limit will be respected, the parameter sets specified in this document must not be used."*

**5. Stateless still.** Unlike SP 800-208's schemes, these sets keep SLH-DSA's statelessness; caching parts of the hypertree *"is permissible and does not affect the security properties of the algorithm."*

## Relevance to indelible

- ⭐ **The size cost of a hash-based seal halves.** A category 1 anchor signature falls from 7,856 to 3,856 bytes, with security still resting on hashes alone ([[nist-fips-205-slh-dsa-2024]]). **R1's arithmetic:** a key that seals one batch root per minute uses about 525,600 signatures a year, so 2^24 (16,777,216) lasts about 32 years; one per second lasts about half a year. The rate decides whether these sets fit.
- **The budget must be counted across every device sharing the key** (claim 4). A fleet of sensors sharing one key multiplies the rate; a key per device divides it.
- ⚠ **Draft only.** Nothing here may be described as approved until NIST publishes a final.
- **FIPS 205's message-binding caveat is not addressed here** (FIPS 205, claim 7); whether it applies to these sets is not stated.

## Open questions

- The final SP 800-230, and whether the sets or limit change after comments.
- Whether the message-binding gap is larger or smaller for these sets.
