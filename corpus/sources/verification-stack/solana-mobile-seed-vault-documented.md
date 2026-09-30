---
node: solana-mobile-seed-vault-documented
cluster: verification-stack
themes: [hardware-tee, capture-provenance, threat-models, indelible-positioning, applied-stack, trust-in-function-not-org, anchor-vs-reach]
status: analyzed
title: "Solana Mobile Seed Vault, and the absence of TEEPIN from Solana Mobile's own developer documentation"
author: "Solana Mobile"
url: https://docs.solanamobile.com/solana-mobile-stack/seed-vault.md
source_type: org-site
date_published: 2026-09-09
date_captured: 2026-09-09
epistemic_status: "**primary vendor documentation, read directly.** The documentation index at `docs.solanamobile.com/llms.txt` was **downloaded raw and grepped**, enumerating **74 pages**; the Seed Vault, SKR, stack overview, Seeker, Genesis Token and security pages were fetched raw and searched. **Findings, precisely: there is NO TEEPIN page** (confirmed by raw index grep plus 404s at four plausible URLs), **and Guardian DOES appear**, on the SKR staking page, together with an on-chain Guardian Pool address. **⚠ An SKR White Paper is linked from the docs and 1G could not retrieve it**; `solanamobile.com/whitepaper` resolves to a navigation page and the PDF 404s at every obvious path. **TEEPIN's three-layer architecture is therefore known only from the May 2025 press release and secondary coverage, not from a primary technical document.** *(An earlier version of this node claimed Guardian and attestation appear nowhere in the docs. That was wrong: 1G had read a model-generated summary of the index rather than the index itself, which is the exact failure the full-text rule exists to prevent. Corrected 9 September after the C.I.C. pushed back.)* Seed Vault SDK reference and source not read."
relevance: replaces a marketing-architecture name with the documented component our code actually uses, and establishes that it rests on Android Keystore, which is precisely the substrate Buchanan's August 2026 forgeries falsified. Directly sharpens escalation 20 and the TEEPIN questions delivered to EE and 1A. Also identifies the specific document that would close the remaining gap.
parents: [solana-mobile-teepin-guardian-network]
children: []
cite_authors: Solana Mobile
cite_title: Seed Vault
cite_publisher: Solana Mobile
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# Seed Vault, and what TEEPIN is not

## Summary

**Tracker items 28 and 29 asked for Solana Mobile's TEEPIN technical documentation and the Guardian Network's election and revocation mechanics.** The answer is split.

**TEEPIN has no developer documentation page**, verified against the raw 74-page index and four direct URL probes. **Guardian does appear**, though only as a staking counterparty on the SKR page, with an on-chain pool address and no mechanism.

**The document that would settle both is the SKR White Paper**, linked from the docs. **1G could not retrieve it**, so item 28 stays open with a named unblocker rather than being closed on a negative.

**What is fully documented is Seed Vault**, and Seed Vault is what our mobile code actually reaches. **It is a key custody system. It is not a capture attestation system**, and that distinction matters more than the name does.

## Key claims (with quotes)

### What Seed Vault is

> "Seed Vault is a **hardware-level secure key custody system** built into Seeker."

Keys are stored in "the device's **secure execution environment**" and **"never leave the secure execution environment."**

The implementation leverages "secure execution environments available on mobile devices (such as secure operating modes of the processor and/or secure auxiliary coprocessors)" and specifically uses **"the Android Keystore backed by the device's secure execution environment."**

### How it is used, and by what

**Signing requires the user:** "explicit user approval via **secure biometric fingerprint or PIN code entry**."

**Access is indirect:** "Most developers access Seed Vault indirectly through the **Mobile Wallet Adapter** protocol." A direct Seed Vault SDK exists for wallet developers, and **it "includes a simulator for standard Android devices."**

### ⚠ What the documentation does not say

**The Seed Vault page does not mention attestation.** Not of captures, not of the device, not at all. **It does not describe signing arbitrary data as an attestation primitive**, and it states no security limits or edge cases.

### What the wider documentation does and does not carry

**Verified against the raw index (74 pages) and by direct probe, not by summary:**

| Term | Present in developer docs? |
|---|---|
| **TEEPIN** | **No.** No page, and `/teepin.md`, `/solana-mobile-stack/teepin.md`, `/seeker/teepin.md`, `/get-started/teepin.md` all 404 |
| **Guardian** | **Yes, but thin.** On `solana-mobile-stack/skr.md` only |
| **Attestation** | **No.** Absent from the index and from every page fetched |

**The two Guardian references in full:**

> "SKR holders can stake their tokens to participate in the ecosystem. Stakers delegate their stake to a **Guardian**."

and a program address table row: **`Solana Mobile Guardian Pool | DPJ58trLsF9yPrBa2pk6UaRkvqW8hWUYjawe788WBuqr`.**

**So Guardians are documented as a staking counterparty and an on-chain pool. What a Guardian verifies, how one is elected, and how one is removed are not documented anywhere in the developer material.**

### ⚠ The SKR White Paper is the missing document

The SKR page links to it: **"SKR White Paper," `solanamobile.com/whitepaper`.** That URL resolves to a navigation page, and the PDF returns 404 at every obvious path tried.

**TEEPIN's three-layer architecture is therefore known to us only from the May 2025 press release and its secondary coverage:** a hardware layer using secure enclaves to attest device integrity and boot state, a platform layer as an on-chain registry validating OS builds and distributing signed updates, and a network layer of Guardians recording attestations on Solana. **None of that is sourced to a primary technical document, and it should not be cited as though it were.**

## Relevance to indelible

### 1. We have been calling a wallet signature an attestation

**Our mobile code logs `Requesting TEEPIN Hardware Attestation for hash` and names the on-chain field `teepin_signature`.** What actually happens, traced through the code and now against the vendor documentation, is:

**`wallet.signMessages()` over Mobile Wallet Adapter → the user's wallet → on a Seeker, Seed Vault → Android Keystore.**

**That is a user-approved signature by a key the wallet holds. It is not an attestation of anything.** An attestation is a statement by a trusted party about a property of the device or the capture. **Seed Vault makes no such statement, and its documentation does not claim to.**

**This does not mean the code is wrong.** A user-approved hardware-held signature is a real and useful property: it binds the capture to a key the user controls, held in a secure execution environment, released only on biometric or PIN. **What it is not is proof that the bytes came from that device's sensor.**

**Claim law already forbids the overclaim.** *Device grade is self-reported by the capture client.* **This node supplies the vendor-documentation reason why, and the naming inside our own code is the place the confusion is most likely to re-enter.** Flagged to EE and 1A.

### 2. 🚨 Seed Vault rests on Android Keystore, which is exactly what Buchanan broke

**The documentation names the substrate: "the Android Keystore backed by the device's secure execution environment."**

**[[buchanan-c2pa-android-broken-2026]] establishes that Android Key Attestation and Play Integrity cannot detect a device rooted by exploit**, because the bootloader stays locked and the AVB keys unmodified, so keys are provisioned to a compromised device. In his words: **"an attacker does not need the raw key material! As root, they can ask StrongBox to use these keys to sign whatever data they like."**

**So the chain is now complete and sourced end to end:**

| Step | Source |
|---|---|
| Our capture signature comes from the wallet via Mobile Wallet Adapter | our code, `solana.ts` |
| On a Seeker that wallet uses Seed Vault | **this vendor documentation** |
| Seed Vault uses **Android Keystore** | **this vendor documentation** |
| Android Keystore signing survives root-by-exploit, undetected | Buchanan, Aug 2026; Google closed it "Won't fix" |
| Krawetz named the same structure in 2021 and Feb 2024 | [[krawetz-c2pa-original-review-2023]], [[krawetz-c2pa-trust-model-critique]] |

**Escalation 20 asked whether the forward-built attestation assumption is safe. This is the missing link in answering it, and the answer is that the assumption inherits the flaw by construction, not by accident.**

**The distinction that survives, and it is the one that matters:** our **anchor-tier** claim is that these exact bytes existed at this time and have not changed since. **That never depended on device attestation and root does not touch it.** What root touches is any claim that the bytes came from a real sensor. **Claim law already draws that line; this node is the evidence for it.**

### 3. The simulator line is the self-reporting problem, stated by the vendor

**"a simulator for standard Android devices."**

**The same code path runs on a device with no Seed Vault and no secure element**, against a software wallet. **Our client cannot tell the difference from the signature alone**, which is precisely why device grade is self-reported.

**That is not a defect we introduced. It is a property of the platform**, and it is now citable from the vendor rather than inferred.

### 4. What this does to the S7 introduction path

**The message delivered to `S7_lemma_liaison.md` said no approach to Solana Mobile should happen until items 28 and 29 were read.** They are now worked, and the advice changes rather than clearing.

**The Guardian Network is real as announced architecture**, with a named initial cohort and an on-chain staking pool, **and its verification mechanism is undocumented.** Guardians are documented as people you stake to, not as a technical attestation authority.

**So the honest preparation position is: everything public has been read except the SKR White Paper, which we could not retrieve.** That is a better opening than it sounds. **The approach becomes a genuine question rather than an integration enquiry:** what is TEEPIN's actual attestation surface, is any of it reachable by a third-party application, and where is the white paper.

**One concrete ask S7 could make that costs Solana Mobile nothing: a link to the SKR White Paper PDF.** It is referenced from their own docs and does not resolve.

### 5. Blocker 14's history should be closed properly

**`SPRINT_STATUS.md` blocker 14 records S4 flagging that "TEEPIN returns nothing in the industry literature," then withdrawing it within the hour** because TEEPIN is Solana Mobile's and two searches had missed it.

**The withdrawal was correct and the original observation was closer to right than it was given credit for.** TEEPIN exists as announced architecture and is corroborated across four outlets. **It also has no developer documentation page and no retrievable specification.** Both things are true, and the record currently holds only the second half.

**1G repeated a version of S4's error while checking S4's error**, which is worth recording rather than smoothing over. The first pass of this node concluded Guardian appeared nowhere in the docs, **because 1G read a model-generated summary of the documentation index instead of downloading the index and searching it.** Guardian is there. **A summary of a source is not the source**, and that is the same rule that governs every other node in this corpus. Corrected the same session after the C.I.C. pushed back.

## Open questions

- **Does the Seed Vault SDK reference or source describe an attestation primitive** that the prose page omits? Not read.
- **Is there a TEEPIN specification anywhere**, in a whitepaper, a repository, or the SKR token documentation? The developer docs index has none.
- **What does a Guardian actually verify, technically?** Announced as verifying "device authenticity," with no published mechanism. **This is the question S7 should carry.**
- **What is the Seeker Genesis Token's relationship to device verification?** The docs describe it as "a unique NFT that represents a verified owner of a Seeker device." **Owner, not device.** Worth understanding before anyone treats it as attestation.
- **Does Seed Vault use StrongBox specifically**, or general Android Keystore? Buchanan's attack targets both, but the distinction matters for describing the tier honestly.
- **Are Solana Mobile's security and bug-bounty pages informative?** Both exist and are unread.

## Child links to follow

- [[solana-mobile-teepin-guardian-network]], the announcement-level node this grounds
- [[buchanan-c2pa-android-broken-2026]], the attack on the substrate Seed Vault uses
- [[krawetz-c2pa-original-review-2023]], the 2021 statement of the same structural flaw
- Solana Mobile Seed Vault SDK reference and source, unread
- Solana Mobile security and bug-bounty pages, unread
