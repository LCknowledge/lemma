---
node: emva-1288-linear-4-0-camera-characterization-2021
cluster: reconstruction-provenance
themes: [metrology, sensor-root-of-trust, standards-bodies]
status: analyzed
title: "EMVA Standard 1288, Release 4.0 Linear (European Machine Vision Association, 16 June 2021): how a camera's noise, sensitivity, linearity, dark current and defect pixels are measured and published, with self-certified compliance and a datasheet whose nature (typical, individual or guaranteed) must be stated"
author: "European Machine Vision Association (EMVA)"
url: https://www.emva.org/wp-content/uploads/EMVA1288Linear_4.0Release.pdf
source_type: standard
date_published: 2021-06-16
date_captured: 2026-11-24
epistemic_status: "**Primary, the standard's own PDF from emva.org, fetched 24 November 2026 (sha256 prefix 7d9839c3d0942169), 51 pages, licensed CC BY-ND 4.0.** **Read: the preface (rights, licensing, 'About this Standard'), section 1 (introduction and scope, structure), the passage on the statistical uncertainty of the variance estimate (section 6), and the photon transfer passage reporting gain with its one-sigma uncertainty.** The mathematical model, the measuring setup and the other evaluation methods were not read. The General release (for non-linear cameras) was not read. Text extracted with pypdf; quotations machine-checked against the extracted text."
relevance: "Strand (e), sensors throughout: the standard method for stating how well an image sensor measures, which is what a sealed image would need to carry, or point to, for its accuracy to be checkable."
parents: [jcgm-vim-gum-measurement-uncertainty]
children: []
cite_authors: "European Machine Vision Association"
cite_year: 2021
cite_title: "EMVA standard 1288: Standard for characterization of image sensors and cameras (Release 4.0 Linear)"
cite_container: "European Machine Vision Association"
cite_url: "https://www.emva.org/wp-content/uploads/EMVA1288Linear_4.0Release.pdf"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# EMVA 1288: characterizing an image sensor

## Summary

**EMVA 1288 is the machine-vision industry's standard for measuring and publishing how a camera or image sensor performs**: linearity, sensitivity, noise, dark current, non-uniformity across the pixel array, defect pixels and spectral sensitivity. It is endorsed by the G3 group of machine-vision associations (US, China, Japan, Germany) and free to read.
- **Results are published as a datasheet** with mandatory measurements and graphs.
- **The publisher chooses what kind of data to give** (typical, one unit's, guaranteed, or guaranteed over life) **and must say which.**
- **Compliance is self-certified** by the licensee; EMVA can withdraw the logo license.
- **Some results carry their statistical uncertainty**, such as the system gain with a one-sigma uncertainty from the regression.

## Key claims (with quotes)

**1. What it covers.** *"this release of the standard covers all digital cameras with linear photo response characteristics."* Its sections address *"linearity, sensitivity, and noise for monochrome and color cameras"*, *"dark current"*, and *"sensor array nonuniformities and characterization of defect pixels"*.

**2. The nature of the data must be stated.** *"It is up to the publisher of the datasheet to decide if he wishes to publish typical data, data of an individual component, guaranteed data, or even guaranteed performance over life time of the component. However it shall clearly be indicated what the nature of the presented data is."*

**3. Self-certification.** *"Licensed users will self-certify compliance of their measurement setup, computation and representation with which the “EMVA standard 1288 compliant” logo is used."* And: *"EMVA keeps the right to withdraw the granted license if a licensee violates one the license rules."*

**4. The full datasheet travels with any claim.** *"Anybody publishing data claimed to be EMVA standard 1288 compliant or provides them to a customer or any third party also has to provide the full datasheet"*.

**5. Uncertainty is stated for some results.** *"The system gain K is given with its one-sigma statistical uncertainty in percent, computed from the linear regression."* And for the variance estimate: *"This means that for a megapixel image sensor the standard deviation in the estimation of the temporal variance is about 0.14%."*

## Relevance to indelible

- ⭐ **This is what "the sensor's calibration and uncertainty" means for a camera, in a published method.** The foundations found that a sealed image carries no statement of how well the sensor measures (`corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`, section 4). **EMVA 1288 defines that statement for image sensors: noise, linearity, dark current, defect pixels, with uncertainty on key parameters** (claims 1 and 5). R1's reading: a capture record could point to the capturing sensor's EMVA 1288 datasheet, by hash, as the evidence of its process. That is a finding about the standard, not a candidate mechanism.
- **Typical is not individual** (claim 2). A datasheet of typical data says how a model of camera performs, not how the unit that took this picture performs. **Only "data of an individual component" speaks to a particular capture**, and the standard requires the publisher to say which it is. R1's reading; it is ASPRS's "produced to meet" against "tested to meet" in sensor form ([[asprs-positional-accuracy-standards-ed2-v2-2024]]).
- **Compliance is self-certified** (claim 3). In Hadfield and Clark's terms there is no independent checker of the checker ([[hadfield-clark-regulatory-markets-2026]]); the logo's sanction is withdrawal of the license.
- **Temperature and drift matter.** Dark current depends on temperature, which the standard's dark-current section addresses (not read in full). **A characterization made at one temperature describes the sensor at that temperature**, which is why calibration needs a time and condition stamp (SSN's drift; [[sensor-and-capture-standards-uncertainty-2026]]).

## Open questions

- The mathematical model and the measuring setup (sections 2 to 9); the summary datasheet format (section 10.2).
- The General release for non-linear cameras and cameras with unknown pre-processing, which describes most phone and drone cameras.
- Whether any capture-provenance system references an EMVA 1288 datasheet; none found in the corpus.
