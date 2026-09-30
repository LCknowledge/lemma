---
node: remote-inspection-adversary-controlled-environments-2023
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, capture-provenance, anchor-vs-reach, verification-rnd, unforgeability-vs-surveillance]
status: analyzed
title: "Remote inspection of adversary-controlled environments (Nature Communications, 2023): a virtual proof built at room scale, against a prover who owns the room"
author: "Johannes Tobisch, Sebastien Philippe, Boaz Barak, Gal Kaplun, Christian T. Zenger, Alexander Glaser, Christof Paar, Ulrich Ruhrmair"
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10582185/
source_type: paper
date_published: 2023-10-17
date_captured: 2026-09-11
epistemic_status: "**primary, peer-reviewed in Nature Communications, open access, read from the PubMed Central full text.** **Read directly: abstract, the protocol and its security requirements, the physical-change sensitivity results, both cloning-attack analyses (electromagnetic simulation and machine learning), the learning-curve extrapolation, the concluding paragraph and the experimental-setup methods.** **Not read: the supplementary figures**, which carry the coherence-bandwidth determination and the per-model attack comparison, and which are cited below only as the paper describes them. **This is an experimental paper with a built prototype, not a proposal.**"
relevance: "the single most relevant paper found in the sensor-roots walk. It is a virtual proof of a physical statement, built and measured, in an environment the adversary controls, with the machine-learning attack analysis run against itself. It also shows what a witness object can be, which reframes the problem for us."
parents: [ruhrmair-vp-physical-implementation-2015, ruhrmair-virtual-proofs-of-reality]
children: [philippe-neutron-sensor-2020, ruhrmair-secret-free-security, valente-cardenas-visual-challenges-cameras]
cite_authors: Tobisch, J., Philippe, S., Barak, B., Kaplun, G., Zenger, C. T., Glaser, A., Paar, C., & Rührmair, U.
cite_year: 2023
cite_date: 2023, October 17
cite_title: Remote inspection of adversary-controlled environments
cite_container: Nature Communications
cite_publisher: Nature Portfolio
cite_doi: 10.1038/s41467-023-42314-2
cite_identifier: PMID 37848432
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Remote inspection of adversary-controlled environments

## Summary

**A virtual proof, built, at room scale, where the prover is the adversary and owns the room being inspected.**

The insight is a change of scale. Physical unclonable functions normally authenticate small objects. **Here the room and its contents are the unclonable object.** An array of movable mirrors and two antennas fingerprint the space with radio waves; a remote verifier sends challenges and checks responses to confirm that valuable items are still present and undisturbed.

The motivating application is **arms control: monitoring non-deployed nuclear warheads** under a treaty, where the party being inspected cannot be trusted and the inspector cannot be resident.

## Key claims (with quotes)

### The threat model is ours, at national scale

> "Our proof of principle **does neither require secure communication channels nor tamper-resistant sensor hardware at the inspected site.**"

The three security requirements are stated explicitly: the prover should **(1)** not be able to alter the room undetectably, **(2)** not be able to collect all challenge-response pairs, **(3)** not be able to clone the room.

### What was actually built

A **flat-pack steel container, 6m by 2.2m by 2.1m**, at the Max Planck Institute in Bochum, holding drums. An aluminium strut frame with an octagonal base carries an array of mirrors and two antennas connected to a **Keysight P9372B vector network analyzer**.

A response is the magnitude of the **forward transmission coefficient S21 at 100 points evenly spaced from 3 to 9 GHz**. **Setting a challenge and collecting its response takes about 0.4 seconds.** A challenge is a configuration of mirror rotations.

### Sensitivity, measured in millimetres

Drum displacement was tested in **0.25 mm increments** using a linear translation table, against a set of 100 challenges, and the mean effect of displacement and of removing a drum entirely were both resolved. **The protocol works because the response difference caused by a physical change exceeds the response difference caused by noise, temperature and humidity drift.** That is the same criterion the 2015 temperature proof used, at a different scale.

### ⭐⭐ They attacked their own system with machine learning, and quantified the security scaling

**This is the part that distinguishes it from a demonstration.** Two cloning attacks are analyzed.

**Electromagnetic simulation:** a digital clone would need a 3D model with material properties, and meshes of roughly **wavelength over 100**, which they argue is infeasible even for a small room. Ray tracing is considered and rejected on the basis of a measured **coherence bandwidth of about 1 MHz**, indicating dominance of small-scale fading that ray tracing does not capture.

**Machine learning:** *"The attacker model is the same as in the case of Strong PUFs."* They trained linear regression, k-nearest neighbours, gradient-boosted trees and neural networks, on training sets up to **1,280,000 challenge-response pairs**, for mirror counts from 4 to 20, **collecting more than 5,000,000 pairs in total.**

> "we find that the learning error follows a **power-law type dependency**. Using this scaling law, we find that **breaking systems of 16 and 20 active mirrors would require training set sizes of ~3,000,000 and ~11,000,000**."

**At roughly 0.4 seconds per pair, 11,000,000 pairs is on the order of 50 days of continuous measurement**, which is the security argument stated as an attacker cost rather than as an impossibility.

## Relevance to indelible

**1. ⭐⭐⭐ It is an existence proof for the thing this cluster is trying to establish.** Every other design in the corpus assumes the adversary is not holding the device. **This one hands the adversary the entire building and still gets a checkable proof that physical items are present and undisturbed, without tamper-resistant hardware on site.** Published in Nature Communications with a co-author list spanning hardware security, arms control and theoretical cryptography. **The concept is not speculative and we should stop treating it as though it were.**

**2. It reframes what a witness object can be, and that may matter more than the technique.** The 2015 implementation used **fabricated blocks of glass beads in silicone, handed over by the verifier.** [[ruhrmair-vp-physical-implementation-2015]] records that as the cluster's sharpest open problem for us, because the carrier hands a claimant nothing. **Here the witness object is a room that already existed.** The verifier did not fabricate it; they instrumented it and enrolled it. **That is a materially different posture and it is closer to ours: a phone that already exists, in a claimant's hand.**

**3. ⚠ And the enrolment problem survives the reframing, so this does not solve it.** The protocol has an **on-site setup phase** in which the verifier installs the apparatus and collects challenge-response pairs, then a long-term remote proof phase. **A registrar is still present, and the verifier still had physical access once.** Every node in this cluster now hits the same wall. **The public-setup variant remains the only candidate answer in the literature and nothing here implements it.**

**4. The security argument is a cost argument, and that is the honest form.** Breaking a 20-mirror system needs an extrapolated 11,000,000 challenge-response pairs. **That is not impossibility, it is a power law extrapolated past the measured range, and the authors present it as such.** **Any sensor-root claim we make will have this shape too**, and the discipline this paper models is worth copying: state the scaling law, state the extrapolation, do not call it proof.

**5. It is the counterweight to [[gavra-deep-learning-puf-attacks-2021]] and should be read beside it.** The thesis shows modelling attacks on strong PUFs getting cheaper every year. **This paper accepts that adversary, measures its own learning curve, and designs the parameter (mirror count) that buys margin against it.** **The responsible pattern is not to claim unmodellability but to measure it and then choose parameters.**

**6. ⚠ What it does not do, stated so nobody stretches it.** It is **radio-wave, not optical**. It proves that **a space is unchanged**, not that an image corresponds to a scene. **There is no camera in it and it says nothing about image authenticity.** **No artifact may cite this as evidence for capture provenance.** Its value to us is the threat model, the scaling discipline and the existence proof.

## Open questions

1. **Could an equivalent be built where the sensed environment is the scene in front of a lens rather than a sealed room?** **The obvious objection is that our scene is uncontrolled and changes constantly, which is the opposite of the stability this protocol depends on.** That objection may be fatal, and it is worth stating precisely rather than avoiding.
2. **What replaces the on-site setup phase?** Asked at every node in this cluster, answered at none.
3. **Does the power-law scaling hold beyond the measured range?** The 16 and 20-mirror figures are extrapolations, which the paper says. **Five years of better models have passed since.**
4. **Is there a published attack on this system?** It is a high-profile target in Nature Communications. **Cheap to check and it would say a great deal about how durable this class of argument is.**
5. **What does the arms-control literature know about adversarial physical verification that security research does not?** Philippe and Glaser come from that field, and [[philippe-neutron-sensor-2020]] is queued. **It is a discipline that has thought about untrusted provers for decades.**

## Child links to follow

- ⭐ **Philippe and d'Errico, *A physical unclonable neutron sensor for nuclear arms control inspections*, Scientific Reports 2020.** An unclonable **sensor**, in a real verification regime.
- ⭐⭐ **Rührmair, *Secret-free security: a survey and tutorial*, Journal of Cryptographic Engineering 2022**, and the earlier **SoK at ASHES 2020.** A named programme for security without stored secrets, which is the frame this whole line sits in.
- **Valente and Cárdenas**, on visual challenges to cameras and remote proofs of video freshness. **The closest existing work to our question.**
