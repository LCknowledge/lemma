---
node: ghorbani-zou-data-shapley-2019
cluster: consent-and-contribution
themes: [formal-models, ai-control]
status: analyzed
title: "Data Shapley: Equitable Valuation of Data for Machine Learning"
author: "Amirata Ghorbani, James Zou"
url: https://proceedings.mlr.press/v97/ghorbani19c.html
source_type: paper
date_published: 2019
date_captured: 2026-11-22
epistemic_status: "**Primary: the published paper, Proceedings of the 36th International Conference on Machine Learning (PMLR 97), PDF fetched 22 November 2026 (sha256 prefix 48979f27f610c834).** Read: abstract, introduction, section 2 (equitable properties and Proposition 2.1), the opening of section 3 (approximation), section 5 (related work) and section 6 (discussion). **Not read: the approximation algorithms in detail, section 4 (experiments) and the appendices.** Peer-reviewed. Quotations machine-checked against the extracted text."
relevance: "PC-64 area C (Shapley-value attribution: which attribution methods are honest at small scale), and link 5 (sharing value by contribution)."
parents: []
children: []
cite_authors: "Ghorbani, A., & Zou, J."
cite_year: 2019
cite_title: "Data Shapley: Equitable valuation of data for machine learning"
cite_container: "Proceedings of the 36th International Conference on Machine Learning"
cite_volume: "97"
cite_publisher: "PMLR"
cite_url: "https://proceedings.mlr.press/v97/ghorbani19c.html"
cite_type: conference-paper
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Data Shapley: the one fair rule for splitting credit among data, and why it is context-bound

## Summary

**Data Shapley values each training datum by its average marginal contribution to a model's performance over all subsets of the other data.** The authors show it is the only valuation satisfying three fairness properties (no value for data that never helps, equal value for data that always helps equally, and additivity), which is Shapley's 1953 result applied to data. **Two limits matter for CoBuild: a datum's value depends on the model, the metric and the other data, so it is not a fixed property of the person's contribution; and exact computation is exponential in the number of contributors.** The authors themselves do not propose paying people their Shapley value.

## Key claims (with quotes)

**1. The motivating question is compensation.** *"For example, in healthcare and consumer markets, it has been suggested that individuals should be compensated for the data that they generate, but it is not clear what is an equitable valuation for individual data."*

**2. Value is relative to a model, a metric and the other data.** *"Note that we do not define a universal value for data. Instead, the value of each datum depend on the learning algorithm, the performance metric as well as on other data in the training set."*

**3. Why leave-one-out fails.** With duplicated data, *"the leave-one-out approach would assign every training point zero value, regardless of how well the actual predictor performs."*

**4. Uniqueness.** *"Data Shapley uniquely satisfies three natural properties of equitable data valuation."* (Proposition 2.1 gives the formula; the proof reduces to the game-theoretic Shapley value.)

**5. Cost.** *"As mentioned, computing the Shapley value has exponential complexity in number of data points n."* The paper develops Monte Carlo and gradient approximations.

**6. The authors' own caution.** *"We acknowledge that there are nuances in the value of data—e.g. privacy, personal association—not captured by our framework. Moreover we do not propose that people should be exactly compensated by their data Shapley value; we believe data Shapley is more useful for the quantitative insight it provides."*

**7. Context again.** *"A datum that is not valuable for one context could be very valuable if the context changes."*

## Relevance to indelible

- **Shapley is the principled answer to "split value by contribution" when there is a measurable score to split.** Its fairness properties (claim 4) are the ones a cooperative would want. **CoBuild's request names it, and this is its foundation.**
- **It is not honest at CoBuild's scale for outcomes, for a reason the paper makes plain (claim 2): it needs a value for every subset of contributors.** For a model, that value can be computed by retraining. **For a community outcome (did a food program improve resilience), the value of the same program run without some members' data is a counterfactual nobody observed.** Computing a Shapley share of an outcome would put false precision on a guess. This is R1's inference from the paper's setup, not the authors' claim.
- **Where it can be honest is narrow and measurable**: valuing contributed data to something the Hub computes and scores, such as a forecast of event attendance. **Small n makes exact computation feasible there** (claim 5's exponential cost is small at ten or twenty contributors).
- **Claim 6 aligns with this cluster's other sources**: value is not only marginal accuracy; privacy and personal association matter. **For returns, the recorded-contribution basis ([[mayne-contribution-analysis-2008]], [[wilson-grau-britt-outcome-harvesting-2013]]) stays primary**, with Shapley used as insight where a score exists.
- **Paying by data value interacts with free consent**, CoBuild's own concern in area E: a payment proportional to usefulness could pressure people to share more. Not addressed by the paper.

## Open questions

- Later work on group or collective Shapley values (the paper's own Figure 5 mentions "Group Shapley"), and on Shapley for data marketplaces, unread.
- Shapley-based attribution in evaluation practice outside machine learning, not searched.

## Child links to follow

- Shapley, L. S. (1953). A value for n-person games. Contributions to the Theory of Games II.
- Jia et al. (2019), Towards efficient data valuation based on the Shapley value (AISTATS).
