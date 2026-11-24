---
node: bittensor-robotics-subnets-2026
cluster: network-ecosystems
themes: [decentralized-substrate, anchor-vs-reach, embodied-agents, capture-provenance]
status: analyzed
title: "Bittensor's robotics subnets, read in their own code: SN80 (OpenRoboto) scores models on real xArm 6 robots, publishes every scored trial as complete video and lets anyone challenge a reward; SN49 (Nepher) and SN58 (Attune) score policies in simulation; SN58 and SN80 also pay for physical robot data, accepted by the operator; SN112 has no public code"
author: "OpenRoboto (SN80); Nepher AI (SN49); Robotensor (SN58)"
url: https://github.com/openroboto-ai/openroboto-subnet
source_type: org-site
date_published: "SN80 at 822e3b668c (5 Oct 2026); SN49 at c4c3f11dac (6 Nov 2026); SN58 at 40a45756da (20 Nov 2026)"
date_captured: 2026-11-21
epistemic_status: "**Primary: each subnet's own repository, fetched through the GitHub API on 21 November 2026, read at the README level.** **SN80's repository says it is the season-1 protocol record**; current submissions run through a separate CLI repository (`openroboto-ai/openroboto-cli`), whose real-track rules (`REAL_TRACK.md`) were not read. **SN80's held-out task data and scoring service are outside its repository by its own statement.** SN112 (THOR) declares no repository; nothing was read. Chain figures from [[bittensor-mainnet-rules-2026-11]]. Quotations machine-checked against the fetched files."
relevance: "PC-62 step 2, fourth batch. Robotics is where AI meets physical action, the boundary the Steward's AI coordination and constraint work (C5) is about, and where data collected from the physical world is being bought."
parents: [bittensor-mainnet-rules-2026-11]
children: []
cite_authors: "OpenRoboto; Nepher AI; Robotensor"
cite_year: 2026
cite_title: "Bittensor robotics subnets 49, 58 and 80 [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/openroboto-ai/openroboto-subnet"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); commits cited"
cite_status: agent-verified
cite_provenance: external
---

# Bittensor's robotics subnets: scoring on real robots, and buying physical data

## Summary

**SN80 (OpenRoboto) is the first subnet read that scores AI against physical action.** Models are run on real robot arms. Every scored trial is published as video, and anyone can challenge a reward. **SN49 (Nepher) and SN58 (Attune) score robot policies in simulation.** **Two subnets also pay people to collect real-world robot data** (SN58's Horizon, SN80's egocentric track), and in both the operator decides what is accepted.

## Key claims (with quotes)

**1. SN80 tests models on physical robots, in public.** Its real-robot tracks run on *"xArm 6"* arms, *"with 10 trials per task and 70 trials per submitted model"*. *"Every scored trial is published on complete"* … *"video; a rewarded model must stay public for its whole payout period, and during that"* … time anyone can challenge it, and *"an upheld"* … *"challenge burns whatever has not been paid."* (quoted line by line; the source wraps mid-sentence). Emission splits 15% to simulation, 25% to each of two real-robot tracks, and 35% to egocentric data collection.

**2. SN80 draws its own trust boundary.** *"Held-out task data, the scoring service deployment, and subnet-owner operational tools are outside this repository."* Its evaluation seeds cannot be gamed in advance: *"the future block hash and drand value do not exist when a miner submits a model."*

**3. SN49 scores policies in an isolated simulator, winner takes all.** *"Miners submit trained policies; validators score them inside isolated GPU **sandbox** containers running Isaac Lab. The tournament winner takes all weights."*

**4. SN58 splits pay between a simulated competition and physical data collection, and the operator scores the data.** *"30%"* goes to the policy competition and *"70%"* to *"robot data collection"*. Horizon, the operator's platform, *"checks and scores that work"*; validators *"weight each scored hotkey by its score."* Policies are bound before scoring: the chain commitment carries *"the revision and the sha256 of `model.safetensors`"*.

## Relevance to indelible

**SN80's real-robot track is the most accountable physical-world measurement found on Bittensor:**
- the score is a physical outcome (did the arm complete the task);
- every trial is recorded on video;
- anyone can challenge a reward;
- an upheld challenge claws back what has not been paid.

**Its limit is the one `indelible.` exists to close:** the evidence is video recorded by the operator, whose authenticity rests on trusting the operator. **Trial video sealed at the camera would make SN80's public challenge rest on proof rather than on the operator's good faith.** That is a direct, concrete fit for the capture work.

**Physical data is now a paid commodity on Bittensor**: SN58 gives 70% of its miner emission to robot data, and SN80 gives 35% to egocentric capture. **In both, acceptance is the operator's judgment, and nothing read shows where the data came from, under what consent, or whether it is real.** That joins two strands of the queue:
- **capture provenance:** was this recording made by a real sensor, when and where;
- **CoBuild's PC-64:** consent, contribution and return, for the people whose bodies and spaces the egocentric data records.

**For C5 (constraint at the point of action):** these subnets measure whether a policy succeeds, not whether its actions stay inside permitted bounds. No robotics subnet read constrains action.

## Open questions

1. **SN80's `REAL_TRACK.md`**: who operates the robots, and whether a challenger can obtain the raw sensor logs as well as the video.
2. **What consent and provenance checks** SN58's Horizon and SN80's egocentric track apply to the people and places recorded.

## Sources read, with links

*Every file this node quotes or relies on, pinned to the commit or page as read, so a reader can return to it.*

**SN80:**
*   https://github.com/openroboto-ai/openroboto-subnet/blob/822e3b668c/README.md
**SN49:**
*   https://github.com/nepher-ai/nepher-subnet/blob/c4c3f11dac/README.md
**SN58:**
*   https://github.com/robotensor/attune-subnet/blob/40a45756da/README.md
**SN112:** no repository declared.

```refs
- key: openroboto-subnet-822e3b668c
  authors: "OpenRoboto"
  title: "openroboto-subnet, commit 822e3b668c [Computer software]"
  year: 2026
  url: https://github.com/openroboto-ai/openroboto-subnet/tree/822e3b668c
  type: webpage
  status: agent-verified
- key: nepher-subnet-c4c3f11dac
  authors: "Nepher AI"
  title: "nepher-subnet, commit c4c3f11dac [Computer software]"
  year: 2026
  url: https://github.com/nepher-ai/nepher-subnet/tree/c4c3f11dac
  type: webpage
  status: agent-verified
- key: attune-subnet-40a45756da
  authors: "Robotensor"
  title: "attune-subnet, commit 40a45756da [Computer software]"
  year: 2026
  url: https://github.com/robotensor/attune-subnet/tree/40a45756da
  type: webpage
  status: agent-verified
```
