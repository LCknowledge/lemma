---
node: key-custody-incidents-parity-2017-bybit-2025
cluster: security-architecture
themes: [key-custody, threat-models]
status: captured
title: "Two multisignature custody incidents, from primary records only: the Parity multisig library issue of 6 November 2017 and the FBI's notice on the Bybit theft of 21 February 2025"
author: "GitHub issue openethereum/parity-ethereum#6995; Federal Bureau of Investigation (IC3)"
url: https://www.ic3.gov/PSA/2025/PSA250226
source_type: report
date_published: "2017-11-06 (issue); 2025-02-26 (PSA)"
date_captured: 2026-11-28
epistemic_status: "**Primary, and thin: the GitHub issue *anyone can kill your contract* (openethereum/parity-ethereum#6995, opened 6 November 2017; API record sha256 prefix 0ac80495113ad797), read at its title, date and body; and the FBI's public service announcement PSA250226 (9cf8434440fc2412), read in full.** **Neither primary describes the mechanism**: Parity's postmortem page rendered no text to an automated fetch, and the Bybit mechanism (a disguised transaction approved through a compromised signing interface) is from press reports and a statement attributed to Safe, **not read at a primary and not used as a claim here.** Fireblocks' BitForge disclosure on threshold-wallet flaws returned HTTP 403. **Captured, not analyzed in depth: it records that the incidents happened and what the primaries say, and lists what is owed.** Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 2: known failures of multisignature custody."
parents: []
children: []
cite_authors: "Federal Bureau of Investigation"
cite_year: 2025
cite_date: "2025, February 26"
cite_title: "North Korea responsible for $1.5 billion Bybit hack"
cite_container: "Internet Crime Complaint Center"
cite_identifier: "PSA250226"
cite_url: "https://www.ic3.gov/PSA/2025/PSA250226"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Multisignature custody incidents: what the primary records say, and what they do not

## Summary

**Two incidents bound what multisignature custody protects.** In November 2017 a user reported, on Parity's own issue tracker, that they had *killed* the shared library Parity's multisig wallets depended on; **the wallets' keys were intact, and the failure was in the code every wallet shared** (R1's reading of the report; the amounts frozen are not in the record read). In February 2025 the FBI attributed to North Korea the theft of about $1.5 billion from the exchange Bybit, whose funds were held in a multisignature wallet; **the FBI's notice names the actor and the addresses, not the mechanism.** **R1's reading, to be tested against the owed primaries: a multisig protects against one stolen key; it does not protect against shared code or against signers approving something other than what they think.**

## Key claims (with quotes)

**1. Parity, 2017.** The issue's title: *"anyone can kill your contract"*. Its body: *"I accidentally killed it."*

**2. Bybit, 2025.** *"The Federal Bureau of Investigation (FBI) is releasing this PSA to advise the Democratic People's Republic of Korea (North Korea) was responsible for the theft of approximately $1.5 billion USD in virtual assets from cryptocurrency exchange, Bybit, on or about February 21, 2025."* *"FBI refers to this specific North Korean malicious cyber activity as "TraderTraitor.""*

## Relevance to indelible

- **Design rules these point to, as R1's reading**: signers verify the transaction on a device independent of the interface that proposed it; shared contract code is audited and upgrade-controlled (Sui's guidance, [[sui-key-schemes-multisig-zklogin-passkeys-2026]]); delays and limits ([[buterin-social-recovery-wallets-2021]]) give time to stop an approved theft.

## Open questions

- Parity's postmortem and Bybit's and Safe's forensic reports, read at the source.
- Fireblocks' BitForge disclosure (2023) on threshold-wallet implementations (blocked).
