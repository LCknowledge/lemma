---
node: donorbox-pricing-2026
cluster: consent-and-contribution
themes: [market-demand]
status: analyzed
title: "Donorbox pricing: platform and payment processing fees for nonprofits (pricing page, as fetched 23 November 2026)"
author: Donorbox
url: https://donorbox.org/pricing
source_type: org-site
date_published: 2026
date_captured: 2026-11-23
epistemic_status: "**Primary, the vendor's own pricing page, fetched 23 November 2026 (sha256 prefix ef090d44ad24736d), read in full as page text.** Vendor statements, current only as of capture; processors' own fee pages (Stripe, PayPal) were not opened, so their rates are as Donorbox states them. Quotations machine-checked against the extracted text."
relevance: "PC-64 area H and deliverable 5: the cost of CoBuild's current incoming rail (its fiscal sponsor's Donorbox page), as the baseline any open rail is compared against."
parents: []
children: []
cite_authors: "Donorbox"
cite_year: 2026
cite_title: "Pricing"
cite_container: "Donorbox"
cite_url: "https://donorbox.org/pricing"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Donorbox pricing

## Summary

**CoBuild's donations currently go through its fiscal sponsor's Donorbox page.** Donorbox charges a platform fee per donation (2.95% to 3.95% on the free Standard plan; 1.75% to 2% on Pro at $150 a month; 1.6% to 2% on Premium), and **the payment processor charges its own fee on top**: for US registered nonprofits, Stripe 2.2% + 30¢ for cards, 0.8% capped at $5 for ACH bank transfers, PayPal 1.99% + 49¢. Donors can be offered the option to cover fees. **It is an incoming rail only, in the processors' currencies, through two companies.**

## Key claims (with quotes)

**1. Platform fees by plan.** On the free Standard plan, *"Fees between 2.95% and 3.95%"*; on Pro, *"Fees between 1.75% and 2%"*; on Premium, *"Fees between 1.6% and 2%"*. *"These numbers represent the Donorbox platform fees. Other payment gateways fees may apply."*

**2. Processor fees for nonprofits.** *"In the US, the discounted nonprofit rate is typically 2.2% + $.30 (Stripe) or 1.99% + $.49 (PayPal) per transaction."* For Stripe ACH: *"ACH bank transfer 0.8% (capped at $5 per transaction)"*.

**3. One processing fee per transaction.** *"You will only be charged one payment processing fee per transaction."*

**4. Donors may cover fees.** *"Give your donors the option to cover processing fees at checkout."*

**5. Where it works.** *"Donorbox is supported in any country where Stripe or PayPal is available."*

## Relevance to indelible

- **The baseline cost of money coming in.** *Ours, computed from claims 1 and 2:* on the Standard plan at its lowest platform fee, with a Stripe card payment, a **$10 gift loses about $0.82 (8.2%)** and a **$25 gift about $1.59 (6.4%)**. The fixed 30¢ is what makes small amounts expensive. **ACH at 0.8% is far cheaper** where donors can use it. A fiscal sponsor's own fee (4% to 15%, [[fiscal-sponsorship-and-charitable-class-2026]]) comes on top.
- **It does not carry money back out.** Shares going to members need a separate rail ([[interledger-open-payments-rafiki-2026]] and the options in deliverable 5).
- **Dependence**: one platform and two processors, in the processors' currencies (claim 5). That is the single-company dependence CoBuild's area H asks to reduce, though it is mature, regulated and familiar to donors.

## Open questions

- Stripe's and PayPal's own nonprofit fee pages, and Stripe's payout and Connect pricing for sending money out, unread.
