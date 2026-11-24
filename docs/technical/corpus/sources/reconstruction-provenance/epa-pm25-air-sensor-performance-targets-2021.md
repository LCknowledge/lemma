---
node: epa-pm25-air-sensor-performance-targets-2021
cluster: reconstruction-provenance
themes: [metrology, environmental-mrv, sensor-root-of-trust]
status: analyzed
title: "U.S. EPA, Performance Testing Protocols, Metrics, and Target Values for Fine Particulate Matter Air Sensors (EPA/600/R-20/280, February 2021): low-cost sensors tested against collocated reference monitors, with target values for precision, bias, linearity and error, and no certification"
author: "U.S. Environmental Protection Agency, Office of Research and Development"
url: https://cfpub.epa.gov/si/si_public_record_Report.cfm?dirEntryId=350785&Lab=CEMM
source_type: report
date_published: 2021-02
date_captured: 2026-11-24
epistemic_status: "**Primary, the report's PDF from EPA's Science Inventory (download 544837), fetched 24 November 2026 (sha256 prefix 44efc9b6a74e3c46), 79 pages; EPA's air sensor toolbox page (e89a813b28382055) read for context.** **Read: the disclaimer, the executive summary's statement of purpose, Table ES-1 (testing protocols), Table ES-2 (base testing targets) and Table ES-3 (enhanced testing conditions).** The protocols in full, the metric calculations and the appendices were not read. The 2024 supplements (PM10; NO2, CO, SO2) and the ozone report were not read. Text extracted with pypdf; quotations machine-checked against the extracted text."
relevance: "Strand (e), sensors throughout: how a public regulator states the accuracy of low-cost environmental sensors, which bears on community and field sensor networks (CoBuild's deliverable 3; indelible.Infrastructure's environmental capture) and on C2 (scoring against a reference)."
parents: [jcgm-vim-gum-measurement-uncertainty]
children: []
cite_authors: "U.S. Environmental Protection Agency"
cite_year: 2021
cite_title: "Performance testing protocols, metrics, and target values for fine particulate matter air sensors: Use in ambient, outdoor, fixed site, non-regulatory supplemental and informational monitoring applications (EPA/600/R-20/280)"
cite_container: "U.S. Environmental Protection Agency"
cite_url: "https://cfpub.epa.gov/si/si_public_record_Report.cfm?dirEntryId=350785&Lab=CEMM"
cite_identifier: "EPA/600/R-20/280"
cite_type: report
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# EPA's performance targets for PM2.5 air sensors

## Summary

**Low-cost air sensors will not meet the requirements for regulatory monitors, so EPA set separate testing protocols and target values for non-regulatory use.**
- **Base testing:** at least three sensors beside a regulatory reference monitor for at least 30 days, at two sites in different climates.
- **Enhanced testing (laboratory):** the effects of humidity and temperature, drift, and accuracy at high concentrations.
- **Targets for base testing** (24-hour averages): precision (SD ≤ 5 µg/m³ or CV ≤ 30%), bias (slope 1.0 ± 0.35, intercept within ±5 µg/m³), linearity (R² ≥ 0.70), error (RMSE ≤ 7 µg/m³ or NRMSE ≤ 30%).
- **Testing results are not certification or endorsement by EPA.**

## Key claims (with quotes)

**1. Why a separate standard.** Regulatory programs *"contain standards and performance certification processes for air quality instruments used for regulatory monitoring purposes, it is recognized that air sensors will likely not meet those stringent requirements."* And: *"Currently, there are no standard testing protocols or targets for air sensors."*

**2. Field testing against a reference.** Base testing *"Consists of field deployments of at least three replicate PM2.5 air sensors with collocated FRM/FEM monitors for a minimum of 30 days each, at two test sites within different climate regions."*

**3. Laboratory testing for conditions.** Enhanced testing covers *"the effect of temperature and relative humidity; drift; and accuracy at higher concentration levels."*

**4. Not certification.** *"Testing results do not constitute certification or endorsement by the U.S. EPA."*

**5. Targets are of their time.** *"The performance metrics and target values for base and enhanced testing are recommended based on the current knowledge of PM2.5 air sensors at the time this report was released."*

## Relevance to indelible

- ⭐ **Environmental sensors are judged the way the walk keeps finding: against an independent reference, in the field.** Collocation with a regulatory monitor (claim 2) is the checkpoint of ASPRS ([[asprs-positional-accuracy-standards-ed2-v2-2024]]) and the ground truth of C2. **A community sensor reading is only as trustworthy as its record of collocation, drift and conditions**, which none of the capture standards read would carry ([[sensor-and-capture-standards-uncertainty-2026]]; ISO 19156's optional slots, [[ogc-iso-19156-observations-measurements-samples-2023]]).
- **Humidity, temperature and drift change the answer** (claim 3). R1's reading: a sealed low-cost sensor reading needs the conditions and the time since last collocation to be interpretable, the time dimension of calibration found in the foundations.
- **Testing is not certification** (claim 4), and targets are provisional (claim 5). **A sensor "meeting EPA targets" is a statement about a tested model under tested conditions**, not about a unit in the field today. It is EMVA's typical-against-individual distinction ([[emva-1288-linear-4-0-camera-characterization-2021]]).
- **For CoBuild (deliverable 3) and Montana field work**, wildfire-smoke PM2.5 is the obvious case: high concentrations are exactly where enhanced testing applies. R1's reading; whether any CoBuild indicator uses low-cost sensors is not established here.

## Open questions

- The full protocols and the metric calculations; the 2024 supplements; the ozone report.
- Whether EPA's later work (for example on smoke corrections for consumer PM sensors) changes the targets; not searched.
