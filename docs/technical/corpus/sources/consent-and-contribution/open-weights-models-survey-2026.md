---
node: open-weights-models-survey-2026
cluster: consent-and-contribution
themes: [model-supply-chain, applied-stack]
status: analyzed
title: "Open-weights models as of November 2026, from their own Hugging Face cards: DeepSeek V4.1-Flash, Kimi K3, Inkling 2 Mini and Small, SmolLM3, OLMo 3, Apertus v1.5"
author: "DeepSeek; Moonshot AI; Thinking Machines Lab; Hugging Face; Allen Institute for AI; Swiss AI Initiative"
url: https://huggingface.co/thinkingmachines/Inkling-2-Mini
source_type: org-site
date_published: 2026
date_captured: 2026-11-23
epistemic_status: "**Primary: each model's Hugging Face card (README) and Hugging Face's API record (license tag, stored parameter count, gating), fetched 23 November 2026, read for license, size, active parameters, languages, tool calling and hardware; benchmark tables were not read except where named.** Cards: DeepSeek-V4.1-Flash, Kimi-K3 with its LICENSE file, Inkling-2-Mini, Inkling-2-Small, SmolLM3-3B, Olmo-3-7B-Instruct and Olmo-3.1-32B-Instruct. **Apertus v1.5 is gated (`auto`), so its card was not read**: accepting a publisher's terms is the Steward's call. **Every capability is the publisher's own claim; nothing was run.** Parameter counts from the API are stored tensors and can include non-backbone parts (DeepSeek's 763B includes its 196B memory module). Quotations machine-checked against the card texts."
relevance: "PC-64 area K and deliverable 9, at the Steward's request (23 November 2026): every useful model for the conversational CRM, including the large open-weights families and purpose-built small ones."
parents: [small-open-weights-models-licenses-2026, tml-inkling]
children: []
cite_authors: "Thinking Machines Lab"
cite_year: 2026
cite_title: "Inkling 2 Mini [Model card]"
cite_container: "Hugging Face"
cite_url: "https://huggingface.co/thinkingmachines/Inkling-2-Mini"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Open-weights models, November 2026

## Summary

**The open-weights field splits in two for CoBuild's purpose.**

**Frontier-scale models** need data-center hardware:
- **DeepSeek V4.1-Flash** (MIT; 552B backbone, 8B to 16B active);
- **Kimi K3** (2.8T total, 104B active; a permissive license with an attribution duty only at very large scale);
- **Inkling 2 Small** (Apache-2.0; 594B total, 17B active).

**Purpose-sized models** run on one well-equipped computer or less:
- **Inkling 2 Mini** (Apache-2.0; 26.4B total, 3.4B active, run on 32 GB of memory);
- **SmolLM3** (Apache-2.0; 3B; Spanish among six native languages; tool calling);
- **OLMo 3** (Apache-2.0; 7B and 32B; data, code and checkpoints released).

**Apertus v1.5**, built by the Swiss AI Initiative for many languages, is gated, and its card is unread.

## Key claims (with quotes)

**1. DeepSeek V4.1-Flash.** *"a multimodal Mixture-of-Experts (MoE) model with 552B backbone parameters and support for contexts of up to one million tokens."* Beside the backbone, *"Engram conditional memory (196B parameters, sparsely accessed via token-based lookup)"*. Its base-model table lists 8B / 16B activated parameters. *"This repository and the model weights are licensed under the"* MIT License. Tool calling is in its reference encoder: *"multi-turn conversations, tool calling, thinking mode"*.

**2. Kimi K3.** *"It is a 2.8T-parameter model built on Kimi Delta Attention (KDA) and Attention Residuals (AttnRes), with native vision capabilities and a 1-million-token context"*; its table gives 104B activated. Its license adds one condition to otherwise open terms: for *"commercial products or services that have more than 100 million monthly active users, or more than 20 million US dollars (or equivalent in other currencies) in monthly revenue,"* the name must be *"prominently displayed"*. For multi-turn tool use, *"Kimi K3 requires the complete assistant message returned by the API to be passed back"*.

**3. Inkling 2 Mini.** *"Inkling 2 Mini is a general-purpose multimodal model that accepts text and image inputs and generates text outputs."* Languages: *"English, general multilingual support"*. Hardware: *"Apple silicon devices with 32GB or more memory (MacBooks, Mac minis and Studios)"*; *"Other GPUs and platforms are possible, with 32GB or more of VRAM recommended"*. *"Since the model runs with three passes, there are 5.4B effective active parameters per token."* Apache-2.0; 26.4B stored parameters; tool use is among its evaluated areas.

**4. Inkling 2 Small.** Apache-2.0; its card gives 594B total and 17B active parameters.

**5. SmolLM3.** *"SmolLM3 is a 3B parameter language model designed to push the boundaries of small models."* *"6 natively supported (English, French, Spanish, German, Italian, and Portuguese)"*. *"SmolLM3 supports tool calling!"* It describes itself as *"a fully open model"*.

**6. OLMo 3.** Apache-2.0, at 7B and 32B. *"We are releasing all code, checkpoints, logs (coming soon), and associated training details."* Its 7B card lists English as its language.

**7. Apertus v1.5.** Apache-2.0 on the API record, at 8B and 70B; **gated**, card unread.

## Relevance to indelible

- **For the Hub running on the organization's own hardware, the purpose-sized models are the candidates.**
  - **SmolLM3** is the smallest, with native Spanish, which matters for CoBuild's members.
  - **Inkling 2 Mini** is the most capable that fits one machine: 32 GB of memory, a few billion active parameters, Apache-2.0.
  - **OLMo 3** publishes its training data and code, so **what the model learned from can itself be inspected**, which is the provenance discipline this cluster asks of every record. R1's reading.

  **None is a substitute for CoBuild's own acceptance suite**, and **none of these was on the April 2026 BFCL board read** ([[berkeley-function-calling-leaderboard-live-2026]]).
- **The frontier models (DeepSeek, Kimi, Inkling 2 Small) cannot run on an office computer.** Using one means sending members' data to whoever runs it: the publisher's API, a cloud host, or a network of miners ([[bittensor-inference-chutes-targon-2026]]). **That is a consent decision, not only a technical one** (deliverable 1). Their licenses (MIT, Apache-2.0, Kimi's attribution clause far above CoBuild's scale) do not stand in the way.
- **A practical pattern, R1's reading:** run a purpose-sized model locally for everything touching members' data, and use a frontier model only for work with no personal data in it, such as drafting a template or summarizing public sources, under the same tool and confirmation rules.
- **Languages beyond Spanish** (for example the Indigenous languages of Montana's tribes) are claimed by none of the cards read. Apertus is the lead to read for many-language coverage.

## Open questions

- Apertus v1.5's card and its language list (gated; the Steward's call).
- Independent tool-calling scores for these models on a current board; 4-bit builds and their memory use; Kimi K3's and DeepSeek's hosted-API data terms.

```refs
- key: deepseek-v4-1-flash-card-2026
  authors: DeepSeek
  title: DeepSeek-V4.1-Flash [Model card]
  year: 2026
  publisher: Hugging Face
  url: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
  type: webpage
  status: agent-verified
- key: kimi-k3-card-2026
  authors: Moonshot AI
  title: Kimi K3 [Model card and license]
  year: 2026
  publisher: Hugging Face
  url: https://huggingface.co/moonshotai/Kimi-K3
  type: webpage
  status: agent-verified
- key: smollm3-3b-card-2026
  authors: Hugging Face
  title: SmolLM3-3B [Model card]
  year: 2026
  publisher: Hugging Face
  url: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
  type: webpage
  status: agent-verified
- key: olmo-3-7b-instruct-card-2026
  authors: Allen Institute for AI
  title: Olmo-3-7B-Instruct [Model card]
  year: 2026
  publisher: Hugging Face
  url: https://huggingface.co/allenai/Olmo-3-7B-Instruct
  type: webpage
  status: agent-verified
- key: inkling-2-small-card-2026
  authors: Thinking Machines Lab
  title: Inkling 2 Small [Model card]
  year: 2026
  publisher: Hugging Face
  url: https://huggingface.co/thinkingmachines/Inkling-2-Small
  type: webpage
  status: agent-verified
```
