---
node: montana-wellbeing-baselines-2026
cluster: consent-and-contribution
themes: [epistemic-infrastructure]
status: analyzed
title: "Montana baselines for the Deep Dive indicators: County Health Rankings (2025 release and 25 March 2026 supplement); USDA ERS state food insecurity, 2022 to 2024; NLIHC's Gap and Out of Reach for Montana; DOE's LEAD Tool 2022 data for Montana"
author: "University of Wisconsin Population Health Institute (County Health Rankings & Roadmaps); USDA Economic Research Service; National Low Income Housing Coalition; U.S. Department of Energy"
url: https://www.countyhealthrankings.org/health-data/methodology-and-sources/data-documentation
source_type: dataset
date_published: "2026-03-25 (CHR supplement); 2026-03-30 (ERS page update); 2026 (NLIHC); 2024-10 (LEAD 2022 files), 2024-12 (LEAD methodology)"
date_captured: 2026-11-23
epistemic_status: "**Four public data sources, fetched 23 November 2026.** (1) **County Health Rankings & Roadmaps:** the supplemental analytic CSV of 25 March 2026 (sha256 prefix ba5a8f9565b65afc) and its codebook (0b3d483b2f95add2, read in full), the 2025 analytic CSV v3 (5a129b856489fe66) and data dictionary (df3cbc4f0840da8e), the 2025 technical document (248e5d862661f1b9, searched, not read in full), and three measure pages (poor physical health days, food insecurity, severe housing cost burden; read for definition, data and caveats). Montana's state and all 56 county rows were read from the supplement. (2) **USDA ERS**, Food Security in the U.S., Key Statistics & Graphics, updated 30 March 2026 (fdc3fea2f5ff5af3, read in full), and its state data file `mapdata.xlsx` (4a19cbbe6719152a, read in full). (3) **NLIHC**, The Gap for Montana, 2024 data selected by default (04e8dc59e6794b6e), and Out of Reach for Montana (460bc8d838a9d532), both read in full as page text; the state PDF reports were not opened. (4) **DOE LEAD Tool 2022 update**, OpenEI submission 6219: `MT-2022-LEAD-data.zip` (744565dc0483d876; the county and tract files by federal poverty level were used), the tribal areas list (2d908dea0fcbaa45) and tribal-tract overlaps (18531b1116f44ccb), and the LEAD methodology of December 2024 (6afc7d8e652edf31, searched, not read in full). **Figures computed from the LEAD files are R1's derivations, marked as ours, and are not in this node's Key claims.** The U.S. Census Bureau's API was not used: it now requires a registered key. Quotations machine-checked against the extracted texts."
relevance: "PC-64 deliverable 3: Montana, county and tribal-area baselines for the starter indicators (food security, housing cost burden, energy burden, unhealthy days), and the limits of each."
parents: [usda-household-food-security-six-item-2024, crs-housing-cost-burdens-2024, doe-lead-energy-burden-2026, cdc-healthy-days-hrqol-measures]
children: []
cite_authors: "University of Wisconsin Population Health Institute"
cite_year: 2026
cite_date: "2026, March 25"
cite_title: "County Health Rankings & Roadmaps: Supplemental data release (analytic dataset)"
cite_container: "County Health Rankings & Roadmaps"
cite_url: "https://www.countyhealthrankings.org/health-data/methodology-and-sources/data-documentation"
cite_type: dataset
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Montana baselines for the Deep Dive indicators

## Summary

**Public data now give CoBuild a Montana, county and, for energy, tribal-area starting point for four of its five Deep Dives.** County Health Rankings (CHR) publishes every Montana county's unhealthy days, food insecurity and severe housing cost burden, updated on 25 March 2026. USDA ERS publishes Montana's household food insecurity for 2022 to 2024. NLIHC publishes Montana's renter cost burden by income. DOE's LEAD Tool publishes energy cost and income by county, tract and income band, from which energy burden can be computed for tribal areas too. **The sources' own caveat is the finding that matters most for CoBuild: county figures are modeled, and the smaller the county, the more the number comes from the model rather than from anyone's answers.**

## Key claims (with quotes)

**1. Unhealthy days, defined, and how county figures are made (CHR).** The measure is *"Average number of physically unhealthy days reported in past 30 days (age-adjusted)."* *"For most states and counties, updated data were released on March 25, 2026 using data from 2023."* For counties, *"the CDC produced county estimates using single-year BRFSS data and a multilevel modeling approach"*. CHR cautions: *"Caution should be used when comparing these estimates across states"*.

**2. Food insecurity, defined, and the limit of a modeled county figure (CHR).** *"Percentage of population who lack adequate access to food."* It comes from Feeding America's Map the Meal Gap (2023 data in the supplement, per its codebook). *"The smaller the population or sample size of a county, the more the estimates are derived from the model itself and the less they are based on survey responses."* CHR adds that *"confirming this data with additional sources of data at the local level is particularly valuable"*.

**3. Severe housing cost burden, defined (CHR).** *"Percentage of households that spend 50% or more of their household income on housing."* The supplement uses American Community Survey five-year estimates for 2020 to 2024 (codebook).

**4. CHR figures for Montana and the United States, 25 March 2026 supplement** (read from the CSV):

| | Physically unhealthy days | Mentally unhealthy days | Fair or poor health | Food insecurity (population) | Severe housing cost burden (households) |
|---|---|---|---|---|---|
| **United States** | 4.5 | 5.7 | 19.9% | 14.3% | 15.1% |
| **Montana** | 4.5 | 5.8 | 17.9% | 12.3% | 12.3% |
| **Montana counties, range** | 3.8 (Gallatin) to 6.3 (Glacier) | 5.1 (Gallatin) to 6.9 (Glacier) | 13.5% (Gallatin) to 30.8% (Glacier) | 8.4% (McCone) to 21.0% (Glacier) | 4.6% (Valley) to 20.9% (Prairie) |

Selected counties:

| County | Physically unhealthy days | Fair or poor health | Food insecurity | Severe housing cost burden |
|---|---|---|---|---|
| Glacier | 6.3 | 30.8% | 21.0% | 13.2% |
| Roosevelt | 6.0 | 28.2% | 19.1% | 9.7% |
| Big Horn | 5.5 | 28.8% | 17.0% | 5.9% |
| Blaine | 5.7 | 25.1% | 17.2% | 10.7% |
| Rosebud | 5.4 | 24.3% | 17.2% | 12.7% |
| Hill | 5.4 | 22.7% | 14.5% | 10.8% |
| Lake | 4.8 | 19.8% | 14.5% | 13.8% |
| Missoula | 4.2 | 15.3% | 12.0% | 14.9% |
| Yellowstone | 4.4 | 17.4% | 11.5% | 12.1% |
| Gallatin | 3.8 | 13.5% | 9.9% | 14.8% |
| Flathead | 4.1 | 16.4% | 11.1% | 13.7% |

**5. Montana household food insecurity, 2022 to 2024 (ERS).** *"Data for 3 years, 2022–2024, were combined to provide more reliable statistics at the State level."* From `mapdata.xlsx`: **Montana 11.7% of households food insecure** (margin of error 1.7 points at 90% confidence; not significantly different from the U.S.), and **4.2% with very low food security, significantly below the U.S.** (U.S.: 13.3% and 5.2%). Nationally in 2024, *"13.7 percent (18.3 million) of U.S. households were food insecure at some time during 2024."*

**6. Montana renters by income (NLIHC, The Gap, 2024 data).** NLIHC's definition: *"Renter households spending more than 30% of their income on housing costs and utilities are cost burdened; those spending more than half of their income are severely cost burdened."* For Montana: 30,831 extremely low-income renter households; 14,163 affordable and available rental homes for them; **46 affordable and available homes per 100 extremely low-income renter households.** **Cost burdened: 85% of extremely low-income renters, 67% from there to 50% of area median income, 35% at 51% to 80%, 20% at 81% to 100%. Severely cost burdened: 61%, 22%, 9% and 2%.**

**7. Montana's housing wage (NLIHC, Out of Reach).** Minimum wage $10.85; **two-bedroom housing wage $29.97**; one-bedroom fair market rent $1,240 a month; at minimum wage, 88 hours of work a week to afford it. 141,459 renter households, 21% of them below 30% of area median income.

**8. Energy burden, defined, and LEAD's data limit (DOE).** *"Energy burden is defined as the average annual housing energy costs divided by the average annual household income."* LEAD tabulates by state, county, city, census tract and tribal area, by income band, tenure, building age, building type and heating fuel. Its stated limit: *"In the ACS PUMS, electricity and gas expenditures are taken for only a single month and that month is not reported publicly."* The Montana file holds 56 counties and their tracts; tribal areas are defined by tract overlaps published as a separate list.

## Relevance to indelible

- **Every Deep Dive indicator in deliverable 3 now has a Montana number to start from**, and for unhealthy days, food insecurity and severe housing cost burden, a number for every county. The synthesis carries them.
- **The places CoBuild may most want to serve are where the public numbers are weakest.** Glacier, Roosevelt and Big Horn counties, whose populations are majority American Indian on CHR's 2025 figures, lead the state on unhealthy days and food insecurity. **They are small counties, where claim 2 says the estimate is mostly model.** That is the opening the BRIC authors also named ([[cutter-disaster-resilience-indicators-2010]]): **consented, locally gathered records could confirm or correct a modeled figure, which CHR itself calls particularly valuable.** It is the walk's thesis, an anchor in local evidence in place of a reach from a model, applied to community well-being.
- **Two food insecurity figures, two measures.** ERS counts households from survey answers (11.7%); CHR counts people from a model (12.3%). **CoBuild should name which one it compares against, every time.**
- **Housing: the 30% threshold matters most at the bottom.** NLIHC's figures show cost burden falling steeply with income. **CoBuild's participants' income band decides which baseline is fair to compare with.**
- **Figures about tribal areas and majority-Native counties are collective data.** Publishing a reservation's figures, even from public sources, should be done with that Nation ([[care-principles-indigenous-data-governance-2019]]; [[fnigc-ocap-path-to-first-nations-information-governance-2014]]). R1's reading.

## Open questions

- Montana BRFSS's own annual report (DPHHS) for state figures with tribal breakouts, not read.
- The CHR technical document's full methods, and CHR's race-specific values for American Indian residents in the 2025 release, not read.
- The ERS report *Household Food Security in the United States in 2024* itself, not read; whether ERS will publish 2025 data was not checked.
- LEAD's own tribal-area figures as DOE computes them (the interactive tool), against R1's tract-overlap derivation.
- County-level 30% housing cost burden (ACS table B25070) needs a Census API key or the data.census.gov interface.

## Child links to follow

- Montana DPHHS, Behavioral Risk Factor Surveillance System reports: https://dphhs.mt.gov/publichealth/BRFSS/
- Feeding America, Map the Meal Gap (county and congressional district food insecurity).
- NLIHC, 2026 Out of Reach state report for Montana (`2026-OOR-MT.pdf`).

```refs
- key: ers-food-security-key-statistics-2026
  authors: USDA Economic Research Service
  title: Food Security in the U.S., Key Statistics & Graphics (with state data file, 2022 to 2024)
  year: 2026
  publisher: USDA Economic Research Service
  url: https://www.ers.usda.gov/topics/food-nutrition-assistance/food-security-in-the-u-s/key-statistics-graphics
  type: webpage
  status: agent-verified
- key: nlihc-gap-montana-2026
  authors: National Low Income Housing Coalition
  title: The Gap, Montana (2024 data)
  year: 2026
  publisher: National Low Income Housing Coalition
  url: https://nlihc.org/gap/state/mt
  type: webpage
  status: agent-verified
- key: nlihc-out-of-reach-montana-2026
  authors: National Low Income Housing Coalition
  title: Out of Reach 2026, Montana
  year: 2026
  publisher: National Low Income Housing Coalition
  url: https://nlihc.org/oor/state/mt
  type: webpage
  status: agent-verified
- key: doe-lead-2022-update-data
  authors: U.S. Department of Energy
  title: Low-Income Energy Affordability Data (LEAD) Tool, 2022 update (data files and methodology)
  year: 2024
  publisher: OpenEI
  url: https://data.openei.org/submissions/6219
  type: dataset
  status: agent-verified
```
