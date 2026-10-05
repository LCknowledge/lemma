---
node: west-redd-offsets-synthetic-control-science-2023
cluster: environmental-mrv
themes: [environmental-mrv, earth-observation, remote-sensing]
status: analyzed
title: "West et al., Science 2023: comparing 26 voluntary REDD+ project sites in six tropical countries against satellite-measured synthetic controls, most showed no significant reduction in deforestation, and on the authors' estimate about 6% of the offsets the projects expected were tied to additional reductions; the credits rest on baselines the projects set in advance, and a published rebuttal disputes the satellite data, the matching and two calculations"
author: "Thales A. P. West, Sven Wunder, Erin O. Sills, Jan Börner, Sami W. Rifai, Alexandra N. Neidermeier, Gabriel Frey, Andreas Kontoleon"
url: https://doi.org/10.1126/science.ade3535
source_type: paper
date_published: 2023-08-25
date_captured: 2026-10-04
epistemic_status: "**Peer-reviewed (Science 381(6660), 873-877; DOI 10.1126/science.ade3535). Read from the University of Cambridge repository copy (DOI 10.17863/CAM.99745), which the repository labels the accepted version, under CC BY 4.0**: 61 pages, the main text plus supplementary materials (methods, Figs. S1-S14, Tables S1-S12, Annex A). Extracted locally with pypdf (16,574 words; sha256 of the PDF begins `8cf693bdebda3bd4`); manuscript line numbers were stripped before checking. **Main text and supplementary methods read in full; tables S1-S6 read; tables S7-S12 and the Annex A balance tables scanned, not read cell by cell. Figures do not extract.** **Every quotation below was machine-checked against the extracted text** (whitespace- and ligature-tolerant matching). ⚠ **Not the typeset Science text.** Its title adds the word 'tropical' (*Action needed to make carbon offsets from tropical forest conservation work for climate change mitigation*), and other wording may differ from the published version, so quotations must be checked against Science before external use. ⚠ **Disputed**: see [[mitchard-rebuttal-west-redd-2023]]. A 2025 follow-up in Science (DOI 10.1126/science.adw4094) is a Steward unblock and unread."
relevance: "PC-48. The central empirical claim in the forest carbon dispute, and the clearest case in the corpus of a remote-sensing measurement being used after the fact to audit credits that were issued against a forecast. It shows how environmental MRV checks itself, and where that check is contested."
parents: [west-redd-brazilian-amazon-pnas-2020]
children: [mitchard-rebuttal-west-redd-2023, badgley-california-forest-offsets-overcrediting-gcb-2022]
cite_authors: "West, T. A. P., Wunder, S., Sills, E. O., Börner, J., Rifai, S. W., Neidermeier, A. N., Frey, G. P., & Kontoleon, A."
cite_year: 2023
cite_title: "Action needed to make carbon offsets from forest conservation work for climate change mitigation"
cite_container: "Science"
cite_volume: "381"
cite_issue: "6660"
cite_pages: "873-877"
cite_doi: "10.1126/science.ade3535"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Action Needed to Make Carbon Offsets from Forest Conservation Work for Climate Change Mitigation

## Summary

**REDD+ projects sell carbon offsets for forest they say they saved.** How much was saved is computed against a *baseline*, a forecast made before the project started of how much forest would have been lost without it. **This paper checks those forecasts after the fact.** For each project site it builds a *synthetic control*, a weighted mix of similar unprotected areas elsewhere in the same country, and compares deforestation in the project with deforestation in the control, both measured from the same global satellite dataset.

**The headline, in the authors' words:** *"We find that most projects have not significantly reduced deforestation. For projects that did, reductions were substantially lower than claimed."*

## Key claims (with quotes)

**1. The sample.** 27 Verra-certified projects in Peru, Colombia, the Democratic Republic of Congo, Tanzania, Zambia and Cambodia, split into 31 sites, of which 26 were kept after the authors' fit checks: *"Our final sample was thus reduced to 26 project sites."*

**2. Project by project.** *"Eight of the remaining 26 project sites showed some evidence of additional reductions in deforestation compared to their individual SCs"*, *"although generally not to the extent claimed by the projects based on their ex-ante crediting baselines."* By country: *"Additionality was most likely in Peru"*; *"No evidence of avoided deforestation was found for the REDD+ sites in the DRC, Tanzania, and Zambia vis-à-vis their counterfactuals."*

**3. The credits.** For the 18 projects with enough public baseline data: *"If we replace the ex-ante baselines adopted by the projects with the deforestation observed in the SCs, our estimates suggest that only 5.4 million (6.1%) of the 89 million expected offsets from the REDD+ projects would likely be associated with additional carbon emission reductions."* Of credits already issued: *"As of November 2021, those 18 REDD+ projects had issued 62 million carbon-offset credits"*, of which *"at least 14.6 million (24%) have already been used"* to offset emissions.

**4. Why the baselines overshoot, as the authors see it.** *"poor foresight, adverse site selection, limited room for adjustments over time, and “gaming.”"* On the last: *"flexibility in baseline methodologies may have been opportunistically exploited to maximize revenues from offset sales."* And on the certifiers: *"Certification schemes are allegedly in place to safeguard the additionality of offsets, but our results indicate that currently approved methodologies do not guarantee additionality."*

**5. The measurement.** Deforestation came from the Global Forest Change (GFC) satellite product for every area and year, chosen for consistency: *"We use the GFC data for consistency across countries."* The authors note that GFC and official figures differ (*"Many remote sensing studies highlight the differences in deforestation rates detected by GFC and officially recognized by governments"*) and removed four control areas whose deforestation *"seemed to “flatten out” after 2011, potentially as a result of recent improvements in the GFC mapping methodology."*

**6. Limits the authors state for their own method.** If ex-post controls were used to set baselines, *"ideal control areas for the project sites may not always exist or be possible to identify"*, and *"those control areas could be manipulated (e.g., intentionally degraded or conserved) to misleadingly improve or reduce estimated project performance."* Average effects in Colombia and Africa were not statistically significant, which the authors attribute in part to *"our small sample sizes"*.

**7. Not a verdict against all REDD+.** *"the evidence from this and other studies indicates that some voluntary projects have effectively reduced deforestation"*, *"particularly in Peru."*

## Relevance to indelible

⭐⭐ **A forecast became a credit, and the check came years later from satellites.** The credits were issued against baselines that the projects chose before any outcome existed and that third-party audits approved under the standard's rules. **This paper is the first check against what actually happened, and its instrument is the same remote-sensing record anyone can download.** That is the shape the corpus keeps meeting: an attested claim is only as good as the reference it is checked against, and here the reference was set in advance by an interested party.

⭐ **And the dispute is about the instrument.** [[mitchard-rebuttal-west-redd-2023]] argues the satellite product is not fit to measure these differences, that the controls are poorly matched, and that two calculations are wrong. **Both sides agree that the answer turns on the quality and use of the Earth-observation data.** For a cooperative that may one day speak about environmental measurement, that agreement matters more than either side's number.

⛔ **What it is NOT evidence for.** Not all REDD+ projects (26 sites from six countries, not a random sample, which the rebuttal stresses); not the 2025 follow-up; not California's compliance program, which is a different design ([[badgley-california-forest-offsets-overcrediting-gcb-2022]]).

**R-CON use (sources only).** *Shown, per the authors:* in 26 sites, most projects showed no significant reduction against satellite-measured controls, and only about 6% of expected offsets tied to additional reductions. *Said:* current approved methodologies do not guarantee additionality. *Disputed:* the data choice, the matching and two calculations ([[mitchard-rebuttal-west-redd-2023]]). *Left open:* the 2025 follow-up.

## Open questions

- 🔎 **A table row appears duplicated in the copy read.** In Table S4, project 1359 (Isangi, DRC) and project 1395 (Bajo Calima, Colombia) show identical figures, 1,620,202 credits issued and 747,709 retired. **The rebuttal's Table S2 carries the same 1,620,202 for 1359.** Whether this is a copy error, and whether the typeset Science supplement has it, is unchecked. This is our observation, not a claim of either paper.
- **The typeset Science text and supplement** were not read; quotations need checking there before external use.
- **Whether the authors replied to the rebuttal.** A search on 4 October found none; not established.
- **The 2025 follow-up**, *Tropical forest carbon offsets deliver partial gains amid persistent over-crediting*, Science 390(6769), 182-187, DOI 10.1126/science.adw4094, is a Steward unblock.

## Child links to follow

- The 2020 precursor is now [[west-redd-brazilian-amazon-pnas-2020]]; note it used MapBiomas, not GFC.
- Guizar-Coutiño, A., et al. (2022). *A global evaluation of the effectiveness of voluntary REDD+ projects at reducing deforestation and degradation in the moist tropics.* Conservation Biology 36. The pixel-matching study that reports significant reductions; both West and the rebuttal cite it.
- Replication data: Vrije Universiteit Amsterdam dataset, DOI 10.34894/IQC9LM (cited by the rebuttal).
