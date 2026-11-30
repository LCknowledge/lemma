---
node: nist-sp-800-227-kem-recommendations-2025
cluster: post-quantum-transition
themes: [post-quantum, standards-bodies, privacy]
status: analyzed
title: "NIST SP 800-227 (final, 18 September 2025), Recommendations for Key-Encapsulation Mechanisms: how to use a KEM securely, including the four conditions for secure use and how to combine a post-quantum KEM with a classical one so the result holds if either does; it does not cover when to migrate"
author: "Gorjan Alagic, Elaine Barker, Lily Chen, Dustin Moody, Angela Robinson, Hamilton Silberg, Noah Waller (NIST)"
url: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-227.pdf
source_type: standard
date_published: 2025-09-18
date_captured: 2026-11-25
epistemic_status: "**Primary, NIST's own PDF (doi 10.6028/NIST.SP.800-227), fetched 25 November 2026 (sha256 prefix 41e427a461c1ae0c), 64 pages.** **Read:** section 1 (background, scope), 4.2 (conditions for using KEMs securely), the opening of 4.6 (multi-algorithm key establishment), 4.6.3 (security considerations for composite schemes) and the opening of 5.2.1 (KEM-DEM encryption). **Not read:** sections 2 and 3, 4.1, 4.3 to 4.5, 4.6.1 and 4.6.2 (the approved combiners in detail), the rest of section 5. Final 09/18/25 per the CSRC page. Quotations machine-checked."
relevance: "Proposal G, the confidentiality half: how an encrypted, consent-bound record would use a post-quantum KEM, and the hybrid guidance IR 8547 points to."
parents: [nist-fips-203-ml-kem-2024]
children: []
cite_authors: "Alagic, G., Barker, E., Chen, L., Moody, D., Robinson, A., Silberg, H., & Waller, N."
cite_year: 2025
cite_title: "Recommendations for key-encapsulation mechanisms"
cite_container: "NIST Special Publication (SP) 800-227"
cite_publisher: "National Institute of Standards and Technology"
cite_url: "https://doi.org/10.6028/NIST.SP.800-227"
cite_identifier: "NIST SP 800-227"
cite_doi: "10.6028/NIST.SP.800-227"
cite_type: standard
cite_status: agent-verified
cite_provenance: external
---

# SP 800-227: using key-encapsulation mechanisms

## Summary

**NIST's guidance for using a KEM such as ML-KEM, final since September 2025.**
- **Four conditions for secure use:** the KEM itself, the device, the channel's integrity, and how the shared key is used.
- **Hybrid (composite) KEMs** combine a post-quantum and a classical KEM so the result holds if either holds, **but only with the right key combiner.**
- **It does not say when to migrate**; IR 8547 does.

## Key claims (with quotes)

**1. Scope.** *"This recommendation does not discuss how or when to migrate from quantum-vulnerable key-establishment procedures to post-quantum KEMs (see [4]), nor does it provide a specification for any particular KEM."*

**2. Conformance is not security.** *"Adherence to these requirements does not guarantee that the relevant KEM application will be secure."* The requirements fall into *"KEM algorithm security, device security, channel security, and key usage security."*

**3. Keys need an owner.** *"If an encapsulating party obtains the static encapsulation key of another party, it must have assurance of the other party’s ownership of the key before or during the execution of key-establishment."*

**4. Integrity is a separate requirement.** *"The key-establishment process that takes place over the channel used by Alice and Bob must satisfy an application-appropriate notion of integrity."*

**5. Hybrid: the aim and the trap.** *"A well-designed multi-algorithm scheme will be secure if at least one of the component schemes is secure."* But the naive combiner, which hashes only the two shared secrets, *"does not preserve IND-CCA security"*, whatever key-derivation function is used (the extraction splits "regardless", so the quotation stops before it). So *"NIST encourages the use of key combiners that generically preserve IND-CCA security"*. It names *"X-Wing KEM is a hybrid PQ/T KEM built from two components: ML-KEM (a lattice-based post-quantum KEM) and X25519 (a traditional Diffie-Hellman-style key exchange)"*.

**6. Complexity is a risk.** *"adding composite schemes introduces additional choices in protocols, which could also introduce vulnerabilities (e.g., in the form of “downgrade attacks”)."*

## Relevance to indelible

- **For encrypted records, not seals.** Where a record is encrypted under an access policy (consent-bound data, PC-64; Seal, [[seal-sui-access-policy-encryption-2026]]), this is the guidance on doing it with ML-KEM, alone or in a hybrid. A KEM gives secrecy, and integrity must come from elsewhere (claim 4).
- **Hybrid is the hedge for secrecy the way SLH-DSA is for signatures**, and it carries its own risk (claims 5 and 6).

## Open questions

- Section 4.6.2's approved combiners, in detail.
- Whether Seal's key agreement is, or will be, a composite with ML-KEM.
