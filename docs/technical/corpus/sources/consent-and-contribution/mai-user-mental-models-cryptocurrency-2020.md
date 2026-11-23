---
node: mai-user-mental-models-cryptocurrency-2020
cluster: consent-and-contribution
themes: [key-custody, privacy]
status: analyzed
title: "User Mental Models of Cryptocurrency Systems - A Grounded Theory Approach"
author: "Alexandra Mai, Katharina Pfeffer, Matthias Gusenbauer, Edgar Weippl, Katharina Krombholz"
url: https://www.usenix.org/conference/soups2020/presentation/mai
source_type: paper
date_published: 2020-08
date_captured: 2026-11-22
epistemic_status: "**Primary: the paper in the Proceedings of the Sixteenth Symposium on Usable Privacy and Security (SOUPS 2020), PDF fetched 22 November 2026 from USENIX (sha256 prefix a41bcc093d389eb7).** Read: abstract, introduction opening, sections 4.4 to 4.6 (security and privacy threats, tool bias), section 5 (discussion and recommendations), section 6 (limitations) and section 7 (conclusions). **Not read: related work, methodology in detail, sections 4.1 to 4.3, the expert focus group and appendices.** Peer-reviewed qualitative study, N = 29, two Austrian cities, higher-educated sample, 2020; wallets have changed since. Quotations machine-checked against the extracted text."
relevance: "PC-64 area H (the usability and key-safety burden on people new to digital payments, for blockchain wallets and stablecoins)."
parents: [genius-act-payment-stablecoins-2025]
children: []
cite_authors: "Mai, A., Pfeffer, K., Gusenbauer, M., Weippl, E., & Krombholz, K."
cite_year: 2020
cite_title: "User mental models of cryptocurrency systems: A grounded theory approach"
cite_container: "Proceedings of the Sixteenth Symposium on Usable Privacy and Security (SOUPS 2020)"
cite_pages: "341–358"
cite_publisher: "USENIX Association"
cite_url: "https://www.usenix.org/conference/soups2020/presentation/mai"
cite_type: conference-paper
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# How people misunderstand crypto wallets: keys, privacy, and helplessness

## Summary

**Interviews and drawing tasks with 29 people found that users frequently fail to manage private keys securely and wrongly believe they are anonymous**, and that wallets did not correct these misconceptions. **Half the participants felt helpless to protect themselves.** The authors recommend automating key handling, enforcing seed-phrase backups, encrypting by default, and showing users plainly that transactions are public and permanent.

## Key claims (with quotes)

**1. The headline.** *"Our results suggest that current cryptocurrency tools (e.g., wallets and exchanges) are not capable of counteracting threats caused by these misconceptions. Hence, users frequently fail to securely manage their private keys or assume to be anonymous when they are not."*

**2. Keys are misunderstood.** *"less than half of our participants were able to correctly describe how keys are generated and used."* *"We observed that many users did not draw a connection between their private key and the ability to carry out transactions from their account."*

**3. Loss is permanent.** Users must understand that their seed phrase *"(i) should not be shared with anybody else, and (ii) can currently not be recovered in case of loss, leading to the loss of all funds."*

**4. Helplessness.** *"Many participants described feeling helpless as they do not think that (technically non-adept) users can actively apply any measures to circumvent such threats."*

**5. False privacy.** *"many participants presumed that transactions cannot be tracked due to the encryption of the blockchain."*

**6. Recommendations.** *"we suggest to automate tools as far as possible so that users do not have to deal with key generation or key back-ups"*; alternatively *"automatic key recovery (e.g., similar to trusted friends [14])."*

**7. Limits.** The sample *"is biased towards a higher educated social stratum"*, and recruitment *"was limited to two cities in Austria."*

## Relevance to indelible

- **Self-custody wallets put a burden on members that even a higher-educated sample did not carry well** (claims 1, 2, 4). **For CoBuild's members, many new to digital payments, self-custody should not be the default way to receive returns.** That is R1's inference from a sample more educated than CoBuild's community.
- **Claim 3 makes loss permanent**, and the GENIUS Act's protections run through regulated issuers and custodians ([[genius-act-payment-stablecoins-2025]]). **The trade-off for CoBuild is custodial convenience (identity checks, freezable) against self-custody risk (permanent loss)**; for most members, a regulated provider or a non-crypto payout is safer.
- **Claim 5 is a consent problem**: a public ledger records payments permanently, and people believe it is private. **Paying returns on a public chain would publish who received what from CoBuild**, which contradicts the cluster's protection floor ([[nist-sp-800-226-differential-privacy-2025]]) unless members understand and agree.
- **Claim 6's "trusted friends" recovery fits a community**: social recovery by people a member trusts mirrors the Credit Commons' trust-based design ([[slater-jenkin-credit-commons-2016]]), and is worth testing with members ([[nielsen-test-with-five-users-2000]]).

## Open questions

- Newer usability studies of wallets with social recovery or passkeys (2022 onward), not searched.
- Studies with low-income or rural users, not searched.

## Child links to follow

- Krombholz et al. (2016), The other side of the coin: User experiences with Bitcoin security and privacy (Financial Cryptography).
- Voskobojnikov et al. (2021), The U in crypto stands for usable (CHI).
