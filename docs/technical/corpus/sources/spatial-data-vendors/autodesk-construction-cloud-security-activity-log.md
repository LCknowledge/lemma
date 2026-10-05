---
node: autodesk-construction-cloud-security-activity-log
cluster: spatial-data-vendors
themes: [capture-provenance, trust-in-function-not-org]
status: analyzed
title: "Autodesk Construction Cloud (now under the Autodesk Forma name in Autodesk's help pages): the security whitepaper page describes encryption, hosting and certifications and makes no audit-trail claim; the project Activity Log is viewable back 12 months, and its published list of tracked events contains no file deletion, no file upload and no new version; no hash, signature or verification mechanism is described"
author: "Autodesk, Inc."
url: https://help.autodesk.com/cloudhelp/ENU/Docs-Admin/files/project-administration/Project_Activity_Log.html
source_type: org-site
date_published: unknown
date_captured: 2026-10-04
epistemic_status: "**A vendor's own documentation: an interested party describing its own product.** Read in full, each fetched with curl and extracted locally: (1) Autodesk Help, 'Project Activity Log' (485 words; sha256 of the HTML begins `4eb0d1481bdff36c`); (2) 'Activity Log FAQs' (591 words; `b9dde89f2de593a4`); (3) 'Activities Tracked in Activity Log' (332 words; `ab0db258dd231008`), whose table was parsed column by column; (4) the 'Security Whitepaper' page in Autodesk Construction Cloud's resource center (an article page, not a PDF; 934 words with navigation; `14bf323adff6d417`). **No publication date is printed on any of the four**; the help pages are undated and the whitepaper page's markup carries only unlabeled timestamps, so `date_published` is unknown. **Every quotation was machine-checked.** ⚠ **Absence claims (no hash, signature, checksum, tamper or immutable) rest on full-text search of these four pages only**; Autodesk's Trust Center, API documentation, per-file version history help and the 'file activity log' named in the tracked list were not read. ⚠ **Two search-engine summaries attributed to Autodesk wording not found on the pages read** ('all changes and actions in the system are tracked, providing full visibility into who has done what and when'; an October 2025 publication date for the whitepaper); neither is used. ⚠ **No third-party snapshot**: the Wayback Machine is unusable for readers (Steward, 4 October 2026); the pages are cited live."
relevance: "PC-49, AEC and construction digital twins (Steward, 4 October). Autodesk is the largest vendor in this market. With [[trimble-connect-security-audit-trail-claims-2026]] and [[bentley-itwin-imodelhub-changeset-ledger]], it completes the three major construction data platforms."
parents: [bentley-itwin-imodelhub-changeset-ledger, trimble-connect-security-audit-trail-claims-2026]
children: []
cite_authors: "Autodesk, Inc."
cite_year: "n.d."
cite_title: "Project activity log"
cite_container: "Autodesk Help"
cite_url: "https://help.autodesk.com/cloudhelp/ENU/Docs-Admin/files/project-administration/Project_Activity_Log.html"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live page cited"
cite_status: agent-verified
cite_provenance: external
---

# Autodesk Construction Cloud: security whitepaper and project Activity Log

## Summary

**Autodesk Construction Cloud (ACC) is Autodesk's cloud platform for construction documents, models and issues**; its help pages now also use the name Autodesk Forma (*"The Activity Log is designed specifically for the Autodesk Forma platform."*). Read for the same question as Trimble and Bentley: what record of changes does the platform keep, and can anyone other than Autodesk check it?

## Key claims (with quotes)

**1. The whitepaper is about IT security and makes no audit-trail claim.** It opens: *"Confidentiality, integrity, and availability of your data is vital to your business operations, and we take that responsibility seriously."* Mechanisms: *"All files uploaded to any of the Autodesk Construction Cloud platform products are stored in the cloud on encrypted storage."* and *"Network traffic containing sensitive information, such as credentials and session tokens, is transmitted securely encrypted using Transfer Layer Security (TLS) encryption technology."* *("Transfer Layer Security" is the source's wording.)* On certification it says: *"Autodesk Construction Cloud is scheduled to be included in Autodesk's next annual SOC2 and ISO audit."*, undated, so the reader cannot tell whether that audit has happened. **It describes no activity log, version history or integrity mechanism for project data.**

**2. The Activity Log: a viewer for administrators.** *"The tool provides project administrators with a detailed overview of who performed which activity and when."* Viewing is bounded: *"The Activity Log supports a default filter of the last 31 days, where 50 events are loaded at a time. Members can adjust the filter to view data up to the last 12 months."* *(Whether older events are retained and simply not shown is not stated.)* Export exists: *"Yes, you can export Activity Log data as a report."* Coverage is per product: *"BIM 360 and PlanGrid have their own activity logs in Project Admin modules."*

**3. What is tracked, and what is not.** *"The following table lists activities that are recorded in the Activity Log"*: 61 events in four columns (Admin 8, Data Management 26, Issues 16, Sheets 11; our count from the parsed table). **The Data Management column lists no file deletion, no file upload and no new file version**, and moves only folders (*"Move an entity (folder)"*), although it lists *"Restore an entity (file, folder)"*. Sheets, by contrast, log deletion. The list also names *"Export a file activity log"*, so a separate per-file log exists; **it was not read**, and it may record what the project log omits. Autodesk says coverage will grow: *"In the future, we aim to enhance our platform by incorporating additional activity data verbs and expanding the range of supported tools."*

## Relevance to indelible

⭐⭐ **The largest construction platform documents a convenience log, not an evidentiary record.** The project log is a 12-month administrator view whose published event list omits file deletion and upload (Key claims 2 and 3), and nothing on the pages read is hashed, signed or independently checkable. **It answers "who did what" for a project manager; it does not let a third party prove what a model contained at a given time** (our reading).

⭐ **Across the three major platforms, the pattern holds.** Bentley describes hash-chained changesets it holds itself ([[bentley-itwin-imodelhub-changeset-ledger]]); Trimble claims "immutable activity trails" without a mechanism ([[trimble-connect-security-audit-trail-claims-2026]]); Autodesk makes no integrity claim for its log at all. **None offers a record a party outside the vendor can verify** (our synthesis of three vendor-documentation nodes; not a survey of the market).

⛔ **What it is NOT evidence for.** Not evidence about Autodesk Docs' per-file version history or the per-file activity log, which were not read. Not evidence that Autodesk's back-end logs are mutable; only that the documentation read describes no protection.

**R-CON use (sources only, attributed).** *Said, by Autodesk's help pages:* the project Activity Log can be viewed for up to the last 12 months; its tracked-events list (as published, read 4 October 2026) includes no file deletion or upload. *Our reading:* no verification mechanism is described.

## Open questions

- **Autodesk Docs per-file version history and "file activity log".** Not read; may record uploads and deletions.
- **Retention**: are events older than 12 months kept?
- **Autodesk Trust Center** (SOC 2, ISO reports). Not read.

## Child links to follow

- Autodesk Docs help: file version history; file activity log.
- Autodesk Trust Center, autodesk.com/trust.

```refs
- key: autodesk-acc-security-whitepaper
  year: n.d.
  authors: Autodesk, Inc.
  title: Security whitepaper: Autodesk Construction Cloud
  container: Autodesk Construction Cloud Resource Center
  url: https://construction.autodesk.com/resources/guides/acc-security-whitepaper/
  type: webpage
  status: agent-verified
- key: autodesk-activity-log-faqs
  year: n.d.
  authors: Autodesk, Inc.
  title: Activity log FAQs
  container: Autodesk Help
  url: https://help.autodesk.com/cloudhelp/ENU/Docs-Admin/files/project-administration/project-activity-log/Project_Admin_Activity_Log_FAQs.html
  type: webpage
  status: agent-verified
- key: autodesk-activities-tracked-activity-log
  year: n.d.
  authors: Autodesk, Inc.
  title: Activities tracked in activity log
  container: Autodesk Help
  url: https://help.autodesk.com/cloudhelp/ENU/Docs-Admin/files/project-administration/project-activity-log/Activities_Tracked_in_Activity_Log.html
  type: webpage
  status: agent-verified
```
