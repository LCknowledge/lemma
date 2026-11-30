---
node: open-payments-providers-and-interledger-fees-2026
cluster: consent-and-contribution
themes: [regulatory, public-goods-governance]
status: analyzed
title: "Who provides Open Payments accounts (November 2026), and what Interledger costs: the Open Payments wallet list, the Interledger Foundation's statement on network fees, and Fynbos's current site"
author: "Interledger Foundation; Fynbos"
url: https://openpayments.guide/resources/op-wallets/
source_type: org-site
date_published: "Wallet list last reviewed 20 August 2026; fee statement 20 October 2025; Fynbos site current at capture"
date_captured: 2026-11-28
epistemic_status: "**Primary: the Open Payments guide's page *Open Payments-enabled wallets*, last reviewed 20 August 2026 (sha256 prefix 81ca2667aeb10a49, read in full); the Interledger Foundation's *Network Fees in the Interledger Ecosystem*, 20 October 2025 (ee361c8c8fb3c4d1, read in full); and Fynbos's home page at fynbos.app (af89a821e54bb349, read in full as rendered text).** **GateHub's fee pages could not be read**: gatehub.net returns a script shell to automated fetches and its support site returned HTTP 403, so **GateHub's fees at small amounts are not established here.** A web-search summary said the wallet list marks Fynbos as *coming soon*; **the page as fetched does not mention Fynbos**, and that summary is not used. Self-descriptions by the organizations. Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 1: whether GateHub is still the only Open Payments provider serving US users; Fynbos and others; fees at small amounts; whether providers can pay each other."
parents: [interledger-open-payments-rafiki-2026]
children: []
cite_authors: "Interledger Foundation"
cite_year: 2026
cite_date: "2026, August 20"
cite_title: "Open Payments-enabled wallets"
cite_container: "Open Payments"
cite_url: "https://openpayments.guide/resources/op-wallets/"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Open Payments in November 2026: one listed provider, no protocol fee, and interoperability that depends on bilateral agreements

## Summary

**The Open Payments project's own list, last reviewed 20 August 2026, names one provider of real accounts, GateHub, plus the Interledger Foundation's test wallet.** Fynbos, which secondary sources had named as a provider, **is not on the list, and its current site describes a South African investment platform priced at a flat R100 a month**, with no mention of Open Payments or Interledger. **The Interledger Foundation says the protocol imposes no fees and the Foundation collects none**; any fee is set by each provider and by the bilateral agreements between providers, and **payments between two providers need such an agreement** (or, in future, a connector). **On what was read, GateHub remains the only listed provider, and the earlier finding stands that its users can pay only one another** ([[interledger-open-payments-rafiki-2026]]).

## Key claims (with quotes)

**1. The list, as reviewed in August 2026.** *"Last reviewed: Aug 20, 2026"*. *"The following digital wallet providers supply Open Payments-enabled accounts."* It lists a test wallet (*"The Interledger Foundation has a test wallet offering an ILP-enabled wallet that developers can use to test their Open Payments integrations."*) and GateHub (*"Learn more about GateHub and sign up for a wallet at gatehub.net."*), and no other provider.

**2. No protocol fee.** *"Interledger technologies do not impose any mandatory fees, nor does the Interledger Foundation set, enforce, or collect fees."*

**3. No single network.** *"there is no single, centralized Interledger Network under the control of the Interledger Foundation or any other body."*

**4. Paying across providers needs an agreement.** *"Cross-Financial Service Provider Nodes: The Interledger Protocol facilitates bilateral peering between two or more financial service providers who have agreed to do business with one another."* These *"operate under bespoke, bilateral peering agreements/contracts that determine liquidity terms, settlement engines, and, if applicable, fees."* Connectors that route between networks that do not peer are *"not yet widely implemented in current Interledger tools like Rafiki"*.

**5. Regulated institutions only, for the Foundation's own programs.** *"Grantmaking of the Interledger Foundation, and participation in Interledger Foundation-developed reference implementations, is restricted to regulated Account Servicing Entities."*

**6. The Foundation's fee position and its comparison.** It advocates *"zero-cost and no-margin pricing models"*. Its table gives credit cards as *"High (e.g., $0.30 + 2.9%)"*, a PayPal-like wallet as *"High (e.g., ~3% + fixed fee + foreign exchange conversion fee)"*, and Interledger as *"No protocol fees; bilateral and potentially dynamic pricing for transaction settlement"*, with costs *"Always visible before transaction execution"* and the note *"currently only transactions as low as $0.01 are supported by existing network nodes"*.

**7. Fynbos today.** Fynbos's site: *"The investment platform built for South Africans"*; *"R100/month flat fee, no matter how much you invest."*

## Relevance to indelible

- **Open Payments is not yet a rail CoBuild's members can use with each other in the US**: one listed provider, closed to other providers, fees unread. Building the Hub as an Open Payments client remains sound as a standard (PC-64, deliverable 5), **with the rail itself still to arrive.**
- **"No percentage" is a protocol property, not a guarantee to the payer**: each provider sets its own price (claims 2 and 4). The Foundation's comparison is its own advocacy, not a measured price list (claim 6).
- **Only regulated providers take part in the Foundation's programs** (claim 5), which keeps the money-transmission obligations with them and away from a Hub that only instructs (see [[fincen-cvc-guidance-fin-2019-g001]]).

## Open questions

- GateHub's fees at small amounts and its US licensing, from GateHub's own pages (blocked to automated fetches).
- Whether any US bank, credit union or other provider has an Open Payments deployment not yet on the list (the list says what it lists, not that nothing else exists).
- Whether Fynbos ran an Open Payments wallet earlier and stopped, or the secondary sources were wrong.

## Child links to follow

- GateHub's fee schedule and terms (https://gatehub.net).
- The Interledger Foundation's Financial Services Grants recipients, as a list of providers in development.
