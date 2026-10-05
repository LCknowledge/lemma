---
node: calfire-dins-damage-inspection-database
cluster: wildfire-resilience
themes: [evidentiary, capture-provenance, regulatory]
status: analyzed
title: "CAL FIRE Damage Inspection Program (DINS): California's statewide record of structures damaged by wildfire since 2013 is an inspector's visual judgment entered in the field, keeps only the last edit's date and login, lets field staff mark records for deletion, and is published without photographs; the State makes 'no representations or warranties regarding the accuracy of data'"
author: "California Department of Forestry and Fire Protection (CAL FIRE), Office of the State Fire Marshal"
url: https://www.arcgis.com/home/item.html?id=994d3dc4569640caadbbc3198d5a3da1
source_type: org-site
date_published: 2022-09-29
date_captured: 2026-10-04
epistemic_status: "**Primary: the agency's own dataset description and its own data dictionary.** Three things read on 4 October 2026: (1) the ArcGIS item record for the dataset, owner `dins.CALFIRE`, created 29 September 2022 and modified 7 May 2026, read through the ArcGIS REST API (`sharing/rest/content/items/994d3dc4569640caadbbc3198d5a3da1?f=json`; sha256 of the JSON begins `2aec3d1956397a4f`), description, license and access fields read in full; (2) the **DINS Database Dictionary** linked from that description (5 pages, Word-generated PDF dated 25 October 2023 in its metadata; sha256 begins `b75d6fbb0b9cafe1`), **read in full**, all 60 field entries; (3) the published feature service's own metadata (`POSTFIRE_MASTER_DATA_SHARE/FeatureServer/0?f=json`) and a record count. **Every quotation was machine-checked against the extracted text.** ⚠ **What the dictionary and the service show is the data model, not field practice**: how inspectors actually work (photographs taken on devices, internal QC) is not documented in what was read, and nothing here says CAL FIRE keeps no photographs internally. Cited live (Steward, 4 October 2026); no third-party snapshot (the Wayback Machine is not a usable referent)."
relevance: "PC-54, the R-CON wildfire walk (topic 1, post-fire intelligence). DINS is the authoritative structure-damage record for California wildfires, and the labels an automated damage assessment would be judged against."
parents: []
children: [xbd-building-damage-dataset-2019, fema-preliminary-damage-assessment-guide-2025]
cite_authors: "California Department of Forestry and Fire Protection"
cite_year: 2026
cite_title: "CAL FIRE Damage Inspection (DINS) data"
cite_publisher: "California Department of Forestry and Fire Protection"
cite_url: "https://www.arcgis.com/home/item.html?id=994d3dc4569640caadbbc3198d5a3da1"
cite_type: dataset
cite_status: agent-verified
cite_provenance: external
cite_archived: "unavailable: the Wayback Machine is not a usable referent (Steward, 4 October 2026); cited live, read 4 October 2026"
---

# CAL FIRE Damage Inspection Program (DINS) database

## Summary

**After a wildfire in California, CAL FIRE inspectors walk the burned area and record every structure's condition.** The results form DINS, a public database of structures inside or near fire perimeters since 2013, used for incident status reporting and recovery. Read for one question: **what does the authoritative post-fire damage record consist of, and what does it keep about how each entry was made and changed?**

## Key claims (with quotes)

**1. Scope.** *"This database is used to document all structures impacted by wildland fire within the Statewide Responsibility Area (SRA) that are inside or within 300 feet of the fire perimeter."* Coverage is incomplete by the agency's own account: *"Fires in LRA or FRA responsibility areas may or may not be included."* And: *"Structures damaged by fire prior to 2013 do not have a digital record."* *"Beginning in 2018 the DINS Program collected all non-damaged structures, prior to 2018 only damaged/destroyed structures were collected."* The public layer held 132,522 records when queried on 4 October 2026.

**2. Every damage label is an inspector's visual judgment, with stated limits.** Attributes *"are determined as best as possible. Attributes with null values could not be determined."* *"Fire damage and poor access are major limiting factors for damage inspectors. All inspections are conducted using a systematic inspection process, however not all structures impacted by the fire may be identified due to these factors. Therefore, a small margin of error is expected."* The damage field *"drives the symbology for the point"* and takes five bands plus "Inaccessible". **The bands differ between the two documents** (our observation): the dictionary gives *"Destroyed (>50%), Major (26-50%), Minor (10- 25%), Affected (1-9%)"*, the item description ">0-10%" Affected, "10-25%" Minor, "25-50%" Major, "50-100%" Destroyed. The cause fields are flagged as weak: *"May not be reliably determined."*

**3. Addresses are what the inspector saw, then joined to parcels.** *"The street number, street name, and street type fields are “field determined.” The inspector inputs this information based on what they see in the field. The Address (parcel) and APN (parcel) fields are added through a spatial join after data collection is complete."*

**4. The record keeps who created it and who last edited it, not its history.** The dictionary's system fields: *"The system will automatically populate the date and time stamp when the record was edited."* and *"The system will automatically populate the user login when the record was edited"*. **One date and one login per record for the latest edit; no field records earlier versions** (our reading of the field list). The published service reports itself as not versioned (`isDataVersioned: false`).

**5. Records are corrected, approved and deleted inside the same table.** An edit-status field is *"Used to identify records that need field correction."* Publication is a rule on two flags: *"If Edit Status = Approved and Reported = Yes then Shared = Yes. Controls view definition on publicly shared view layer."* Deletion is a field value: *"Allows the field personnel and QCer to mark record for deletion."*, confirmed by another field *"to further confirm a record to be deleted by GIS"*. Reporting runs on a clock: records cleared for the incident report are *"Updated twice daily in the morning and afternoon before release of the report."*

**6. Published without photographs, and without warranty.** **The dictionary lists no photograph or image field, and the public feature layer reports `hasAttachments: false`** (service metadata, 4 October 2026). It publishes 45 of the dictionary's 60 fields. The license text: *"The State of California and the Department of Forestry and Fire Protection make no representations or warranties regarding the accuracy of data or maps."*

## Relevance to indelible

⭐⭐ **The authoritative post-fire damage record is a set of judgments with no evidence attached in public.** A structure is "Destroyed" because an inspector selected it, under time pressure, with the agency itself expecting "a small margin of error". **The public cannot see what the inspector saw**, and the record keeps only the last change (Key claims 4 to 6). **For R-CON topic 1 ("faster, more accurate post-fire intelligence"), this is the baseline any capture-based system would improve on or be checked against** (our reading).

⭐ **These are also the labels automated damage assessment learns from or is measured against**, directly or through datasets built with CAL FIRE's input ([[xbd-building-damage-dataset-2019]]). **A model is only as checkable as the labels it is scored on.**

⛔ **What it is NOT evidence for.** Not evidence of inaccurate inspections: no error rate is given beyond "a small margin". Not evidence about CAL FIRE's internal photographs or QC tools. Not evidence of any record being altered.

**R-CON use (sources only).** *Said, by CAL FIRE:* DINS documents structures within 300 feet of fire perimeters in State Responsibility Areas since 2013; inspections are systematic but limited by damage and access; the State makes no warranty of accuracy. *Shown by its data dictionary and service:* the record keeps the latest edit's date and login, deletion is a field value, and the public layer carries no attachments.

## Open questions

- **Do inspectors photograph each structure, and where are those photographs kept?** The field app and internal QC are not documented in what was read.
- **How are DINS labels reconciled with insurance and FEMA assessments** of the same structures?
- **Which damage bands are current**: the dictionary's or the item description's?

## Child links to follow

- [[xbd-building-damage-dataset-2019]], the public satellite damage dataset built with CAL FIRE's input.
- [[fema-preliminary-damage-assessment-guide-2025]], the federal damage-validation process (supplied by the Steward, 4 October 2026, after fema.gov refused R1).
