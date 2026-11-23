---
node: credit-contributor-role-taxonomy-2022
cluster: consent-and-contribution
themes: [capture-provenance, standards-bodies]
status: analyzed
title: "CRediT, the Contributor Role Taxonomy (ANSI/NISO standard, 2022): the resource hub and its implementation guidance"
author: National Information Standards Organization (NISO)
url: https://credit.niso.org/
source_type: org-site
date_published: unknown
date_captured: 2026-11-21
epistemic_status: "**Primary: NISO's CRediT resource hub, fetched 21 November 2026: the home page (sha256 prefix 163957c09ac5f3ed) and 'Implementing CRediT' (e5e02f0bcf0910ce), main content read in full.** **The standard document itself (ANSI/NISO Z39.104-2022) was not read**; the pages state its approval and license. The pages carry no date. Quotations machine-checked against the extracted texts."
relevance: "PC-64 area B (how to credit data that a group creates together): a standard, machine-readable way to say who contributed what kind of work, without ranking or apportioning."
parents: []
children: []
cite_authors: "National Information Standards Organization"
cite_year: 2022
cite_title: "CRediT: Contributor role taxonomy"
cite_container: "NISO CRediT resource hub"
cite_publisher: "National Information Standards Organization"
cite_identifier: "ANSI/NISO Z39.104-2022"
cite_url: "https://credit.niso.org/"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# CRediT: crediting contributions by role

## Summary

**CRediT is a fourteen-role taxonomy for saying who did what on a research output**, approved as an ANSI/NISO standard in 2022, licensed CC BY 4.0 and built into major manuscript systems; Crossref is adding it to its metadata in 2026. **It names kinds of contribution, lets several people share a role and one person hold several, and says plainly that it does not decide authorship.** It does not weigh or apportion contributions.

## Key claims (with quotes)

**1. What it is.** *"CRediT is a community-owned taxonomy of 14 contributor roles designed to represent the key types of contributions typically made to research outputs, including journal articles."* *"Approved in 2022 as an ANSI/NISO standard and licensed for permissive reuse ( CC-BY 4.0 )"*.

**2. The roles.** *"Conceptualization Data curation Formal analysis Funding acquisition Investigation Methodology Project administration Resources Software Supervision Validation Visualization Writing – original draft Writing – review & editing"* (as listed on the hub).

**3. Many-to-many.** *"Individuals can have several roles"*; *"The same role can be assigned to multiple individuals"*; *"Some roles won’t apply"*.

**4. Agree roles in advance.** *"best practice is always to ensure that there is clarity of roles at the beginning and throughout a research project. This will help to speed things up and avoid confusion and potential disputes"*.

**5. Description, not authorship or weight.** *"CRediT is not designed to determine authorship but to provide more information about the specific contributions of authors."*

**6. Machine-readable, with stable identifiers.** *"it is important to make CRediT information machine readable"*; each role has a published identifier (for example, Data curation *"f93e0f44-f2a4-4ea1-824a-4e0853b05c9d"*). *"Crossref are adding CRediT to their metadata schema for publishers in 2026"*.

## Relevance to indelible

- **For CoBuild's question on crediting group-created data, CRediT is a working pattern to adapt**: record each contributor's kind of contribution (collected the field data, curated it, supervised, provided resources) against the shared output, with machine-readable role identifiers. **It fits PROV's attribution** ([[w3c-prov-data-model-2013]]): CRediT names the role, PROV links the agent to the entity.
- **Its roles are for research outputs.** CoBuild's contributions (an RSVP, a map listing, field data from a food project, a household's energy readings) need **roles of their own, agreed with the community in advance** (claim 4), which is also FAO's and CARE's point about who defines the terms.
- **Claim 5 marks the boundary with link 5 (return).** CRediT says who did what; it deliberately does not say how much each was worth. **Apportioning value is areas C and E**, and should not be read into a role list.
- **Lemma's own practice touches this:** the corpus records conception under a named person. A role taxonomy is the public, non-patent face of the same discipline.

## Open questions

- Has CRediT, or a role taxonomy like it, been adapted for community data or citizen science?
- The standard document (Z39.104-2022) itself, unread.

## Child links to follow

- ANSI/NISO Z39.104-2022.
- Contributor Role Ontology (an extension of CRediT), if relevant.
