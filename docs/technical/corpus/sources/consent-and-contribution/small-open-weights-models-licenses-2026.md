---
node: small-open-weights-models-licenses-2026
cluster: consent-and-contribution
themes: [software-licensing, model-supply-chain, ai-control]
status: analyzed
title: "Small open-weights models for a conversational CRM, read on their own Hugging Face cards: Qwen3-4B (Apache-2.0), Phi-4-mini-instruct (MIT), Granite 3.3 2B (Apache-2.0), Ministral 8B (Mistral Research License); Gemma 3 and Llama 3.2 gated"
author: "Qwen team (Alibaba Cloud); Microsoft; IBM; Mistral AI; Google; Meta"
url: https://huggingface.co/Qwen/Qwen3-4B
source_type: org-site
date_published: "cards last modified between October 2024 and December 2025"
date_captured: 2026-11-22
epistemic_status: "**Primary: each model's own Hugging Face card (README) and Hub metadata, fetched 22 November 2026.** Cards read at their front matter, model overview, capabilities and license passages: Qwen/Qwen3-4B (sha256 prefix 71add1cd091c309b), microsoft/Phi-4-mini-instruct (c4f34916182a3ee8), ibm-granite/granite-3.3-2b-instruct (dd7a9d401b703f4d), mistralai/Ministral-8B-Instruct-2410 (09ab14b347f9ae64; license text read at its opening, definitions and section 4). **google/gemma-3-4b-it and meta-llama/Llama-3.2-3B-Instruct are gated: their cards could not be read without logging in and accepting terms**; only their Hub license tags (`gemma`, `llama3.2`) are recorded. **Every capability claim is the publisher's; no model was run or tested.** **This is a sample of models current in 2024 and 2025 that R1 could open, not a survey of the best small models in November 2026**, which were not searched. Thread 1's lesson applies: a license badge is not the whole license, and the LICENSE files themselves were not read except Mistral's. Quotations machine-checked against the fetched cards."
relevance: "PC-64 area K (which small open-weights models can carry out requests in a system like the Hub, on what hardware, and under what terms), and the model-agnostic requirement."
parents: [owasp-llm-excessive-agency-prompt-injection-2025]
children: []
cite_authors: "Qwen Team; Microsoft; IBM; Mistral AI"
cite_year: 2025
cite_title: "Model cards for Qwen3-4B, Phi-4-mini-instruct, Granite-3.3-2B-Instruct and Ministral-8B-Instruct-2410"
cite_container: "Hugging Face"
cite_url: "https://huggingface.co/Qwen/Qwen3-4B"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Small open-weights models: what their publishers claim, and the terms they carry

## Summary

**Four small models whose cards could be read all claim tool or function calling**, from 2B to 8B parameters. **Their terms differ sharply.** Qwen3-4B and Granite 3.3 2B are Apache-2.0 and Phi-4-mini is MIT, all permissive. **Ministral 8B is under the Mistral AI Research License**, which requires a separate license for uses it does not expressly authorize. **Gemma 3 and Llama 3.2 are gated behind custom licenses** whose cards R1 could not read. **None of the claims was tested.**

## Key claims (with quotes)

**1. Qwen3-4B: Apache-2.0, agent use claimed.** Card front matter: *"license: apache-2.0"*. It claims *"Expertise in agent capabilities"* (bold in the card), *"enabling precise integration with external tools in both thinking and unthinking modes"*. *"Number of Parameters: 4.0B"*.

**2. Phi-4-mini-instruct: MIT, function calling trained, English first.** *"license: mit"*. Post-training was used *"for instruction following, function calling"*. *"The Phi models are trained primarily on English text and some additional multilingual text. Languages other than English will experience worse performance"*.

**3. Granite 3.3 2B: Apache-2.0, built for business assistants.** *"This model is designed to handle general instruction-following tasks and can be integrated into AI assistants across various domains, including business applications."* Its capabilities list includes *"Function-calling tasks"*.

**4. Ministral 8B: a research license.** *"license_name: mrl"*. *"If You want to use a Mistral Model, a Derivative or an Output for any purpose that is not expressly authorized under this Agreement, You must request a license from Mistral AI, which Mistral AI may grant to You in Mistral AI's sole discretion."* On outputs: *"We claim no ownership rights in and to the Outputs."*

**5. Ministral's own function-calling figures.** It "Supports" *"function calling"* (the phrase is bold in the card); on Mistral's *"Internal bench"*, Ministral 8B Instruct scores *"31.6"* (a vendor benchmark, unverified).

## Relevance to indelible

- **For CoBuild's default model, the permissive three (Qwen3-4B, Granite 3.3 2B, Phi-4-mini) are the candidates on terms**: Apache-2.0 and MIT let a community run, modify and share them, which matches CoBuild's plan to publish an open protocol. **Ministral 8B's research license does not fit a production Hub**, and the gated Gemma and Llama licenses must be read before either is considered.
- **Small enough to run locally.** At 2B to 4B parameters these are the size class that can run on an organization's own computer, **which keeps contributors' data off a model vendor's servers**, a consent advantage. **Hardware figures were not read** and are owed.
- **Language matters for CoBuild's people**: Phi-4-mini says plainly that non-English use is worse (claim 2). **Montana's tribes and Spanish-speaking members are part of CoBuild's community**; multilingual claims (Qwen's 100+ languages) need testing with real users, which is CoBuild's last question in area K.
- **None of these claims shows the model can be trusted to act.** OWASP's position holds for every one of them ([[owasp-llm-excessive-agency-prompt-injection-2025]]): **the guarantees come from the system around the model (consent-gated data, user-context permissions, confirmation before action), so the model can be swapped without the guarantees changing.** That is what makes the model-agnostic design safe.
- **Model supply chain:** a model's weights are a dependency like code. **Pin versions and record each model's license and hash in the Hub's own provenance**, as thread 1 did for reconstruction weights.

## Open questions

- Which small open-weights models are current and strongest for tool use in November 2026 (not searched).
- Independent tool-calling benchmarks (for example the Berkeley Function Calling Leaderboard, which Phi-4-mini's card names), unread.
- The full Gemma and Llama 3.2 license terms (gated).

## Child links to follow

- Berkeley Function Calling Leaderboard.
- Qwen3 technical report; Phi-4-mini technical report; Granite 3.3 documentation.

```refs
- key: phi-4-mini-instruct-card
  authors: Microsoft
  title: Phi-4-mini-instruct [Model card]
  year: 2025
  publisher: Hugging Face
  url: https://huggingface.co/microsoft/Phi-4-mini-instruct
  type: webpage
  status: agent-verified
- key: granite-3-3-2b-instruct-card
  authors: IBM
  title: Granite-3.3-2B-Instruct [Model card]
  year: 2025
  publisher: Hugging Face
  url: https://huggingface.co/ibm-granite/granite-3.3-2b-instruct
  type: webpage
  status: agent-verified
- key: ministral-8b-instruct-2410-card
  authors: Mistral AI
  title: Ministral-8B-Instruct-2410 [Model card]
  year: 2024
  publisher: Hugging Face
  url: https://huggingface.co/mistralai/Ministral-8B-Instruct-2410
  type: webpage
  status: agent-verified
```
