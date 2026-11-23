---
node: money-transmission-montana-federal-2026
cluster: consent-and-contribution
themes: [regulatory]
status: analyzed
title: "Money transmission rules for a Montana community program: the Montana Division of Banking's statement that it does not regulate money transmitters, and the federal definition at 31 C.F.R. § 1010.100(ff)(5)"
author: "Montana Division of Banking and Financial Institutions; Financial Crimes Enforcement Network (US Treasury)"
url: https://banking.mt.gov/BFID/mortgage-consumer-finance/
source_type: org-site
date_published: "Montana notice and article of 12 April 2023, current at capture; eCFR current at capture"
date_captured: 2026-11-22
epistemic_status: "**Primary: the Montana Division of Banking and Financial Institutions' Mortgage and Consumer Finance page (sha256 prefix b8d2e924bd3cd170), read at its money-transmitter notice, its article of 12 April 2023, and its list of exempt bona fide not-for-profit entities; and 31 C.F.R. § 1010.100(ff)(5) as rendered by the eCFR (c40c5c6a92de6253), read at the money transmitter definition and its limitations.** The Division's dedicated money-transmitter pages returned 404. **Not read: FinCEN's interpretive guidance (including its 2019 guidance on convertible virtual currency), Montana's 2025 digital-asset bills, and other states' laws, which apply when members live elsewhere.** **This is R1's reading of regulatory text, not legal advice; every conclusion below is a question for counsel.** Quotations machine-checked against the extracted texts."
relevance: "PC-64 area H (the legal limits on taking payments and sending value back: money transmission, identity checks, the rules of a fiscal sponsor)."
parents: [interledger-open-payments-rafiki-2026]
children: []
cite_authors: "Montana Division of Banking and Financial Institutions"
cite_year: 2023
cite_date: "2023, April 12"
cite_title: "The challenge of being the only state not regulating money transmitters"
cite_container: "Montana Department of Administration"
cite_url: "https://banking.mt.gov/BFID/mortgage-consumer-finance/"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Money transmission: Montana does not license it, federal law defines it, and paying out your own funds is not it

## Summary

**Montana's banking regulator says it does not regulate money transmitters, and that money transmission is not defined in Montana law**, while warning that other Montana licenses may still apply. **Federally, a money transmitter is anyone who accepts value from one person and transmits it to another**, with listed exceptions, including a payment processor working for a seller and someone moving funds only as part of selling their own goods or services. **On R1's reading, CoBuild paying its own funds to members, or taking fees for its own events, is not money transmission; collecting money from some people to pass to others could be.** Members outside Montana bring other states' laws into play.

## Key claims (with quotes)

**1. Montana does not regulate money transmitters.** *"The Montana Division of Banking and Financial Institutions (Division) does not regulate money transmitters."*

**2. Undefined, and not a free pass.** *"However, this does not mean that your company – a money transmitter – doesn’t need any licenses in Montana unless the only thing you are doing is money transmission. Which, inconveniently, is not defined under Montana law."* *"Montana does, however, license consumer finance companies and anyone who collects on a consumer loan."*

**3. Ask counsel; the Division will not.** Applicants should determine, *"hopefully with the assistance of your own legal counsel as the Division cannot act as private legal counsel, what licenses you may need"*.

**4. The federal definition.** *"The term “money transmission services” means the acceptance of currency, funds, or other value that substitutes for currency from one person and the transmission of currency, funds, or other value that substitutes for currency to another location or person by any means."* *"Whether a person is a money transmitter as described in this section is a matter of facts and circumstances."*

**5. Federal exceptions that matter here.** The term excludes a person that only *"Acts as a payment processor to facilitate the purchase of, or payment of a bill for, a good or service through a clearance and settlement system by agreement with the creditor or seller"*, or that *"Accepts and transmits funds only integral to the sale of goods or the provision of services, other than money transmission services, by the person who is accepting and transmitting the funds."*

## Relevance to indelible

- **The safe shape for CoBuild's money flows, on R1's reading**: CoBuild (or its fiscal sponsor) receives fees and contributions **as its own revenue**, and pays returns to members **from its own funds**. Neither step accepts value from one person to transmit to another (claim 4), and event fees fall under the exception for one's own services (claim 5).
- **The risky shape**: the Hub collecting money from members to pass to other members (a member-to-member marketplace, or holding a pooled fund that members direct). **That looks like transmission under claim 4.** Open Payments' design keeps the Hub on the safe side by leaving money movement to members' own regulated providers ([[interledger-open-payments-rafiki-2026]]).
- **Montana's silence is not the whole map** (claim 2): consumer finance and escrow licensing exist, federal registration as a money services business can still apply, and members in other states bring those states' laws. **Counsel and the fiscal sponsor need to see a money-flow chart**, exactly as the Division once asked of applicants.
- **Identity checks follow the money**: regulated providers verify identity (the wallet page's 24-hour note), so a member who wants a payout needs an account somewhere. **For members without bank accounts or ID, in-kind and non-monetary returns ([[midata-cooperative-2026]]) are not a lesser option but sometimes the only one.**

## Open questions

- FinCEN's interpretive guidance on money transmission and convertible virtual currency, and its application to stablecoin payouts, unread.
- Montana's 2025 digital-asset legislation, unread.
- The fiscal sponsor's own policies on payments to program participants, not obtained.

## Child links to follow

- FinCEN, Application of FinCEN's Regulations to Certain Business Models Involving Convertible Virtual Currencies (FIN-2019-G001).
- NMLS state licensing requirements for money transmission.

```refs
- key: cfr-31-1010-100-ff-5
  authors: Financial Crimes Enforcement Network
  title: 31 C.F.R. § 1010.100(ff)(5), Money transmitter
  year: 2026
  publisher: Electronic Code of Federal Regulations
  url: https://www.ecfr.gov/current/title-31/subtitle-B/chapter-X/part-1010/subpart-A/section-1010.100
  type: legislation
  status: agent-verified
```
