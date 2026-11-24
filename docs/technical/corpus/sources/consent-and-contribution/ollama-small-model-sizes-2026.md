---
node: ollama-small-model-sizes-2026
cluster: consent-and-contribution
themes: [applied-stack]
status: analyzed
title: "Ollama model library: download sizes and context windows for Qwen3, Phi-4-mini and Granite 3.3 (tag pages, as fetched 23 November 2026)"
author: Ollama
url: https://ollama.com/library/qwen3/tags
source_type: org-site
date_published: 2026
date_captured: 2026-11-23
epistemic_status: "**Primary: three Ollama library tag pages, fetched 23 November 2026, read as page text** (qwen3, sha256 prefix 842159bacd24eb9b; phi4-mini, 1a245c34d645c210; granite3.3, a3ba751609131443). **These are the sizes of Ollama's packaged builds, not of the publishers' original weights**; Ollama's default tags are 4-bit quantized (the Phi-4-mini page names `q4_K_M` for its default). **Ollama's README (also fetched) states no memory requirement**, so any RAM figure below is R1's reading, not a source's. Nothing was run. Quotations machine-checked against the extracted texts."
relevance: "PC-64 area K and deliverable 9: what hardware the permissive small models need, the hardware question CoBuild asked."
parents: [small-open-weights-models-licenses-2026]
children: []
cite_authors: "Ollama"
cite_year: 2026
cite_title: "Model library: qwen3, phi4-mini and granite3.3 tags"
cite_container: "Ollama"
cite_url: "https://ollama.com/library/qwen3/tags"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Small models, packaged: how big they are

## Summary

**Ollama, a widely used open-source runner for local models, packages the three permissive candidates CoBuild could use as follows:**
- **Granite 3.3 2B: 1.5 GB**;
- **Qwen3 4B: 2.5 GB**;
- **Phi-4-mini (3.8B): 2.5 GB**;
- their 8B siblings: **about 5 GB**.

All are listed with a "tools" capability, and most have context windows of 128K tokens or more. **At these sizes the models fit an ordinary recent laptop or office computer**; whether they fit a phone was not established.

## Key claims (with quotes)

**1. Qwen3.** *"qwen3:4b 359d7dd4bcda • 2.5GB • 256K context window"*; the 8B default: *"qwen3:latest 500a1f067a9f • 5.2GB • 40K context window"*.

**2. Phi-4-mini.** *"phi4-mini:3.8b-q4_K_M 78fad5d182a7 • 2.5GB • 128K context window"*; the 8-bit build: *"phi4-mini:3.8b-q8_0 0be8e6979181 • 4.1GB • 4K context window"*.

**3. Granite 3.3.** *"granite3.3:2b 07bd1f170855 • 1.5GB • 128K context window"*; the 8B: *"granite3.3:8b latest fd429f23b909 • 4.9GB • 128K context window"*.

## Relevance to indelible

- **CoBuild asked on what hardware these models run.** *R1's reading:* a model needs at least its file size in free memory, plus working memory that grows with the conversation. **A 2.5 GB model is within reach of a computer with 8 GB of RAM; a 5 GB model wants 16 GB.** These are estimates to confirm by running the models, not sources' figures.
- **Running the model on the organization's own computer keeps contributors' data off a model vendor's servers**, the consent advantage noted in [[small-open-weights-models-licenses-2026]].
- **Quantization trades quality for size.** The default builds are 4-bit; whether they keep their tool-calling ability on CoBuild's tasks is what CoBuild's own acceptance suite must test ([[patil-berkeley-function-calling-leaderboard-2025]]).
- **Pin the exact build**: each tag carries an identifier (for example `359d7dd4bcda`), which the Hub's provenance should record with the license.

## Open questions

- Measured memory use and speed on typical office hardware, and on phones; not read.
- Whether the 4-bit builds keep their published tool-calling scores.
