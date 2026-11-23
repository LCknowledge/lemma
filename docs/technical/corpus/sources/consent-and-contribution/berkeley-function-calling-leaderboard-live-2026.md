---
node: berkeley-function-calling-leaderboard-live-2026
cluster: consent-and-contribution
themes: [ai-control, model-supply-chain]
status: analyzed
title: "Berkeley Function Calling Leaderboard, live standings (last updated 12 April 2026): small open-weights models"
author: "Gorilla project, UC Berkeley"
url: https://gorilla.cs.berkeley.edu/leaderboard.html
source_type: dataset
date_published: 2026-04-12
date_captured: 2026-11-22
epistemic_status: "**Primary: the leaderboard's own data file, data_overall.csv (sha256 prefix ede5081a24bc5ac7; 109 model rows), and the leaderboard page, which states Last Updated: 2026-04-12; both fetched 22 November 2026.** Figures below are copied from the CSV, not quoted from prose, and were read by script. **Only the overall, multi-turn, memory and irrelevance columns and the license column were read**; the cost, latency, web-search and format-sensitivity columns were not. **The standings are seven months old at capture**: models released since April 2026 are absent. **Phi-4-mini, Granite 3.3 2B and Gemma's and Llama's newest small models are not on the board.** The benchmark method is in [[patil-berkeley-function-calling-leaderboard-2025]]. Scores are the benchmark's, not CoBuild's tasks."
relevance: "PC-64 area K (which small open-weights models can carry out requests in a system like the Hub; a current, independent comparison rather than publishers' claims)."
parents: [patil-berkeley-function-calling-leaderboard-2025]
children: []
cite_authors: "Patil, S. G., Mao, H., Yan, F., Ji, C. C.-J., Suresh, V., Stoica, I., & Gonzalez, J. E."
cite_year: 2026
cite_date: "2026, April 12"
cite_title: "Berkeley Function Calling Leaderboard [Dataset]"
cite_container: "Gorilla, UC Berkeley"
cite_url: "https://gorilla.cs.berkeley.edu/leaderboard.html"
cite_type: dataset
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# The live function-calling leaderboard: where small open models stand

## Summary

**On BFCL's standings of 12 April 2026, small open-weights models trail the large proprietary ones by a wide margin, and the gap is widest exactly where the Hub's work lies: multi-turn tasks and memory.** The top model overall scores 77.47%; the best permissively licensed model under 10 billion parameters, Nanbeige4-3B-Thinking (Apache-2.0), scores 51.40%. **Several of the strongest small tool-calling models carry non-commercial or research licenses**, so the license and the score have to be read together. **The board is seven months old.**

## Key claims (figures from the CSV)

**1. The top of the board.** Rank 1: Claude-Opus-4-5-20251101 (FC), overall 77.47%, multi-turn 68.38%, memory 73.76%, proprietary. **The highest open-weights entry is GLM-4.6 (FC thinking), MIT license, rank 4, overall 72.38%**, a large model.

**2. Permissive small models (Apache-2.0 or MIT, 8B parameters or fewer).**

| Rank | Model | Overall | Multi-turn | Memory | Irrelevance | License |
|---|---|---|---|---|---|---|
| 25 | Nanbeige4-3B-Thinking-2511 (FC) | 51.40% | 51.12% | 36.77% | 83.09% | apache-2.0 |
| 36 | BitAgent-Bounty-8B | 46.23% | 62.38% | 1.51% | 97.48% | Apache-2.0 |
| 39 | Qwen3-8B (FC) | 42.57% | 41.75% | 14.62% | 79.07% | apache-2.0 |
| 40 | ToolACE-2-8B (FC) | 42.44% | 38.38% | 18.49% | 90.79% | Apache-2.0 |
| 54 | Qwen3-4B-Instruct-2507 (FC) | 35.68% | 22.12% | 17.63% | 84.93% | apache-2.0 |
| 71 | Qwen3-1.7B (FC) | 28.41% | 11.00% | 6.02% | 76.54% | apache-2.0 |
| 81 | Granite-3.1-8B-Instruct (FC) | 27.10% | 7.50% | 14.41% | 79.98% | Apache-2.0 |
| 86 | MiniCPM3-4B-FC (FC) | 25.55% | 3.88% | 12.04% | 72.84% | Apache-2.0 |

**3. Strong small models under restrictive licenses.** xLAM-2-8b-fc-r (FC): rank 34, overall 46.68%, multi-turn 70.00%, license cc-by-nc-4.0. xLAM-2-3b-fc-r (FC): rank 42, 41.22%, multi-turn 58.38%, cc-by-nc-4.0. Arch-Agent-3B: rank 56, 35.36%, katanemo-research. Hammer2.1-7b (FC): rank 64, 31.67%, cc-by-nc-4.0.

**4. The models read on their own cards** ([[small-open-weights-models-licenses-2026]]). Qwen3-4B appears as Qwen3-4B-Instruct-2507 (rank 54 above). Ministral-8B-Instruct-2410 (FC): rank 105, overall 11.10%, multi-turn 0.00%, irrelevance 100.00%. Gemma-3-4b-it (Prompt): rank 101, 19.62%, multi-turn 0.38%. Llama-3.2-3B-Instruct (FC): rank 98, 21.95%, multi-turn 4.00%. Phi-4-mini and Granite 3.3 2B are not listed.

## Relevance to indelible

- **No small open model on this board is ready to act unsupervised in a CRM.** The best permissive small model completes about half the multi-turn tasks and about a third of the memory tasks. **That fits the design the sources already point to: the assistant proposes, the person confirms, and the Hub holds the truth** ([[owasp-llm-excessive-agency-prompt-injection-2025]], [[brynjolfsson-li-raymond-generative-ai-at-work-2023]]).
- **High irrelevance scores can mean a model that rarely acts.** Ministral 8B scores 100% at declining when no tool fits and 0% on multi-turn tasks. **A single score misleads; CoBuild should read the multi-turn column first**, then irrelevance, then memory, and weigh them against its own acceptance suite.
- **License and score must be read together.** Several of the best small tool-callers (the xLAM-2 family, Hammer, Arch-Agent) are non-commercial or research-only, which a production Hub cannot use. **The permissive leaders here are Nanbeige4-3B, Qwen3-8B, ToolACE-2-8B and BitAgent-Bounty-8B**; their LICENSE files and model cards were not read, and BitAgent's 1.51% memory score is a warning against picking on the headline number.
- **Model-agnostic design is the right answer to a fast-moving board.** These standings are seven months old and will change again. **CoBuild should pick a default from whatever board is current at build time, run its own suite, and keep the swap cheap**, as MCP allows ([[model-context-protocol-spec-2026]]).

## Open questions

- Standings after April 2026, and the newest small models (not on the board at capture).
- Cost and latency columns for local deployment, unread.
- The permissive leaders' own cards and LICENSE files, unread.

## Child links to follow

- BFCL changelog: https://github.com/ShishirPatil/gorilla/blob/main/berkeley-function-call-leaderboard/CHANGELOG.md
- Nanbeige4-3B, ToolACE-2-8B and BitAgent-Bounty-8B model cards.
