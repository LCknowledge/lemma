---
node: sourcecred-sensorica-contribution-scoring
cluster: consent-and-contribution
themes: [organizational-form, public-goods-governance]
status: analyzed
title: "Contribution scoring in practice: SourceCred (Cred and Grain) and Sensorica's open value accounting"
author: "SourceCred contributors; Tiberius Brastaviceanu (Sensorica)"
url: https://github.com/sourcecred/sourcecred/tree/main/packages/sourcecred
source_type: repo
date_published: "SourceCred README (repository last pushed 14 February 2023); Brastaviceanu essay (undated, c. 2013–2014)"
date_captured: 2026-11-22
epistemic_status: "**Primary: SourceCred's package README (sha256 prefix 6de037a49a038f56), read in full, and the repository's GitHub metadata (last push 14 February 2023; no license detected by GitHub's API at the repository root); and Tiberius Brastaviceanu's essay on the open value network practice at Sensorica, read in full as reproduced on the P2P Foundation wiki (page sha256 prefix 0b6ceb28ce57ab40), which links its original Google document (not opened).** Sensorica's own value-accounting pages returned 404. **Both are self-descriptions by the projects; neither is an evaluation of whether the scoring was fair or worked.** Quotations machine-checked against the extracted texts."
relevance: "PC-64 area E (how networks have shared value by contribution: open value accounting (Sensorica), contribution graphs (SourceCred))."
parents: []
children: []
cite_authors: "SourceCred"
cite_year: 2023
cite_title: "SourceCred [Computer software README]"
cite_container: "GitHub"
cite_url: "https://github.com/sourcecred/sourcecred/tree/main/packages/sourcecred"
cite_type: software
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# SourceCred and Sensorica: two working attempts to score contribution and pay by it

## Summary

**Both projects did what CoBuild's link 5 asks: record contributions, weigh them, and share value by the result.** SourceCred built a graph of contributions from GitHub, Discourse and Discord, computed a score (Cred) and issued tokens (Grain) by it. Sensorica recorded members' time, money and materials and applied a democratically agreed "value equation" to share benefits. **Two warnings come from their own words: in SourceCred, sponsors who buy Grain can influence scores; and Sensorica's founder says the accumulated contribution profiles are dangerous if controlled by private interests.** SourceCred's repository has had no push since February 2023.

## Key claims (with quotes)

**1. SourceCred's model.** *"SourceCred is an open-source tool that enables online communities to create a community-specific contribution score, called Cred, which measures how much value every contributor has added to the project. SourceCred then enables the project to issue tokens, called Grain, to contributors based on their Cred."*

**2. Money buys influence over the score.** *"Grain is purchased by sponsors of the project, and gives sponsors the ability to influence Cred scores."*

**3. What it can count.** It can reward any contribution *"so long as you can assign addresses to contributions, and record how they relate to one another."* Its plugins load GitHub, Discourse and Discord activity; manual contributions are *"Still in alpha."*

**4. Sensorica's value equation.** *"activities are compared and weighted against each others based on metrics that are agreed upon democratically."* *"All this is packaged into an IT tool, a contribution accounting system and an algorithm for computing the redistribution of benefits that we call a value equation. This represents a social contract among affiliates, designed to generate a sense of fairness among them and to render the economic activity effective and efficient."*

**5. Not only quantity.** *"Qualitative characteristics of economic contributions and behavior are also taken into consideration, based on how the contribution is made, on different dimensions of reputation of the affiliate, etc."*

**6. The danger in the record itself.** *"This data accumulated for every affiliate can be distilled into a socioeconomic profile that can be consulted by anyone around the world. It is very dangerous to allow all this information to be gathered and controlled by private interests."*

## Relevance to indelible

- **These are the closest working precedents for the Hub's return rule**, and both show the rule is a social contract, not a neutral formula (claim 4). **CoBuild's weights should be set and revisable by members**, recorded like any other decision ([[alonso-coello-grade-evidence-to-decision-2016]]).
- **Claim 2 is a design to avoid**: if funders can buy influence over contribution scores, the score stops measuring contribution. **CoBuild's return rule should keep funders' money and the scoring separate.**
- **Claim 3 shows the bias of what is easy to count**: platform activity is scored automatically, manual contributions lag. **In CoBuild, the most valuable contributions (care work, local knowledge, field labor) are the least digital**, so a score built from Hub activity alone would undervalue them. Outcome descriptions ([[wilson-grau-britt-outcome-harvesting-2013]]) are one way to bring them in.
- **Claim 6 meets this cluster's consent findings**: a contribution profile is personal data about a person's economic life. **It needs the same consent, minimization and aggregation as any other** ([[nist-sp-800-226-differential-privacy-2025]]), and members should see and contest their own records.
- **SourceCred's dormancy** (no push since February 2023) means it is a design reference, not a dependency.

## Open questions

- Independent evaluations of SourceCred or Sensorica in use (gaming, fairness, member satisfaction), not searched.
- SourceCred's licensing (no root license detected by GitHub's API), unread.
- Sensorica's NRP-CAS software and its current status, unread.

## Child links to follow

- Brastaviceanu's original document (Google Docs link on the P2P Foundation wiki page).
- sourcecred.io documentation on CredRank.

```refs
- key: brastaviceanu-ovn-practice-sensorica
  authors: Brastaviceanu, T.
  title: Tiberius Brastavicenau on the open value networks practice at Sensorica
  year: n.d.
  publisher: P2P Foundation Wiki
  url: https://wiki.p2pfoundation.net/Tiberius_Brastavicenau_on_the_Open_Value_Networks_Practice_at_Sensorica
  type: webpage
  status: agent-verified
```
