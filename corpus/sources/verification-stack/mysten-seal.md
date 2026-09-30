---
node: mysten-seal
cluster: verification-stack
themes: [decentralized-substrate, applied-stack, indelible-positioning]
status: analyzed
title: "Seal (Mysten Labs), identity-based encryption + on-chain access control"
author: Mysten Labs
url: https://docs.sui.io/sui-stack/seal/
source_type: org-site
date_published: "testnet beta 2025; mainnet rollout 2025–2026"
date_captured: 2026-07-22
epistemic_status: "⚠ **URL REPOINTED 21 September 2026 by S0, and the reason is a live demonstration of why archival snapshots were adopted the day before.** **This node cited `https://seal-docs.wal.app/`. That host now serves Sui's documentation page for Seal, whose canonical URL is `https://docs.sui.io/sui-stack/seal/`, and the `url` has been changed to the canonical form.** 🚨 **The Wayback capture of the old host, dated 3 February 2026, shows a DIFFERENT and older documentation site titled *Seal Documentation*, and it does NOT contain the sentence this node quotes.** ⛔ **So that snapshot is not a valid referent for this node and was NOT recorded as one.** ✅ **The quoted sentence WAS verified present on the live canonical page on 21 September: *Committee mode is currently only available on Testnet* appears in the decentralized-committee-mode passage.** ✅ **SNAPSHOT SECURED the same day at `web.archive.org/web/20260921160845/` and the qualifying test was RUN: the quoted sentence is present in the captured text, in context.** ⭐ **The lesson, one day after the convention was written: a documentation site was reorganized under us, and without a snapshot of the page we actually read there is no record of what it said when we read it.** **Original note follows. Primary docs + vendor blog + third-party (Triton, Gate). Maturity is the key caveat, the trust-minimizing committee/MPC mode is testnet-only as of mid-2026; permissioned mode is mainnet.**"
relevance: indelible's OWN access layer (L2), and the mechanism that makes "creator-directed" real. Honest maturity accounting required, "trustless access" is premature today.
parents: [applied-verification-stack]
children: [mysten-walrus, sui-move, arcium-mpc]
cite_authors: Mysten Labs
cite_title: Seal documentation
cite_publisher: Mysten Labs
cite_type: webpage
cite_status: ratified
cite_archived: "https://web.archive.org/web/20260921160845/https://docs.sui.io/sui-stack/seal/"
cite_archived_date: 2026-09-21
cite_provenance: external
---

# Seal (Mysten Labs), identity-based encryption + on-chain access control

## Summary

Seal is Mysten Labs' decentralized access-control and secrets-management layer, **indelible's access layer (Layer 2).** It provides identity-based encryption where the *decryption policy* is defined and enforced on-chain in Move on Sui, and key access is brokered by a set of key servers (optionally in a committee/MPC configuration) rather than by a single custodian. It lets a producer encrypt a record at rest on Walrus and dictate, in code, exactly who may decrypt and when.

## Key claims (with quotes)

- "Seal enables identity-based encryption and decryption of sensitive data, with access controlled by onchain policies on Sui."
- "Application developers and users can use Seal to secure sensitive data at rest on decentralized storage like Walrus or any other onchain/offchain storage."
- "The Seal client operates in conjunction with an onchain Seal policy, defined and managed using Move on Sui, dictating the access structure. The policy maps when a user can access an identity-based key, or who can access that key."
- **Maturity (honest):** "Seal's beta is available on the Sui Testnet"; Triton runs Seal servers in "open (testnet only) and permissioned (mainnet and testnet) modes"; **"Committee mode is currently only available on Testnet."** (The trust-minimizing MPC/committee configuration, where no single key server can unilaterally defect, is *not yet mainnet.*)
- Directional signal (prior synthesis): a "Seal MPC prototype for AI-agent payments", Mysten independently steering Seal toward AI.

## Relevance to indelible

Seal is the mechanism by which indelible's **creator-directed** promise becomes concrete: the producer, not the platform, encodes the access policy, and it is enforced by on-chain code rather than by an intermediary's goodwill. That is the Creator-Directed Allocation ethic expressed at the encryption layer, governance stays with the record's maker. It also gives directional validation of indelible's substrate choice: Mysten is independently pulling Seal toward AI use cases, i.e., the layer indelible bet on is being drawn toward the same AI-provenance frontier.

**The critical honesty flag:** the *trust-minimizing* mode of Seal (committee/MPC) is testnet-only as of mid-2026. In the currently-mainnet **permissioned** mode, you are trusting the key-server operator not to defect. Therefore any indelible claim that access control is "trustless" *today* is premature. Until committee mode reaches mainnet, indelible ships with a named, honest interim trust assumption, and application/security copy must say so rather than gloss it. This is exactly the kind of "built, not yet fully deployed at scale" line the honesty floor exists to protect.

## Open questions

- When does committee/MPC mode reach mainnet, and what is the honest interim trust assumption indelible ships under until then?
- How does Seal's policy-governed selective disclosure compare to Starling's ZKP-redaction workflow for the legal-evidence vertical? (Same goal, reveal-to-some, prove-to-all, two mechanisms.)
- Does identity-based encryption's key-brokering introduce a key-escrow-like concentration risk that cuts against indelible's anti-concentration invariant (GV1)?

## Child links to follow (paused, not yet captured)

- Walrus, the storage Seal protects → [[mysten-walrus]]
- Sui / Move, the policy-execution layer → [[sui-move]]
- Arcium, MPC-without-hardware comparand for the same confidentiality goal → [[arcium-mpc]]
