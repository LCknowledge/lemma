---
node: seal-sui-access-policy-encryption-2026
cluster: consent-and-contribution
themes: [consent, key-custody, decentralized-substrate, privacy]
status: analyzed
title: "Seal Design (Sui documentation) and the Seal repository README: identity-based encryption whose decryption keys are released only when an onchain Move policy approves"
author: Mysten Labs
url: https://docs.sui.io/sui-stack/seal/design
source_type: org-site
date_published: unknown
date_captured: 2026-11-21
epistemic_status: "**Primary: the developer's own documentation.** (1) 'Seal Design' on docs.sui.io, fetched 21 November 2026 (sha256 prefix f7dea263cb90716a), read in full (about 1,400 words). The page cites a Seal whitepaper whose latest version is v2; **the whitepaper was not read** (the copy found by search returned 404). (2) The MystenLabs/seal repository README at `main`, fetched the same day (sha256 prefix 618a5e48d1061141), read in full. **Mechanisms are as the developer describes them; no code was audited and no security proof read.** The page carries no date. Production status (testnet, mainnet, beta) is not stated on the pages read and is not asserted here. Quotations machine-checked against both fetched texts."
relevance: "PC-64 area A (CoBuild names 'access policies that control decryption, such as Seal on Sui' as a way to make consent machine-checkable) and area K (a consent check enforced at key release, not by the application)."
parents: [mysten-seal]
children: []
cite_authors: "Mysten Labs"
cite_year: 2026
cite_title: "Seal design"
cite_container: "Sui Documentation"
cite_url: "https://docs.sui.io/sui-stack/seal/design"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Seal: decryption keys gated by an onchain policy

## Summary

**Seal encrypts data so that the key to decrypt it is released only when a policy written as Move code on Sui approves the request.** Key servers off chain check the policy and hand out keys; data can be split across several servers so no single one can decrypt alone. **CoBuild named Seal as one way to make consent machine-checkable.** What it offers is real: the consent check runs at the moment of key release, outside the application. **What it does not offer is recall**: once a key is released and data decrypted, withdrawal cannot reach that copy. And the policy is only as fixed as the package's upgrade rights.

## Key claims (with quotes)

**1. What it is.** Seal *"is a decentralized secrets management (DSM) product."* (the README's first sentence; "Seal" is a link there). It *"enables identity-based encryption and decryption of sensitive data, with access controlled by onchain policies on Sui. Lightweight key servers enforce these policies and provide threshold-based decryption keys"*.

**2. Policies are code, and key servers enforce them.** A package *"defines, through Move code, who is authorized to access the keys associated with its identity subdomain."* *"Key servers are off-chain services that validate onchain access policies and return derived secret keys to authorized users."* *"The key server evaluates seal_approve to determine whether the derived key can be returned."* *"Developers can define custom authorization logic within seal_approve* functions"*.

**3. Threshold trust across several servers.** Users *"can choose any combination of one or more key servers"*, which *"supports t-out-of-n threshold encryption, which ensures: Privacy as long as fewer than t key servers are compromised. Liveness as long as at least t key servers are available."* A decentralized key server can be *"an MPC committee in a t-out-of-n configuration."*

**4. The policy can change if the package can.** *"Keep in mind that if a package is upgradeable, the access control policy can be changed at any time by the package owner. These changes are transparent and publicly visible onchain."* Security assumes a *"Correct access control policy"*.

**5. The server set is fixed at encryption.** *"The set of key servers is not dynamic once the data is encrypted, and encrypted data cannot be changed to use a different set of servers."*

**6. Keys go to the caller, under a time-limited session.** *"Decryption keys returned from the key server are returned directly to the caller, which is typically the dApp's web page."* The user approves once per package, authorizing *"a session key"* that lets the application *"retrieve associated decryption keys for a limited time without requiring repeated user confirmations."*

**7. Not yet post-quantum.** Current primitives: *"Boneh-Franklin IBE with the BLS12-381 curve"*; *"Post-quantum primitives are planned to be added in the future."*

**8. Seal cannot see the data.** *"Seal does not have visibility into the data it helps secure."*

## Relevance to indelible

- **What Seal gives CoBuild:** a consent condition can be written as code that every decryption must pass, enforced by servers the Hub does not run, with no single server able to decrypt. **That is consent enforced by function rather than by trust in the organization**, the walk's own thesis.
- **What it does not give, stated before anyone relies on it:**
  - **Withdrawal works forward only.** A later decryption can be refused; **a copy already decrypted is out of reach.** That matches the GDPR's rule that past use stays lawful, but it means the Hub cannot promise more than that.
  - **Upgrade rights decide who can change consent rules** (claim 4). A consent policy the organization can upgrade at will is not a contributor's control. **The Hub would need the policy package immutable, or upgradeable only by a body the contributors govern.**
  - **Session keys (claim 6) widen the window**: within a session the application fetches keys without asking again. A withdrawal during a session needs its own check.
  - **Durability:** the encryption is not post-quantum (claim 7) and the server set is fixed at encryption (claim 5). **Data meant to stay protected for decades needs a plan for re-encryption**, which ties to Proposal G (post-quantum durability) in the walk.
- **Area K, the assistant:** an assistant that can only decrypt what a Seal policy releases cannot exceed a person's consent settings by mistake. **That is a stronger guarantee than an assistant told to respect them.**
- **The corpus already holds [[mysten-seal]]** (`verification-stack`, July 2026), which reads Seal as indelible's own access layer and warns that "trustless access" is premature. **This node reads the current design page for CoBuild's consent question**; the two should be read together.
- **Where it sits in the chain:** Seal enforces access at link 1 (consent) for stored data. It does not record the consent itself; a 27560-style record ([[pandit-iso-27560-consent-records-dpv-2024]]) would still be needed beside it.

## Open questions

- Production status, key-server operators and terms of service (the README points to seal-docs.wal.app).
- The Seal whitepaper v2 and its security proofs, unread.
- Can a Seal policy read a consent state held as a record on Sui, so that withdrawal recorded once stops every future key release?

## Child links to follow

- Seal whitepaper, v2 (MPC committees).
- seal-docs.wal.app: security best practices and terms of service.
- Walrus, the storage Seal is designed beside.

```refs
- key: mystenlabs-seal-readme
  authors: Mysten Labs
  title: Seal [Computer software]
  year: 2026
  publisher: GitHub
  url: https://github.com/MystenLabs/seal
  type: webpage
  status: agent-verified
```
