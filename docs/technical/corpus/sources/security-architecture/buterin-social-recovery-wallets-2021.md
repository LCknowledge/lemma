---
node: buterin-social-recovery-wallets-2021
cluster: security-architecture
themes: [key-custody]
status: analyzed
title: "Buterin (2021), Why we need wide adoption of social recovery wallets: one signing key, a set of guardians who can replace it, delays on changing guardians, and a vault with a one-week withdrawal delay"
author: "Buterin, V."
url: https://vitalik.eth.limo/general/2021/01/11/recovery.html
source_type: blog
date_published: 2021-01-11
date_captured: 2026-11-28
epistemic_status: "**Primary: the author's post at vitalik.eth.limo (sha256 prefix 39e5d49d7286d59f), searched in full for its design and failure passages and read at those passages: the social recovery definition, guardian choice, the vault extension and the wallets named.** Not read in full. A designer's argument and description, not an evaluation; the wallets it names (Argent, Loopring) are described as of January 2021. Quotations machine-checked against the extracted text."
relevance: "PC-65 question 2: social recovery and time-delayed recovery, how each works and fails."
parents: []
children: []
cite_authors: "Buterin, V."
cite_year: 2021
cite_date: "2021, January 11"
cite_title: "Why we need wide adoption of social recovery wallets"
cite_container: "Vitalik Buterin's website"
cite_url: "https://vitalik.eth.limo/general/2021/01/11/recovery.html"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Social recovery and delays: guardians replace a lost key, and time gives the owner a chance to stop a thief

## Summary

**A social recovery wallet has one everyday signing key and a set of guardians, a majority of whom can replace that key.** **Changing guardians takes a delay**, and **a vault can hold assets that leave only after a one-week delay during which the owner or guardians can cancel.** The design's stated defense against guardian collusion is diversity (different social circles, ideally one institution). **On R1's reading, its failure modes are collusion or simultaneous compromise of a majority of guardians, guardians who are unreachable when needed, and an owner who misses the delay window**; the post's protections are social and temporal, not cryptographic. Its post-quantum status is that of the signatures the wallet's contract accepts.

## Key claims (with quotes)

**1. The design.** *"There is a single "signing key" that can be used to approve transactions There is a set of at least 3 (or a much higher number) of "guardians", of which a majority can cooperate to change the signing key of the account. The signing key has the ability to add or remove guardians, though only after a delay (often 1-3 days)."*

**2. Against collusion.** *"it's recommended to choose a diverse collection of guardians from different social circles (including ideally one institutional guardian); these recommendations together would make it extremely difficult for the guardians to be attacked simultaneously or collude."*

**3. Time-delayed withdrawal.** Assets *"can be moved out of the vault only with a 1 week delay. During that delay, the signing key (or, by extension, the guardians) can cancel the transaction."*

**4. Limits instead of approvals for small amounts.** Argent's wallet *"has a daily limit: transactions up to that amount are instant but transactions above that amount require guardians to approve to finalize the withdrawal."*

## Relevance to indelible

- **For an organization, guardians are a governance choice**: who may replace a lost officer's key, by what majority, after what delay. **Delays and limits (claims 3 and 4) are the cheapest protection against a stolen key** and work with any signature scheme.
- **None of this is native to every chain**; on Sui, multisig with a backup signer is the documented pattern ([[sui-key-schemes-multisig-zklogin-passkeys-2026]]).
