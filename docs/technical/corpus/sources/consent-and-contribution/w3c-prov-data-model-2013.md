---
node: w3c-prov-data-model-2013
cluster: consent-and-contribution
themes: [capture-provenance, archival-science, standards-bodies]
status: analyzed
title: "PROV-DM: The PROV Data Model (W3C Recommendation, 30 April 2013); with PROV-Overview (W3C Working Group Note)"
author: "W3C Provenance Working Group (PROV-DM editors Moreau, L., & Missier, P.; PROV-Overview editors Groth, P., & Moreau, L.)"
url: https://www.w3.org/TR/prov-dm/
source_type: org-site
date_published: 2013-04-30
date_captured: 2026-11-21
epistemic_status: "**Primary: the W3C's published texts, fetched 21 November 2026.** PROV-Overview (Working Group Note; sha256 prefix fc45beed479aef76) read in full. PROV-DM (Recommendation; sha256 prefix 5c925c21bc96c285): **read the abstract and the core definitions of entity, activity, agent, derivation, attribution, delegation, collection and bundle; the detailed specification sections were not read.** **A word search of PROV-DM finds no treatment of signatures or tamper evidence**: the model describes provenance and does not secure it. PROV-DM's editors (Luc Moreau, Paolo Missier) confirmed on the fetched page. Quotations machine-checked against the extracted texts."
relevance: "PC-64 area B (recording where each piece of data came from, under which consent; crediting contributors) and deliverable 2 (the data model for the five-link chain)."
parents: []
children: []
cite_authors: "Moreau, L., & Missier, P."
cite_year: 2013
cite_date: "2013, April 30"
cite_title: "PROV-DM: The PROV data model"
cite_publisher: "World Wide Web Consortium"
cite_url: "https://www.w3.org/TR/prov-dm/"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); W3C's dated Recommendation is the referent"
cite_status: agent-verified
cite_provenance: external
---

# W3C PROV: a standard model of where data came from

## Summary

**PROV is the W3C's family of specifications for describing provenance: the entities, activities and agents involved in producing a piece of data or thing.** Its core is small: things (entities), what happened to them (activities), who was responsible (agents), and the relations between them, including derivation, attribution and delegation. **It also models the provenance of provenance**, through bundles. **It describes provenance; it does not secure it.**

## Key claims (with quotes)

**1. What provenance is for.** *"Provenance is information about entities, activities, and people involved in producing a piece of data or thing, which can be used to form assessments about its quality, reliability or trustworthiness."*

**2. The three core types.** *"An entity is a physical, digital, conceptual, or other kind of thing with some fixed aspects; entities may be real or imaginary."* *"An activity is something that occurs over a period of time and acts upon or with entities; it may include consuming, processing, transforming, modifying, relocating, using, or generating entities."* *"An agent is something that bears some form of responsibility for an activity taking place, for the existence of an entity, or for another agent's activity."*

**3. Derivation, attribution, delegation.** *"A derivation is a transformation of an entity into another, an update of an entity resulting in a new one, or the construction of a new entity based on a pre-existing entity."* *"Attribution is the ascribing of an entity to an agent."* *"Delegation is the assignment of authority and responsibility to an agent (by itself or by another agent) to carry out a specific activity as a delegate or representative, while the agent it acts on behalf of retains some responsibility for the outcome of the delegated work."*

**4. Collections.** *"A collection is an entity that provides a structure to some constituents that must themselves be entities."*

**5. Provenance of provenance.** *"A bundle is a named set of descriptions, but it is also an entity so that its provenance can be described."*

**6. What it was built to support.** The incubator group recommended *"the core concepts of identifying an object, attributing the object to person or entity, and representing processing steps; accessing provenance-related information expressed in other standards; accessing provenance; the provenance of provenance; reproducibility; versioning; representing procedures; and representing derivation."*

## Relevance to indelible

- **PROV gives CoBuild's chain a ready vocabulary.** Link 2 (contribution) is an entity attributed to an agent; link 3 (decision) is an activity that used entities; link 4 (value) is an entity derived from that activity. **"Which data informed which decision, and who decided" is a PROV graph.**
- **Delegation (claim 3) models a collective acting through representatives**, the gap found in the consent standards: an organization or a tribe as the responsible agent, a member or representative acting on its behalf, each with their own responsibility. **That is one way the Hub could record collective consent beside individual consent**, pairing PROV with the DPV consent record ([[pandit-iso-27560-consent-records-dpv-2024]]).
- **Attribution to more than one agent supports crediting data a group creates together** (area B), though PROV says nothing about how much each contributed. **Shares belong to areas C and E.**
- **PROV is a description, not a proof.** A provenance graph the organization can rewrite is an assertion by an interested party. **Signatures over bundles, or anchoring them, is the trustworthy-record step PROV leaves open**, and it is the same step the walk's capture strand works on for images and sensors.

## Open questions

- Has PROV been used for consent or contribution accounting in any community data system?
- PROV-Constraints (validity) and PROV-AQ (access), unread.

## Child links to follow

- PROV-PRIMER (the entry point for users), PROV-O (the ontology), PROV-CONSTRAINTS.

```refs
- key: w3c-prov-overview-2013
  authors: Groth, P., & Moreau, L.
  title: PROV-Overview: An overview of the PROV family of documents
  year: 2013
  publisher: World Wide Web Consortium
  url: https://www.w3.org/TR/prov-overview/
  type: standard
  status: agent-verified
```
