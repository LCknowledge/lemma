---
node: interledger-open-payments-rafiki-2026
cluster: consent-and-contribution
themes: [standards-bodies, regulatory, decentralized-substrate]
status: analyzed
title: "The Interledger payment stack as of November 2026: ILPv4, Open Payments, Rafiki and Web Monetization, read from their own specifications and documentation"
author: "Interledger Foundation and contributors"
url: https://openpayments.dev/overview/getting-started/
source_type: org-site
date_published: "Open Payments overview last reviewed 2 November 2026; Rafiki repository active at capture"
date_captured: 2026-11-22
epistemic_status: "**Primary: the Open Payments overview (sha256 prefix 98df19d94e2c6d11, read in full); Rafiki's README (a9663f9052d86da2, read through its components and community sections) with GitHub metadata (Apache-2.0, pushed 22 November 2026); the ILPv4 RFC (03138d39a6088334, read through its design goals, terminology and simplifications); the Web Monetization specification's status and opening (0b17a992eaf91c9b); and the Web Monetization compatible-wallets page, last reviewed 20 August 2026 (fa328793a4bd1fbd, read in full), all fetched 22 November 2026.** **Not read: Open Payments' grant and flow pages, ILP's packet and error sections, STREAM, Rafiki's architecture docs, and providers' own sites (Fynbos and others are named by secondary sources but were not opened).** The wallets page is the projects' own list for Web Monetization; it may not list every Open Payments provider. Self-descriptions by the projects. Quotations machine-checked against the extracted texts."
relevance: "PC-64 area H (taking payments and sending value back without depending on one processor or on US dollars alone: what Interledger, Open Payments, Rafiki and Web Monetization make possible today; legal limits; who must run what)."
parents: [network-ecosystems-map-2026]
children: []
cite_authors: "Interledger Foundation"
cite_year: 2026
cite_title: "Open Payments: Getting started"
cite_container: "Open Payments documentation"
cite_url: "https://openpayments.dev/overview/getting-started/"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Interledger and Open Payments: an open standard for payment instructions, settled by regulated providers

## Summary

**Open Payments is an open API standard that lets an app instruct any participating financial provider to send or receive money, with the account holder's fine-grained, revocable grants.** It does not move money itself; the providers do, and they settle among themselves, over Interledger where they share it. **That separation is what lets an organization like CoBuild build payments into the Hub without becoming a licensed money transmitter.** **The limit is adoption**: only accounts at providers that implement Open Payments can take part, and Rafiki, the open-source server that providers run, is explicitly for regulated providers only. Web Monetization is still a community draft. The corpus's earlier map of the Interledger Foundation is [[network-ecosystems-map-2026]].

## Key claims (with quotes)

**1. What Open Payments is.** *"Open Payments is an API standard for banks, mobile money providers, and other financial service providers. It allows developers to build payment capabilities into their apps without the need for custom integrations or third-party payment processors."*

**2. Instructions, not money movement.** *"Open Payments does not execute payments or touch funds in any way. Instead, the APIs allow clients to issue payment instructions to FSPs."* *"By separating payment instructions from execution/settlement, client developers can include payment functionality within their feature sets without, for example, also registering as a licensed money transfer business."*

**3. Consent-like grants with limits.** *"GNAP allows account holders to have specific and fine-grained control over the permissions they grant to the clients that connect to their accounts, including control over the amounts of transactions with time-based and velocity-based limits."*

**4. Wallet addresses.** *"Wallet addresses in Open Payments are designed to be user-friendly and publicly shareable. They function like email addresses"*.

**5. Not tied to one currency or method.** *"The standard doesn’t rely on any singular payment method, currency, or programming language, encouraging interoperability between FSPs and other parties."* ILPv4: *"Interledger is not tied to any company, currency, or network."* It is *"optimized for routing large volumes of low-value packets"*.

**6. Rafiki is for regulated providers.** *"Rafiki is open source software that provides an efficient solution for a financial service provider (FSP) to enable Interledger functionality on its users' accounts."* *"Rafiki is intended to be run by financial service providers only and should not be used in production by non-regulated entities."*

**7. Web Monetization is a draft.** *"This specification is a work in progress within the community on the best shape it should take."*

**8. Adoption in practice: one listed US provider, and it does not interoperate.** The compatible-wallets page lists one provider, GateHub, available in *"USA, EU"*, and notes: *"GateHub wallet users can only send and receive from other GateHub wallet users."* Opening an account involves identity checks: *"It can take up to 24 hours for a wallet provider to confirm your identity when setting up a new account."*

## Relevance to indelible

- **For CoBuild's area H, Open Payments is the right layer to build on, and Rafiki is not CoBuild's to run.** The Hub would be an Open Payments *client*: it asks members' own providers to pay or be paid. **CoBuild should not operate Rafiki or hold members' funds**; that is a regulated provider's role (claim 6), and claim 2 is the documented route around money-transmitter licensing. **Counsel should confirm claim 2 for Montana and for a fiscal sponsor**; it is the projects' statement, not a legal opinion.
- **Claim 3 makes payment permissions look like the consent records in this cluster**: a member grants the Hub a scoped, time-limited, amount-limited right, and can revoke it. **The Hub's consent record ([[pandit-iso-27560-consent-records-dpv-2024]]) and its payment grants could share one interface**, so members manage both in one place.
- **Claim 5 answers "not on US dollars alone" at the protocol level**: ILP is currency-agnostic and built for small payments, which suits returns of a few dollars. **Claim 8 answers whether it is usable now: barely.** On the projects' own list (August 2026), one provider serves US users, and its users can pay only each other. **Cross-provider payment, the point of the standard, is not yet available to Montana members.** CoBuild could pilot on one provider, but it would then depend on that one provider, which is what area H asks to avoid.
- **Claim 7 means Web Monetization is not yet a dependable income source**; treat it as an experiment.

## Open questions

- Whether any provider beyond GateHub (Fynbos, named by secondary sources) serves US users in production, and fees at small amounts.
- Open Payments' grant flow in detail (interactive consent for outgoing payments).
- Montana and federal money-transmission rules as applied to an Open Payments client and to a fiscally sponsored program.

## Child links to follow

- Open Payments: grant negotiation and authorization; Open Payments flow.
- Rafiki architecture documentation; STREAM protocol RFC.

```refs
- key: interledger-rafiki-readme
  authors: Interledger Foundation
  title: Rafiki [Computer software README]
  year: 2026
  publisher: GitHub
  url: https://github.com/interledger/rafiki
  type: software
  status: agent-verified
- key: interledger-ilpv4-rfc
  authors: Interledger Foundation
  title: Interledger Protocol V4 (ILPv4) [RFC]
  year: n.d.
  publisher: Interledger Foundation
  url: https://interledger.org/developers/rfcs/interledger-protocol/
  type: standard
  status: agent-verified
- key: web-monetization-spec
  authors: Interledger Foundation
  title: Web Monetization [Draft specification]
  year: n.d.
  publisher: Interledger Foundation
  url: https://webmonetization.org/specification/
  type: standard
  status: agent-verified
```
