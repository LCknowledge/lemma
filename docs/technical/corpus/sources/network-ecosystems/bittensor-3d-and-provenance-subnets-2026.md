---
node: bittensor-3d-and-provenance-subnets-2026
cluster: network-ecosystems
themes: [decentralized-substrate, anchor-vs-reach, reconstruction-provenance, capture-provenance]
status: analyzed
title: "Bittensor's 3D and provenance subnets, read in their own code: SN17 (404-GEN) generates 3D models judged by a vision-language model, with source replay and public state; SN111 (Claims) extracts claims and evidence from papers, scored by judge models; SN119 promises record-level data provenance but publishes almost no code; SN32 (ItsAI) detects AI text; SN54 (Yanez) generates synthetic faces, including screen replays, to break identity checks"
author: "404 (SN17); DeSciClaims (SN111); CapabilityForge Next (SN119); It's AI (SN32); Yanez (SN54)"
url: https://github.com/404-Repo/404-gen-subnet
source_type: org-site
date_published: "SN17 at 9fd95d9616 (11 Nov 2026); SN111 at e1b0abcc64 (22 Nov 2026 UTC); SN119 at 33e2ade40c (9 Sep 2026); SN32 at f1848743c4 (28 Oct 2026); SN54 at 3b2c0045d0 (20 Nov 2026)"
date_captured: 2026-11-21
epistemic_status: "**Primary: each subnet's own repository, fetched through the GitHub API on 21 November 2026, read at the README level.** Mechanisms are as each project describes them; scoring code was not audited. **SN119's repository holds a README of about 220 words, last changed 9 September 2026, with no license; its provenance claims are declarations only.** SN111's 'Silver judges' are not defined in the files read. SN32's accuracy figures are its own claims, not checked against the cited benchmarks. Chain figures from [[bittensor-mainnet-rules-2026-11]]. Quotations machine-checked against the fetched files."
relevance: "PC-62 step 2, fifth batch: the subnets nearest Proposal I (3D), Lemma's own method (claims and evidence), CoBuild's PC-64 (data provenance and rights), and `indelible.Imagery`'s threat model (synthetic faces and screen replay)."
parents: [bittensor-mainnet-rules-2026-11]
children: []
cite_authors: "404; DeSciClaims; CapabilityForge Next; It's AI; Yanez"
cite_year: 2026
cite_title: "Bittensor 3D and provenance subnets 17, 32, 54, 111 and 119 [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/404-Repo/404-gen-subnet"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); commits cited"
cite_status: agent-verified
cite_provenance: external
---

# Bittensor's 3D and provenance subnets: generation, judgment and declared lineage

## Summary

**None of these five anchors anything to the physical world.**
- **SN17 generates 3D content**: the "filled" side of Proposal I's thread 3, not reconstruction of real places.
- **SN111 and SN32 rest on models' judgments.**
- **SN119's provenance claims are declarations with almost no code behind them.**
- **SN54 is the sharpest find for `indelible.Imagery`**: a subnet paid to generate synthetic faces, including screen replays, built to defeat identity and liveness checks.

## Key claims (with quotes)

**1. SN17 (404-GEN) judges 3D generation with a model, and makes the process auditable.** *"A vision-language model compares miners' outputs in pairwise tournament duels."* A validator *"replays its source against recorded requests/responses and publishes one pass/fail verdict."* *"All competition state is stored in a public git repository, making every decision auditable and every transition traceable."*

**2. SN111 (Claims) extracts scientific claims and evidence; the controller runs and scores everything.** *"Claims is a Bittensor competition for extracting scientific claims and their supporting evidence from research papers."* *"The controller runs eligible packages, scores the outputs with the Silver judges and tiebreak, and publishes the results and weight vector."* Code stays private: evaluation is inspectable *"without publishing competitors' code."*

**3. SN119 declares record-level provenance and rights checks.** Miners generate *"bounded synthetic or appropriately licensed data patches with record-level provenance."* Validators *"check data rights, privacy, lineage, duplication, contamination, and evaluation leakage."* Rewards reflect *"measurable capability improvements—not dataset size, compute expenditure, or unverified claims."*

**4. SN32 (ItsAI) is an AI-text detector.** *"It's AI is an ai-detector tool, which helps people to identify whether the text was human-written or ai-generated."*

**5. SN54 (Yanez) is paid to generate attacks on identity verification, including screen replay.** It describes itself as an *"identity testing"* and *"identity data generation"* subnet. Miners produce *"6 synthetic"* face variations, one of them *"screen_replay"*, which should *"aim to break Passive Liveness v3"*. Validators also *"Perform manual validation to assess transformation accuracy"*.

## Relevance to indelible

**SN54 is evidence for `indelible.Imagery`'s own honesty line.** Imagery's README says what it does not prove: *"A photograph of a screen passes both checks."* Here a funded market produces exactly such attacks against liveness detection. **Detection-side defenses face a paid, continuous supply of adversarial examples**, which is the structural argument for prevention at capture over detection afterward. **SN32 is the detection side of that same argument**, applied to text.

**SN17 belongs on the "filled" side of thread 3** (observed or filled). A subnet producing convincing 3D content at scale raises the stakes for reconstructions that claim to depict a real place.

**SN111 does in public, with judge models, part of what Lemma does in private, with machine-checked quotations.** Its scores rest on models' judgments of extraction quality. Lemma's corpus rests on exact-match checks against the source text. **That is the anchor-versus-reach split applied to research itself**, and a useful contrast for the CRC's research model.

**SN119's declaration reads like PC-64 deliverables:** record-level provenance, rights, privacy and lineage checks, and rewards for measured contribution. **With almost no code published, it is a lead, not a precedent.** PC-64 area B (contribution) should look for whether it ships.

## Open questions

1. **What SN111's "Silver judges" are**, and whether its released paper samples allow outside re-scoring.
2. **Whether SN119 publishes its validator** and the provenance record format it describes.
3. **Who consents for the faces SN54 starts from.** Its base images come from validators; their source is not in the files read.

## Sources read, with links

*Every file this node quotes or relies on, pinned to the commit or page as read, so a reader can return to it.*

**SN17:**
*   https://github.com/404-Repo/404-gen-subnet/blob/9fd95d9616/README.md
**SN111:**
*   https://github.com/DeSciClaims/Claims/blob/e1b0abcc64/README.md
**SN119:**
*   https://github.com/capabilityforge-next/capabilityforge/blob/33e2ade40c/README.md
**SN32:**
*   https://github.com/It-s-AI/llm-detection/blob/f1848743c4/README.md
**SN54:**
*   https://github.com/yanez-compliance/MIID-subnet/blob/3b2c0045d0/README.md
**`indelible.Imagery`'s README**, quoted once: the family's own repository, `indelible.Imagery/README.md` (private; held locally).

```refs
- key: 404-gen-subnet-9fd95d9616
  authors: "404"
  title: "404-gen-subnet, commit 9fd95d9616 [Computer software]"
  year: 2026
  url: https://github.com/404-Repo/404-gen-subnet/tree/9fd95d9616
  type: webpage
  status: agent-verified
- key: claims-e1b0abcc64
  authors: "DeSciClaims"
  title: "Claims, commit e1b0abcc64 [Computer software]"
  year: 2026
  url: https://github.com/DeSciClaims/Claims/tree/e1b0abcc64
  type: webpage
  status: agent-verified
- key: capabilityforge-33e2ade40c
  authors: "CapabilityForge Next"
  title: "capabilityforge, commit 33e2ade40c [Computer software]"
  year: 2026
  url: https://github.com/capabilityforge-next/capabilityforge/tree/33e2ade40c
  type: webpage
  status: agent-verified
- key: llm-detection-f1848743c4
  authors: "It's AI"
  title: "llm-detection, commit f1848743c4 [Computer software]"
  year: 2026
  url: https://github.com/It-s-AI/llm-detection/tree/f1848743c4
  type: webpage
  status: agent-verified
- key: miid-subnet-3b2c0045d0
  authors: "Yanez"
  title: "MIID-subnet, commit 3b2c0045d0 [Computer software]"
  year: 2026
  url: https://github.com/yanez-compliance/MIID-subnet/tree/3b2c0045d0
  type: webpage
  status: agent-verified
```
