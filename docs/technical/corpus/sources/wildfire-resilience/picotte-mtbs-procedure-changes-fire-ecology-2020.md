---
node: picotte-mtbs-procedure-changes-fire-ecology-2020
cluster: wildfire-resilience
themes: [earth-observation, remote-sensing, evidentiary, environmental-mrv]
status: analyzed
title: "Picotte et al., Changes to the Monitoring Trends in Burn Severity program mapping production procedures and data products (Fire Ecology 16:16, 2020): the national burn-severity record is revised in place; of 6,588 large fires reviewed, 794 were flagged and 123 remapped, with burned area unchanged but severity classes significantly different; thresholds remain 'largely subjective', published commission errors reach 46.4%, users are told to 'always download the most recent' data, and partner products are 'not considered to be official MTBS data records'"
author: "Joshua J. Picotte, Krishna Bhattarai, Danny Howard, Jennifer Lecker, Justin Epting, Brad Quayle, Nate Benson, Kurtis Nelson"
url: https://fireecology.springeropen.com/articles/10.1186/s42408-020-00076-y
source_type: paper
date_published: 2020-06-01
date_captured: 2026-10-04
epistemic_status: "**Peer-reviewed, open-access journal article (Fire Ecology 16, article 16), written by the program's own staff and contractors** ('This study was supported by the MTBS program'). **Read in full** from a PDF supplied by the Steward on 4 October 2026 (Springer refuses R1; 12 pages, sha256 begins `bbd58ab23074dd69`; pypdf, 8,378 words). The Spanish abstract and figures were not read. **Every quotation was machine-checked against the extraction.** ⚠ **The cited URL has not been opened by R1**; a check for the Steward before ratification. **Date:** accepted 27 May 2020 per the article; the day of publication is not printed in what was read, so 2020-06-01 marks the month only, as R1's placeholder."
relevance: "PC-58, the R-CON wildfire walk (topic 1). How a national public record of fire effects changes after publication, and what that means for anyone who used an earlier copy: part 2's Movement 3 (which copy is authoritative) and G6 (durability)."
parents: [eidenshink-mtbs-project-fire-ecology-2007]
children: []
cite_authors: "Picotte, J. J., Bhattarai, K., Howard, D., Lecker, J., Epting, J., Quayle, B., Benson, N., & Nelson, K."
cite_year: 2020
cite_title: "Changes to the Monitoring Trends in Burn Severity program mapping production procedures and data products"
cite_container: "Fire Ecology"
cite_volume: "16"
cite_pages: "16"
cite_identifier: "doi:10.1186/s42408-020-00076-y"
cite_url: "https://fireecology.springeropen.com/articles/10.1186/s42408-020-00076-y"
cite_type: journal-article
cite_status: agent-verified
cite_provenance: external
---

# Picotte et al.: Changes to MTBS mapping procedures and data products (2020)

## Summary

**Thirteen years after [[eidenshink-mtbs-project-fire-ecology-2007]], the MTBS program reports how its methods, inputs and published records changed**, and tests whether remapped fires differ from the originals. Read for one question: **when a public national record is corrected, what happens to the earlier versions people already used?**

## Key claims (with quotes)

**1. The record is revised in place.** *"users should be aware that the MTBS burned area and severity products havebeen actively reviewed and revised to benefit from more robust satellite image availability and to address any observed quality issues."* (as extracted). *"The MTBS dataset is dynamic and will improve as problems are identified or new data become available."* Users *"should al- ways download the most recent individual fire data- sets or mosaics"* (as extracted).

**2. What the revision changed.** *"The MTBS program reviewed all fires that were ≥2023 hectares ( n = 6588). Of these reviewed fires, 794 were identified as potentially having imagery or mapping errors. A total of 123 fires subsequently were remapped"*. *"In a sample of 123 remapped fires, we found no significant change in the burned area boundary products when compared to the original mapped fires; however, significant changes did exist in the distribution of unburned, low, and moderate burn severity pixels within the thematic product."* The authors warn: *"These burn severity changes could alter the results of studies using classified severity product"*.

**3. Thresholds remain subjective.** *"The thresholding process is therefore largely subjective"*. Citing an outside critique, the paper lists *"burn thresh- olds are variable and subjectively determined, and burn"* severity *"thresholds are not tied to a quantifiable eco- logical measure"* (as extracted, across a page break). *"None of these remote sensing efforts directly measure the eco- logical effects of burn severity"* (as extracted).

**4. Known error rates, from the literature.** *"MTBS product commission errors have been estimated to be 46.4% in the US Pacific Northwest (Meddens et al. 2016) and to range between 4.3% to 15.5% in the northern US Great Basin (Sparks et al. 2015)."*

**5. A provenance database, held internally.** In 2014 MTBS moved to *"a relational database management sys- tem (MTBS internally used Event Tracking Database, ETD)"*, into which *"input data, output products, processing and analysis parameters, and other metadata information collected for each mapped fire were uploaded"* (as extracted).

**6. Official and unofficial copies.** Fires mapped for federal partners may not follow MTBS practice; distributed in future, *"users should be aware of what is provided with these data and their limitations"* and that they *"are not considered to be official MTBS data records"* (this passage extracts with its spaces scrambled; checked by a space-insensitive comparison).

**7. Cost shaped the record.** Before Landsat became free in 2008, *"This cost-related restriction limited the ability of analysts to select the best available image for each fire assessment, resulting in potential burned area boundary and burn severity product errors as well as unmappable fires."*

## Relevance to indelible

⭐⭐⭐ **A public national record that changes after publication, by design, and asks users to fetch the latest** (Key claims 1 and 2). **A study, claim or legal document that cited an earlier version has no stated way to show which version it used, or that the version it used is the one MTBS published at the time** (our reading). For part 2's Movement 3, this is the authoritative-copy problem inside a well-run public program: **the authoritative record is "the most recent", and earlier authoritative records are superseded without, as far as the paper says, a published version history.**

⭐⭐ **Provenance is recorded, internally** (Key claim 5): the ETD holds inputs, parameters and metadata for each fire. **The ingredients of a checkable lineage exist; the paper does not say they are published** (our reading).

⭐ **"Official" is a label the program applies to some copies and not others** (Key claim 6), the explicit form of the distinction the Steward's Movement 3 question asks about.

⛔ **What it is NOT evidence for.** Not evidence that MTBS products are unreliable for broad trends: burned area was not significantly changed by remapping. Not evidence of any misuse of earlier versions.

**R-CON use (sources only, attributed).** *Said, by the MTBS program's authors (2020):* MTBS products are "actively reviewed and revised"; in 123 remapped fires burned area did not change significantly but severity classes did; thresholds are "largely subjective"; users should "always download the most recent" data; partner products are "not considered to be official MTBS data records".

## Open questions

- **Does MTBS publish a version history or keep superseded products available?** Not stated in what was read.
- **Is the Event Tracking Database, or per-fire parameter metadata, available to users?** Per-fire metadata include the dNBR offset (stated); the rest is not described.

## Child links to follow

- Kolden et al. (2015), cited for the critique of MTBS thresholds.
- Meddens et al. (2016), the 46.4% commission-error estimate.
