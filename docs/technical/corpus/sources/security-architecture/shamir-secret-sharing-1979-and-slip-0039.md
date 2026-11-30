---
node: shamir-secret-sharing-1979-and-slip-0039
cluster: security-architecture
themes: [key-custody, post-quantum]
status: analyzed
title: "Shamir's secret sharing: the 1979 paper (How to Share a Secret) and SLIP-0039, the standard for splitting a wallet's master secret into shares"
author: "Shamir, A.; Rusnak, P. et al. (SatoshiLabs)"
url: https://web.mit.edu/6.857/OldStuff/Fall03/ref/Shamir-HowToShareASecret.pdf
source_type: paper
date_published: "1979-11 (Communications of the ACM 22(11), 612 to 613); SLIP-0039 created 2017-12-18, status Final"
date_captured: 2026-11-28
epistemic_status: "**Primary: Shamir (1979), from a copy hosted for MIT course 6.857 (sha256 prefix d26af0bacb935dbd), read in full (two pages; the scanned text has OCR errors, so quotations are taken only from clean passages); and SLIP-0039 from SatoshiLabs' repository (ac3a06c19b64593b), read at its header, abstract, motivation, the Shamir and two-level sections, and its design rationale items 1 to 10.** Not read: SLIP-0039's encoding, checksum, encryption and test-vector sections in detail. Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 2: how Shamir secret sharing works, its known failures, and whether it has a post-quantum version."
parents: []
children: []
cite_authors: "Shamir, A."
cite_year: 1979
cite_title: "How to share a secret"
cite_container: "Communications of the ACM"
cite_volume: "22(11)"
cite_pages: "612-613"
cite_url: "https://web.mit.edu/6.857/OldStuff/Fall03/ref/Shamir-HowToShareASecret.pdf"
cite_type: journal
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Shamir secret sharing: any k of n pieces rebuild a secret, fewer reveal nothing, and the secret is whole again at the moment of use

## Summary

**Shamir (1979) divides a secret into n pieces so that any k rebuild it and k - 1 reveal nothing at all**: the guarantee is information-theoretic, resting on polynomial interpolation over a finite field rather than on any hard problem. **On R1's reading, it therefore needs no post-quantum version**, since no computational assumption is there to break. **Its limits are operational**: the secret is reassembled in one place to be used (unlike a threshold signature, which never rebuilds the key), and a plain scheme does not detect tampered or wrong shares. **SLIP-0039 is the wallet standard**: two levels of groups and members, a digest to detect a wrong reconstruction, encryption of the master secret because Shamir's scheme has no proof of security when parts of shares leak, and a warning that auto-correcting a mnemonic can lose funds.

## Key claims (with quotes)

**1. The guarantee.** The scheme divides data D *"into n pieces in such a way that D is easily reconstructable from any k pieces, but even complete knowledge of k - 1 pieces reveals absolutely no information about D."*

**2. Why it helps key management.** *"in order to protect the encryption key we need a different method (further encryptions change the problem rather than solve it)."* With n = 2k - 1 the key survives the loss of half the pieces while opponents holding k - 1 still cannot rebuild it.

**3. Majority power, minority veto.** *"By properly choosing the k and n parameters we can give any sufficiently large majority the authority to take some action while giving any sufficiently large minority the power to block it."*

**4. Use means reconstruction.** In Shamir's example, the company's device accepts three pieces *"in order to generate (and later destroy) a temporary copy of the actual signature key D."*

**5. Why wallets standardized it.** *"there is a substantial risk of the backup holder absconding with the asset."* *"the lack of SSS standardization to date presents a risk of being unable to perform secret recovery in the future should the tooling change."*

**6. Detecting a wrong reconstruction.** Encoding a digest *"makes it possible to verify that the shared secret has been correctly recovered."*

**7. Partial leaks.** *"we are not aware of any proof that Shamir's secret sharing scheme is secure in scenarios where partial information about the shares is leaked."*

**8. Do not auto-correct.** *"Use of such a mnemonic may cause funds to be lost irrecoverably"*.

**9. An implementation trap.** If an implementation does not check that a share's index is non-zero, *"An attacker that has write access to one of the shares can then change the stored point"*.

## Relevance to indelible

- **Shamir is the backup, not the signer**: it fits recovering an organizational key or a vault secret (claims 2 and 3), with the key whole again at use (claim 4); a threshold signature or multisig keeps it split while signing ([[rfc-9591-frost-threshold-schnorr-2024]], [[sui-key-schemes-multisig-zklogin-passkeys-2026]]).
- **It is quantum-safe by construction (R1's reading of claim 1)**, but the key it protects may not be: splitting an Ed25519 key does not make Ed25519 post-quantum.
- **The known failures are custody and tooling failures** (claims 5, 7, 8, 9): shareholders colluding, lost tooling, partial leaks, implementation checks.
