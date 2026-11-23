---
node: hubspot-marketing-contacts-and-history-2026
cluster: consent-and-contribution
themes: [market-demand, privacy]
status: analyzed
title: "HubSpot, the reference CRM CoBuild names, read in its own knowledge base: per-contact billing by 'marketing contacts', automatic tier upgrades, and capped property history"
author: HubSpot
url: https://knowledge.hubspot.com/account/understand-marketing-contacts-billing
source_type: org-site
date_published: "pages last updated 8 September, 12 November and 19 November 2026"
date_captured: 2026-11-22
epistemic_status: "**Primary: HubSpot's own Knowledge Base, fetched 21 November 2026.** Read in full (article text): 'Understand marketing contacts billing' (last updated 19 November 2026; sha256 prefix 8dff1dbc727daf07) and 'Export property history' (8 September 2026; e6c3546f155c07db); 'Understand marketing contacts' (12 November 2026; dd7c5717f97fa130) read at its opening. **HubSpot's product features (forms, workflows, pipelines and so on) were not read here**; CoBuild's own Hub design document holds its list of building blocks. **Pricing figures were not read.** A vendor describing its own product. Quotations machine-checked against the extracted texts."
relevance: "PC-64 area J (where current CRMs extract value from, or lock in, the people whose data they hold: CoBuild names per-contact pricing and exports that drop history)."
parents: [open-source-crms-2026]
children: []
cite_authors: "HubSpot"
cite_year: 2026
cite_date: "2026, November 19"
cite_title: "Understand marketing contacts billing"
cite_container: "HubSpot Knowledge Base"
cite_publisher: "HubSpot"
cite_url: "https://knowledge.hubspot.com/account/understand-marketing-contacts-billing"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# HubSpot: pricing by the people you reach, and history with a ceiling

## Summary

**HubSpot's Marketing Hub prices by "marketing contacts": the people an organization engages through its marketing tools each month.** **Crossing a tier by one contact triggers an automatic upgrade that cannot be prevented once the limit is exceeded and is not reversed until renewal.** Separately, **property history is kept to a fixed number of revisions** (45 for contacts, 20 for other objects). **These are two of the lock-in patterns CoBuild named, confirmed in the vendor's own words.**

## Key claims (with quotes)

**1. Pricing by the people reached.** *"Only marketing contacts count toward your contact tier and impact the cost of your subscription."* *"Your contact tier determines the cost of your HubSpot subscription."*

**2. One contact over, and the tier goes up.** *"If you exceed your current tier by even one marketing contact, you’ll be upgraded to the next contact tier."* *"contact tier upgrades occur automatically and cannot be prevented once the limit is exceeded."*

**3. No downgrade until renewal.** *"You are billed for the higher contact tier until your subscription's next renewal date, even if your marketing contact count later drops. HubSpot doesn't downgrade contact tiers mid-term. Downgrades can only happen at renewal."*

**4. Automated features can add billable contacts.** To stop *"imports and automated features (e.g., workflows, forms, and chatflows) from setting additional contacts as marketing, set a maximum number of marketing contacts."*

**5. History is capped.** *"the limit on the number of revisions saved in each property's history is based on the object."* *"Contact properties: up to 45 revisions. Company, deal, ticket, and custom object properties: up to 20 revisions."*

**6. History can be exported, with its source.** The export includes *"the property's current and historical values, and when the values were updated"*, and optionally *"which user or tool triggered the update"*.

## Relevance to indelible

- **Claims 1 to 4 show the pricing pattern CoBuild wants to escape: cost rises with the number of people an organization serves.** For a community organization whose purpose is to reach more people, **that is a tax on the mission**, and the automatic, irreversible upgrade (claims 2 and 3) shifts the risk to the organization. Self-hosted AGPL software ([[open-source-crms-2026]]) has no per-contact charge.
- **Claim 5 bears directly on CoBuild's chain.** A contact's consent status, if stored as a property, **keeps only its last 45 changes**; older states are lost. **The GDPR rule that past use is judged against the consent in force at the time** ([[edpb-guidelines-consent-gdpr-2020]]) **needs a consent history that is never truncated.** An append-only consent event log (ISO 27560's events section, [[pandit-iso-27560-consent-records-dpv-2024]]) is the design that meets it.
- **Claim 6 is the good practice to keep**: every change records when and by whom or by which tool. **The Hub should keep that and drop the cap.**
- **This node does not show HubSpot as worse than its peers**: commercial competitors' pricing and history limits were not read. **It confirms the two patterns CoBuild named, at the reference vendor.**

## Open questions

- HubSpot's building blocks as documented (CoBuild's list for deliverable 8), from the knowledge base.
- Whether HubSpot's export of a contact includes full consent and subscription history.

## Child links to follow

- HubSpot Knowledge Base, "Export contact data" and "Export your records".
- HubSpot Knowledge Base on subscription types and email consent (legal basis for processing).

```refs
- key: hubspot-export-property-history-2026
  authors: HubSpot
  title: Export property history
  year: 2026
  publisher: HubSpot Knowledge Base
  url: https://knowledge.hubspot.com/properties/export-property-history
  type: webpage
  status: agent-verified
- key: hubspot-understand-marketing-contacts-2026
  authors: HubSpot
  title: Understand marketing contacts
  year: 2026
  publisher: HubSpot Knowledge Base
  url: https://knowledge.hubspot.com/records/marketing-contacts
  type: webpage
  status: agent-verified
```
