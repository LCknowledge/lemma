---
node: nist-sp-800-226-differential-privacy-2025
cluster: consent-and-contribution
themes: [privacy, formal-models]
status: analyzed
title: "Guidelines for Evaluating Differential Privacy Guarantees (NIST SP 800-226, March 2025); with Dwork & Roth (2014), The Algorithmic Foundations of Differential Privacy"
author: "Near, J. P., Darais, D., Lefkovitz, N., & Howarth, G. S. (NIST); Dwork, C., & Roth, A."
url: https://doi.org/10.6028/NIST.SP.800-226
source_type: report
date_published: 2025-03
date_captured: 2026-11-21
epistemic_status: "**Two primaries.** (1) NIST SP 800-226 (March 2025), PDF from nvlpubs.nist.gov fetched 21 November 2026 (sha256 prefix 36568d5056587186), extracted with pdfminer: **read the executive summary, section 2.1 (the promise, the definition and its properties), 2.2 (ε, at the passages quoted), 2.4 (the unit of privacy) and 3.3.1 (systemic bias) in full; the rest (algorithms, utility, deployment and the trust model in section 4) was not read.** (2) Dwork and Roth (2014), *Foundations and Trends in Theoretical Computer Science* 9(3-4), 211 to 407, the authors' PDF from upenn.edu (sha256 prefix 599bb0add9a0ec7b): **read chapter 1's opening and section 2.3 (group privacy; what differential privacy promises and does not promise) only.** The extracted text carries 'ﬀ' ligatures, folded by the checker. Quotations machine-checked against both extracted texts."
relevance: "PC-64 area G (statistical privacy as the floor; how it combines with a traceable chain); bears on OCAP®'s finding that protecting individuals can leave groups exposed, and on area F (small-organization statistics)."
parents: []
children: []
cite_authors: "Near, J. P., Darais, D., Lefkovitz, N., & Howarth, G. S."
cite_year: 2025
cite_date: "2025, March"
cite_title: "Guidelines for evaluating differential privacy guarantees"
cite_publisher: "National Institute of Standards and Technology"
cite_identifier: "NIST SP 800-226"
cite_doi: "10.6028/NIST.SP.800-226"
cite_type: report
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); DOI is the referent"
cite_status: agent-verified
cite_provenance: external
---

# Differential privacy: what it protects, and what it does not

## Summary

**Differential privacy bounds how much any one person's presence in a dataset can change what is published**, so a release reveals about the same whether or not that person took part. NIST's 2025 guidelines say it **treats all information as identifying, resists linking attacks, and composes across releases**, but that it **does not protect raw data as collected and stored**, does not stop inferences about people drawn from population patterns, **and its noise hurts small groups most**. Dwork and Roth state the formal limit for groups: **protection weakens linearly with group size.**

## Key claims (with quotes)

**1. The promise.** NIST: *"any privacy reduction to an individual that results from a differentially private analysis could have happened even if the individual had not contributed their data."* Dwork and Roth: the promise is *"You will not be aﬀected, adversely or otherwise, by allowing your data to be used in any study or analysis, no matter what other studies, data sets, or information sources, are available."*

**2. Its properties.** *"Differential privacy treats all information as identifying information"*; it *"is resistant to privacy attacks based on auxiliary data, so it can effectively prevent the linking attacks that are possible on de‐identified data"*; and it *"is compositional"*. *"These properties are direct mathematical implications of the definition itself—they can be proved true."*

**3. It protects releases, not raw data.** *"Differential privacy protects privacy of data subjects in the context of intentional differentially private data releases, but does not protect data as it is collected, stored, and analyzed in raw form."*

**4. It does not stop inferences from populations.** *"Differential privacy thus does not protect against inferences made about an individual as long as those inferences can be made without that individual’s data."* Dwork and Roth: it *"does not promise unconditional freedom from harm. Nor does it create privacy where none previously exists."*

**5. Groups get weaker protection, by design.** Dwork and Roth: *"Any (ε, 0)-diﬀerentially private mechanism M is (kε, 0)-diﬀerentially private for groups of size k."* *"as the group gets larger, the privacy guarantee deteriorates, and this is what we want"*. NIST: the guarantee also covers *"a group of people. The strength of the guarantee depends on the size of the group."*

**6. The unit of privacy decides what is protected.** *"The differential privacy guarantee is defined by both the privacy parameters (e.g., ε) and the unit of privacy (i.e., the definition of neighboring datasets)."* *"Event‐level privacy can result in surprisingly weak privacy guarantees, since it protects individual events rather than people."* *"User‐level privacy provides a strong guarantee, and is the best default setting for this component."*

**7. Budgets add up over time.** *"if differential privacy is released using an ε of 1, and the same analysis is re‐run and published, the combined ε across both releases is 2."* A user-day guarantee of ε = 1 *"may appear to be a strong guarantee (due to the small value of ε), but the total privacy loss may be ε = 365 over the course of an entire year."* Dwork and Roth: *"overly accurate answers to too many questions will destroy privacy in a spectacular way."*

**8. No recommended ε; publish it.** *"Selecting privacy loss parameters, such as ε, is challenging, and we offer no specific guidelines on their selection."* *"Publishing privacy parameters establishes trust and accountability in differentially private releases."*

**9. Noise hurts small groups most.** *"the noise introduced by differentially private algorithms impacts smaller groups more than larger ones. Since marginalized social groups are often smaller than advantaged ones (and are sometimes underrepresented in the underlying data), the noise can magnify or even create biases in the differentially private results."* In NIST's census example, *"when ε = 1, there is a chance that the noise required by differential privacy will reduce the American Indian population to zero."* *"This type of bias is an unavoidable property of any robust anonymization mechanism, and is not unique to differential privacy."*

**10. Implementation is hard; use validated libraries.** It is *"best to use existing rigorously validated libraries when possible."*

## Relevance to indelible

- **CoBuild asked how statistical privacy combines with a chain traceable to each contributor. The answer from these sources is that they protect different things at different points.** Differential privacy protects **what is published** (claim 3). The traceable chain is **internal records**, protected by consent, access control and minimization, not by noise. **So the Hub can be both: an internal record traceable by and to each contributor, and public outputs released only with differential privacy.**
- **Claim 5 and claim 9, read beside OCAP®, give a hard result for CoBuild's collectives.** Differential privacy is built to let conclusions about groups through; that is its purpose. **It will not protect a tribe, a town or a cooperative from what is learned about it as a group**, and for small groups its noise distorts their numbers most. **Protection for collectives therefore has to come from the collective's consent to each release** ([[fnigc-ocap-path-to-first-nations-information-governance-2014]], claim 11), not from statistics.
- **For CoBuild's small events and Deep Dives, claim 9 bites hard.** Counts in the tens are where noise distorts most. **A small organization may do better to publish only with the group's consent and with coarse aggregates than to claim differential privacy it cannot tune well.** That is a design judgment for CoBuild, stated here as a trade-off, not a recommendation from the sources.
- **The unit of privacy should be the contributor (user level), not the event** (claim 6): a person who RSVPs to twenty events would otherwise be protected twenty times weakly.
- **Publishing ε (claim 8) is itself a trustworthy-record practice**: it lets anyone check what was promised.

## Open questions

- NIST section 4 (deployment, the trust model, side channels) is unread; read it before any Hub release design.
- Which validated open-source libraries NIST's supplemental archive points to.

## Child links to follow

- NIST SP 800-226 supplemental software archive.
- Dwork and Roth, section 8.1 (the Fundamental Law of Information Recovery).

```refs
- key: dwork-roth-algorithmic-foundations-differential-privacy-2014
  authors: Dwork, C., & Roth, A.
  title: The algorithmic foundations of differential privacy
  year: 2014
  container: Foundations and Trends in Theoretical Computer Science
  volume: 9
  pages: 211-407
  doi: 10.1561/0400000042
  type: journal
  status: agent-verified
```
