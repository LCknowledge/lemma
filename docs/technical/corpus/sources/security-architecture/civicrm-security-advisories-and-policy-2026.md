---
node: civicrm-security-advisories-and-policy-2026
cluster: security-architecture
themes: [threat-models, software-licensing]
status: analyzed
title: "CiviCRM's security advisories (2013 to November 2026) and security policy: 7 to 24 advisories a year until 2025, then 81 in 2026, mostly access bypass in its Form Builder; releases on the first or third Wednesday, for supported versions only"
author: "CiviCRM"
url: https://civicrm.org/advisory
source_type: org-site
date_published: "advisory list current at capture (latest 18 November 2026); policy page undated"
date_captured: 2026-11-30
epistemic_status: "**Primary: CiviCRM's *Security Advisories* list, read across its pages (first page sha256 prefix e159846249128aa2; pages 1 to 12 fetched), and its *Security Policy & Announcements* page (b5fad3e54a1441f0), read in full.** **Counts per year are R1's**, the highest advisory number seen for each year, which matched the number of distinct advisories seen in every year but 2020 (19 numbered, 18 seen). **Severity, affected versions and reporters were not read** (they sit on each advisory's own page). **Why 2026 has ten times the usual count is not stated on the pages read**; it was not established whether a new audit, automated tooling or the Form Builder's growth explains it. Quotations machine-checked against the extracted text."
relevance: "PC-65 question 4: evidence on mature adopted software (CiviCRM) for security and upkeep, against a small custom back end."
parents: []
children: []
cite_authors: "CiviCRM"
cite_year: 2026
cite_title: "Security advisories"
cite_container: "CiviCRM"
cite_url: "https://civicrm.org/advisory"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# CiviCRM publishes its flaws on a schedule, and in 2026 it published many

## Summary

**CiviCRM has published every security advisory since June 2013.** Counted by year (R1): 10 (2013), 6, 11, 23, 16, 7, 24, 19, 9, 7, 15, 8, 8 (2025), and **81 in 2026, 29 of them on a single day, 18 November (R1's count across the pages)**. The 18 November batch is **mostly access bypass** (users reading or changing records they were not allowed to) **in the Form Builder (Afform)**, plus cross-site scripting and an SQL injection in core. **Its policy:** security releases on the first or third Wednesday of the month, **only for supported versions**, with an email list and a reporting address. **Upkeep of a CiviCRM install means applying these releases promptly, on a schedule CiviCRM sets.**

## Key claims (with quotes)

**1. The record.** *"This page lists all security advisories since June 2013."*

**2. The kinds of flaw, from the 18 November 2026 batch.** *"Users with permission to view their own invoices could access and generate contribution invoices belonging to other contacts by supplying arbitrary contribution identifiers."* *"In APIv4, update operations on contact type facades (Individual, Organization, and Household) did not enforce contact ACL checks, allowing unauthorized users to update contact records."* *"prefill join lookups using ordinary non-autofill fields returned records belonging to other contacts, allowing unauthenticated users to access data of arbitrary contacts."* *"In CiviCRM core, user input was improperly escaped in queries handling group filters, tagsets, scheduled reminder recipient lists, and campaign filters, leading to SQL injection."*

**3. Supported versions only.** *"Security releases are made for supported versions of CiviCRM only. Previous / unsupported versions will not receive security advisories."*

**4. A fixed release rhythm.** *"Whenever there is a new security release, it will be published on the first or third Wednesday of the month."*

**5. How to report.** *"Email full details to security@civicrm.org"*; reporters are credited unless they ask for anonymity. The policy was written with reference to Drupal's and Joomla's.

## Relevance to indelible

- **Mature software is not flaw-free; it is flaw-visible.** CiviCRM's flaws are found, numbered, fixed and announced, by a security team and on a schedule (claims 1, 3, 4). **A custom back end's flaws are found by no one until an attacker or an auditor looks.** The absence of advisories for a custom stack is not evidence of safety.
- **The flaws that dominate are the ones a custom back end would face too**: access control on records and forms (claim 2). These are the Hub's riskiest areas (question 6: static analysis misses them, [[vulnerability-research-methods-2026]]).
- **The 2026 count is a warning for adopters**: a CiviCRM install needs someone to apply security releases within days, twice a month at most, and to stay on a supported version. **Its upkeep is a standing duty, not a one-time setup.**

## Open questions

- Severity of the 2026 advisories and why their number jumped.
- How quickly typical small organizations apply CiviCRM's releases (not found).
