---
node: mitchard-rebuttal-west-redd-2023
cluster: environmental-mrv
themes: [environmental-mrv, earth-observation, remote-sensing]
status: analyzed
title: "Mitchard et al., 2023 rebuttal of West et al.: the satellite forest-loss product West used is, by its own providers' account, not meant for area estimates and would understate avoided deforestation; the synthetic controls are poorly matched and unstable; correcting two calculation errors raises West's 'real' share of credits from 6.1% to 9.8%; and 24 projects cannot speak for all REDD+. Preprint, not peer-reviewed; five authors work for a forest-monitoring data company and one sits on a Verra advisory group"
author: "Edward T. A. Mitchard, Harry Carstairs, Riccardo Cosenza, Sassan S. Saatchi, Jason Funk, Paula Nieto Quintano, Thom Brade, Iain M. McNicol, Patrick Meir, Murray B. Collins, Eric Nowak"
url: https://arxiv.org/abs/2312.06793
source_type: paper
date_published: 2023-12-11
date_captured: 2026-10-04
epistemic_status: "**Preprint, not peer-reviewed** (arXiv:2312.06793 v1, submitted 11 December 2023, the only version listed on 4 October 2026; also posted to SSRN). **Read in full from the arXiv PDF**, main text, notes and supplementary materials (Tables S1-S6; figures do not extract). Extracted locally with pypdf (7,224 words; sha256 of the PDF begins `8cc5841326fb45c0`). **Every quotation below was machine-checked against the extracted text** (whitespace- and ligature-tolerant matching). ⚠ **Interested parties, by their own declaration**: *'ETAM, HC, PNQ, TB and MC are employed by Space Intelligence, a company providing data for nature-based project identification, screening, and monitoring. EN is an independent (non-remunerated) expert member of the Verified Carbon Standard (VCS) Advisory Group at Verra.'* ⚠ **Its strongest number, the 89% understatement for African drylands, rests on a study co-authored by two of its own authors** (McNicol, Ryan & Mitchard, 2018). ⚠ **It refers to West's tables by the published numbering; the copy of West in this corpus is the accepted manuscript, whose numbering may differ** (it cites 'Table S1' for the ex-ante totals that appear in Table S5 of the manuscript)."
relevance: "PC-48. The other side of the West et al. dispute, recorded so that neither side is cited alone. Its central argument is about the fitness of a global remote-sensing product to adjudicate project-level claims, which is the question environmental MRV turns on."
parents: [west-redd-offsets-synthetic-control-science-2023]
children: []
cite_authors: "Mitchard, E. T. A., Carstairs, H., Cosenza, R., Saatchi, S. S., Funk, J., Nieto Quintano, P., Brade, T., McNicol, I. M., Meir, P., Collins, M. B., & Nowak, E."
cite_year: 2023
cite_title: "Serious errors impair an assessment of forest carbon projects: A rebuttal of West et al. (2023)"
cite_container: "arXiv"
cite_identifier: "arXiv:2312.06793"
cite_doi: "10.48550/arXiv.2312.06793"
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# Serious Errors Impair an Assessment of Forest Carbon Projects: A Rebuttal of West et al. (2023)

## Summary

**A rebuttal of [[west-redd-offsets-synthetic-control-science-2023]], calling for it to be retracted or heavily revised.** Its three main arguments: the satellite data are the wrong instrument for this comparison; the synthetic controls fail reasonable validation tests and move a lot under small changes; and two calculation errors bias the result against the projects. A fourth point concerns sample size.

**Its one-sentence summary:** *"The result of West et al. (1) that most REDD projects do not deliver carbon benefits is undermined by major flaws."*

## Key claims (with quotes)

**1. The satellite product, used against its providers' guidance.** The Global Forest Change dataset is described by its providers as a stratifier for sampling, and the rebuttal quotes the data website: *"definitive area estimation should not be made using pixel counts from the forest loss layers"*. **The mechanism argued:** if the product misses some real deforestation and flags some false deforestation equally inside projects and controls, the measured difference shrinks by the detection rate minus the false-alarm rate. Using the providers' own wet-tropics accuracy figures, *"leading to underestimation of real avoided deforestation by 17%."* Using a dryland African study, *"We calculate that in this region this error rate would lead to an 89% understatement of project carbon benefits"*. ⚠ That study is by two of the rebuttal's authors (see epistemic status). **It also argues the product changed method mid-period**: *"a change in method and the use of Landsat 8 caused a big increase in detections post 2012"*.

**2. Poorly matched controls.** Controls were drawn from random circles across whole countries, omitting *"‘distance to roads’ - identified by Busch & Ferretti-Gallon (12) as the single most important driver of deforestation risk."* The worked example is a DRC rainforest project matched to areas of which *"only 1 of the 4 selected donor areas for site DRC 934 is in a closed canopy forest like the PA"*, and where *"the chosen SCs for site DRC 934 all have 0% ‘Logging concession cover’, whereas the project has 100%"*. From this: *"a lack of significant difference in deforestation rates between PAs and SCs after project implementation is not surprising, and indeed could even itself indicate project success."*

**3. Validation, re-run.** West's own test passed most sites; with stricter tests the rebuttal proposes, *"we find that only 7 out of 30 PAs pass the requirement in Equation 3"*, and with both of its tests *"24 out of 30 PAs would fail."* ⚠ **The thresholds are the rebuttal's choice**, and one is set empirically: *"as this seemed to keep only projects where by eye the match appeared strong in the validation period."*

**4. Instability.** Removing one filtering step West used *"leads to reversal of outcomes for 7 of the PAs."*

**5. Two calculation errors.** First, West compared against credits the projects expected rather than credits actually issued, which is lower after deductions. Second, pre-project deforestation was added to the baselines, *"inflating the baseline deforestation by a mean of 18.0%"*. Combined: *"the ‘proportion of credits that deliver real carbon benefits’ should be increased by 61.6%"*. **The rebuttal is candid that this changes the headline little**: *"an increase in effectiveness from 6.1% to 9.8% is still far from 100%"*.

**6. Sample.** *"there are 103 registered Verra REDD projects (4), so they cover only 23%"*, and the sample *"is not random"*.

**7. What it does not claim.** *"It is certainly possible that some REDD projects have issued more credits than, in retrospect, was warranted: but that is not possible to prove using West et al.’s approach."* Its call: *"We call for future studies on REDD project effectiveness that use locally tuned forest change data with known accuracies or point-based sampling approaches to quantify deforestation."*

**8. Interests, in its own words.** Five authors are employed by Space Intelligence; one serves on Verra's VCS Advisory Group. The rebuttal adds: *"These affiliations demonstrate the authors’ knowledge and passion for the topic, but did not influence the scientific rigor of their analysis."*

## Relevance to indelible

⭐⭐ **The dispute is a dispute about the instrument.** West used one global satellite product consistently everywhere; the rebuttal says that product is the wrong tool for area comparisons and that locally tuned or sample-based measurement is needed. **Neither side argues that the projects' own reporting settles the question.** For environmental MRV, the question of who measures, with what, and with what known error is the whole question, and this exchange shows two expert groups unable to agree on it in public.

⭐ **And the interests sit on one side in the open, which is how they should.** The rebuttal declares its authors' commercial and standards-body ties. A reader should weigh that, not dismiss the argument for it: the GFC usage guidance it quotes is the providers' own, and the calculation points are checkable against West's tables.

⛔ **What it is NOT evidence for.** Not that the projects worked: the rebuttal itself says it cannot show that. Not peer-reviewed. Not a re-analysis with better data; it argues what better data would show and asks for it.

**R-CON use (sources only).** *Said:* the satellite product used is unsuited to these area comparisons and likely understates avoided deforestation; the controls are poorly matched; corrected calculations raise the "real" share of credits from 6.1% to 9.8%. *Interests declared:* five authors at a monitoring-data company, one on a Verra advisory group. *Left open:* any re-analysis with locally tuned data; a reply from West et al.

## Open questions

- **The 1,620,202 figure for DRC project 1359** in this paper's Table S2 equals the figure for Colombian project 1395 in West's Table S4; see [[west-redd-offsets-synthetic-control-science-2023]]. Our observation; unchecked against the typeset Science supplement or the Verra registry.
- **No reply by West et al. was found** on 4 October 2026; not established that none exists.
- The GFC website text it quotes (*"definitive area estimation should not be made using pixel counts from the forest loss layers"*) is quoted here as the rebuttal printed it. **Opened 4 October 2026 (R1, session 5):** every GFC download page from v1.9 to v1.12 reads *"pixels counts"*; the rebuttal silently corrected the typo. Substance unchanged; logged as FAB-015 (minor).

## Child links to follow

- McNicol, I. M., Ryan, C. M., & Mitchard, E. T. A. (2018). *Carbon losses from deforestation and widespread degradation offset by extensive growth in African woodlands.* Nature Communications 9, 3045. The basis of the 89% figure.
- Hansen et al., Global Forest Change data and usage notes (storage.googleapis.com/earthenginepartners-hansen/), to open directly.
- *Sensitivity of estimates of the effectiveness of REDD+ projects to matching* (bioRxiv 2024.05.22.595326), surfaced in search; unread.
