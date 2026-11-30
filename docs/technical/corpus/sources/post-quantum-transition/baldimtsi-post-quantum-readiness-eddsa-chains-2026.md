---
node: baldimtsi-post-quantum-readiness-eddsa-chains-2026
cluster: post-quantum-transition
themes: [post-quantum, decentralized-substrate, key-custody, verifiable-computation]
status: analyzed
title: "Baldimtsi, Chalkias, Roy and Sedaghat, Post-Quantum Readiness in EdDSA Chains (Mysten Labs and others; full version of the FC 2026 paper): EdDSA's seed-derived keys let an account prove, in a post-quantum zero-knowledge proof, that it owns its old key and bind a new quantum-safe key to the same address, even after the old public key is exposed; it makes future signatures safe and says nothing about signatures already on the chain"
author: "Foteini Baldimtsi, Kostas Kryptos Chalkias, Arnab Roy, Mahdi Sedaghat"
url: https://eprint.iacr.org/2025/1368
source_type: paper
date_published: 2026
date_captured: 2026-11-25
epistemic_status: "**Primary, the authors' full version (26 pages), supplied by the Steward on 25 November 2026 as a PDF (sha256 prefix 68f6eeb78c2ba222)**, after eprint.iacr.org refused R1 (HTTP 403). Its first page says it is the full version of the paper in the proceedings of FC 2026. **Which ePrint revision the copy is was not determined.** **Read in full:** abstract; sections 1 (problem, migration strategies, contributions), 2 (EdDSA's key derivation), 3 (PQ signing, one-time certification, migration requirements), 5 (benchmarks), 6 (conclusion); Appendix B (structured key derivation, including its ECDSA/BIP-32 relation) and Appendix C (related work). **Read only at its opening:** section 4 (the dual-mode signature definitions); **the security games, proofs and Appendix A were not read**, so the security argument is recorded as the authors' claim. **Benchmarks are the authors' own**, on one laptop, not reproduced. **The authors work at Mysten Labs, which builds Sui**, the chain the paper names first. Text extracted with pypdf; quotations machine-checked."
relevance: "Proposal G: the research behind Sui's address-preserving migration, and the test of whether it answers the half Sui's post left open, the validator signatures behind the chain's history. It does not."
parents: [sui-quantum-ready-post-quantum-accounts-2026, post-quantum-transition-anchor-durability]
children: []
cite_authors: "Baldimtsi, F., Chalkias, K. K., Roy, A., & Sedaghat, M."
cite_year: 2026
cite_title: "Post-quantum readiness in EdDSA chains"
cite_container: "Financial Cryptography and Data Security (FC 2026); full version, IACR Cryptology ePrint Archive, Paper 2025/1368"
cite_url: "https://eprint.iacr.org/2025/1368"
cite_identifier: "IACR ePrint 2025/1368"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Post-quantum readiness in EdDSA chains

## Summary

**The paper argues that blockchains using EdDSA (Sui, Solana, Near) can move to post-quantum signatures without changing any address.**
- **Why EdDSA and not ECDSA:** an EdDSA private key is derived by hashing a 256-bit seed (RFC 8032). A quantum computer can recover the key from the public key, but not the seed behind it, because that would mean inverting SHA-512.
- **The mechanism:** the owner proves in a post-quantum zero-knowledge proof that they know the seed behind the address, and binds a new post-quantum public key (Dilithium or Falcon are named) to it. **This works even for accounts whose public key is already exposed.**
- **Done once:** the proof (about 5.4 MB) certifies the new key one time; later transactions use the post-quantum signature alone.
- **The authors' benchmarks:** 6.2 seconds to prove, 2.3 seconds to verify, on a MacBook Pro M4, with the Ligetron zkVM; code open-sourced.
- **What still has to change:** validators, contracts that verify signatures, and wallets. Validators accept both kinds during a transition and may then refuse the old one.
- **What it does not cover:** signatures already made. It makes *future* signatures quantum-safe. **It says nothing about the validators' own signatures on the chain's history.**

## Key claims (with quotes)

**1. The goal.** *"Our goal is thus a backward-compatible cryptographic mechanism that enables making future signatures quantum-safe through a validator update, without asset transfers or address rotation."* The four requirements: *"(i) preserve existing addresses, (ii) work even when the public key has already been revealed, (iii) protect sleeping addresses"*, and (iv) cover users regardless of how accounts were created.

**2. Why the seed survives.** *"Given this structure, recovering seed from sk requires inverting a cryptographic hash function, a task that remains infeasible even in the presence of quantum adversaries under standard pre-image resistance assumptions"*. And: *"Thus, even if legacy signatures are quantum-vulnerable, chains that keep the seed secret can still securely migrate to a post-quantum model."*

**3. The hash assumption is stated.** *"Assuming SHA512 remains secure against quantum adversaries, this deterministic key derivation enables capabilities that ECDSA lacks."* The footnote: *"The currently known best quantum algorithm for inverting hashes remains Grover’s algorithm, which only oﬀers a quadratic speed up, instead of an exponential one."*

**4. One-time certification.** *"In the most common deployment scenario, one sets the message msg to be a PQ secure signature public key pqpk, such as that of Dilithium, or Falcon."* And: *"once it is attested on-chain, it can be reused across all future transactions."*

**5. What has to be updated.** *"Validators/miners: Must be updated to accept and verify Mode 2 signatures"*; contracts that verify signatures *"may require redeployment"*; and *"Once the transition is complete, validators can reject Mode 1 signatures, forcing all users to use Mode 2."*

**6. Who cannot be saved.** *"Note that accounts from random scalars, proprietary HSMs, or lost mnemonics cannot be saved."*

**7. The benchmarks.** *"processing 331,238 linear constraints and 4,592,987 quadratic constraints in a total of 6 .2 seconds, producing proofs of size 5 .4 MB with 34 MB of memory usage"* (the spaces inside the numbers are the PDF's). Measured on *"a MacBook Pro M4 with 12 cores and 24 GB of memory"*, averaged over 100 runs. The authors call it *"mainly a proof of concept"*.

**8. A hedge against lattices failing.** *"If in the future, algorithmic advancements break lattice assumptions, the same method of proof of knowledge of underlying seed would enable rotation into accepted PQ signatures."*

**9. The recommendation to standards.** *"future cryptographic signature schemes, even those already considered quantum-secure, such as Falcon or Dilithium, should explicitly deﬁne canonical, deterministic key derivation mechanisms from compact seeds."* Appendix B: Dilithium and Falcon *"lack a standardized, deterministic mapping from a compact seed to a keypair"*.

**10. Dates it attributes to NIST.** *"NIST’s post-quantum cryptography (PQC) migration guidance recommends that systems managing long-lived secrets begin transitioning by 2030, and mandates full migration for embedded and national security systems by 2035 [30]."* **This is the authors' summary of NIST, not NIST's words; it is to be checked against IR 8547 final in batch 2.**

## Relevance to indelible

- 🚨 **The open half stays open.** Sui's post covered account signatures and was silent on the validator signatures behind the chain's history ([[sui-quantum-ready-post-quantum-accounts-2026]]). **This paper is the research under the account half, and it is silent on the same point.** Its scope is *"making future signatures quantum-safe"* (claim 1). **A record anchored on Sui today rests on validator signatures over checkpoints that this migration does not touch.** Whether those can be re-attested, or must be anchored a second way, is still unanswered by any source read.
- ⭐ **The idea that does carry over is hash isolation.** What protects an exposed account is that its key sits one hash away from a secret seed (claims 2 and 3). **That is the same argument as the IR 8547 draft's: hashes age, public-key signatures do not** ([[post-quantum-transition-anchor-durability]]). R1's reading.
- **A tension with FIPS 204, recorded and not resolved.** The paper says Dilithium lacks a standardized seed-to-keypair mapping (claim 9). **FIPS 204 as published specifies key generation from a 32-byte seed**, and allows the seed to be stored: *"The seed 𝜉 generated in step 1 of ML-DSA.KeyGen can be stored for the purpose of later expansion"* ([[nist-fips-204-ml-dsa-2024]]). FIPS 204 also says the internal interfaces *"should not be made available to applications"* other than for testing. The paper may mean the submission rather than the standard, or a mapping exposed to applications; it does not say. Whether FN-DSA has one is batch 3.
- **Size and time are the authors' own**, on one machine (claim 7). They are evidence of feasibility, not of production cost.
- **Interest disclosed:** the authors are at Mysten Labs, which builds Sui.

## Open questions

- **The validator half:** how Sui's validators sign checkpoints, and what the chain plans for them under a quantum adversary. Not in this paper or in Sui's post.
- The security games and proofs (section 4, Appendix A) were not read.
- Which ePrint revision the supplied copy is.
- The open-source code (`SoundnessLabs/PQChain`) was not read.
