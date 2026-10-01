---
node: perceptual-hash-registry-blockchain-2026
cluster: competitive-landscape
themes: [capture-provenance, anchor-vs-reach, decentralized-substrate, indelible-positioning, verification-rnd, model-supply-chain, applied-stack]
status: analyzed
title: "Provenance Verification of AI-Generated Images via a Perceptual Hash Registry Anchored on Blockchain"
author: "Apoorv Mohit, Bhavya Aggarwal, Chinmay Gondhalekar"
url: https://arxiv.org/abs/2602.02412
source_type: paper
date_published: 2026-02-02
date_captured: 2026-09-09
epistemic_status: "**primary, READ IN FULL. 10 pages, text extracted locally with `pdftotext -layout` after WebFetch returned binary.** arXiv preprint (2602.02412v1), CC-BY-NC-SA, not peer reviewed, affiliations not stated. **The authors are unusually disciplined about their own claims and it should be credited:** the similarity score is explicitly labelled *'a heuristic... not intended to represent a calibrated probability of AI generation,'* and the scaling table is captioned **'ANALYTICAL; NOT EXPERIMENTALLY VALIDATED.'** **That is the exact discipline the watermarking preprint in [[editing-away-the-evidence-watermarking]] failed at**, and the contrast is instructive."
relevance: the closest published architecture to ours in mechanism and the opposite in polarity. It registers synthetic images so platforms can recognise them; we register authentic captures so anyone can verify them. Reading it sharpens what our on-chain design costs and buys, and supplies a concrete reason the two approaches are complementary rather than competing.
parents: []
children: []
cite_authors: Mohit, A., Aggarwal, B., & Gondhalekar, C.
cite_year: 2026
cite_date: 2026, February 2
cite_title: Provenance verification of AI-generated images via a perceptual hash registry anchored on blockchain
cite_identifier: arXiv:2602.02412
cite_type: preprint
cite_status: agent-verified
cite_provenance: external
---

# A perceptual hash registry on chain, pointed the other way

## Summary

**Same mechanism as ours. Opposite polarity.**

They hash images and anchor the hashes to a blockchain, then match later uploads against the registry. **But they register AI-generated images at generation time**, so a platform can recognise synthetic content when it reappears. **We register authentic captures**, so anyone can establish that a specific file is unaltered.

**And the hash is perceptual rather than cryptographic**, which changes everything downstream.

## Key claims (with quotes)

### The architecture

**Registration:** the generator submits an AI-created image with metadata; a **perceptual hash (pHash, 64-bit)** is computed; hash plus timestamp are registered.

**Storage is split, and the split is the interesting part:**

> "On-chain storage is intentionally minimized to crypto[graphic commitments]... a **Merkle Patricia Trie (MPT) stores a root hash that commits to the current state of the corresponding BK-tree**."

**Full hashes and metadata live off-chain.** A **Burkhard-Keller tree** provides approximate nearest-neighbour search; **prefix bucketing** with a 4-character, 16-bit prefix yields 65,536 buckets, of which **137 are searched** at a bit-flip tolerance of 2.

**Verification** happens at upload: recompute the pHash, search the registry by **Hamming distance**, and flag matches.

### The results, with the authors' own caveats attached

> "an operating point around **τ = 6** provides a favorable trade-off (**approximately 98-99% recall with sub-0.2% false positive** [rate])"

**And immediately, on the similarity score they publish:**

> "This similarity score is a heuristic derived from normalized Hamming distance and **is not intended to represent a calibrated probability of AI generation.**"

**And on their scaling table, captioned in the table itself:**

> "**THEORETICAL EXTRAPOLATION OF CANDIDATE SEARCH SPACE (ANALYTICAL; NOT EXPERIMENTALLY VALIDATED).**"

> "These values are theoretical extrapolations provided to characterize asymptotic scaling behavior... **they do not imply that registries of this magnitude are currently practical or evaluated in this work.**"

### Their own framing of scope

> "**Rather than attempting universal synthetic image detection**, the proposed system verifies whether an uploaded image matches previously registered AI-generated content (or near-duplicate variants)."

## Relevance to indelible

### 1. The polarity difference is the whole thing, and it makes them complementary

| | This paper | indelible |
|---|---|---|
| **What is registered** | **AI-generated** images, at generation | **Authentic captures**, at capture |
| **Who registers** | The generator | The capturer |
| **Question answered** | "Have I seen this synthetic image before?" | "Is this exact file unaltered since capture?" |
| **Hash type** | **Perceptual**, survives edits | **Cryptographic**, breaks on any change |
| **On-chain** | An MPT root committing to off-chain state | The content hash itself |

**These do not compete. They cover different halves of the same problem**, and a world with both is better than a world with either.

**It also restates the SynthID contrast** that Nieman Lab drew for Apple: **one class of system says "this is fake," the other says "this is real."** This paper is the ledger-based version of the first. **We are the ledger-based version of the second.**

### 2. ⚠ It is a registry of the generated, which inherits the coverage problem

**A registry only recognises what was registered.** An image from a model that does not participate, or a jailbroken local model, or any generator outside the scheme, produces no entry and therefore no match.

**That is the same structural limit as Verisk's contributory database** in [[verisk-claimsearch-network]], reached from the opposite direction: **the database is strong on what it has seen and blind on what it has not.**

**The authors say so themselves**, which is to their credit: this is not "universal synthetic image detection."

### 3. Their on-chain minimisation is a real design choice with a real cost, and it clarifies ours

**They put only an MPT root on chain, committing to off-chain state.** That scales beautifully and it means **a verifier must obtain the off-chain data from somewhere before it can check anything.**

**We put the content hash itself on chain.** That costs more per capture, and it means **verification needs only the file and the chain.** No registry operator, no off-chain fetch, no availability dependency beyond the ledger.

**This is a genuine articulation of what our design buys**, and it should be said as a tradeoff rather than a win: **their approach scales to a trillion entries on paper; ours is directly verifiable by a stranger with no intermediary.** For a claims adjuster who must be able to check independently, the second property is the one that matters.

### 4. By ADR-008, their whole system is reach tier, and their numbers show why that is right

**Perceptual hashing with a Hamming threshold is a similarity judgement with a chosen operating point.** Same class as PRNU, same class as durable Content Credentials recovery.

**Their own figure: sub-0.2% false positive at 98-99% recall.** That is a good result. **It is also, at internet scale, an enormous number of false matches**, 0.2% of a billion uploads is two million.

**This is the clearest available illustration of why our ladder caps the robust layer at "likely."** Not because such systems are bad, but because **an operating point selected by an operator cannot produce a verdict that admits no doubt.** The authors agree in their own words: a heuristic, not a calibrated probability.

### 5. The scientific-hygiene contrast is worth recording

**This paper labels its extrapolations as extrapolations, in the table caption, and disclaims its own similarity score.**

**[[editing-away-the-evidence-watermarking]] captioned twelve tables "Illustrative," wrote "Values are hypothetical," and still said in its abstract "We further evaluate... The results indicate."**

**Same venue, same year, same field, opposite integrity.** A reminder that "arXiv preprint" is not an epistemic grade, and that the caption is where the truth usually is.

## Open questions

- **What was the experimental setup behind the 98-99% recall figure?** The conclusion states it; the extraction did not surface the dataset, the transformation set, or the number of images. **Recall against what corpus of edits matters enormously.**
- **Which blockchain?** The paper discusses "generic smart contract deployment patterns compatible with Ethereum-compatible chains" and names none. **Gas cost per registration is unaddressed and is the obvious practical objection.**
- **Who operates the off-chain BK-tree, and what happens when they stop?** The MPT root proves the state was committed; it does not make the state available.
- **Does anyone actually do this?** No deployment is claimed. **Compare Numbers Protocol and Starling Lab**, which are deployed and already in this corpus.
- **Is perceptual hashing robust to the diffusion-editing attack** that [[editing-away-the-evidence-watermarking]] argues degrades watermarks? Different mechanism, possibly the same asymmetry. **The paper cites Zhao et al. (2024) on watermarks being "provably removable using generative AI," so the authors are aware of the neighbourhood.**

## Child links to follow

- **Zhao et al. (2024), "Invisible image watermarks are provably removable using generative AI," NeurIPS 37**, cited here, and it is the real empirical source behind PC-9's watermarking thread
- Farid, H. (2021), "An overview of perceptual hashing," *Journal of Online Trust and Safety*
- Li et al. (2025), "Is Artificial Intelligence Generated Image Detection a Solved Problem?", arXiv 2505.12335
- [[numbers-protocol-architecture]] and [[starling-lab]], the deployed ledger-provenance peers
- [[editing-away-the-evidence-watermarking]], for the integrity contrast
