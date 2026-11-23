---
node: solid-protocol-2024
cluster: consent-and-contribution
themes: [privacy, decentralized-substrate, standards-bodies]
status: analyzed
title: "Solid Protocol, Version 0.11.0 (Solid Community Group, Draft Community Group Report, 12 May 2024)"
author: "Capadisli, S., Berners-Lee, T., & Kjernsmo, K. (editors), W3C Solid Community Group"
url: https://solidproject.org/TR/protocol
source_type: org-site
date_published: 2024-05-12
date_captured: 2026-11-21
epistemic_status: "**Primary: the specification as published at solidproject.org, version 0.11.0 (12 May 2024), fetched 21 November 2026 (sha256 prefix bba2066e0e2dab41).** Read: the header and status, the introduction, section 4.3 (auxiliary resources and Web Access Control), the authentication and authorization requirements (sections 10 and 11), and the security, privacy and societal-impact considerations (13.1, 13.2, 13.6). **Not read: the HTTP, URI, resource read and write, notification and CORS sections, and the separate Web Access Control and Access Control Policy specifications it cites.** **A Community Group report, not a W3C Standard.** Quotations machine-checked against the extracted text."
relevance: "PC-64 area B (people holding their own data, the second standard CoBuild names) and area I (build or adopt)."
parents: []
children: []
cite_authors: "Capadisli, S., Berners-Lee, T., & Kjernsmo, K."
cite_year: 2024
cite_date: "2024, May 12"
cite_title: "Solid protocol (Version 0.11.0)"
cite_container: "Solid Community Group"
cite_publisher: "W3C Solid Community Group"
cite_url: "https://solidproject.org/TR/2024/protocol-20240512"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); the dated version URL is the referent"
cite_status: agent-verified
cite_provenance: external
---

# Solid Protocol: people holding their own data

## Summary

**Solid is a set of specifications for storing data in "pods" that its owner controls, with applications given permissioned access to it**, rather than each application keeping its own copy. The protocol ties together HTTP, identity (WebID, Solid-OIDC) and access control (Web Access Control or Access Control Policy). **It is a draft Community Group report at version 0.11**, not a W3C Standard. Its societal-impact section lists the right questions and, in the version read, answers none of them.

## Key claims (with quotes)

**1. What it is.** *"This document connects a set of specifications that, together, provide applications with secure and permissioned access to externally stored data in an interoperable way."* *"Solid adds to existing Web standards to realise a space where individuals can maintain their autonomy, control their data and privacy, and choose applications and services to fulfil their needs."*

**2. Its standing.** *"It is not a W3C Standard nor is it on the W3C Standards Track."*

**3. Access control is required, by one of two models.** *"Servers MUST conform to either or both Web Access Control [ WAC ] and Access Control Policy [ ACP ] specifications."* Web Access Control *"is a decentralized cross-domain access control system providing a way for Linked Data systems to set authorization conditions on HTTP resources using the Access Control List ( ACL ) model."*

**4. Authentication.** *"The current recommendation for authentication relies on Solid-OIDC"*.

**5. Privacy is encouraged, not required.** The privacy section is marked *"This section is non-normative."* Servers are *"encouraged to use authorization techniques to prevent unwanted access to resources, rather than depending on the relative obscurity of their resource names."*

**6. The societal questions are asked and left open.** The section lists questions such as *"What groups of people are excluded from using features of your specification?"*, *"What effect may features of your specification have on minority groups?"* and *"What are the power dynamics at play in implementations of your specification?"*, each followed in the version read by *".."* rather than an answer.

## Relevance to indelible

- **Solid is the strongest existing form of CoBuild's principle that data belongs to those who create it**: the contributor's data lives in a store the contributor controls, and the Hub would be an application granted access, not the holder. **That is also OCAP®'s "possession"** ([[fnigc-ocap-path-to-first-nations-information-governance-2014]], claim 4) for individuals.
- **What it does not supply, for CoBuild's chain:**
  - **Access control lists are not consent records.** A pod's ACL says who may read now; it does not record what was consented to, under what notice, or the history the GDPR and ISO 27560 require. **The consent record ([[pandit-iso-27560-consent-records-dpv-2024]]) would sit beside the pod.**
  - **Once an application reads a resource, it has a copy**, as with Seal ([[seal-sui-access-policy-encryption-2026]]): withdrawal works forward only.
  - **Collectives:** pods are per agent; a group pod is possible in principle, but how a collective governs one is not in the sections read.
  - **Maturity:** version 0.11, a draft. **Building the Hub on it is a bet on a moving specification**, which belongs in area I's build-or-adopt weighing.
- **Claim 6 is a fair test for the Hub's own design**: the same questions, answered rather than listed.

## Open questions

- The Access Control Policy specification, and whether it can express purpose-bound or time-bound access (closer to consent than an ACL is).
- Which Solid servers are maintained and in production use (area I).

## Child links to follow

- Web Access Control and Access Control Policy specifications.
- Solid-OIDC.
