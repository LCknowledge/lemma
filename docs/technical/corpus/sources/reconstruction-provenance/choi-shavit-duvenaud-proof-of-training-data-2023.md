---
node: choi-shavit-duvenaud-proof-of-training-data-2023
cluster: reconstruction-provenance
themes: [verifiable-computation, reconstruction-provenance, model-supply-chain]
status: analyzed
title: "Choi, Shavit and Duvenaud, Tools for Verifying Neural Models' Training Data (arXiv 2307.00682, 2023): Proof-of-Training-Data, a seed derived from the hashed dataset, and memorization tests that show a checkpoint was trained on the data it claims"
author: "Choi, D. (University of Toronto and Vector Institute), Shavit, Y. (Harvard University), & Duvenaud, D. (University of Toronto and Vector Institute)"
url: https://arxiv.org/abs/2307.00682
source_type: paper
date_published: 2023-07-02
date_captured: 2026-11-23
epistemic_status: "**Primary, the arXiv preprint, version 1 (2 July 2023, marked 'Preprint. Under review.'), fetched 23 November 2026 (sha256 prefix b96fc48a6232465a), 36 pages.** **Read: the abstract, sections 1 to 7 in full** (introduction, related work, formal definition, verification strategies, experimental setup, attacks and defenses, discussion and limitations), figures' captions included. **The appendices (the full protocol, the statistical test, the hardness argument, further experiments) were not read.** Whether a peer-reviewed version exists was not checked; it is cited as the preprint. Text extracted with pypdf; quotations machine-checked against the extracted text. **The paper's experiments are on language models (GPT-2, Pythia), not 3D reconstruction**; its bearing on reconstruction is R1's reading."
relevance: "Strand (e), thread 2 of Proposal I (was this model built from these captures?): the nearest primary to the thread's own question, asked of neural networks. It defines what a verifier must be able to check, binds the training run's randomness to the dataset by hash, and states what its tests cannot catch."
parents: [proof-of-learning, aumann-lindell-covert-adversaries-2007]
children: []
cite_authors: "Choi, D., Shavit, Y., & Duvenaud, D."
cite_year: 2023
cite_title: "Tools for verifying neural models' training data"
cite_container: "arXiv"
cite_identifier: "arXiv:2307.00682"
cite_url: "https://arxiv.org/abs/2307.00682"
cite_type: preprint
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Proof-of-Training-Data

## Summary

**Choi, Shavit and Duvenaud ask thread 2's question of neural networks: how can a verifier confirm which data produced a set of model weights?** They call the problem Proof-of-Training-Data. The trainer discloses a training transcript (data, code, hyperparameters and checkpoints), and the verifier runs tests that an honest trainer passes and a liar fails.

**Two conditions have to hold:**
- **uniqueness**: no other dataset could honestly have produced the same weights;
- **faithfulness**: invented checkpoints are detected.

**Their tools:**
- **A seed derived from the dataset's hashes** fixes the initialization and data order. Changing one bit of one data point changes the whole order, so the trainer cannot quietly substitute a dataset or engineer the order to steer the weights.
- **Memorization tests:** a model briefly overfits to the data it has just seen. That lets a verifier check, with inference only, that each checkpoint followed training on its claimed segment.
- **Retraining a few segments** as ground truth, within a tolerance.

The cost is about 1.3% of the original training. **The authors call it an opening proposal, not a proven protocol**, and name what it cannot catch: small additions of data, and so backdoors and copyright violations.

## Key claims (with quotes)

**1. The problem.** *"We introduce the concept of a “Proof-of-Training-Data”: any protocol that allows a model trainer to convince a Verifier of the training data that produced a set of model weights."* Self-reporting is not enough: *"if such data is self-reported by the AI developer, it could be falsified. This uncertainty limits the trust such audits can create."*

**2. Why not prove it cryptographically.** *"In principle, one could solve PoTD by cryptographically attesting to the results of training on a dataset using delegated computation [CKV10]. However, in practice such delegation methods are impractically slow, forcing us to turn to heuristic verification approaches."*

**3. Why not simply re-run everything.** A full re-run is too expensive: *"a government Verifier would need to be spending as much on compute for audits as every AI developer combined."* And, in a footnote: it *"would also fail in practice because of irreducible hardware-level noise which means that no two training runs return exactly the same final weight vector"*.

**4. Two conditions.** Uniqueness: *"the Prover must not be able to find a second D̸=D∗ andM that would honestly yieldW∗ via a valid sequence of checkpointsW, even given a large amount of time."* Faithfulness: *"If the Prover provides a fake sequence of checkpointsW that could not result from actually training onD∗ via a validP andM, the Verifier should be able to detect such spoofing."* (Both quoted with the extraction's spacing.)

**5. The adversary is a covert one.** The lying trainer *"will only risk this lie if they believe that with high probability they will not get caught (making them a “covert adversary” [AL07])."*

**6. The seed is bound to the data.** The verifier requires *"a particular random seeds, constructed as a function of the datasetD itself."* *"A Verifier given access toD (or only even just the hashes ofD) can later rederive the above seed and, using the pseudorandom generators, check that it produces the reportedW0 andS."* And: *"modifying even a single bit of a single data point inD∗ to yield a secondD will result in a completely different data orderS′ that appears random relative toS."* (Quoted with the extraction's spacing.)

**7. Memorization as a witness.** *"when a Prover reports the true training data, on average the greatest memorization occurs where Πi andWj=i match."* Interpolated checkpoints *"fail our memorization tests, as they are artificial and not the result of actual"* training.

**8. Cost.** *"the verification cost of computing our new tests in Sections 4.2 and 4.3 totals just 1.3% of the original cost of training, assuming inference is 3× cheaper than training."*

**9. Its limits, stated by the authors.** *"The verification strategies we describe are not provably robust, but are intended as an opening proposal"*. *"The method also does not address small-scale data additions, and thus cannot yet detect copyright violations or spot inserted backdoors"*. And: *"these defenses would not detect an attacker that adds a modest amount of data within a small number of segments."*

**10. Where it does not apply.** *"our protocol does not apply to online or reinforcement learning, or to schemes that require multiple models to be co-trained [GPAM+20], as the data is unknown in advance."* The experiments *"only include language models"*, and the memorization tests *"may need to be adjusted models trained with less data on many epochs, such as image models"*. (Quoted as written.)

**11. Confidentiality.** *"One significant challenge to using this protocol in practice is that it requires that the Prover disclose confidential information to the Verifier, including training data, model weights, and code."* They suggest *"the Prover may only need to disclose hashes of the data and weights to the Verifier, with the matching full data and weights"* *"only ever supplied on the secure cluster during verification."* (Split at a page break.)

## Relevance to indelible

- ⭐ **The dataset-derived seed is thread 2's binding, already published for neural networks.** Its seed is a hash of the hashes of every data point. **For a reconstruction, the data points would be the sealed captures**, so their hashes could fix the run's randomness and order. A model whose run did not follow from those captures would then fail the check. R1's reading of how the published idea maps; whether it carries to reconstruction is untested, and it is a finding about the literature, not a candidate mechanism.
- **Its threat model is Lemma's already.** The trainer is a covert adversary, who lies only when unlikely to be caught ([[aumann-lindell-covert-adversaries-2007]], already in the corpus). **The goal is to make lying likely to be caught, not impossible**: Casey's raised certainty, not C6 (`corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`, section 5).
- **It disagrees with [[srivastava-optimistic-verifiable-training-2024]] on one point, a year apart.** Choi et al. (2023) state that *"no two training runs return exactly the same final weight vector"*, so they compare within a tolerance. Srivastava et al. (2024) achieved exact replication across GPU types by logging rounding decisions. **The later paper bounds the earlier footnote**; they are reconciled by method, not by contradiction. R1 records both.
- **Memorization tests suit few-epoch training on large data and may not suit reconstruction.** A 3D Gaussian Splatting model is fitted to a few hundred images over thousands of iterations, the many-epoch regime the authors say *"may need to be adjusted"*. **Whether a splat "remembers" the views it was fitted on in a checkable way is an open question this paper raises and does not answer.** View coverage is thread 3's subject too.
- **Small additions defeat it.** A few inserted or substituted captures in a reconstruction are exactly the attack these tools cannot see (claim 9). **That is the case where per-capture sealing and an exact re-run matter most**, and where a statistical test is weakest. R1's reading.
- **Proof-of-Learning's spoofing attacks are answered here** (glue-ing, interpolation, synthetic data, reordering), which updates the corpus's [[proof-of-learning]] node: those attacks are addressed by data-bound seeds and memorization checks, on language models, at the depth this paper tested.

## Open questions

- The appendices: the full protocol, the statistical test for the certified order, the hardness argument for initialization, results on larger models.
- Whether the paper was later published in peer-reviewed form, and whether later work breaks or extends it; not searched.
- Shavit (2023), the framework it builds on (*What does it take to catch a Chinchilla?*), held or not; not checked.
- Whether a memorization-style signal exists for scene reconstruction (per-view loss before and after a view enters optimization).
