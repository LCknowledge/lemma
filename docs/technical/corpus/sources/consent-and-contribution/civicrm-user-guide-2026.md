---
node: civicrm-user-guide-2026
cluster: consent-and-contribution
themes: [applied-stack]
status: analyzed
title: "CiviCRM User Guide (latest edition, as fetched 23 November 2026): its table of contents as a map of what CiviCRM implements"
author: CiviCRM community (Documentation Working Group)
url: https://docs.civicrm.org/user/en/latest/
source_type: org-site
date_published: 2026
date_captured: 2026-11-23
epistemic_status: "**Primary: the CiviCRM User Guide's home page and full table of contents, fetched 23 November 2026 (sha256 prefix e7a5ee5b402990f8), read in full.** **Only the table of contents and the home page were read**, not the chapters: a chapter title shows that the guide documents a feature, not how well it works. The guide is written by CiviCRM's own community. No feature was tested. Quotations machine-checked against the extracted text."
relevance: "PC-64 area J and deliverable 8: which of HubSpot's building blocks CiviCRM implements, from its own documentation."
parents: [open-source-crms-2026]
children: []
cite_authors: "CiviCRM"
cite_year: 2026
cite_title: "CiviCRM user guide"
cite_container: "CiviCRM Documentation"
cite_url: "https://docs.civicrm.org/user/en/latest/"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# CiviCRM User Guide

## Summary

**The user guide documents, as chapters, almost every building block CoBuild listed from HubSpot**:
- contacts, relationships, groups, tags and smart groups;
- custom fields and profiles;
- activities;
- a form builder;
- searching and reporting (SearchKit, CiviReport);
- dashboards;
- mass email (CiviMail, including A/B testing and list health);
- SMS;
- contributions, pledges, events, memberships, campaigns, surveys and petitions;
- case management and grants;
- import and export;
- permissions and access control;
- logging and translation.

**It has no chapter on deal pipelines, appointment booking or AI**, and none on consent records or contributor ownership.

## Key claims (with quotes)

**1. Scope.** *"This guide is for CiviCRM users and covers all the functionality available through CiviCRM's web-based interface."*

**2. Chapters that map to CoBuild's building blocks** (from the table of contents, read as text):
- **Records and fields:** *"Contacts Groups and tags Smart groups Activities Relationships Creating Custom Fields Profiles"*.
- **Mail:** *"What is CiviMail?"*, *"Maintaining Healthy Email Lists"*, *"CiviMail A/B Testing"*.
- **Membership and events:** *"What is CiviMember?"*, *"What is CiviEvent?"*.
- **Fundraising:** *"What is CiviContribute?"*, *"Payment processors"*.
- **Forms:** *"What is FormBuilder?"*.
- **Searching and reporting:** *"Introduction to SearchKit"*, *"What is CiviReport?"*.
- **Dashboards:** *"Menu, dashboard and dashlets"*.
- **Data in and out:** *"Importing and exporting data Importing Exporting"*.
- **Permissions:** *"Permissions and access control"*.
- **Logging:** *"Logging"*.
- **Cases and grants:** *"What is CiviCase?"*, *"What is CiviGrant?"*.

**3. Written in the open.** *"This guide is collaboratively written by the CiviCRM community, with facilitation from the Documentation Working Group."*

## Relevance to indelible

- **CiviCRM covers more of CoBuild's list than any other open-source CRM read**, including what a community organization needs and HubSpot sells separately: membership, events, donations, surveys and petitions. **That supports it as the first base to evaluate** ([[open-source-crms-2026]]), on documentation, not on use.
- **Smart groups are segments; scheduled reminders and CiviCase activities are the nearest documented forms of automated workflows and tasks.** Whether CiviCRM has a general workflow engine comparable to HubSpot's is not shown by the contents. R1's reading.
- **Logging (claim 2) is a start toward the append-only record**, but a change log the administrator controls is not tamper-evident ([[pandit-iso-27560-consent-records-dpv-2024]], claim 6).
- **No consent-record, ownership or return chapter**: the ownership layer is still CoBuild's to build beside it.

## Open questions

- The Logging, Permissions, Export and CiviMail chapters themselves; whether export includes history; whether open and click tracking can be off per contact.
- Extensions for booking, pipelines and workflows (CiviRules is a known lead, not read).
