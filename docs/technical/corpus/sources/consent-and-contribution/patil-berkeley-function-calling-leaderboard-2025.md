---
node: patil-berkeley-function-calling-leaderboard-2025
cluster: consent-and-contribution
themes: [ai-control, model-supply-chain]
status: analyzed
title: "The Berkeley Function Calling Leaderboard (BFCL): From Tool Use to Agentic Evaluation of Large Language Models"
author: "Shishir G. Patil, Huanzhi Mao, Fanjia Yan, Charlie Cheng-Jie Ji, Vishnu Suresh, Ion Stoica, Joseph E. Gonzalez"
url: https://proceedings.mlr.press/v267/patil25a.html
source_type: paper
date_published: 2025
date_captured: 2026-11-22
epistemic_status: "**Primary: the published paper, Proceedings of the 42nd International Conference on Machine Learning (PMLR 267), PDF fetched 22 November 2026 from the PMLR asset store (sha256 prefix 5248f4770823b2a7).** Read: abstract, introduction, sections 3 (datasets), 4 (evaluation methodology), 5 (results and analysis, prose only), 6 (conclusion) and the impact statement. **Not read: related work, the appendices, and Table 1's per-model scores** (the table did not survive text extraction, so no model's score is reported here). **The live leaderboard, which carries current scores, was not read.** Peer-reviewed conference paper by the benchmark's own authors. Quotations machine-checked against the extracted text."
relevance: "PC-64 area K (which small open-weights models can carry out requests in a system like the Hub; an independent measure of tool calling rather than the publishers' own claims; how to test the assistant before trusting it)."
parents: [small-open-weights-models-licenses-2026]
children: []
cite_authors: "Patil, S. G., Mao, H., Yan, F., Ji, C. C.-J., Suresh, V., Stoica, I., & Gonzalez, J. E."
cite_year: 2025
cite_title: "The Berkeley Function Calling Leaderboard (BFCL): From tool use to agentic evaluation of large language models"
cite_container: "Proceedings of the 42nd International Conference on Machine Learning"
cite_volume: "267"
cite_pages: "48371–48392"
cite_publisher: "PMLR"
cite_url: "https://proceedings.mlr.press/v267/patil25a.html"
cite_type: conference-paper
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# The Berkeley Function Calling Leaderboard: an independent test of tool use

## Summary

**BFCL is the independent benchmark for whether a model calls tools correctly**, published at ICML 2025 by the Berkeley group behind it. It tests single calls, choices among several tools, cases where no tool should be called, requests missing information, multi-turn conversations against a changing system state, and memory. **Its finding is that models do well on single requests and poorly on multi-step work and memory**: the best model in the paper scores 12% on memory. **The method itself (check the system's final state, and check that the model called the functions it needed rather than guessing) is a template for testing the Hub's assistant.**

## Key claims (with quotes)

**1. Why a benchmark was needed.** *"Despite its prominence, there does not exist a standard benchmark to evaluate function calling due to two reasons – the challenging nature of evaluating when a function call is valid, and the challenge of acquiring diverse, real-world functions."*

**2. Where models fail.** *"Evaluating a wide range of models, we observe that while state-of-the-art LLMs excel at single-turn calls, memory, dynamic decision-making, and long-horizon reasoning remain open challenges."*

**3. Knowing when not to act, and when to ask.** Single-turn tests include *"Irrelevance"*, *"cases where tools are available but not invoked"*. Multi-turn tests include *"Missing Parameters tests the model's ability to recognize when critical parameter information is missing from the user request and cannot be inferred from the system"* and *"Missing Functions tests the model to identify when no available function can fulfill the user request."*

**4. Testing what actually changed, and how.** *"State-Based Evaluation compares the system's final state after each turn (i.e., after all function calls) with the ground-truth state."* *"Response-Based Evaluation verifies that the model follows the necessary sequence of function calls (the minimal viable execution result path) to produce the requested output. This is critical for read-only requests (e.g., retrieving stock prices), where we want to ensure the model calls the appropriate functions rather than guessing the result."*

**5. The commonest failure: a wrong picture of the system.** *"The most prevalent failure mode across models was Failed to Understand Environment State"*; *"These errors occurred when the model either hallucinated or assumed incorrect environment state information"*.

**6. Memory is weak.** *"Current models struggle with memory tasks; even the benchmark leader, openai o1-2024-12-17 (FC), reaches only 12% accuracy."* *"Even worse, many models give up after a single failure, mistakenly concluding that the information is unavailable rather than attempting to look up valid keys."*

**7. Real users ask differently, and small models can overfit.** The crowd-sourced set *"contain multi-lingual user prompts, multi-lingual function docs, as well as user prompts that contains lots of redundant information"*. On contamination: *"It is noteworthy that both are specialized or smaller-"* … *"scale models, which may have been exposed to limited data variety; consequently, when confronted with genuinely novel queries, their performance markedly declines."* (A page break and figure captions fall inside this sentence in the PDF, so the quotation is given in two parts.)

## Relevance to indelible

- **This is the independent check the model cards lack** ([[small-open-weights-models-licenses-2026]]). Before CoBuild picks a default model, **its BFCL standing (live leaderboard, unread here) is the first filter**, and the multi-turn and memory columns matter more than the single-turn ones, because the Hub's work is multi-step.
- **Claim 3 is a consent property, not only an accuracy one.** A Hub assistant that asks when a recipient or a consent scope is missing, and refuses when no tool fits, is one that does not guess its way past a person's settings. **These categories should be part of CoBuild's own acceptance test.**
- **Claims 5 and 6 say where the truth must live: in the Hub, not in the model.** The model will misremember contacts and consent states; the Hub's database and consent records ([[pandit-iso-27560-consent-records-dpv-2024]]) must be the only source the assistant acts from, read fresh through tools on each turn. This matches OWASP's conclusion ([[owasp-llm-excessive-agency-prompt-injection-2025]]).
- **Claim 4 gives CoBuild a test design that survives model swaps**: a fixed suite of Hub tasks (add a contact, send to a segment, honor a withdrawal) scored by the Hub's resulting state and by whether the right tools were called. **Run it on every candidate model; adopt only what passes.** That is how the model-agnostic plan stays safe, and it would also answer CoBuild's question on testing, from the system side. **Testing with non-technical users is a separate matter**, still owed.
- **Claim 7 warns that a small model's published score may not hold on CoBuild's own members' requests**, especially multilingual ones. The Hub's test suite should be written from real member requests, in the languages members use.

## Open questions

- Current BFCL standings for small open-weights models (the live leaderboard), unread.
- Whether BFCL's later versions add safety or prompt-injection categories, unread.

## Child links to follow

- BFCL live leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
- The paper's appendices (category definitions, AST matching rules, judge prompts).
