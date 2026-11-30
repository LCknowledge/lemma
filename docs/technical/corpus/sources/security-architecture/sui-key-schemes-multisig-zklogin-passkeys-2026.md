---
node: sui-key-schemes-multisig-zklogin-passkeys-2026
cluster: security-architecture
themes: [key-custody, decentralized-substrate, post-quantum]
status: analyzed
title: "What Sui supports natively for keys (November 2026): weighted k-of-n multisig, zkLogin from OpenID sign-in, passkeys, and its key-management guidance"
author: "Mysten Labs (Sui documentation)"
url: https://docs.sui.io/concepts/cryptography/zklogin
source_type: docs
date_published: "current at capture"
date_captured: 2026-11-28
epistemic_status: "**Primary: Sui's documentation pages *Multisig Authentication* (sha256 prefix 1d8680e753c725ac; read in full except its command-line tutorial), *zkLogin* (79fb57e7cb523fd8; read in full from its components through its FAQ), *Passkey* (fcd29baf3c907396; read in full) and *Security best practices* (c5070fb26092f588; read at its key-management section).** The pages no longer sit in Sui's main repository (tree 51507a719b, checked), so no commit is pinned. **Sui's planned post-quantum accounts are held in [[sui-quantum-ready-post-quantum-accounts-2026]] and were not re-read.** Self-description by the platform's developer; nothing run. Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 2: which recovery and custody schemes Sui supports natively, including multisig, zkLogin and its planned post-quantum accounts."
parents: [sui-quantum-ready-post-quantum-accounts-2026]
children: []
cite_authors: "Mysten Labs"
cite_year: 2026
cite_title: "zkLogin"
cite_container: "Sui Documentation"
cite_url: "https://docs.sui.io/concepts/cryptography/zklogin"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Sui's native key schemes: visible weighted multisig, sign-in through an OpenID provider, and passkeys, all on quantum-vulnerable signatures today

## Summary

**Sui natively supports k-of-n multisig with per-key weights, up to 10 parties**, mixing Ed25519, secp256k1 and secp256r1 keys, and its passkey and zkLogin pages say both can also sit inside a multisig. **Multisig is visible by design**: observers see who signed. **zkLogin derives an address from an OpenID sign-in (Google and others) plus a salt**: a two-factor design in which losing the OpenID account, or the salt, loses the address, and **Sui's documented recovery is a multisig with a backup signer**. **Passkeys keep the private key in the authenticator**, with recovery depending on the vendor's cloud account. **Sui's guidance for organizations: privileged keys under multisig or hardware custody, keys separated by role, and recovery and rotation written down before launch.** On R1's reading, **every scheme here rests on signatures or proofs a quantum computer could break** (Ed25519, ECDSA, the RSA signature on the sign-in token, and a pairing-based Groth16 proof); the documents read do not discuss it, and Sui's post-quantum plan is held separately.

## Key claims (with quotes)

**1. Multisig.** *"Sui supports k out of n multisig transactions, where k is the threshold and n is the total weight of all participating parties. The maximum number of parties is 10."* Valid keys listed: *"Pure Ed25519"*, *"ECDSA Secp256k1"*, *"ECDSA Secp256r1"*.

**2. Multisig against threshold signatures.** Multisig accounts *"are accountable and transparent by design because both participating parties and observers can see who signed each transaction. On the other hand, threshold signatures provide the benefits of hiding the threshold policy"*.

**3. Hold privileged capabilities under multisig.** *"Choose the k-of-n threshold deliberately so no single party can act alone, and distribute the signing keys across different people and devices to avoid a single point of compromise. Document your recovery and key-rotation procedures before you need them."*

**4. zkLogin's address.** *"The zkLogin address is derived from sub (user identifier), iss (provider), aud (application), and user_salt, not from a public key."* The token: *"zkLogin only supports RS256 (RSA + SHA-256)."* The proof: *"zkLogin uses Groth16 zkSNARKs for proof generation."*

**5. zkLogin's trust.** The ceremony's *"security model requires that at least one participant in the ceremony acted honestly, generated strong entropy, and discarded it."* *"The proving service and salt service can link user identity (they see both the JWT and salt), but both services are stateless by design."*

**6. zkLogin's losses.** *"Losing the salt means permanent loss of access to that zkLogin address."* If the OpenID account is lost, *"Yes. You must produce a current JWT to use zkLogin. If recovery from a lost OAuth account is a concern, use a Sui multisig wallet with a backup signer, even another zkLogin signer from a different provider (for example, a 1-of-2 multisig with Google and Facebook)."* *"Can I convert a traditional wallet to a zkLogin wallet?​ No."* (the source's own heading marker kept)

**7. Passkeys.** *"Sign transactions securely while the private key stays securely stored within the authenticator."* *"You can also use passkey in a multisig setup"*. *"Passkey recovery and availability depend on the vendor."* *"Do not rely on a single passkey as the sole custody mechanism for high-value or administrative accounts; place privileged keys under multisig or hardware custody and maintain independent recovery paths."*

**8. Separate keys by role.** *"Use separate keys for the deployer, the admin, and routine operations, so a compromise of one role does not grant the others."* *"Write down how to recover and rotate every privileged key before you launch."*

## Relevance to indelible

- **For CoBuild, the native toolkit already supports an organization that survives a lost key**: a weighted multisig of officers' passkeys and hardware keys, with a backup signer, privileged capabilities held by it, and written recovery (claims 1, 3, 7, 8). **Members could use zkLogin or passkeys** with a second signer for recovery (claim 6).
- **The multisig page lists three key types while the passkey and zkLogin pages say both can join a multisig**; which signature types a multisig accepts today should be confirmed in Sui's code or SDK before design.
- **None of it is post-quantum yet (R1's reading of claim 4)**; Sui's planned ML-DSA accounts and SLH-DSA vaults are in [[sui-quantum-ready-post-quantum-accounts-2026]], and how existing multisig and zkLogin addresses migrate is not stated in what was read.
