---
node: nielsen-test-with-five-users-2000
cluster: consent-and-contribution
themes: [applied-stack]
status: analyzed
title: "Why You Only Need to Test with 5 Users"
author: Jakob Nielsen
url: https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/
source_type: org-site
date_published: 2000-03-18
date_captured: 2026-11-22
epistemic_status: "**Primary: the article on Nielsen Norman Group's site, fetched 22 November 2026 (sha256 prefix 99b1ebc0cefc4df0), read in full (about 1,460 words).** **The curve and the formula are images and were not read**; the article states the model's single-user discovery rate (31%) in text, which is what is quoted. **The underlying paper (Nielsen and Landauer, INTERCHI '93, pp. 206–213) returned 403 at the ACM Digital Library and was not read**; it is on the Steward's blocked list. **A practitioner's article from 2000 about websites, not a study of conversational assistants or of non-technical users specifically**; NN/g's newer follow-up and the published critiques of the five-user figure were not read. Quotations machine-checked against the extracted text."
relevance: "PC-64 area K (how to test the assistant with non-technical users before relying on it), and CoBuild's need for methods a small organization can afford."
parents: []
children: []
cite_authors: "Nielsen, J."
cite_year: 2000
cite_date: "2000, March 18"
cite_title: "Why you only need to test with 5 users"
cite_container: "Nielsen Norman Group"
cite_url: "https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Testing with five users: small, repeated tests a small organization can afford

## Summary

**Nielsen's argument is that usability testing does not need a large budget**: a handful of representative users finds most of a design's problems, and the money is better spent on several small rounds, fixing between each, than on one large study. **Where users fall into distinct groups, each group must be tested, with at least three people from each.** The article concerns websites and is from 2000; the five-user figure has been debated since, and those critiques were not read here.

## Key claims (with quotes)

**1. Small tests, not elaborate ones.** *"Some people think that usability is very costly and complex and that user tests should be reserved for the rare web design project with a huge budget and a lavish time schedule. Not true. Elaborate usability tests are a waste of resources. The best results come from testing no more than 5 users and running as many small tests as you can afford."*

**2. The model behind it.** *"The typical value of L is 31%, averaged across a large number of projects we studied."* (L is the share of problems one test user reveals.) *"After the first study with five participants has found 85% of the usability problems, you will want to fix these problems in a redesign."*

**3. Iterate.** *"Spend this budget on 3 studies with 5 users each!"* *"You want to run multiple tests because the real goal of usability engineering is to improve the design and not just to document its weaknesses."* *"in introducing a new design, there is always the risk of introducing a new usability problem, even if the old one did get fixed."*

**4. Not fewer than three.** *"There is always a risk of being misled by the spurious behavior of a single person who may perform certain actions by accident or in an unrepresentative manner."*

**5. Distinct groups each need testing.** *"You need to test additional users when a website has several highly distinct groups of users. The formula only holds for comparable users who will be using the site in fairly similar ways."* The recommendation: *"3 users from each category if testing three or more groups of users (you always want at least 3 users to ensure that you have covered the diversity of behavior within the group)"*.

## Relevance to indelible

- **This is a testing method sized for CoBuild.** Three rounds of five members each, with fixes between rounds, costs a few afternoons, not a research budget. **It answers the cost half of CoBuild's question on testing with non-technical users.**
- **Claim 5 is the important one for CoBuild's community.** CoBuild's members are not one group: staff who run the Hub, contributors whose information it holds, tribal members, Spanish speakers, people with little computer experience. **Each is a distinct group by Nielsen's test, so each needs at least three testers of its own**, and a test run only with staff would miss the contributors' experience of consent entirely.
- **Pair it with the system-side test** ([[patil-berkeley-function-calling-leaderboard-2025]]). The benchmark-style suite checks that the assistant does the right thing; the five-user rounds check that people can tell it what they mean, understand what it is about to do before they confirm, and find and change their own consent. **Neither replaces the other.**
- **Usability findings could be gathered as stories as well as counts.** Most Significant Change ([[davies-dart-most-significant-change-2005]]) is a way to collect what changed for members once the Hub is in use, after these pre-launch tests.
- **Testing sessions are themselves data collection.** Recordings of members using the Hub fall under the same consent the Hub is built to honor ([[edpb-guidelines-consent-gdpr-2020]]); the test plan should say what is recorded, who keeps it and for how long.

## Open questions

- The underlying INTERCHI '93 paper (blocked) and the published critiques of the five-user figure, unread.
- Usability testing of conversational interfaces specifically, and with people of low digital literacy, not searched.
- NN/g's newer analysis, "How Many Test Users in a Usability Study?", unread.

## Child links to follow

- Nielsen, J., & Landauer, T. K. (1993). A mathematical model of the finding of usability problems. Proceedings of INTERCHI '93, 206–213.
- NN/g, "How Many Test Users in a Usability Study?"

```refs
- key: nielsen-landauer-1993-usability-problems
  authors: Nielsen, J., & Landauer, T. K.
  title: A mathematical model of the finding of usability problems
  year: 1993
  publisher: ACM
  container: Proceedings of the INTERACT '93 and CHI '93 Conference on Human Factors in Computing Systems
  pages: 206–213
  doi: 10.1145/169059.169166
  type: conference-paper
  status: unverified
```
