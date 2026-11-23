---
node: listmonk-mautic-email-automation-2026
cluster: consent-and-contribution
themes: [software-licensing, privacy]
status: analyzed
title: "Self-hosted email and marketing automation CoBuild names, read in their own repositories: Listmonk (newsletters and mailing lists, AGPL-3.0) and Mautic (marketing automation, GPL-3.0)"
author: "listmonk contributors (Kailash Nadh); the Mautic community"
url: https://github.com/knadh/listmonk
source_type: org-site
date_published: "repositories as of 21 November 2026"
date_captured: 2026-11-22
epistemic_status: "**Primary: each project's own repository, fetched 21 November 2026.** Read in full: listmonk's README (sha256 prefix e3592dcea7270590) and Mautic's README opening through 'Using Mautic' (55dd0ce6b549ccef); Mautic's LICENSE.txt opening (7f2d9f57ab32b85d). Repository metadata from the GitHub API the same day (listmonk: AGPL-3.0, last push 15 November 2026; Mautic: license not identified by GitHub, last push 20 November 2026). **Documentation, features and code were not read; neither README was read for how mail is actually delivered** (which sending service each relies on). Quotations machine-checked against the fetched files."
relevance: "PC-64 area J (email and automation building blocks to build on) and area I (email delivery, the one service most organizations still rent)."
parents: [open-source-crms-2026]
children: []
cite_authors: "listmonk contributors; Mautic community"
cite_year: 2026
cite_title: "listmonk and Mautic [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/knadh/listmonk"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Listmonk and Mautic: self-hosted email and automation

## Summary

**Listmonk is a small, single-binary newsletter and mailing-list manager on PostgreSQL, licensed AGPL-3.0.** **Mautic is a full marketing-automation platform, licensed GPL-3.0 or later**, which describes itself as privacy-focused and free of vendor lock-in. **Both replace the rented software; neither README read says they replace the rented sending**: mail still leaves through some delivery service, which is CoBuild's area I question.

## Key claims (with quotes)

**1. Listmonk.** *"listmonk is a standalone, self-hosted, newsletter and mailing list manager. It is fast, feature-rich, and packed into a single binary. It uses a PostgreSQL database as its data store."* *"listmonk is free and open source software licensed under AGPLv3."*

**2. Mautic, what it is.** *"Mautic is the world’s largest open source marketing automation project."* Its vision: *"to be the most privacy-focused, accessible and extendable marketing automation product on the market, giving everyone the power to understand, manage and grow their business or organization while respecting and safeguarding the privacy of their end users."*

**3. Mautic's claims against lock-in.** *"Use your own database and own your data"*; *"No vendor lock-in - switch or modify at will"*; *"Unlimited segmentation and automation"*.

**4. Mautic's license.** *"This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version."*

## Relevance to indelible

- **These cover two of HubSpot's building blocks CoBuild lists** (marketing email; segments and automated workflows) with software CoBuild can own. **Listmonk is the lighter choice for a small organization; Mautic covers automation.**
- **License difference worth noting:** Mautic is GPL-3.0, not AGPL. **GPL's obligation to share source is triggered by distribution, not by running the software as a network service**, so a hosted, modified Mautic need not publish its changes. CoBuild plans to publish anyway; the AGPL projects make that an obligation.
- **Mautic's claims (claim 3) are its own.** Self-hosting removes the vendor from holding the data; **it does not by itself give contributors ownership, consent records or return**, which remain CoBuild's layer to build.
- **Email tracking is a consent question.** Marketing automation usually tracks opens and clicks. **Under the consent model in this cluster, tracking is a purpose a contributor consents to or not**, and the default should be off (GDPR Article 25; [[montana-consumer-data-privacy-act-2025]]).
- **Area I, email delivery, is still open**: self-hosting the list manager leaves the sending reputation problem CoBuild named, which these READMEs do not address.

## Open questions

- How each delivers mail (own SMTP server, or a relay such as a commercial sending service), and what that costs and exposes.
- Whether open and click tracking can be switched off per contributor in each.

## Child links to follow

- listmonk.app documentation; Mautic documentation.
- Cooperative or shared-reputation email sending (area I), not yet searched.

```refs
- key: mautic-readme-2026
  authors: Mautic community
  title: Mautic: Open source marketing automation software [Computer software]
  year: 2026
  publisher: GitHub
  url: https://github.com/mautic/mautic
  type: webpage
  status: agent-verified
```
