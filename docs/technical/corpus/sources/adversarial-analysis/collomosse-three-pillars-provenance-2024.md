---
node: collomosse-three-pillars-provenance-2024
cluster: adversarial-analysis
themes: [capture-provenance, anchor-vs-reach, decentralized-substrate, indelible-positioning, threat-models]
status: analyzed
title: "Collomosse and Parsons, the three pillars of provenance (IEEE CG&A, 2024): C2PA's own answer to metadata stripping, and the ledger Adobe already built"
author: John Collomosse (Adobe Research and University of Surrey), Andy Parsons (Content Authenticity Initiative, Adobe Inc.)
url: https://www.collomosse.com/pubs/Collomosse-IEEECGA-2024.pdf
source_type: paper
date_published: 2024-05-01
date_captured: 2026-09-10
epistemic_status: "**peer-reviewed, published in IEEE Computer Graphics and Applications 44(3), read from the author-deposited PDF** at collomosse.com, extracted locally with `pdftotext -layout`. This is the author's accepted version, which the header states may change before final publication. **Read directly: the abstract, the three-pillars comparison and its figure captions, the fingerprinting implementation, the durable-recovery workflow, and the distributed-ledger section including its throughput and cost figures.** **Not read line by line: the loss-function derivations and the ORA rights sections beyond their argument.** Resolves item 33, where the mechanism had been read from CAI's implementation docs but the paper itself had not."
relevance: "this is C2PA's own answer to the metadata-stripping problem our reach argument rests on, written by an Adobe researcher and the CAI's own director. It concedes the mechanism's limit in its own figure caption, and it reveals that Adobe built ledger-anchored provenance before we did."
parents: [durable-content-credentials, c2pa-technical-study-full-2026]
children: []
cite_authors: Collomosse, J., & Parsons, A.
cite_year: 2024
cite_title: To authenticity, and beyond! Building safe and fair generative AI upon the three pillars of provenance
cite_container: IEEE Computer Graphics and Applications
cite_volume: 44(3)
cite_doi: 10.1109/MCG.2024.3380168
cite_publisher: Institute of Electrical and Electronics Engineers
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# The three pillars of provenance

## Summary

C2PA's answer to the objection that metadata gets stripped, stated by the people who built it. **Three pillars: metadata, fingerprinting and watermarking**, each individually weak, combined to recover Content Credentials from an image that has lost them.

**Two things in it matter more than the argument itself: the paper concedes its own mechanism's central limit in a figure caption, and it discloses that Adobe implemented ledger-anchored provenance on Polygon.**

## Key claims (with quotes)

### ⭐ The honest limits table, in their own caption

> "**Metadata is easily stripped and replaced**, but requires no network interaction to view, and can be cryptographically ('hard') bound to content. **Visual fingerprinting (search by perceptual hash) is entirely complementary; being a passive signal, there is nothing to strip or replace. A robust fingerprint will survive rendition, but search using such 'soft' bindings is inexact.** Watermarking shares the vulnerabilities of metadata to stripping and spoofing."

**"Soft bindings are inexact" is the concession.** Their durable mechanism trades an exact cryptographic binding for a probabilistic visual match, and they say so plainly rather than hiding it.

### The mechanism, precisely

The fingerprint is a learned perceptual hash: **"compact embeddings"** from a ResNet-based CNN trained with a contrastive loss, **"invariant to editorial change, but sensitive to"** manipulation, so that altered images do not resolve to the original's provenance record. Applied at scale, including to **"generated images in Adobe Firefly."**

The recovery workflow, from the figure caption, is six steps:

> "1) Graphic encountered on social media feed **without metadata**; 2) Browser extension **detects invisible watermark** and extracts unique identifier; 3) **A key-value (K-V) store on a Distributed Ledger (DLT)** uses the watermark ID to obtain a manifest ID and **endpoint URI of the manifest repository**; 4) Extension calls the manifest repository URI and retrieves the manifest; 5) **Anti-spoofing check** using a visual fingerprint within the manifest; 6) Content Credentials displayed next to the image."

**So durable content credentials are a watermark, plus a ledger lookup, plus a hosted manifest repository, plus a perceptual-hash anti-spoofing check.** Four dependencies where plain C2PA had one.

### ⭐⭐ Adobe built ledger-anchored provenance, on Polygon, and published it in 2024

> "**We use Polygon DLT to create an append-only store of key-value (K-V) pairs** that map watermark IDs (the key) to a tuple describing both a unique C2PA manifest ID and an endpoint at which that manifest is available."

> "Polygon is one of several modern **proof of stake (PoS) networks that offer low cost high throughput** and do not require energy intensive mining processes to operate. In our implementation, 10⁵ K-V pairs may be written by a DLT node each second, **at less than US$0.001 per pair.**"

They also name **Alchemy** as the read-throughput provider the browser extension calls.

## Relevance to indelible

**1. 🚨 Escalation 18's no-novelty rule is confirmed from a sixth direction, and this is the most significant one.** Attestiv (2018), the Birthmark Standard, DataTrails, the perceptual-hash registry and ProofMode were the first five. **This one is Adobe Research and the CAI's own director, publishing ledger-anchored media provenance in IEEE in 2024.** The organization that effectively controls C2PA has already put provenance pointers on a public proof-of-stake ledger. **No artifact of ours may suggest that anchoring provenance to a ledger is novel, unusual, or something the incumbents have not considered.**

**2. ⭐ The clean and defensible contrast, which survives contact with this paper.** They anchor a **pointer**: a watermark ID resolving to a manifest ID and a repository URI. **The manifest itself lives at an endpoint somebody operates**, and recovery needs the watermark to have survived, the ledger to resolve, the repository to answer, and a perceptual match to pass. **We anchor the content hash itself**, so the check is an equality test against a public record with no repository in the path.

**Say it as a difference in what is anchored, never as a difference in sophistication.** Their design solves a problem ours does not attempt, which is recovering provenance from a rendition.

**3. ⚠ And the honest trade must travel with it, because it is the same one item 55 caught Birthmark overreaching on.** Their fingerprint **survives rendition, inexactly**. Our hash **does not survive rendition at all**, exactly. A re-encoded copy of our capture fails our check outright. **That is a real limitation of ours and this paper is a good occasion to state it rather than a stick to beat them with.** The reach tier in ADR-008 exists precisely because of it.

**4. It sharpens what "no error rate" is worth.** A soft binding has a false-match rate and a false-miss rate that depend on a trained model. **An equality test on a hash has neither**, which is the same argument [[evidentiary-standing-hash-and-ledger]] found in the PRNU comparison: their error rates are chosen at a threshold, a hash has no threshold. **This paper puts C2PA's own durable mechanism on the probabilistic side of that line, by their own description.**

**5. A gas comparison that is usable and must be quoted carefully.** They report **under US$0.001 per key-value pair on Polygon**. Our own figures are per-capture and include Walrus storage, so **the two numbers are not comparable and no artifact may set them side by side.** What it does establish is that a major incumbent priced ledger writes into a production design and found the economics acceptable.

## Open questions

* **Is the Polygon deployment live in production, or was it a research implementation?** The paper says "in our implementation," which is not the same as shipped. **CAI's durable-credentials documentation would settle it and is already a node.**
* **What is the fingerprint's actual false-match rate?** Not given here. **It is the Daubert question for their mechanism** and the natural counterpart to the Goljan PRNU figures.
* **Who operates the manifest repositories, and what happens when one goes away?** The recovery path depends on an endpoint answering, which is a durability question they do not address in this paper.
* Has the ORA rights framework gone anywhere since 2024? **Adjacent to Lemma's licensing questions rather than to indelible.Imagery**, and may be worth S7's attention.

## Child links to follow

* **CAI's production durable-credentials documentation**, to settle whether the Polygon store shipped.
* **The fingerprinting paper this one references for its algorithm**, which would carry the error rates.
