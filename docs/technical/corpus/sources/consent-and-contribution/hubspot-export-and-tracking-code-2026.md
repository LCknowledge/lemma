---
node: hubspot-export-and-tracking-code-2026
cluster: consent-and-contribution
themes: [market-demand, privacy]
status: analyzed
title: "HubSpot Knowledge Base: Export your records (updated 12 November 2026) and Install the HubSpot tracking code (updated 20 October 2026)"
author: HubSpot
url: https://knowledge.hubspot.com/import-and-export/export-records
source_type: org-site
date_published: 2026-11-12
date_captured: 2026-11-23
epistemic_status: "**Primary: two HubSpot knowledge-base articles, fetched 23 November 2026, read in full as page text.** (1) *Export your records* (sha256 prefix 11d4d1d4518e010a). (2) *Install the HubSpot tracking code* (7bda42692d1d6943). The linked article on what the tracking code collects, and the account setting for data sharing, were not opened; the page on viewing and exporting property history returned 404. Vendor statements. Quotations machine-checked against the extracted texts."
relevance: "PC-64 area J and deliverable 8: two of the lock-in and value-extraction patterns CoBuild named (exports that drop history; tracking scripts), in the reference vendor's own words."
parents: [hubspot-marketing-contacts-and-history-2026]
children: []
cite_authors: "HubSpot"
cite_year: 2026
cite_date: "2026, November 12"
cite_title: "Export your records"
cite_container: "HubSpot Knowledge Base"
cite_url: "https://knowledge.hubspot.com/import-and-export/export-records"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# HubSpot: what an export carries, and what the tracking code feeds

## Summary

**A HubSpot record export carries each record's current values and its associations, not its history**; activities such as calls and notes have to be exported by other routes. **The HubSpot tracking code, installed on a customer's website, collects visitors' data, and HubSpot uses some of it to improve its own products, including its "Breeze Intelligence commercial dataset", unless the customer turns data sharing off.** These are two of the patterns CoBuild asked about: exports that drop history, and tracking scripts that extract value from the people a CRM holds.

## Key claims (with quotes)

**1. Exports carry the present.** Exporting records *"downloads their current property values and associations."* *"If you want to export contact activities (e.g., calls, notes) instead, you can: Export individual contact data . Export certain activity reports . Use the engagements API ."* (Quoted with the extraction's spacing.)

**2. Limits on associations.** By default an export includes *"up to 1,000 associated record ID values per association column"*.

**3. What the tracking code does.** *"The HubSpot tracking code is unique to each HubSpot account and allows HubSpot to monitor your website traffic"*. *"If you use the HubSpot tracking code , your visitors' data is collected and used to monitor your website traffic."*

**4. Visitors' data feeds HubSpot's own dataset.** *"HubSpot also uses certain data collected from the HubSpot tracking code to improve Hubspot's products and services, including the Breeze Intelligence commercial dataset. You can turn off data sharing with HubSpot for your account by navigating to your account settings."*

## Relevance to indelible

- **Claim 1 confirms "exports that drop history" at the reference vendor.** With history kept to 45 revisions for a contact ([[hubspot-marketing-contacts-and-history-2026]]), **an organization leaving HubSpot takes its contacts' present state, not the record of how consent and engagement changed.** For CoBuild's chain, where past use is judged against the consent in force at the time ([[edpb-guidelines-consent-gdpr-2020]]), **that history is the part that matters.** The Hub's export should be the full append-only record, in an open format. R1's reading.
- **Claim 4 is value extraction in the vendor's own words**: visitors to a customer's website contribute data to a commercial dataset the vendor sells, by default. **The people affected are the customer's visitors, who never dealt with HubSpot.** In CoBuild's terms, that is contribution without consent and without return. **The Hub should run no third-party tracking code, and its own analytics should be consented, first-party and minimal.** R1's reading.
- **These are statements about one vendor**; other commercial CRMs were not read.

## Open questions

- HubSpot's article on the data its tracking code collects, and the default state of the data-sharing setting; not opened.
- Whether HubSpot's individual contact export includes property history; the property history page returned 404.
