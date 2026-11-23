---
node: gmail-sender-guidelines-shared-reputation-2026
cluster: consent-and-contribution
themes: [applied-stack, standards-bodies]
status: analyzed
title: "Email delivery for a community organization: Google's Gmail sender guidelines (requirements since February 2024, shared IP reputation) and May First, a member-run technology cooperative"
author: "Google; May First Movement Technology"
url: https://support.google.com/a/answer/81126?hl=en
source_type: org-site
date_published: "Gmail guidelines current at capture (requirements effective 1 February 2024)"
date_captured: 2026-11-22
epistemic_status: "**Primary: Google's Email sender guidelines (sha256 prefix d7ad3890c2327251), read through the requirements for all senders and for 5,000+ messages a day, the authentication section, and the shared IP addresses and subscription sections; and May First's About page (c894acf5eb3c62ad), read in full (about 120 words), both fetched 22 November 2026.** **May First's deliverability wiki is behind an anti-bot challenge and was not read**; its bulk-sending arrangements are known here only from a search snippet and are not relied on. **Also read: Yahoo's Sender Requirements & Recommendations (d5e623f2cf4a3a71), through its requirements and additional recommendations; Microsoft's Outlook announcement for high-volume senders (418c5554b648580d), at its requirements, its update on rejection, and its FAQ; and mail.coop's home page (ba6a5780c3a68e8c), read in full.** **A search for a cooperative bulk-sending service for nonprofits found none**; one search is not proof of absence. Quotations machine-checked against the extracted texts."
relevance: "PC-64 area I (email delivery, the one service almost every organization still rents: do cooperative or shared-reputation sending models exist, and could community organizations run one together?)."
parents: [listmonk-mautic-email-automation-2026]
children: []
cite_authors: "Google"
cite_year: 2026
cite_title: "Email sender guidelines"
cite_container: "Google Workspace Admin Help"
cite_url: "https://support.google.com/a/answer/81126?hl=en"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Sending email together: what Gmail requires, and why a shared pool is only as good as its rules

## Summary

**Since February 2024, Gmail requires every sender to authenticate (SPF or DKIM), keep reported spam below 0.3%, and, for bulk senders, publish DMARC and offer one-click unsubscribe.** **Gmail also states the principle behind any sending cooperative: on a shared IP address, every sender's behavior affects every other sender's reputation.** May First is a working example of a democratically run, member-owned technology cooperative serving movement organizations. **A community email cooperative is technically feasible; its hard part is governance**, since one member's bad list can harm all.

## Key claims (with quotes)

**1. Requirements for all senders.** *"Starting February 1, 2024, all email senders who send email to Gmail accounts must meet the requirements in this section."* Among them: *"Set up SPF or DKIM email authentication for your sending domains."* and *"Keep spam rates reported in"* Postmaster Tools *"below 0.3%."*

**2. Bulk senders.** Those sending more than 5,000 messages a day must also *"Set up DMARC email authentication for your sending domain."* *"Marketing messages and subscribed messages must support one-click unsubscribe, and include a clearly visible unsubscribe link in the message body."*

**3. Shared reputation.** *"A shared IP address is an IP address used by more than one email sender. The activity of any senders using a shared IP address affects the reputation of all senders for that shared IP address."*

**4. Consent is the deliverability rule.** *"If you manage mailing lists or other email subscriptions, you should send email only to people who want to get messages from you."*

**6. Yahoo: the same floor, plus speed and confirmation.** Bulk senders must *"Honor unsubscribes within 2 days"*; Yahoo recommends confirmed opt-in: *"When users subscribe to your mailing list, send them an email asking them to click to confirm their opt-in."* And: *"Following these recommendations should provide senders with a consistent reputation for their domain, regardless of which IP mail is sent from."*

**7. Microsoft: rejection for large senders.** *"For domains sending over 5,000 emails per day, Outlook will soon require compliance with SPF, DKIM, DMARC."* Microsoft later decided *"to reject messages that don't pass the required authentication requirements detailed above."* For smaller senders: *"While enforcement first targets large senders, all senders benefit from these best practices."*

**5. A cooperative that exists.** May First describes itself: *"We are a democratically run non-profit binational cooperative of movement organizations and activists."* *"Every year our membership votes."*

**8. Cooperative mailboxes exist; cooperative bulk sending was not found.** mail.coop is *"Cooperatively owned and run"* and *"was created as part of the Innovation.coop initiative by three tech worker cooperatives"*; its plans are personal and small-organization mailboxes, not list sending.

## Relevance to indelible

- **A shared sending pool is how small senders get good reputation they could not build alone, and how one bad sender ruins it for all** (claim 3). **For CoBuild's question, the answer is yes, community organizations could run one together, provided membership comes with enforced rules**: consent-only lists, a spam-rate ceiling below Gmail's 0.3%, removal of members who breach it. That is R1's synthesis.
- **Claim 4 makes the consent chain a deliverability asset**: the Hub's consent records ([[pandit-iso-27560-consent-records-dpv-2024]]) are exactly what lets a cooperative prove its members mail only people who asked. **Consent and deliverability are the same discipline.**
- **The technical floor is modest and open**: SPF, DKIM, DMARC and one-click unsubscribe can be run with the open-source tools already in the corpus ([[listmonk-mautic-email-automation-2026]]). **The hard parts are IP reputation warm-up, abuse handling and someone on call**, which is why most organizations rent.
- **Claim 6 shifts the cooperative's design**: reputation now attaches to each sender's own authenticated domain as well as to the IP. **A sending cooperative can share infrastructure and abuse handling while each member builds its own domain reputation**, which limits how much one member's bad list harms the rest. R1's reading.
- **The three largest mailbox providers now agree on one floor** (claims 1, 2, 6, 7): authentication, spam under 0.3%, one-click unsubscribe honored within 2 days. **That floor is the Hub's email requirement regardless of build or buy.**
- **May First (claim 5) shows the organizational form works for technology services**; whether it runs shared bulk sending, and on what terms, is in the wiki R1 could not read.

## Open questions

- May First's bulk-sending terms and limits (wiki blocked).
- Whether any cooperative or shared-reputation bulk-sending pool for nonprofits exists; one extended search found none (claim 8). **If none exists, this is a real gap CoBuild could help fill with partners**, as the request asks.

## Child links to follow

- Gmail Email sender guidelines FAQ; Google Postmaster Tools.
- RFC 7489 (DMARC); RFC 8058 (one-click unsubscribe).

```refs
- key: mail-coop-2026
  authors: mail.coop
  title: The cooperative email provider
  year: 2026
  publisher: mail.coop
  url: https://mail.coop/
  type: webpage
  status: agent-verified
- key: yahoo-sender-requirements-2026
  authors: Yahoo
  title: Sender requirements & recommendations
  year: 2026
  publisher: Yahoo Sender Hub
  url: https://senders.yahooinc.com/best-practices/
  type: webpage
  status: agent-verified
- key: microsoft-outlook-high-volume-senders-2025
  authors: Microsoft
  title: Strengthening email ecosystem: Outlook's new requirements for high-volume senders
  year: 2025
  publisher: Microsoft Tech Community
  url: https://techcommunity.microsoft.com/blog/outlook/strengthening-email-security-outlook-new-requirements-for-high-volume-senders/4399730
  type: webpage
  status: agent-verified
- key: mayfirst-about-2026
  authors: May First Movement Technology
  title: About
  year: 2026
  publisher: May First Movement Technology
  url: https://mayfirst.coop/en/about/
  type: webpage
  status: agent-verified
```
