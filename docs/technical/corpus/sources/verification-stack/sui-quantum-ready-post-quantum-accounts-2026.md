---
node: sui-quantum-ready-post-quantum-accounts-2026
cluster: verification-stack
themes: [post-quantum, decentralized-substrate, key-custody]
status: analyzed
title: "Sui Foundation, Making Sui Quantum Ready (6 August 2026): ML-DSA-65 for native accounts and SLH-DSA in Move vaults, migration keeping existing addresses; the post addresses account signatures, not the validator signatures behind the chain's history"
author: "Sui Foundation"
url: https://www.sui.io/blog/making-sui-quantum-ready
source_type: org-site
date_published: 2026-08-06
date_captured: 2026-11-24
epistemic_status: "**Primary for Sui's stated plans: the Sui Foundation's own post, fetched 24 November 2026 (sha256 prefix 715b16c371534c6e), read in full as rendered text, including its FAQ.** **Claims it makes about others** (Google Quantum AI's March 2026 estimate, Executive Order 14412's deadlines, the HAWK incident, Android 17 and AWS KMS) **are recorded as Sui's statements, not verified at their sources.** **Mysten Labs' paper behind the migration, *Post-Quantum Readiness in EdDSA Chains* (IACR ePrint 2025/1368), returned HTTP 403 and was not read**; it is listed for the Steward. The post's timelines are targets, which it says remain open. Quotations machine-checked against the extracted text."
relevance: "Proposal G (post-quantum durability of the anchor), within strand (e): the substrate's own plan for the quantum transition, answering part of the open question left by post-quantum-transition-anchor-durability, and leaving the rest open."
parents: [post-quantum-transition-anchor-durability]
children: [baldimtsi-post-quantum-readiness-eddsa-chains-2026]
cite_authors: "Sui Foundation"
cite_year: 2026
cite_title: "Making Sui quantum ready"
cite_container: "Sui blog"
cite_url: "https://www.sui.io/blog/making-sui-quantum-ready"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Making Sui quantum ready

## Summary

**Sui, the ledger the ventures anchor on, plans two NIST post-quantum signature schemes.**
- **ML-DSA-65** (FIPS 204) as a native signature scheme for everyday accounts: Testnet by the end of 2026, Mainnet targeted for the first quarter of 2027.
- **SLH-DSA-SHA2-128s** (FIPS 205, hash-based) inside Move smart contracts for high-value vaults, targeted for Mainnet in 2026.
- **Existing accounts migrate without changing address**, because Sui keys derive from a seed, and address aliases let an account change its authorization key.

**The post concerns how users sign transactions. It does not address how validators sign the chain's history**, which is the half of an anchor the corpus found carries public-key risk ([[post-quantum-transition-anchor-durability]]).

## Key claims (with quotes)

**1. The plan.** *"Sui is adding two NIST-approved post-quantum signature schemes: ML-DSA-65 as a native protocol signature scheme for everyday accounts, and hash-based SLH-DSA-SHA2-128s inside Move smart contracts for high-value vaults."*

**2. Migration without moving.** *"Because Sui keys derive deterministically from a seed, users will be able to move to a quantum-safe key using the recovery phrase they already hold. Address aliases, already live on Sui, let an existing account update its authorization key without transferring assets out."*

**3. Timelines, stated as open.** *"Quantum-safe vaults are targeted for Mainnet this year and native ML-DSA-65 accounts for Testnet by end of year, with native account authentication on Mainnet targeted for Q1 2027. Timelines remain open while independent audits and Testnet feedback continue."*

**4. Why a chain is exposed early.** *"Onchain, the key is already published, exposed permanently the moment an account transacts."* *"Harvest-now-forge-later collection doesn't require quantum hardware; it requires a visible key and patience."*

**5. The deadlines, as Sui reports them.** *"NIST had planned to deprecate classical algorithms by 2030 and disallow them by 2035. Executive Order 14412 , signed June 2026, pulls that forward for federal agencies’ sensitive systems: post-quantum key establishment by the end of 2030, digital signatures by the end of 2031."* (Quoted with the extraction's spacing; Sui's statement, not verified at NIST or in the order.)

**6. No change to existing state.** Adding a scheme *"is a routine protocol-feature update, not a change to consensus or existing state"*.

## Relevance to indelible

- ⭐ **This answers half of Proposal G's open question.** The held node asked what happens to Sui's signatures in a post-quantum migration ([[post-quantum-transition-anchor-durability]]). **For accounts, Sui's plan is NIST schemes with address-preserving migration** (claims 1 and 2). **For the chain's history, meaning the validator signatures that make an anchored digest's timestamp and permanence believable, the post says nothing.** R1's reading: the durability of a 2026 anchor turns on that second half, which is still unread.
- **The anchor's own primitive is hash-based; the vault option is too.** SLH-DSA is a hash-based signature (claim 1). That fits the held node's finding that hash functions are the durable primitive. R1's reading; FIPS 205 itself was not read.
- **The exposure accrues now** (claim 4): a public key published on chain can be harvested today and forged later. **For a records system, a forged signature by an old key could rewrite what an account appears to have attested**, unless history is otherwise fixed. That is the question for validators and checkpoints.
- **The deadlines are moving earlier** (claim 5, as Sui reports them). A record meant to last decades will outlive several signature schemes, the same failure mode as C2PA's certificate expiry, on a longer clock.
- **Claim law is unchanged:** nothing here supports calling any venture's records quantum resistant. The careful statement in the held node stands.

## Open questions

- **Mysten Labs, *Post-Quantum Readiness in EdDSA Chains*** (IACR ePrint 2025/1368): HTTP 403 at eprint.iacr.org; also published in Financial Cryptography 2026 pre-proceedings (fc26.ifca.ai), not tried. **Read 25 November 2026 from a copy the Steward supplied: [[baldimtsi-post-quantum-readiness-eddsa-chains-2026]].** It is the research under the account migration and, like this post, says nothing about the validator signatures behind the chain's history.
- Sui's validator and checkpoint signatures (BLS) and their post-quantum plan; not found in this post.
- NIST IR 8547's final timeline and FIPS 204 and 205, read at source.
