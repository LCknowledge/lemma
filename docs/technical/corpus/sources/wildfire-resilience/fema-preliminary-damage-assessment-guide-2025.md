---
node: fema-preliminary-damage-assessment-guide-2025
cluster: wildfire-resilience
themes: [evidentiary, capture-provenance, earth-observation, regulatory]
status: analyzed
title: "FEMA, Preliminary Damage Assessment Guide (July 2025): the federal process that decides whether a disaster qualifies for federal aid rests on damage documented by local governments with geotagged photos, GIS and drones; FEMA 'validates damage, it does not identify damage', accepts geolocated news footage and geotagged social-media photos among its imagery sources, may validate from photographs alone, imposes no requirements on how local assessments are made, and recommends every level of government keep 'their own copies'; the published file carries a notice that it 'should not be considered a final draft'"
author: "Federal Emergency Management Agency (FEMA)"
url: https://www.fema.gov/sites/default/files/documents/fema_rd_pda-guide_07012025.pdf
source_type: report
date_published: 2025-07-01
date_captured: 2026-10-04
epistemic_status: "**Primary federal guidance, supplied by the Steward on 4 October 2026** (fema.gov refuses R1's requests behind a Cloudflare challenge; the Steward downloaded the file, whose name matches the cited URL). 116 pages (sha256 begins `586486755963208f`), extracted with pypdf (38,672 words). ⚠ **The file carries a draft notice**: page i reads *'DRAFT This document is for developmental purposes only and may contain gaps in information'* and *'This document should not be considered a final draft.'*, and the cover carries a stray header, *'Force Structure Guide (Draft 1.0) D-0 Table'*. **Whether this is the guide FEMA treats as in force, or a published draft, is not established**; the date used is July 2025 from the cover and the file name. **Scoped read, per the Steward's ruling of 4 October, pages cited by the guide's own numbering:** readiness and the PDA process (pp. 9-10, 13-14, 18), roles (p. 23), Chapter 3 methodologies (pp. 29-34), Appendix E technology (pp. E-1, E-2), Appendix I documentation checklist (p. I-1). Not read: declaration factors, most appendices. **Every quotation was machine-checked against the extraction.**"
relevance: "PC-54, the R-CON wildfire walk (topic 1, post-fire intelligence). The federal gate between local damage records and federal disaster aid; what it accepts as evidence, and who holds the records, is the baseline for any post-fire documentation tool."
parents: [calfire-dins-damage-inspection-database]
children: []
cite_authors: "Federal Emergency Management Agency"
cite_year: 2025
cite_date: "2025, July"
cite_title: "FEMA preliminary damage assessment guide"
cite_publisher: "Federal Emergency Management Agency"
cite_url: "https://www.fema.gov/sites/default/files/documents/fema_rd_pda-guide_07012025.pdf"
cite_type: report
cite_status: agent-verified
cite_provenance: external
cite_archived: "unavailable: the Wayback Machine is not a usable referent (Steward, 4 October 2026); fema.gov refuses R1, so the copy read was supplied by the Steward"
---

# FEMA Preliminary Damage Assessment Guide (July 2025)

## Summary

**After a disaster, a state, tribal or territorial government asks FEMA to confirm the damage before requesting a Presidential disaster declaration.** That confirmation is the Preliminary Damage Assessment (PDA). Local governments first document damage (the Initial Damage Assessment, IDA); joint teams then validate it. Read for three questions: **what counts as evidence of damage, how is it validated, and who holds the record?**

## Key claims (with quotes)

**1. FEMA confirms; others document.** *"FEMA has standardized two main practices during PDAs: 1. FEMA validates damage, it does not identify damage; and 2. FEMA must visually confirm damage and review documentation to consider damage validated."* (p. 10). *"Joint PDA field teams are primarily intended to validate—not find—damage already identified and validated by SLTT government officials."* (p. 18).

**2. Local documentation is photographs, GIS and drones, with no prescribed method.** *"The local government or Tribal Nation documents damage by taking pictures with geotags, using Geographic Information System (GIS) capabilities, and using drones from local, Tribal Nation, or state agencies to share imagery with the regional PDA teams to validate."* (p. 13). *"FEMA does not impose specific requirements on how STT governments conduct IDAs or validate the information."* (p. 14).

**3. Imagery sources include the news and social media.** Among virtual-sensing data types: *"Photographs or news footage from traditional media can be geo-located in order to determine locations of damaged houses."* and *"Geo-tagged photographs or videos posted to social media sites."* (p. 32). Also: *"Advanced analytics could be used to automatically identify and categorize damaged structures from imagery."* (p. 32).

**4. Validation can be by photograph alone.** *"Visual confirmation does not necessarily need to be in person in certain circumstances."* (p. 34). *"FEMA requires visual proof or proper documentation to validate damage."* (p. 34). *"In certain circumstances, FEMA may use photographs and other data collected by SLTT governments to validate damage virtually."* (p. E-1). Photo guidance asks the photographer to *"Include GPS coordinates and perspective (e.g., east and west) on each photograph."* (p. E-2). **No step in the pages read checks that a submitted photograph is unaltered, original or taken when and where it claims** (our reading).

**5. Who holds the record: everyone keeps a copy.** *"FEMA recommends that SLTT government staff maintain their own copies of PDA information."* (p. 18). Data moves as files: an IDA dataset *"can also be exported from the STT’s GIS system as either an Excel file or a Geospatial Database file."* (p. 30). Digital surveys allow *"the instant transfer of data to the server when the user has access to a data connection"* (p. 30). Among considerations for technology: *"Data storage and whether data is accessible to all parties who can use it (local, state, and federal)."* and *"Data accuracy."* (p. E-2).

**6. Pre-disaster records are requested for large projects.** The documentation checklist asks for *"Recent safety inspection reports or maintenance records that show pre-disaster condition"* (p. I-1), optional for small projects and required for large ones.

## Relevance to indelible

⭐⭐⭐ **The federal damage-validation process accepts geolocated news footage and geotagged social-media photos as imagery sources, and can validate from photographs alone, with no stated check that an image is authentic** (Key claims 3 and 4). **The same channel carried generated and misdated fire imagery in January 2025** ([[la-fires-2025-generated-and-misdated-imagery-fact-checks]]). Nothing read shows such imagery entering a PDA; the guide shows the door is open (our reading).

⭐⭐ **The record is distributed by design.** Local governments make it, states validate it, FEMA confirms it, and each keeps its own copy; it moves as spreadsheets and geodatabase exports (Key claim 5). **There is no single original and no described way to show that the copies agree** (our reading). This is part 2's Movement 3 question in its plainest form.

⭐ **Pre-disaster condition evidence is the utility-style inspection record** (Key claim 6) whose reliability [[butte-county-da-camp-fire-public-report-2020]] put in doubt.

⛔ **What it is NOT evidence for.** Not evidence that any PDA used manipulated imagery. Not evidence of FEMA's practice beyond the guide. Its draft notice leaves its status open (see `epistemic_status`).

**R-CON use (sources only, attributed).** *Said, by FEMA (PDA Guide, July 2025):* FEMA "validates damage, it does not identify damage"; local governments document with geotagged photos, GIS and drones under no prescribed method; imagery sources include geolocated news footage and geotagged social-media posts; validation may be by photograph; FEMA recommends each government keep its own copy of PDA data. *To state with it:* the file is marked as not a final draft.

## Open questions

- **Is the July 2025 guide in force, or a published draft?** FEMA's PDA page would say; fema.gov refuses R1.
- **What does FEMA's HQ Remote Sensing Office do to establish the provenance of imagery it supplies?**
- **Has generated or misdated imagery been caught in a PDA or an Individual Assistance claim?**

## Child links to follow

- FEMA.gov/PDA, the IA and PA survey templates.
- FEMA Response Geospatial Office, Geospatial Damage Assessment tool.
