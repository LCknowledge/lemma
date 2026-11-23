---
node: fader-hardie-projecting-retention-2006
cluster: consent-and-contribution
themes: [formal-models]
status: analyzed
title: "How to Project Customer Retention"
author: "Peter S. Fader, Bruce G. S. Hardie"
url: http://www.brucehardie.com/papers/021/sbg_2006-05-30.pdf
source_type: paper
date_published: 2006-05
date_captured: 2026-11-22
epistemic_status: "**Primary: the authors' working-paper version of May 2006, PDF fetched 22 November 2026 from Hardie's site (sha256 prefix 2148c33131c44301).** Read: abstract, introduction, section 3's model story and the heterogeneity result, and section 4 (discussion, limits to application). **Not read: section 2's curve-fitting comparison in detail, section 4.2 onward, and the Excel appendix.** The published version (Journal of Interactive Marketing, 2007) was not read; its text may differ. Quotations machine-checked against the extracted text."
relevance: "PC-64 area F (longitudinal and cohort methods that suit community organizations: sign-up, attendance, return, contribution; retention measures)."
parents: []
children: []
cite_authors: "Fader, P. S., & Hardie, B. G. S."
cite_year: 2006
cite_title: "How to project customer retention [Working paper]"
cite_container: "brucehardie.com"
cite_url: "http://www.brucehardie.com/papers/021/sbg_2006-05-30.pdf"
cite_type: report
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Projecting retention: a spreadsheet model, the "ruse of heterogeneity", and which model fits which setting

## Summary

**Fader and Hardie show that a simple probability model (the shifted-beta-geometric) projects how many of a cohort will still be active, runs in a spreadsheet, and beats curve-fitting.** Two findings matter for a community organization. **First, retention that rises over time does not mean people are becoming more committed**: it can arise only because the least committed leave first. **Second, the model fits only one of four settings**; community event attendance, where nobody formally leaves, needs a different model from the same family.

## Key claims (with quotes)

**1. Definitions.** *"the retention rate for period t (rt) is defined as the proportion of customers active at the end of period t − 1 who are still active at the end of period t"*. The survivor function is *"the probability that a customer has “survived” to time t (i.e., is still active at t)."*

**2. A spreadsheet model.** The shifted-beta-geometric *"can be implemented in a simple Microsoft Excel spreadsheet and provides remarkably accurate forecasts and other useful diagnostics about customer retention."*

**3. The ruse of heterogeneity.** *"the observed phenomenon of retention rates increasing over time is simply due to heterogeneity (i.e., the high churn customers drop out early in the observation period, with the remaining customers having lower churn probabilities)."* This *"is often overlooked by those attempting to make sense of various aggregate patterns of customer behavior."*

**4. Four settings, four models.** *"In a “contractual” setting, the time at which the customer becomes inactive is observed (e.g., when the customer fails to renewal his subscription)."* In a noncontractual setting *"the point in time at which the customer becomes inactive is not observed"*, and *"The challenge is how to differentiate between a customer who has ended his “relationship” with the firm versus one who is merely in the midst of a long hiatus between transactions."* For discrete-time noncontractual settings *"we have the BG/BB model (Fader et al. 2004)."*

**5. Right tool for the task.** *"It is therefore important to use the right model for the task at hand, and to acknowledge the limitations to application of any model we develop."*

## Relevance to indelible

- **CoBuild has both settings.** Annual membership is contractual and discrete (claim 4): the sBG model applies, in a spreadsheet. **Event attendance is noncontractual and discrete**: nobody cancels, they just stop coming, so the BG/BB model (unread) is the right one. **A Hub that reports "retention" without saying which setting it measures will mislead.**
- **Claim 3 protects CoBuild from a flattering mistake**: a rising return rate among those still attending may only mean the less engaged already left. **Report cohort survival (how many of those who first came in March are still coming) alongside rates**, by cohort of first contact.
- **These models need only counts per cohort, not individual profiles.** **That fits the cluster's protection floor**: retention can be computed from aggregated cohort counts, with differential privacy at small numbers ([[nist-sp-800-226-differential-privacy-2025]]), rather than from tracking named individuals.
- **The marketing frame is the authors'**: "customer lifetime value" is not CoBuild's measure of a member. **The survival curve is useful; the value calculation is not the point**, and CoBuild's value is community-defined ([[results-based-accountability-guide-2010]]).

## Open questions

- The BG/BB model for discrete-time noncontractual settings (Fader, Hardie and Berger), unread.
- Applications to volunteer or member retention in nonprofits, not searched.

## Child links to follow

- Fader, P. S., & Hardie, B. G. S. (2007). How to project customer retention. Journal of Interactive Marketing, 21(1), 76–90.
- Fader, Hardie and Shang (2010), Customer-base analysis in a discrete-time noncontractual setting (BG/BB).
