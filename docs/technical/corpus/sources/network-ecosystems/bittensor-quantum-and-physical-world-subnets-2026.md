---
node: bittensor-quantum-and-physical-world-subnets-2026
cluster: network-ecosystems
themes: [decentralized-substrate, anchor-vs-reach, post-quantum, earth-observation]
status: analyzed
title: "Bittensor's quantum and physical-world subnets, read in their own code: SN18 (Zeus) scores weather forecasts against the atmosphere's later record (ERA5), committed by hash before the truth exists, the closest match found to trust that reaches the ground; SN63 (Enigma) pays bounties for breaking RSA, checkable by anyone; SN48 rests on a quantum provider's signature; SN72 (NATIX) and SN44 (Score) score image models against labels"
author: "Ørpheus AI (SN18); qBitTensor Labs (SN48, SN63); NATIX Network (SN72); Score (SN44)"
url: https://github.com/Orpheus-AI/Zeus
source_type: org-site
date_published: "SN18 at 76a79ddee4 (15 Oct 2026); SN48 at 62bf9cfe03 (13 Nov 2026); SN63 at c12772ce6d (10 Nov 2026); SN72 at 5d0756bfb5 (7 May 2026); SN44 at 5aeba2d67c (21 Nov 2026)"
date_captured: 2026-11-21
epistemic_status: "**Primary: each subnet's own repository, fetched through the GitHub API on 21 November 2026, read at the README level plus SN18's `docs/Validating.md`, SN72's `docs/incentive.md` and `natix/validator/config.py`, and SN44's `VALIDATOR.md`.** Mechanisms are as each project describes them; scoring code was not audited line by line. **SN44's ground truth is not established from the files read.** **SN72's declared repository was last changed on 7 May 2026**; whether its live code is elsewhere is not known. SN48's full incentive mechanism is in an external whitepaper, not read. Chain figures from [[bittensor-mainnet-rules-2026-11]]. Quotations machine-checked against the fetched files."
relevance: "PC-62 step 2, third batch: the Steward's question whether a quantum-computing subnet exists (it does: SN48), and the subnets nearest `indelible.`'s own territory, the physical world."
parents: [bittensor-mainnet-rules-2026-11]
children: []
cite_authors: "Ørpheus AI; qBitTensor Labs; NATIX Network; Score"
cite_year: 2026
cite_title: "Bittensor quantum and physical-world subnets 18, 44, 48, 63 and 72 [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/Orpheus-AI/Zeus"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); commits cited"
cite_status: agent-verified
cite_provenance: external
---

# Bittensor's quantum and physical-world subnets: where the score meets the world

## Summary

**SN18 (Zeus) is the closest thing found on Bittensor to trust that reaches the ground.** Miners forecast the weather, commit a hash of the forecast before the outcome exists, and are scored against the atmosphere's later record. **SN63 (Enigma) carries the cleanest anchor on the network:** a bounty for factoring RSA numbers, where any claimed answer is checked by one multiplication. **SN48 confirms the Steward's recollection**: a quantum-computing subnet exists, and it rests on a provider's signature. **SN72 and SN44 work on camera imagery** but score models against labels, not against the world.

## Key claims (with quotes)

**1. SN18 scores forecasts against what happened.** The data source is *"ERA5 reanalysis data from the Climate Data Store (CDS) of the European Union's Earth observation programme (Copernicus)."* For challenges *"whose ground truth is ready"*, the validator *"verifies the hash reveal, computes RMSE/MAE vs ground truth"*. Forecasts are bound before the truth exists: *"Miners commit a hash of their compressed prediction to the blockchain before revealing the full forecast."* Anyone can check: *"A public dataset and tutorial support trustless checks of forecast quality"*.

**2. SN63 pays for breaking cryptography, with open results.** It pays the community to *"break cryptographic systems, AI safeguards, post-quantum protocols, and other deep-tech targets."* The live challenges are *"Breaking RSA and Hardening Quantum Proof"*. **Winner takes all:** *"the first valid solution drains the prize. Proof is on-chain."* Its funds sit under validator vote: *"The team cannot unilaterally withdraw funds."*

**3. SN48 rests on the provider's signature, and on stake.** Miners run circuits through *"trusted quantum providers"* certified by the Open Quantum Certificate Authority; every result *"carries a cryptographic *proof of compute* signed by the provider"*. Admission requires *"at least **5,000 alpha** staked"*, and *"work is dispatched in proportion to stake."*

**4. SN72 (NATIX) classifies roadwork against known labels, with real and synthetic images mixed.** Miners run *"binary classifiers that discern between images with and without roadwork"*. Validators *"challenge miners with a balanced mix of real and synthetic media"*, using *"a mix of organic tasks and tasks with known outcomes."* The capture source, NATIX's camera network, is not authenticated by anything read.

**5. SN44 (Score) turns live sports footage into structured data;** validators *"keep the network honest by scoring submitted models on live data."* What that score is compared against is not established from the files read.

## Relevance to indelible

**SN18 is the strongest model for C2 found so far, and it shows the shape of an answer:**
- the claim is bound in advance (commit-reveal);
- the truth arrives later from the world;
- the score compares the two;
- the comparison is published so anyone can re-run it.

**Its limit is the corpus's anchor question one step back. ERA5 is a reanalysis: observations assimilated into a model by one institution (Copernicus, run by ECMWF).** The ground truth is institutional, not a sensor record anyone can authenticate. **An `indelible.`-anchored sensor record could replace or audit that ground truth.** That is the clearest point found where the two systems would meet: a forecast subnet scored against authenticated field measurements.

**SN63 matters to Proposal G (post-quantum durability of the anchor).** A live, funded effort to break RSA, run with a quantum-computing collaborator, is a public indicator of when today's signatures fall. Its results are open and checkable by anyone.

**SN72 is a warning case for capture.** It trains models on street imagery deliberately mixed with synthetic images, and nothing read authenticates which images are real. **That is exactly the gap `indelible.` closes at capture.** A camera network whose frames were sealed at the sensor would turn its "real" set from a label into a property that can be proven.

## Open questions

1. **SN18's ERA5 latency** (how long before the truth is ready), and whether its scoring could take field stations as ground truth.
2. **SN44's ground truth**: human annotation, a reference model, or something else.
3. **Where SN72's live validator code is**, given a repository unchanged since May.

## Sources read, with links

*Every file this node quotes or relies on, pinned to the commit or page as read, so a reader can return to it.*

**SN18:**
*   https://github.com/Orpheus-AI/Zeus/blob/76a79ddee4/README.md
*   https://github.com/Orpheus-AI/Zeus/blob/76a79ddee4/docs/Validating.md
**SN48:**
*   https://github.com/qbittensor-labs/quantum-compute/blob/62bf9cfe03/README.md
**SN63:**
*   https://github.com/qbittensor-labs/enigma/blob/c12772ce6d/README.md
**SN72:**
*   https://github.com/natixnetwork/streetvision-subnet/blob/5d0756bfb5/README.md
*   https://github.com/natixnetwork/streetvision-subnet/blob/5d0756bfb5/docs/incentive.md
*   https://github.com/natixnetwork/streetvision-subnet/blob/5d0756bfb5/natix/validator/config.py
**SN44:**
*   https://github.com/score-technologies/turbovision/blob/5aeba2d67c/README.md
*   https://github.com/score-technologies/turbovision/blob/5aeba2d67c/VALIDATOR.md

```refs
- key: zeus-76a79ddee4
  authors: "Ørpheus AI"
  title: "Zeus, commit 76a79ddee4 [Computer software]"
  year: 2026
  url: https://github.com/Orpheus-AI/Zeus/tree/76a79ddee4
  type: webpage
  status: agent-verified
- key: quantum-compute-62bf9cfe03
  authors: "qBitTensor Labs"
  title: "quantum-compute, commit 62bf9cfe03 [Computer software]"
  year: 2026
  url: https://github.com/qbittensor-labs/quantum-compute/tree/62bf9cfe03
  type: webpage
  status: agent-verified
- key: enigma-c12772ce6d
  authors: "qBitTensor Labs"
  title: "enigma, commit c12772ce6d [Computer software]"
  year: 2026
  url: https://github.com/qbittensor-labs/enigma/tree/c12772ce6d
  type: webpage
  status: agent-verified
- key: streetvision-subnet-5d0756bfb5
  authors: "NATIX Network"
  title: "streetvision-subnet, commit 5d0756bfb5 [Computer software]"
  year: 2026
  url: https://github.com/natixnetwork/streetvision-subnet/tree/5d0756bfb5
  type: webpage
  status: agent-verified
- key: turbovision-5aeba2d67c
  authors: "Score"
  title: "turbovision, commit 5aeba2d67c [Computer software]"
  year: 2026
  url: https://github.com/score-technologies/turbovision/tree/5aeba2d67c
  type: webpage
  status: agent-verified
```
