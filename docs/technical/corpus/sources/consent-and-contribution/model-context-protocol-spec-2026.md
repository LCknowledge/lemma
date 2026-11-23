---
node: model-context-protocol-spec-2026
cluster: consent-and-contribution
themes: [ai-control, privacy, standards-bodies]
status: analyzed
title: "Model Context Protocol specification, version 2026-07-28: overview and security principles"
author: Model Context Protocol project
url: https://modelcontextprotocol.io/specification/2026-07-28
source_type: org-site
date_published: 2026-07-28
date_captured: 2026-11-22
epistemic_status: "**Primary: the specification's overview page, fetched 22 November 2026 from /specification/latest, which resolved to version 2026-07-28 (sha256 prefix 17c23bb7ba153926; page text read in full, about 640 words).** **The detailed sections (architecture, base protocol, server and client features, authorization) were not read.** Quotations machine-checked against the extracted text."
relevance: "PC-64 area K (open standards that let the assistant's model be swapped without rebuilding; keeping it inside each person's consent settings): CoBuild names MCP."
parents: []
children: []
cite_authors: "Model Context Protocol"
cite_year: 2026
cite_date: "2026, July 28"
cite_title: "Model Context Protocol specification (Version 2026-07-28)"
cite_container: "Model Context Protocol"
cite_url: "https://modelcontextprotocol.io/specification/2026-07-28"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); the dated version URL is the referent"
cite_status: agent-verified
cite_provenance: external
---

# Model Context Protocol: a standard plug between models and tools, with consent left to the host

## Summary

**MCP standardizes how an AI application connects a model to data and tools**, over JSON-RPC, with hosts, clients and servers. **It is what would let CoBuild's assistant swap models without rebuilding its tools.** Its security principles are stated in terms of consent: users consent to all data access and to every tool call. **The specification says plainly that the protocol cannot enforce those principles itself**; each implementation must.

## Key claims (with quotes)

**1. What it is.** *"Model Context Protocol (MCP) is an open protocol that enables seamless integration between LLM applications and external data sources and tools."* *"The protocol uses JSON-RPC 2.0 messages to establish communication between: Hosts : LLM applications that initiate connections Clients : Connectors within the host application Servers : Services that provide context and capabilities"*.

**2. What servers offer.** *"Resources : Context and data, for the user or the AI model to use Prompts : Templated messages and workflows for users Tools : Functions for the AI model to execute"*.

**3. Consent and control.** *"Users must explicitly consent to and understand all data access and operations"*; *"Users must retain control over what data is shared and what actions are taken"*.

**4. Data privacy.** *"Hosts must obtain explicit user consent before exposing user data to servers"*; *"Hosts must not transmit resource data elsewhere without user consent"*.

**5. Tool safety.** *"Tools represent arbitrary code execution and must be treated with appropriate caution."* *"descriptions of tool behavior such as annotations should be considered untrusted, unless obtained from a trusted server."* *"Hosts must obtain explicit user consent before invoking any tool"*.

**6. The protocol does not enforce it.** *"While MCP itself cannot enforce these security principles at the protocol level, implementors SHOULD : Build robust consent and authorization flows into their applications"*.

## Relevance to indelible

- **MCP answers CoBuild's model-agnostic question at the interface**: the Hub's actions (find a contact, draft an email, schedule an event) become MCP tools, and any model that speaks MCP can use them. **Swapping the default small model then touches the host, not the tools.**
- **Its principles match CoBuild's area K requirement almost word for word**, consent before data is exposed and before every tool call (claims 3 to 5). **Claim 6 is the catch: they are obligations on the Hub, not guarantees from the protocol.**
- **That is where this cluster's mechanisms come in.** The consent the host checks should be the contributor's recorded consent ([[pandit-iso-27560-consent-records-dpv-2024]]), not a one-time click; and **data the assistant may read could be released only through a policy check such as Seal's** ([[seal-sui-access-policy-encryption-2026]]), so the model cannot see what a person did not allow even if the host errs.
- **Claim 5's warning that tool descriptions are untrusted** bears on any third-party tool added to the Hub: a tool from an untrusted server can misdescribe what it does.

## Open questions

- MCP's authorization section (how a server authenticates the user and scopes access), unread; it decides whether per-person consent can be carried into each tool call.
- The extensions (Tasks, Skills, Apps) and their consent implications.

## Child links to follow

- MCP specification: architecture, authorization, and the security best-practices page.
