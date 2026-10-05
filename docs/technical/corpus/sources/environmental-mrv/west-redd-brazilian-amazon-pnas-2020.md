---
node: west-redd-brazilian-amazon-pnas-2020
cluster: environmental-mrv
themes: [environmental-mrv, earth-observation, remote-sensing]
status: analyzed
title: "West et al., PNAS 2020: for 12 Verra-certified REDD+ projects in the Brazilian Amazon, satellite-measured synthetic controls found no significant reduction in deforestation except in one project, and every baseline built on historical trends overstated deforestation, partly because Brazil's own crackdown cut regional deforestation after 2004; the method the 2023 Science study extended"
author: "Thales A. P. West, Jan Börner, Erin O. Sills, Andreas Kontoleon"
url: https://doi.org/10.1073/pnas.2004334117
source_type: paper
date_published: 2020-09-14
date_captured: 2026-10-04
epistemic_status: "**Peer-reviewed (PNAS 117(39), 24188-24194; DOI 10.1073/pnas.2004334117).** **Read from the University of Cambridge repository copy, which the repository labels the accepted version**: the 15-page manuscript and the 28-page Supporting Information. Extracted locally with pypdf (5,843 and 6,666 words; sha256 of the manuscript PDF begins `8bee43f0a6d64891`, of the SI `6eafe4b6fbc9092a`); manuscript line numbers were stripped before checking. **Main text read in full; SI text sections read in full, SI tables S1-S2 read, remaining figures and tables not read.** **Every quotation below was machine-checked against the extracted text.** ⚠ **Not the typeset PNAS text** (PNAS and PMC both refused automated access on 4 October); wording may differ. ⚠ Deforestation is measured with **MapBiomas** v3.1, not the Global Forest Change product the 2023 study used, so the [[mitchard-rebuttal-west-redd-2023]] critique of GFC does not transfer to this paper as written."
relevance: "PC-48. The precursor to [[west-redd-offsets-synthetic-control-science-2023]], and the cleanest case in the corpus of a regional policy shock making forecast baselines wrong: Brazil's post-2004 enforcement cut deforestation everywhere, so projects whose baselines assumed the old trend appeared to have saved forest they did not."
parents: []
children: [west-redd-offsets-synthetic-control-science-2023]
cite_authors: "West, T. A. P., Börner, J., Sills, E. O., & Kontoleon, A."
cite_year: 2020
cite_title: "Overstated carbon emission reductions from voluntary REDD+ projects in the Brazilian Amazon"
cite_container: "Proceedings of the National Academy of Sciences of the United States of America"
cite_volume: "117"
cite_issue: "39"
cite_pages: "24188-24194"
cite_doi: "10.1073/pnas.2004334117"
cite_identifier: "PMC7533833"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Overstated Carbon Emission Reductions from Voluntary REDD+ Projects in the Brazilian Amazon

## Summary

**The first study, by the authors' account, to compare REDD+ crediting baselines set in advance with counterfactuals built afterwards**: *"To our knowledge, this is the first study that systematically compares deforestation baselines established ex-ante with counterfactual estimates of deforestation constructed ex-post."* It covers *"all VCS-certified REDD+ projects for unplanned deforestation implemented in the Brazilian Amazon in the last decade"*, twelve in all, using Brazil's rural property registry to find comparison properties.

**The finding, in the Significance statement:** *"Results suggest that the accepted methodologies for quantifying carbon credits overstate impacts on avoided deforestation and climate change mitigation."*

## Key claims (with quotes)

**1. Little measurable effect.** *"Overall, we find no significant evidence that voluntary REDD+ projects in the Brazilian Amazon have mitigated forest loss."* Deforestation was lower than the control in four projects, and outside the placebo interval in one: *"this difference is only outside the confidence interval around zero established by the placebo tests in one project ( Maísa"*.

**2. Every trend-based baseline overshot.** *"In all projects that established crediting baselines using historical trends, we find that the crediting baselines significantly overstate deforestation in comparison to the counterfactual estimates based on synthetic controls."* The one exception, Suruí, used a participatory model rather than a historical trend.

**3. The cause is outside the projects.** *"This pattern reflects the confounding effect created by Brazil’s post-2004 efforts to control Amazonian deforestation that were uniquely successful"*. The general rule the authors draw: *"using historical baselines leads to excess carbon credits for projects when deforestation at the regional level drops below the historical baseline. The opposite happens when unanticipated forest threats, such as fires, emerge at the regional scale."*

**4. Credits.** Up to 24.8 million offsets could have been generated on the projects' own estimates; 5.4 million tradable credits had been issued by 2017. *"we find no systematic evidence that the certified carbon offsets claimed by the voluntary projects in our sample (with the exception of Maísa) are associated with additional reductions in deforestation"*. Even for Maísa, *"nearly 40% of the 50 thousand tradable carbon offsets issued by the project by 2017"* may not be additional.

**5. The measurement.** Annual deforestation from MapBiomas v3.1, chosen because the official PRODES series was re-georectified and now starts in 2007: *"We were unable to use the current PRODES data because they would significantly constrain the pretreatment period available for the construction of the synthetic controls."* The authors acknowledge that *"MapBiomas accuracy is lower than TerraClass"*.

**6. Caveats, as stated.** Polygons larger than reported project areas; imperfect matches (*"the synthetic control for Agrocortex is only 61% the size of their project area"*); possibly missing determinants; and *"the period of analysis may not have been long enough to observe significant REDD+ impacts in some cases."*

**7. Not a verdict against the idea.** *"our results do not imply that voluntary REDD+ projects cannot achieve their objectives if designed and implemented effectively."* They recommend shorter baseline revision intervals than the VCS's ten years: *"Our results suggest that this interval should be shorter."*

## Relevance to indelible

⭐⭐ **A forecast that was honest when made can still credit things that did not happen.** The baselines were built by approved methods and audited; the world then changed, because a government cracked down on deforestation. **Nothing in the credit records that change.** A credit is a claim about a counterfactual, and a counterfactual fixed in advance goes stale. This is the general case of the point the corpus makes about any attestation: it is a statement about a reference, and the reference has a date.

⭐ **The instrument differs from the 2023 study.** This paper uses MapBiomas, not Global Forest Change, so the rebuttal's main data objection to the 2023 study ([[mitchard-rebuttal-west-redd-2023]]) does not apply to it as written. Whether other objections (matching, sample) apply is not argued in any source read.

⛔ **What it is NOT evidence for.** Not REDD+ outside the Brazilian Amazon; not planned-deforestation projects (excluded); 12 projects.

**R-CON use (sources only).** *Shown, per the authors:* across 12 Brazilian Amazon REDD+ projects, no significant reduction in deforestation except one, and every trend-based baseline overstated deforestation. *Said:* Brazil's post-2004 enforcement made historical baselines unrealistic; baselines should be revised more often. *Left open:* why projects underperformed, which the authors discuss but do not test.

## Open questions

- **The typeset PNAS text** was not read; quotations need checking there before external use.
- Whether any published critique addresses this paper, as [[mitchard-rebuttal-west-redd-2023]] does the 2023 one. None found in this session's sources.

## Child links to follow

- West, T. A. P., Börner, J., & Fearnside, P. M. (2019). *Climatic benefits from the 2006–2017 avoided deforestation in Amazonian Brazil.* Frontiers in Forests and Global Change 2, 52. The regional reduction the paper leans on.
- Kollmuss, Schneider & Zhezherin (2015) on Joint Implementation and Cames et al. (2016) on the CDM, cited for the claim that most credits in those programs are unlikely to be additional.
