---
node: mtbs-burn-severity-mapping-methods
cluster: wildfire-resilience
themes: [earth-observation, remote-sensing, evidentiary, environmental-mrv]
status: analyzed
title: "Monitoring Trends in Burn Severity (MTBS, USGS EROS and USDA Forest Service GTAC): the national record of large-fire perimeters and burn severity since 1984 is built from public Landsat and Sentinel-2 imagery through automated index calculations, a hand-digitized perimeter and severity classes whose thresholds the program itself calls 'subjective and ... dependent on analyst interpretation'"
author: "Monitoring Trends in Burn Severity program (U.S. Geological Survey EROS and USDA Forest Service Geospatial Technology and Applications Center)"
url: https://www.mtbs.gov/mapping-methods
source_type: org-site
date_published: unknown
date_captured: 2026-10-04
epistemic_status: "**Primary: the program's own description of its methods.** Two pages on mtbs.gov, **both read in full**: *Mapping Methods* (948 words as extracted; sha256 of the HTML begins `d9125854f195313a`) and *Project Overview* (583 words; `673fa2b39bbc7c27`). Neither page is dated. **Every quotation was machine-checked against the extractions.** ⚠ **The program's peer-reviewed papers were not read**: Eidenshink et al. (2007, *Fire Ecology* 3(1)) and the 2020 paper on changed production procedures (*Fire Ecology*, doi 10.1186/s42408-020-00076-y) are behind a Springer client challenge that refused R1; the overview page links copies, not yet fetched. Cited live; no third-party snapshot (Steward, 4 October 2026)."
relevance: "PC-58, the R-CON wildfire walk (topic 1, after a fire; burn-severity maps feed post-fire assessment and recovery planning). The national, public, long-run record of where and how severely large US fires burned."
parents: []
children: [eidenshink-mtbs-project-fire-ecology-2007]
cite_authors: "Monitoring Trends in Burn Severity"
cite_year: "n.d."
cite_title: "Mapping methods"
cite_container: "Monitoring Trends in Burn Severity (MTBS)"
cite_publisher: "U.S. Geological Survey & USDA Forest Service"
cite_url: "https://www.mtbs.gov/mapping-methods"
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
cite_archived: "unavailable: the Wayback Machine is not a usable referent (Steward, 4 October 2026); cited live, read 4 October 2026"
---

# Monitoring Trends in Burn Severity (MTBS): mapping methods

## Summary

**MTBS maps the perimeter and burn severity of every large US fire since 1984** (1,000 acres or more in the West, 500 in the East) from satellite imagery, for policy, land management and research. Read for one question: **how is the national post-fire record made, and where does judgment enter it?**

## Key claims (with quotes)

**1. Scope and inputs.** *"MTBS is an interagency program whose goal is to consistently map the burn severity and extent of large fires across all lands of the United States from 1984 to present."* *"Landsat is the primary data source for MTBS ."* Sentinel-2 has added observations *"since 2015, particularly in regions of relatively persistent cloudiness."*

**2. Fire records were cleaned by hand, now ingested.** Historically fire occurrence data came from databases *"that maintained little consistency in standards for content, geospatial accuracy, and nomenclature. These datasets were then filtered and standardized internally by MTBS staff"*. Now *"Fire occurrence data from IRWIN are routinely ingested into a database maintained by MTBS and other postfire mapping programs"*.

**3. Imagery is corrected and re-aligned before use.** Landsat scenes are processed *"according to existing USGS - EROS protocols that include geometric (including terrain correction) and radiometric correction."* *"Prior to processing the imagery into a burn severity product, prefire and postfire images are inspected for co-registration accuracy and corrected if spatial differences are noted."* The index calculations are *"a straightforward series of calculations relying principally on automated production sequences."*

**4. The perimeter is drawn by an analyst.** *"The burned area boundary is delineated by on-screen interpretation of the reflectance imagery and the NBR , dNBR and RdNBR images. The mapping analyst digitizes a perimeter to include any detectable fire area derived from these images."*

**5. The severity classes are judgment, by the program's own account.** *"The process of developing a categorical burn severity product is subjective and is dependent on analyst interpretation."* *"There are uncertainties in this approach stemming from analyst subjectivity and limited field data(e.g., CBI data) to guide threshold selection."* *"one set of thresholds cannot be expected to apply equally well to all analysis objectives and management issues."*

**6. Distribution.** *"The primary access point for acquiring MTBS data is through the program’s website"*, with downloads and web map services. **Neither page describes checksums, signatures or a lineage record for a downloaded product** (our reading of both pages in full).

## Relevance to indelible

⭐⭐ **The national post-fire record has three layers, and only the first is a measurement.** Public satellite imagery (measured, then corrected and re-registered), automated indices (reproducible from the imagery), and an analyst's perimeter and severity thresholds (stated by the program to be subjective) (Key claims 3 to 5). **A claim that a parcel burned at "high severity" is therefore a claim about an analyst's threshold on a corrected image**, which is a provenance chain that could be recorded but, on these pages, is not described as recorded for the user (our reading).

⭐ **A contrast with commercial imagery.** MTBS's inputs are public archives (Landsat, Sentinel-2) that anyone can re-download and recompute; the subjective step is the only one a third party cannot reproduce from public data (our reading). Compare [[xbd-building-damage-dataset-2019]], built from a vendor's open-data release with an undisclosed processing step.

⛔ **What it is NOT evidence for.** Not evidence of error in MTBS products. Not a description of MTBS quality assurance, which the papers (unread) may cover.

**R-CON use (sources only).** *Said, by the MTBS program:* it maps burn severity and extent of all large US fires since 1984 from Landsat and Sentinel-2; perimeters are digitized by analysts; and "The process of developing a categorical burn severity product is subjective and is dependent on analyst interpretation."

## Open questions

- **What do the 2007 overview and 2020 procedures papers say about QA, versioning and reproducibility?** ⛔ Springer refused R1; the copies linked from mtbs.gov are the next attempt.
- **Do MTBS downloads carry lineage metadata** (scene IDs, thresholds chosen, analyst)?
- **RAVG and BAER**, the rapid post-fire products linked from the same site, were not read.

## Child links to follow

- Eidenshink et al. (2007), *A project for monitoring trends in burn severity*, *Fire Ecology* 3(1), 3-21.
- *Changes to the Monitoring Trends in Burn Severity program mapping production procedures and data products*, *Fire Ecology* (2020).
- RAVG (Rapid Assessment of Vegetation Condition after Wildfire) and BAER imagery support.
