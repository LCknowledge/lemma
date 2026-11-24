---
node: osfi-e23-model-risk-management-2027
cluster: trustworthy-record-foundations
themes: [regulatory, ai-control, epistemic-infrastructure]
status: analyzed
title: "OSFI Guideline E-23, Model Risk Management (2027): published 11 September 2025, effective 1 May 2027"
author: Office of the Superintendent of Financial Institutions (Canada)
url: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/guideline-e-23-model-risk-management-2027
source_type: legal
date_published: 2025-09-11
date_captured: 2026-11-23
epistemic_status: "**Primary: the guideline's own page on osfi-bsif.gc.ca, fetched 23 November 2026 (sha256 prefix 6c72027375d7a49c), read in full as page text except the appendices and footnotes.** A principles-based supervisory guideline for federally regulated Canadian financial institutions; **not effective until 1 May 2027**. Named in the 2026 Hinton Lectures (PC-63's source); the lecture's own use of it is the Steward's listening material, not cited here. Quotations machine-checked against the extracted text."
relevance: "PC-63, what makes a model trustworthy, from a regulator: a working definition of a model and of model risk, and the lifecycle controls a supervisor expects, including data that is accurate and traceable."
parents: []
children: []
cite_authors: "Office of the Superintendent of Financial Institutions"
cite_year: 2025
cite_date: "2025, September 11"
cite_title: "Guideline E-23: Model risk management (2027)"
cite_container: "Office of the Superintendent of Financial Institutions"
cite_url: "https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/guideline-e-23-model-risk-management-2027"
cite_type: legal
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# OSFI Guideline E-23: model risk management

## Summary

**Canada's financial supervisor expects every federally regulated bank and insurer to manage model risk across the whole lifecycle, AI models included**, from 1 May 2027:
- know every model and its risk;
- rate the risk;
- keep the data accurate, representative, compliant, **traceable** and timely;
- have models reviewed independently of their developers;
- deploy under change control;
- monitor for drift;
- decommission deliberately.

**It defines a model broadly enough to cover any AI system that turns inputs into results.** It is principles-based and proportional to an institution's size and risk.

## Key claims (with quotes)

**1. What a model is.** *"An application of theoretical, empirical, judgmental assumptions or statistical techniques, including AI/ML methods, which processes input data to generate results."* It has three components: data input, processing, and results.

**2. What model risk is.** *"the risk of adverse financial impact (for example, inadequate capital, financial losses, inadequate liquidity, operational, or reputational consequences) arising from the design, development, deployment, and/or use of a model."*

**3. The outcomes expected.** *"Model risk is well understood and managed across the enterprise. Model risk is managed using a risk-based approach. Model governance covers the entire model lifecycle."*

**4. Integrity.** *"Model risk management should be conducted with integrity, at all times, particularly in a world where newer use cases, including those powered by AI, play a greater role in day-to-day operations."*

**5. Data must be traceable.** Data used for models should be *"accurate and fit-for-use"*, *"relevant and representative"*, *"compliant"*, *"traceable (that is, having documented lineage and provenance)"* and *"timely"*. *"One important purpose of the above data properties is to enhance the explainability of the model and associated outputs."*

**6. Flawed data persists in AI outputs.** *"This is especially crucial for AI/ML models, since they can easily mirror unwarranted data relationships and preserve them in the outputs."*

**7. Independent review.** *"The model review process should be independent from model development. It should validate that models are properly specified, working as intended, and fit-for-purpose."*

**8. Deployment keeps integrity.** *"Integrating models into operational settings should preserve their integrity and reliability."*

**9. Monitoring for drift.** *"Model monitoring ensures models remain fit-for-purpose and aims to detect performance issues or breaches. This may be particularly challenging for complex AI/ML models, where scalability, performance, and monitoring for model drift are critical."*

## Relevance to indelible

- **For PC-63, this is a regulator's working answer to "what makes a model trustworthy"**: not a property of the model alone, but **a governed lifecycle around it**: inventory, risk rating, data with provenance, independent review, controlled deployment, monitoring, decommissioning. **It is the same answer the corpus reached for CoBuild's assistant** (guarantees from the system around the model, deliverable 9 of `corpus/syntheses/PC64_RESPONSE_TO_COBUILD.md`), reached by a supervisor.
- **Claim 5 makes provenance a supervisory expectation.** "Traceable (that is, having documented lineage and provenance)" is the record discipline the walk seals, required of a model's training and input data. **A sealed, traceable input record is something a bank would be expected to have from May 2027.** R1's reading; whether OSFI would accept any particular mechanism is not addressed.
- **"Accurate", "representative" and "traceable" are three of metrology's and diplomatics' properties in a regulator's words** ([[jcgm-vim-gum-measurement-uncertainty]]; [[duranti-diplomatics-part-1-1989]]). **Drift (claim 9) is the model-side twin of sensor drift** ([[sensor-and-capture-standards-uncertainty-2026]]).
- **Claim 7's independence of review is the structural point** that recurs across the corpus: the reference must be checkable by someone with no stake in the result (the offset-credit findings, `badgley-california-forest-offsets-overcrediting-gcb-2022`).
- **It binds Canadian federally regulated financial institutions only**; it is a reference design, not a rule for any `indelible.` venture or for Lemma.

## Open questions

- The appendices and OSFI's backgrounder; how E-23 relates to the Financial Stability Board's sound practices for AI, which OSFI links.
- Comparable US supervision (the Federal Reserve's SR 11-7), not read.
