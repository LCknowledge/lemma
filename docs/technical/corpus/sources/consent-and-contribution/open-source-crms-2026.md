---
node: open-source-crms-2026
cluster: consent-and-contribution
themes: [software-licensing, privacy]
status: analyzed
title: "Open-source CRMs CoBuild names, read in their own repositories: CiviCRM (for nonprofits), SuiteCRM, EspoCRM and Twenty; what each is, its license, and who maintains it"
author: "CiviCRM LLC (CiviCRM); SuiteCRM Ltd (SuiteCRM); EspoCRM; Twenty.com, PBC (Twenty)"
url: https://github.com/civicrm/civicrm-core
source_type: org-site
date_published: "repositories as of 21 to 22 November 2026"
date_captured: 2026-11-22
epistemic_status: "**Primary: each project's own repository, fetched 21 November 2026.** Read in full: the READMEs of civicrm/civicrm-core (sha256 prefix b69bd417b5587b83), salesagility/SuiteCRM at `master` (2dde96d9c0765aa0), espocrm/espocrm (7e3594c47d68d841) and twentyhq/twenty at `main` (e2b6ecb64f6c2818); SuiteCRM's LICENSE.txt opening (479c172a4f4ec633); **Twenty's LICENSE file, its opening and its closing commercial license in full** (caece25ff05e7058). Repository metadata (license as GitHub reports it, last push) from the GitHub API the same day. **Feature lists, documentation sites and code were not read**; this node records what each project says it is and how it is licensed, not how well it works. **Whether any of these implements HubSpot's building blocks well (CoBuild's question) is not answered here.** Quotations machine-checked against the fetched files."
relevance: "PC-64 area J (which open-source CRMs CoBuild could build on) and area I (build or adopt): licenses decide what CoBuild may build, publish and share as an open protocol."
parents: []
children: []
cite_authors: "CiviCRM LLC; SuiteCRM Ltd; EspoCRM; Twenty.com, PBC"
cite_year: 2026
cite_title: "CiviCRM, SuiteCRM, EspoCRM and Twenty [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/civicrm/civicrm-core"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Four open-source CRMs, read in their own repositories

## Summary

**All four are self-hostable, and three are AGPL-3.0 throughout. Twenty is not**: most of it is AGPL-3.0, some packages are MIT, and **files marked `@license Enterprise` are under a commercial license that requires a paid subscription for production use and claims ownership of any modifications.** **CiviCRM is the only one built for nonprofits and advocacy.** SuiteCRM 7 is the mature line; its maintainers say SuiteCRM 8 is not yet feature-complete.

## Key claims (with quotes)

**1. CiviCRM: built for nonprofits, AGPL-3.0.** *"CiviCRM is a constituent relationship management system designed to meet the needs of advocacy, non-profit and non-governmental groups. It is an open source project, licensed under GNU AGPL 3, and coordinated by CiviCRM LLC."* It runs *"as a Standalone PHP web application, and as a module that runs within the Backdrop, Drupal, Joomla, and WordPress content management systems."*

**2. SuiteCRM: mature line 7, line 8 not yet complete, AGPL-3.0.** *"SuiteCRM 7 is a mature and stable CRM with a large community and regular releases"*. *"At the time of writing, SuiteCRM 8 is in the levelling up phase and not yet as feature complete."* Its vision includes *"giving users full control of their data and freedom to own and customise their business solution."* Its LICENSE.txt is the *"GNU AFFERO GENERAL PUBLIC LICENSE"*, *"Version 3, 19 November 2007"*.

**3. EspoCRM: general-purpose, REST API.** EspoCRM *"is a free, open-source CRM platform designed to help organizations build and maintain strong customer relationships."* (the README's first sentence; the name is a link there) *"EspoCRM is a web application with a frontend designed as a single-page application and a REST API backend written in PHP."* GitHub reports its license as AGPL-3.0.

**4. Twenty: mostly AGPL, with enterprise files under a commercial license.** *"This project is mostly licensed under the GNU Affero General Public License v3.0 (AGPLv3) as described below, with two qualifications"*. *"Certain files are licensed under a commercial license. These files are clearly marked with the following comment at the top of the file: /* @license Enterprise */"*.

**5. Twenty's commercial terms.** Those files *"may only be used in production, if you (and any entity that you represent) have agreed to, and are in compliance with, the Terms available at https://twenty.com/legal/terms"* and *"have a valid Twenty Enterprise Edition subscription for the correct number of hosts and seats"*. On changes: *"You agree that Twenty and/or its licensors (as applicable) retain all right, title and interest in and to all such modifications and/or patches"*.

**6. Twenty positions itself for code and agents.** *"Twenty is the CRM you build, ship, and version like the rest of your stack."* Its README offers agent skills for coding assistants.

## Relevance to indelible

- **The same lesson as thread 1's reconstruction licenses: a repository's headline license is not its whole license** (`corpus/syntheses/THREAD_1_RECONSTRUCTION_LICENSES.md`). **Twenty is described as open source and is mostly AGPL, but its enterprise files are proprietary, require per-seat subscriptions in production, and assign ownership of modifications to the vendor.** For CoBuild, which wants to publish an open protocol any community can use free, **building on those files would contradict the request.**
- **AGPL-3.0 (CiviCRM, SuiteCRM, EspoCRM, most of Twenty) suits CoBuild's aim**: anyone running a modified version as a network service must offer its source to users. **That keeps a Hub built on them open by obligation, not only by intention.** It also means CoBuild's own changes must be published, which matches its stated plan.
- **CiviCRM is the natural first candidate**: built for nonprofits and advocacy, with donations and memberships in its domain (the README says nonprofit; its feature set is unread). **Per-contact pricing does not arise** with self-hosted AGPL software, which answers part of CoBuild's lock-in question.
- **None of the four READMEs describes consent records, contributor ownership or return of value.** **The ownership layer CoBuild wants is not in any of them**; it would be built alongside, from the consent and provenance standards in this cluster.

## Open questions

- Feature coverage against HubSpot's building blocks (deliverable 8), per project, from their documentation.
- Which Twenty features sit in enterprise-licensed files.
- Maintenance health beyond the last push date (contributors, releases, security response).

## Child links to follow

- CiviCRM documentation (docs.civicrm.org): CiviMember, CiviContribute, CiviMail.
- SuiteCRM 8 (SuiteCRM-Core) status.
- Twenty's legal terms (twenty.com/legal/terms).

```refs
- key: suitecrm-readme-2026
  authors: SuiteCRM Ltd
  title: SuiteCRM 7 [Computer software]
  year: 2026
  publisher: GitHub
  url: https://github.com/salesagility/SuiteCRM
  type: webpage
  status: agent-verified
- key: espocrm-readme-2026
  authors: EspoCRM
  title: EspoCRM [Computer software]
  year: 2026
  publisher: GitHub
  url: https://github.com/espocrm/espocrm
  type: webpage
  status: agent-verified
- key: twenty-crm-license-2026
  authors: Twenty.com, PBC
  title: Twenty LICENSE [Computer software license]
  year: 2026
  publisher: GitHub
  url: https://github.com/twentyhq/twenty/blob/main/LICENSE
  type: webpage
  status: agent-verified
```
