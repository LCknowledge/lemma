---
node: sensopuf-2026
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, applied-stack]
status: analyzed
title: "SensoPUF: Securing Sensor Data Using PUF for Lightweight Security (Mandal, Mahalat, Mondal and Sen, IEEE Transactions on Consumer Electronics, May 2026): the 2026 state of the art in the PUF-sensor line, at five temperature levels and three bits of margin"
author: "Suraj Mandal, Mahabub Hasan Mahalat, Anindan Mondal and Bibhash Sen (NIT Durgapur; IIT Kanpur; SSN College of Engineering; BIT Mesra)"
url: https://doi.org/10.1109/TCE.2026.3659494
source_type: paper
date_published: 2026-05-01
date_captured: 2026-09-12
epistemic_status: "**primary, peer-reviewed, read in full from the publisher PDF supplied by the C.I.C. on 12 September 2026**, extracted with `pdftotext -layout` at 8,564 words across pages 3529 to 3538. **This node replaces nothing: PC-30 was terminal-blocked on access and no abstract-based node was ever written.** ⚠ **One real limit: Tables I, II, III and IV are embedded images and carry no extractable text layer**, so the per-cell reliability and similarity matrices were NOT read. **Every figure quoted below is from the paper's own prose, which states the headline values directly.** **UNBLOCKER for the tables: a PDF rasterizer (poppler-utils in WSL), or a rendered copy of page 3536.** ⚠ **The venue is now confirmed from the paper itself and PC-30's citation caution is resolved**: IEEE Transactions on Consumer Electronics, vol. 72, no. 2, pp. 3529-3538, DOI 10.1109/TCE.2026.3659494, received 24 November 2025, accepted 18 January 2026, published 30 January 2026."
relevance: "it is the most recent work in the Rosenfeld-Ruhrmair-Gao-Chatterjee PUF-sensor line and therefore the place the cluster's resolution ceiling had to be tested. It answers that question, confirms the registrar problem persists into 2026, and its adversary model leaves the one attacker our vertical actually has entirely unaddressed."
parents: [gao-puf-sensor-unreliability-2017, puf-sensor-securing-physical-measurements, ruhrmair-vp-physical-implementation-2015]
children: [chatterjee-trustworthy-proofs-sensor-data-2018, chatterjee-ml-puf-calibration-2020, puf-sensor-malicious-attacks-natw-2019]
cite_authors: Mandal, S., Mahalat, M. H., Mondal, A., & Sen, B.
cite_year: 2026
cite_title: "SensoPUF: Securing sensor data using PUF for lightweight security"
cite_container: "IEEE Transactions on Consumer Electronics"
cite_publisher: IEEE
cite_volume: 72
cite_pages: 3529-3538
cite_doi: 10.1109/TCE.2026.3659494
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# SensoPUF: securing sensor data using PUF for lightweight security

## Summary

**A protocol paper, not a device paper.** It proposes a lightweight authentication and sensing protocol in which **the reliable response bits of a PUF carry authentication and confidentiality, and the unreliable bits carry the sensor reading**. It is validated with BAN logic and the Scyther protocol analyzer, and demonstrated on a 64-bit path-changing-switch arbiter PUF implemented on a Spartan-3E FPGA, with temperature as the ambient parameter.

**It sits directly downstream of everything this cluster already holds.** Its reference list names Rosenfeld (HOST 2010) at [16], Rührmair's *Virtual Proofs of Reality and their Physical Implementation* (IEEE S&P 2015) at [14], Gao's PUF sensor (IEEE TCAS-I 2017) at [17], and Chatterjee at [18] and [19]. **It is the 2026 head of the line whose 2017 state [[gao-puf-sensor-unreliability-2017]] captured.**

⭐ **PC-30 existed to ask one question: has PUF-sensor resolution moved beyond three levels? It has, to five, and the margin is three bits.**

## Key claims (with quotes)

### 1. 🚨 The resolution question, answered: five levels across a forty-degree range

> *"We have experimented considering five temperature levels in the range of (25 - 65)C in 2 different boards."*

**That is ten-degree granularity on one scalar quantity**, against the *"hot, warm, cold"* three levels that [[gao-puf-sensor-unreliability-2017]] states as its own appropriate regime. **Nine years, three levels to five.**

⚠ **And the discriminating signal is very small.** The paper gives one cell of its similarity matrix in prose:

> *"considering the temperature levels 25C and 35C, (i.e., cell (25C, 35C)) 125 response bits are the same and the leftover response bits can be used to differentiate these two temperature levels."*

**Three bits out of 128 separate two adjacent temperature levels.** Across the whole range:

> *"The Hamming distance increases proportionally with the temperature difference, with observed values ranging from a maximum of 2.7% to a minimum of 0.3%."*

**0.3 percent of 128 bits is under half a bit; 2.7 percent is about 3.5 bits.** The reliable bits used for authentication are the large majority: **115 of 128 on Board1 and 116 of 128 on Board2.** **So roughly a tenth of the response vector is doing the sensing, and the adjacent-level margin inside it is three bits.**

⭐ **The honest way to state the ceiling now:** the PUF-sensor literature has demonstrated **five-level sensing of a single scalar, on an FPGA, at a margin of about three bits in 128.** **The gap to an image is unchanged in kind**, and the quantitative version of the cluster's maturity warning is sharper rather than softer for having been tested.

### 2. The mechanism, confirmed against the abstract-derived guess PC-30 refused to rely on

> *"We propose a lightweight security protocol for sensor data, utilizing the reliable response bits of PUF to maintain authenticity and confidentiality, and the unreliable response bits to verify sensor data."*

**PC-30 recorded that reading from the abstract and explicitly did not rely on it. The full text confirms it.** ⭐ **Recorded because checking a provisional reading and finding it correct is a result**, on the same principle as the Verisk 58 percent re-verification on 9 September.

**Their four-category classification of response bits is the substance under it.** Bits are unreliable at a fixed temperature (1), reliable at a fixed temperature (2), unreliable under temperature variation (3), or reliable irrespective of temperature variation (4). **Category 4 authenticates; the difference between categories 3 and 1 senses.** Reliable bits are isolated by a bit-wise AND of the helper data across every temperature level.

### 3. ⚠ The registrar problem persists into 2026, and this is now the fifth independent instance

**Stated as a premise, in the paper's own list:**

> *"The verifier has a secure database to store the challenge-response pairs of the prover."*

**Enrollment is one-time, pre-deployment, and assumed secure:**

> *"The enrollment phase is performed only once before deployment of the prover. This phase is assumed to be carried out in a secure environment."*

**What SensoPUF improves is exhaustion, not existence.** Because no CRP is transmitted, a pair can be reused, which removes the limited-authentication problem that forced earlier protocols to delete each CRP after use. **The conclusion still says *"A comparatively small database is required to maintain in the verifier's side."***

⚠ **Smaller is not absent, and the architecture is the inverse of ours.** **Every design in this cluster that reaches a working protocol reaches it through an enrolled registrar**, which is the objection [[cmos-image-sensor-puf]] already carries and which [[fisch-freund-naor-physical-zk-2014]] says has no known general conversion, since there is no physical analogue of hashing a message.

⭐ **The secret moves rather than disappears, exactly as in Gao.** Forward secrecy here is real and worth naming:

> *"the proposed protocol does not store any secret keys or PUF responses within the prover's non-volatile memory... An adversary cannot retrieve any long-term secret by capturing the device (since none are stored)."*

**Secret-free prover, secret-bearing verifier.** ⚠ **In an insurance deployment that is a carrier holding enrolled challenge-response pairs for every insured phone.**

### 4. 🚨 The adversary is Dolev-Yao, and the one attacker our vertical actually has is not in the model

**The formal guarantee is network-shaped, stated plainly:**

> *"Scyther considers an adversary based on the Dolev-Yao model."*

**The paper does have a physical-attack section, and its whole answer is unclonability:**

> *"An adversary can corrupt the sensor embedded into the prover or corrupt the prover itself; even she can capture the prover and pretend as the actual prover (impersonation attack). However, the proposed protocol utilizes the PUF response to authenticate the prover and verify the sensed temperature. Ideally, cloning a PUF instance is hard, if not infeasible. Thus, an adversary cannot have the actual response to pretend to be the prover or forge the sensed temperature."*

⚠ **And it rests on a premise stated as a premise rather than demonstrated:**

> *"PUF circuit is the indivisible part of the device. Hence, the device cannot be tampered with without altering the PUF behavior."*

**Side channels are scoped out explicitly** (*"analysis of side-channel analysis on PUF is beyond the scope of the current work"*), and model-building attacks are answered at the protocol level rather than the construction level: *"the proposed protocol does not reveal any PUF CRP explicitly."* ⚠ **The construction is a plain arbiter PUF, the most heavily modeled-attacked family in the literature and the exact target of [[gavra-deep-learning-puf-attacks-2021]].** **The defense is that the attacker never sees the training data.**

### 5. It is not an image sensor, and the line still has not produced a camera

**The demonstration is a 64-bit challenge PCS-based arbiter PUF on a Spartan-3E FPGA**, with a 64-bit challenge seeding an LFSR to produce 128 response bits, helper data by majority voting over 13 repeated measurements, on two boards. **Temperature is the sensed quantity.**

⭐ **The cluster's maturity sentence survives contact with the newest paper in the line and should be updated only in its detail:** light in simulation (Rosenfeld), pressure in simulation (Rajendran), temperature on an FPGA (Rührmair 2015, Gao 2017, and now SensoPUF 2026 at five levels on two boards), distance on ten lab-cast optical blocks, a room by radio wave. **Nobody in this chain has built a camera.**

## Relevance to indelible

### 🚨 The finding that bounds the direction, and it is our analysis rather than the paper's claim

**Their physical-attack answer defeats an attacker who wants to impersonate the device. It says nothing about an attacker who owns the device and controls what it measures.**

**An adversary in possession does not need to clone anything.** They need only put the sensor in a chosen environment. **Heat the board and the protocol will faithfully, correctly and unforgeably attest a true measurement of a staged condition.** Every cryptographic property in the paper holds while the reported fact is worthless.

⚠ **Checked rather than assumed:** the full text contains no treatment of environment manipulation, sensor spoofing or a prover who stages the measured condition. The security section enumerates man-in-the-middle, replay, denial of service, impersonation, model building and side channels, and stops there.

⭐⭐⭐ **This is the analog hole restated at the sensor level, and it is the most useful thing the paper gives us.** The cluster has been asking whether a sensor root can be made unclonable. **SensoPUF is a reminder that unclonability was never the whole question:** a perfect unclonable sensor proves **which sensor measured what**, and never **that the measurement is representative of the world**. **That is exactly the B3 and B6 split `RESEARCH_FRONTIERS.md` RF-4 already draws**, arriving from a new direction and in the newest paper in the line.

⚠ **It also means the covert-adversary constraint tracked as PC-39 is not the only gap in the fit.** **PC-39 asks whether a claimant willing to be caught breaks the threat model. This is narrower and harder: a claimant who stages the physical condition breaks nothing at all, because the protocol was never claiming the condition was unstaged.**

### What may and may not be said about this line

**Permitted, and now quantitative:** the PUF-sensor line has reached five-level sensing of one scalar on an FPGA, and the 2026 state of the art discriminates adjacent levels on about three bits in 128.

⛔ **Not permitted:** any implication that PUF sensing is near imaging, that a sensor root is a shelf technology, or that this literature has produced a design without an enrolled registrar. **All three would be contradicted by the newest paper in the field.**

### The sixth instance of one pattern

**Five independent literatures in this corpus scope out the adversary who physically holds the device:** Vronicle, SynthID, the C2PA Certificate Policy, the quantum-IoT survey, and Cao's CMOS sensor PUF. **SensoPUF is the sixth, and it is the most instructive**, because it does address a captured device and still leaves the possessing adversary's actual move untouched. ⭐ **[[remote-inspection-adversary-controlled-environments-2023]] and [[ruhrmair-virtual-proofs-of-reality]] remain the only two that face this adversary directly**, and neither is about imaging.

## Open questions

1. ⛔ **What do Tables II and III actually show across all five levels?** **Only the (25C, 35C) cell is given in prose.** **The full similarity matrix would say whether the three-bit margin is typical or is the worst case.** **UNBLOCKER: a PDF rasterizer, or a rendered copy of page 3536.** ⭐ **It matters because a three-bit margin against a 0.3 percent floor is close to the noise it is being read out of.**
2. **What error rate does five-level discrimination actually achieve?** **The paper reports Hamming distances and reliability, not a confusion matrix or a misclassification rate.** ⚠ **A resolution claim without an error rate is not yet an engineering result.**
3. ⭐ **Does anything in this line sense a quantity an adversary cannot trivially stage?** **Temperature, light and pressure are all under the control of whoever holds the device.** **That question, rather than resolution, may be the one that decides whether the line can serve our vertical at all.**
4. **What do Chatterjee 2018 and 2020 add?** They are [18] and [19] here, they are the immediate predecessors this protocol improves on, and **the corpus holds neither.**

## Child links to follow

- **chatterjee-trustworthy-proofs-sensor-data-2018.** Chatterjee, Sahoo, Mukhopadhyay and Chakraborty, *Trustworthy proofs for sensor data using FPGA based physically unclonable functions*, DATE 2018. **Forward reference: spawned but unwritten.** Parked as a Post Threat Model Mapping Queue item.
- **chatterjee-ml-puf-calibration-2020.** Chatterjee, Chatterjee, Mukhopadhyay and Chakraborty, *Machine learning assisted PUF calibration for trustworthy proof of sensor data in IoT*, ACM TODAES 25(4), 2020. **Forward reference: spawned but unwritten.** Parked likewise.
- **puf-sensor-malicious-attacks-natw-2019.** Still the cluster's missing attack paper, still blocked, named here for the second time.

```refs
- key: ruhrmair-vp-physical-implementation-2015
  authors: Rührmair, U., et al.
  year: 2015
  title: "Virtual proofs of reality and their physical implementation"
  container: "Proceedings of the IEEE Symposium on Security and Privacy"
  pages: 70-85
  type: conference
  note: "Reference [14] in SensoPUF. Already a node in this cluster."
- key: rosenfeld-sensor-pufs-2010
  authors: Rosenfeld, K., Gavas, E., & Karri, R.
  year: 2010
  title: "Sensor physical unclonable functions"
  container: "Proceedings of the IEEE International Symposium on Hardware-Oriented Security and Trust (HOST)"
  pages: 112-117
  type: conference
  note: "Reference [16]. The origin of the PUF-as-sensor idea."
- key: chatterjee-trustworthy-proofs-sensor-data-2018
  authors: Chatterjee, U., Sahoo, D. P., Mukhopadhyay, D., & Chakraborty, R. S.
  year: 2018
  title: "Trustworthy proofs for sensor data using FPGA based physically unclonable functions"
  container: "Design, Automation and Test in Europe Conference (DATE)"
  pages: 1504-1507
  type: conference
  note: "Reference [18]. Not in the corpus."
- key: chatterjee-ml-puf-calibration-2020
  authors: Chatterjee, U., Chatterjee, S., Mukhopadhyay, D., & Chakraborty, R. S.
  year: 2020
  title: "Machine learning assisted PUF calibration for trustworthy proof of sensor data in IoT"
  container: "ACM Transactions on Design Automation of Electronic Systems"
  volume: 25
  pages: 1-21
  type: journal
  note: "Reference [19]. Not in the corpus."
- key: mahalat-pcs-arbiter-puf-2022
  authors: Mahalat, M. H., Mandal, S., Mondal, A., Sen, B., & Chakraborty, R. S.
  year: 2022
  title: "Implementation, characterization and application of path changing switch based arbiter PUF on FPGA as a lightweight security primitive for IoT"
  container: "ACM Transactions on Design Automation of Electronic Systems"
  volume: 27
  pages: 1-26
  type: journal
  note: "Reference [15]. The PUF construction SensoPUF is demonstrated on."
- key: cremers-scyther-tool
  authors: Cremers, C. J.
  year: 2008
  title: "The Scyther tool: Verification, falsification, and analysis of security protocols"
  container: "Computer Aided Verification"
  type: conference
  note: "Reference [32]. The Dolev-Yao protocol analyzer used for the formal claim."
```
