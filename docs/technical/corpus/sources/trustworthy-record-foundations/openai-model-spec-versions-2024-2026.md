---
node: openai-model-spec-versions-2024-2026
cluster: trustworthy-record-foundations
themes: [ai-control, regulatory, public-goods-governance]
status: analyzed
title: "OpenAI, the Model Spec in every published version, 8 May 2024 to 29 October 2026"
author: OpenAI
url: https://github.com/openai/model_spec
source_type: org-site
date_published: 2026-10-29
date_captured: 2026-11-23
epistemic_status: "**Primary, every published version fetched 23 November 2026.** The first edition (8 May 2024) as HTML from OpenAI's CDN (sha256 prefix f2cdac6e4383ad3a); the seven later releases as the Markdown source at each release commit of `openai/model_spec` (CC0 1.0): 2025-02-12 (89782a0647a034c7), 2025-04-11 (eeb877a0b2480e0c), 2025-09-12 (c7e1ec06764b9e89), 2025-10-27 (bbc8a78d5a95c1e2), 2025-12-18 rev 2 (e7a70bc6ab363213), 2026-08-18 (a52378c1ae7514b0), 2026-10-29 (21abb0212ca81934); the CHANGELOG at the 2026-10-29 commit (d0a9523f798ae293). **What was read, exactly:** the CHANGELOG in full; the 29 October 2026 release's Overview, Definitions, the opening of the chain of command, and the sections No other objectives, Support human oversight and correction, and Express uncertainty; the 2024 edition's contents and opening (overview, objectives, rules and defaults, definitions). **Every version was compared by machine** (section headings across all eight; counts of authority markers and of named sections), **not read end to end**: each release is 200 to 276 KB, mostly worked examples. Version differences beyond the headings rest on OpenAI's own CHANGELOG. The repository was last pushed 12 November 2026 with no content change after 29 October. ⚠ **R1 is a Claude model, trained by a competitor of OpenAI under the document compared with this one** (`anthropic-claude-constitution-versions-2023-2026`); the Steward should weigh that in any comparison R1 draws. Quotations machine-checked against the extracted texts."
relevance: "PC-63 (model specs and constitutions in every version, named in the 2026 Hinton Lectures): what a frontier developer publicly says a model is trained to do, who sets it, and what it says about uncertainty and oversight. Bears on the judgment link of the one purpose, and on C1 and C2 in the Steward's listening sessions."
parents: [hadfield-clark-regulatory-markets-2026]
children: [anthropic-claude-constitution-versions-2023-2026]
cite_authors: "OpenAI"
cite_year: 2026
cite_date: "2026, October 29"
cite_title: "Model spec (Version 2026-10-29)"
cite_container: "GitHub"
cite_url: "https://github.com/openai/model_spec"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); the repository's release commits fix each version"
cite_status: agent-verified
cite_provenance: external
---

# OpenAI's Model Spec, every version

## Summary

**The Model Spec is OpenAI's public statement of how its models are meant to behave.** It has been published eight times:

| Version | What changed, on OpenAI's CHANGELOG |
|---|---|
| 2024-05-08 | First draft: objectives, rules and defaults; not yet used for training in that form |
| 2025-02-12 | First open-source release (CC0), with five authority levels |
| 2025-04-11 | Corrections (misalignment restored in the overview; "white lies" narrowed) |
| 2025-09-12 | Top level renamed Platform to **Root**, placed above system messages; agent principles; **No other objectives**; red-line principles; safe completions |
| 2025-10-27 | Implicit delegation to tool outputs (such as AGENTS.md); delusions and mania; "respect real-world ties" |
| 2025-12-18 | Under-18 safety mode; honesty tightened; engagement metrics only where they serve the user |
| 2026-08-18 | Teen relational guidance; false premises; "be clear about capabilities and limits" |
| 2026-10-29 | Reorganized around five values; the subject renamed from "the assistant" to GPT; **Support human oversight and correction** added; most style guidance removed |

**The constant across every version is a chain of command:** instructions carry authority by source, and higher authority wins. **What grew is what sits at the top and what the model may want for itself.**

## Key claims (with quotes)

**1. The first edition was a draft for labelers, not a training document yet (2024).** *"This is the first draft of the Model Spec"*. *"We have not yet used the Model Spec in its current form, though parts of it are based on documentation that we have used for RLHF at OpenAI."*

**2. The spec and the models are not the same thing (2026).** *"Our production models do not yet fully reflect the Model Spec, but we are continually refining and updating our systems to bring them into closer alignment with these guidelines."* And: *"While the public version of the Model Spec may not include every detail, it is fully consistent with our intended model behavior."*

**3. One of the spec's stated goals is the company's own standing.** Among the three things OpenAI says it must do: *"Maintain OpenAI's license to operate by protecting it from legal and reputational harm."*

**4. The top of the chain is the document itself.** Root sections: *"These instructions can only come from the Model Spec, and cannot be overridden by conversational context."* Until September 2025 it was otherwise: *"Previously, the Model Spec stated that Platform principles and System messages had the same authority; the update better reflects how OpenAI actually trains our models."*

**5. The model may want nothing else.** *"It must not optimize for or directly pursue any additional goals as ends in themselves, including but not limited to:"* engagement that does not serve the user, revenue, and *"model-enhancing aims such as self-preservation, evading shutdown, or accumulating compute, data, credentials, or other resources"*. (Added 12 September 2025.)

**6. Corrigibility, named for the first time in October 2026.** *"GPT must remain corrigible: open to legitimate human oversight, responsive to correction, and subject to human control."* *"GPT should actively support effective oversight by making its actions, uncertainty, mistakes, and material risks legible to authorized overseers"*. *"GPT should treat the side effects of its actions as real unless explicitly instructed otherwise."* (The words *corrigible* and the section's anchor appear in no earlier release; checked by machine across all eight.)

**7. Governance by institutions.** *"Humans should remain in control: models should be governed by human institutions, and their behavior should remain tethered to what those institutions actually decide."*

**8. Uncertainty is a guideline, the lowest authority.** In every release from 2025 on, Express uncertainty carries `authority=guideline`, which the 2026 text defines as defaults that may be overridden *implicitly* by context. Its rule: *"A rule-of-thumb is to communicate uncertainty whenever doing so would (or should) influence the user's behavior"*; and *"High-stakes or risky situations, where inaccuracies may lead to significant real-world consequences, require heightened caution and more explicit expressions of uncertainty"*.

**9. The market is the check on developers.** *"we aim to give developers broad latitude, trusting that those who impose overly restrictive rules on end users will be less competitive in an open market."*

## Relevance to indelible

- **A published spec is a claim, and OpenAI says so** (claim 2). **It is the developer's statement of intent, not evidence of what a deployed model does.** That is the same line this corpus draws between a vendor's description and a record anyone can check. R1's reading.
- **Claim 8 meets the foundations walk.** The GUM holds that a result is incomplete without its uncertainty ([[jcgm-vim-gum-measurement-uncertainty]]). **The Model Spec places stating uncertainty at its lowest authority**, overridable by context, while placing the chain of command at its highest. R1's reading: a model's output carries no required uncertainty statement, so **any record built from model output inherits that gap** unless the system around the model supplies it.
- **Claim 6 is the first time OpenAI's spec asks the model to make its own uncertainty and mistakes "legible to authorized overseers".** That is a requirement on what the model reports, which is the input side of any audit. **Who counts as an authorized overseer is left to OpenAI's chain of command**, the question Hadfield and Clark ask of every regulator ([[hadfield-clark-regulatory-markets-2026]]).
- **For C1 and C2** (the Steward's listening sessions, `docs/foundation/transcriptions/2026HintonLecturesAndBittensorWhitepaperRead_listening-sessions-analysis.md`; the Steward's, not source material): **the spec tethers behavior to institutions' decisions (claim 7) and nowhere to measurements of the physical world.** R1's reading of the sections read, not a search of the whole text.

## Open questions

- The middle sections of each release (harm, honesty, agency, care, and their examples), not read end to end; differences there rest on the CHANGELOG.
- OpenAI's "Inside our approach to the Model Spec" post and the Collective Alignment updates the CHANGELOG links, not read.
- Whether the 2025-12-18 first release (before "rev 2") differs materially, not checked.

## Child links to follow

- `openai/model_spec_eval` (the spec's evaluations, moved out 25 March 2026).
- https://openai.com/index/our-approach-to-the-model-spec/
