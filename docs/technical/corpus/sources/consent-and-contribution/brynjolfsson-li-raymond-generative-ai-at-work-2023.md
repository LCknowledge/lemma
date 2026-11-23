---
node: brynjolfsson-li-raymond-generative-ai-at-work-2023
cluster: consent-and-contribution
themes: [ai-control, applied-stack]
status: analyzed
title: "Generative AI at Work (NBER Working Paper 31161)"
author: "Erik Brynjolfsson, Danielle Li, Lindsey R. Raymond"
url: https://www.nber.org/papers/w31161
source_type: paper
date_published: "April 2023, revised November 2023"
date_captured: 2026-11-22
epistemic_status: "**Primary: the NBER working paper, revision of November 2023, PDF fetched 22 November 2026 (sha256 prefix 9af82b90f2a94f87).** Read: abstract, the opening of the introduction, section 2.3 (AI system design), the opening of section 3 (deployment) and section 7 (conclusion). **Not read: the literature review, the empirical strategy, the results tables, the adherence and learning analyses, and the appendices**; every figure quoted here is from the abstract, introduction or conclusion. **The peer-reviewed version (Quarterly Journal of Economics, 2025) returned 403 and was not read**; its figures may differ from this revision. The working paper notes it was not peer-reviewed, and that at least one co-author disclosed relationships of potential relevance. **The setting is one large software firm's customer-support operation, not a small organization or a CRM.** Quotations machine-checked against the extracted text."
relevance: "PC-64 area K (evidence that a conversational assistant lowers the cost and expertise needed to do the work), and the cluster's question of how contributors to an AI system share in the value they create."
parents: []
children: []
cite_authors: "Brynjolfsson, E., Li, D., & Raymond, L. R."
cite_year: 2023
cite_title: "Generative AI at work"
cite_container: "NBER Working Paper Series"
cite_identifier: "Working Paper 31161"
cite_publisher: "National Bureau of Economic Research"
cite_doi: "10.3386/w31161"
cite_url: "https://www.nber.org/papers/w31161"
cite_type: report
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Generative AI at work: the biggest gains go to the least experienced, and the experts who trained it are not paid for it

## Summary

**The first large field study of a generative AI assistant at work**: 5,179 customer-support agents at one software firm, given the assistant in a staggered rollout. **Productivity rose 14% on average and 34% for novice and low-skilled agents, with little effect on the most skilled.** The authors' explanation is that the assistant carries the best agents' practices to everyone else. **Their conclusion then raises the question this cluster exists to answer: the top performers whose conversations trained the system gained little, may have lost pay, and were not compensated for the data they provided.**

## Key claims (with quotes)

**1. The headline result.** *"Access to the tool increases productivity, as measured by issues resolved per hour, by 14% on average, including a 34% improvement for novice and low-skilled workers but with minimal impact on experienced and highly skilled workers."*

**2. Why: expertise travels through the model.** *"We argue that this occurs because generative AI systems work by capturing and disseminating the patterns of behavior that characterize the most productive agents, including knowledge that has eluded automation from earlier waves of computerization."*

**3. The assistant suggested; the person decided.** *"Importantly, the AI system we study is designed to augment, rather than replace, human agents. The output is shown only to the agent, who has full discretion over whether to incorporate (fully or partially) the AI suggestions."* And: *"the system does not provide suggestions when it has insufficient training data for that situation."*

**4. Some learning stays.** *"Furthermore, agents who have used the system perform somewhat better even when the system is unexpectedly disabled."*

**5. Contributors to the model are not paid for contributing.** *"In our setting, top performers contribute many of the examples used to train the AI system we study, but they see relatively few improvements in their own productivity as a result. Under our data firm's current pay practices, these workers may even see a reduction in their pay because bonuses are calculated relative to other agents' performance. Our results therefore raise questions about how workers, particularly top performers, should be compensated for the data that they provide to AI systems."*

**6. Limits the authors name.** *"Most importantly, our results do not capture the potential longer-term impacts of generative AI on skill demand, job design, wages, or customer demand."*

## Relevance to indelible

- **This is the strongest field evidence found so far for CoBuild's premise that an assistant lowers the expertise the work requires** (claim 1): the gain is largest for people new to the work. **For a small organization whose staff and volunteers are not CRM specialists, that is the case for the assistant.** The evidence is from one large firm and one kind of work; whether it holds for a Montana nonprofit's volunteers is untested.
- **Claim 3 is the design CoBuild already wants, and it is the safer one**: the assistant proposes and the person decides, which is OWASP's human approval ([[owasp-llm-excessive-agency-prompt-injection-2025]]) in a deployed system. **The assistant's silence when it lacks grounds matches BFCL's "ask or decline" categories** ([[patil-berkeley-function-calling-leaderboard-2025]]).
- **Claim 5 is the cluster's thesis seen from the other side.** A model trained on the work of skilled contributors spread their value to others while their own pay could fall. **CoBuild's request is about exactly this: recording who contributed what, with consent, and sharing the value that results.** If the Hub ever learns from members' conversations or templates, the members whose practice it learns from are contributors in the sense of [[credit-contributor-role-taxonomy-2022]], and their contribution should be recorded ([[w3c-prov-data-model-2013]]) and consented to ([[pandit-iso-27560-consent-records-dpv-2024]]) like any other.
- **Claim 4 suggests the assistant can teach as well as do**, which matters if CoBuild wants members to keep the skill rather than depend on the tool.

## Open questions

- The QJE 2025 version's final figures (blocked).
- Whether the effect holds in small organizations, with volunteers, and in a CRM rather than customer support; not searched.
- Field evidence on the cost, not only the productivity, of adopting such tools in small nonprofits; not found yet.

## Child links to follow

- Brynjolfsson, E., Li, D., & Raymond, L. (2025). Generative AI at work. *The Quarterly Journal of Economics*, 140(2).

```refs
- key: brynjolfsson-li-raymond-2025-qje
  authors: Brynjolfsson, E., Li, D., & Raymond, L.
  title: Generative AI at work
  year: 2025
  container: The Quarterly Journal of Economics
  volume: 140(2)
  type: journal
  status: unverified
```
