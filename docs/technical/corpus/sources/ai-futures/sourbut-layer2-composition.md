---
node: sourbut-layer2-composition
cluster: ai-futures
themes: [epistemic-infrastructure, indelible-positioning, capture-provenance]
status: analyzed
title: "The Composition Layer, Nanopublications, Audrey Tang, Sarah Constantin (Sourbut's Layer 2a/UX references)"
author: (batched) Nanopublications community; Audrey Tang; Sarah Constantin
url: https://nanopub.net/ (+ Audrey Tang "machines in the human loop"; Sarah Constantin "Tech for Thinking")
source_type: article
date_published: various
date_captured: 2026-07-11
epistemic_status: batched composition-layer references; nanopublications fetched (primary), the other two captured from established framing.
relevance: answers the open positioning question, how indelible's Layer 1 (media/artifact anchor) COMPOSES with the claim/inference layers above it
parents: [oliver-sourbut-epistemic-stack, ai-2040-ai-for-epistemics]
children: []
cite_title: "The composition layer: Nanopublications, Audrey Tang and Sarah Constantin"
cite_status: agent-verified
cite_type: webpage
cite_provenance: composite
---

# The Composition Layer (Sourbut's Layer 2a + UX)

## Summary

The layers that sit *above* indelible in Sourbut's stack, and how they compose with it. **Nanopublications** are the concrete Layer 2a: the smallest citable unit of knowledge, "a small knowledge graph snippet with metadata... an independent scientific publication," structured as **assertion + provenance + publication-info**, encoded in RDF so claims are "queried, accessed, reused, and linked." **Audrey Tang** contributes the governance framing ("machines in the human loop", humans stay sovereign). **Sarah Constantin's "Tech for Thinking"** is the broader design space of tools that augment reasoning.

## Key claims (with quotes)

- Nanopublication structure: **assertion** (the claim), **provenance** ("methods and context explaining how the assertion was derived"), **publication-info** (authorship, licensing). Each claim "can be attributed and cited," creating "accountability."
- The unit is atomic and machine-traceable: "each assertion becomes independently traceable to its provenance and creators."
- Audrey Tang's inversion (via Sourbut): "machines are in the human loop", not the reverse.

## Relevance to indelible

**This node answers the composition question directly, and the answer is clean: indelible and the claim-layer are complementary, not competing, and they nest.** A nanopublication's "provenance" field documents *how a claim was derived* and points at its sources. indelible anchors *the primary media/artifact itself* (is this photo/document a genuine unaltered capture). So a nanopublication's provenance can bottom out in an **indelible anchor**: the claim graph says "this assertion rests on this image," and indelible says "this image is a genuine, unaltered capture." **indelible is the ground truth beneath the citation graph.** Nanopublications structure claim-provenance; indelible provides artifact-provenance; the layers compose exactly as Sourbut's Ingestion → Inference structure ordering implies.

This also resolves a scope worry: indelible does NOT need to build the claim/inference/discourse layers (that is nanopublications, Wikipedia-style curation, community notes, the FLF/Forethought work). indelible needs to be the **best possible Layer 1 anchor** and interoperate upward (via C2PA and metadata) so the layers above can rest on it. The "machines in the human loop" framing reinforces the values fit: the composed stack keeps humans sovereign over the record, which is indelible's governance thesis.

## Open questions

- What is the concrete interop format between an indelible anchor and a nanopublication's provenance field? (A real integration-design question, and a possible collaboration/standards contribution.)
- Does anchoring media at Layer 1 meaningfully harden a nanopublication graph in practice, or only at the margins? (Testable once both exist.)

## Child links to follow

- Nanopublications RDF/guidelines (nanopub.net/docs) · Sarah Constantin "Tech for Thinking" (deeper survey of reasoning tools), breadth, queued.
