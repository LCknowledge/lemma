---
node: srivastava-optimistic-verifiable-training-2024
cluster: reconstruction-provenance
themes: [verifiable-computation, reconstruction-provenance, model-supply-chain]
status: analyzed
title: "Srivastava, Arora and Boneh, Optimistic Verifiable Training by Controlling Hardware Nondeterminism (NeurIPS 2024): exact replication of training across GPU types, so an auditor can re-run a training job and show where it diverged"
author: "Srivastava, M., Arora, S., & Boneh, D. (Stanford University)"
url: https://arxiv.org/abs/2403.09603
source_type: paper
date_published: 2024
date_captured: 2026-11-23
epistemic_status: "**Primary, the authors' arXiv version 3 (25 November 2024), which carries the NeurIPS 2024 conference line, fetched 23 November 2026 (sha256 prefix ed8a0afa6241f24b), 23 pages.** **Read in full: the abstract and sections 1 to 8** (introduction, related work, the verification game, the nondeterminism challenge, the method, results, comparison with proof-based systems, security analysis, limitations). The appendices and the NeurIPS checklist were not read; the code at github.com/meghabyte/verifiable-training was not run or read. Text extracted with pypdf; quotations machine-checked against the extracted text. **Proceedings pages not checked**; cited here as the arXiv version. **The paper concerns neural-network training (ResNet-50, GPT-2), not 3D reconstruction**; its bearing on reconstruction is R1's reading."
relevance: "Strand (e), thread 2 of Proposal I (was this model built from these captures?): the 'recomputation on independent compute and comparison' direction, tested by a primary. It shows when re-running a training job can give bit-identical weights across different hardware, which bears on the corpus's held view that a reconstruction is not a checkable function of its input bytes."
parents: [proof-of-learning]
children: []
cite_authors: "Srivastava, M., Arora, S., & Boneh, D."
cite_year: 2024
cite_title: "Optimistic verifiable training by controlling hardware nondeterminism"
cite_container: "Advances in Neural Information Processing Systems 37 (NeurIPS 2024)"
cite_identifier: "arXiv:2403.09603"
cite_url: "https://arxiv.org/abs/2403.09603"
cite_type: conference
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Optimistic verifiable training under hardware nondeterminism

## Summary

**A client who pays someone else to train a model cannot easily tell whether it was trained as agreed.** There are two kinds of answer:
- **proofs**, which are cryptographically strong but too slow for real models;
- **optimistic audits**, in which a third party re-runs the training and challenges the trainer if the results differ.

**Audits failed in practice because two GPUs of different types, given the same data, seed and settings, produce different weights.** Floating-point sums depend on the order of operations, and each GPU orders them differently.

**Srivastava, Arora and Boneh make the re-run exact.**
- The trainer computes at a higher precision and rounds after each layer.
- Where a value lands near a rounding boundary, the trainer logs which way it rounded, and the auditor copies that choice.
- Checkpoint hashes go into a Merkle tree. If the roots differ, a binary search over the tree finds the exact step where training diverged, which is evidence a judge can check by recomputing one step.

**Across three NVIDIA GPU types, ResNet-50 and GPT-2 training replicated exactly.** The costs are storage for the rounding logs, a 1.2 to 1.7 times slowdown, and trust in at least one honest auditor.

## Key claims (with quotes)

**1. The problem.** *"A key challenge with the latter is that nondeterminism between GPU types during training prevents exact replication of the training process, resulting in schemes that are non-robust."* And: *"two models trained on different GPU types, even with same data order and random seed, can learn different weights"*.

**2. Deterministic flags are not enough across hardware.** *"Even after ensuring the same software version, random seed, and use of deterministic algorithms via library flags, training nondeterminism persists between three GPU types."* (Figure 2.) *"While we can repeatedly obtain identical results across training runs on the same GPU architecture, training on different GPU architectures results in fundamentally different models."*

**3. Why weight comparison was forgeable.** Protocols comparing model weights, such as proof of learning, *"are not robust and can be forged due to errors from nondeterminism"*.

**4. The method.** *"we propose a solution where the trainer records the rounding direction for certain intermediate computation so that auditor can stay in sync with the trainer."*

**5. The result.** *"Our method completely eliminates non-determinism between full training runs of both for both the ResNet-50 training and GPT-2 fine-tuning tasks across all possible trainer and auditor pairs between the A40, Titan XP, and RTX 2080 Ti GPUs."* (Quoted as written, including the doubled *both*.)

**6. Disputes are located, not just detected.** The auditor descends the Merkle tree *"until it identifies two consecutive leaf nodes,i andi + 1, where the hash ati matches that of the trainer, but the hash at leafi + 1 does not. This identifies the point in the computation of the dispute."* (Quoted with the extraction's spacing.) A judge *"can only perform minimal computations (e.g., one training epoch), but can examine the auditor's claims"*.

**7. Cost.** The prototype adds *"a small increase in training time for the trainer (1.2-1.4x) and auditor (1.3-1.7x)"*. Storing rounding decisions *"incurs a large baseline storage cost, and is our main limitation"*. For GPT-2 the logs were 18 to 22 MB per training step against 2.78 GB of weights for proof of learning (Table 2).

**8. The trust it needs.** *"Our work makes a 1-of-n honesty assumption, i.e., as long as one ofn auditors is honest, any attack from a malicious trainer that results in diverging model weights will be detected."* And: *"Relative to proof-based systems, a limitation is the need for all parties to trust the third-party auditor."*

**9. What a dishonest trainer can still do.** A trainer who knows the auditor's GPU can choose among the rounding decisions an auditor would copy, and so pick among a small set of models. It *"cannot use this strategy to embed an arbitrary property (e.g., a specific backdoor)"*. The authors leave open *"fully understanding the model properties obtained by manipulating rounding logs adversarially"*.

**10. Randomness must be shared too.** They found *"the torch.randn operation used for dropout in GPT-2 is non-deterministic for long inputs (even for the same seed"*, and wrote their own dropout.

## Relevance to indelible

- ⭐ **This bounds a view the corpus holds.** [[simon-verifiable-reality-nerf-3dgs-2026]]'s node reads that *"A byte-exact anchor cannot survive NeRF or Gaussian Splatting training, because the model is not a function of the bytes in any checkable way."* **This paper shows that GPU-trained models can be made an exact, checkable function of their inputs, training settings, randomness and a rounding log, even across different GPU types.** Whether that holds for a reconstruction pipeline is untested here: the paper trains classifiers and language models, not Gaussian splats or photogrammetry. R1's reading: **"not a checkable function" is a property of how the pipeline is usually run, not of the transform.** The next nodes in this batch test the reconstruction code itself.
- **It is the thread 2 direction "re-computation on independent compute and comparison", made exact rather than "within a tolerance".** A re-run that matches bit for bit lets the comparison be a hash equality, which is an anchor in the corpus's sense, not a judgment of closeness. **Where replication is only approximate, someone has to choose the tolerance**, and that choice is the forgery surface claim 3 describes.
- **The audit answers "trained as specified", not "trained only on these captures".** If the trainer must disclose the data, settings and randomness and the auditor re-runs them, a match shows the model came from exactly those inputs. **It says nothing about whether the inputs were true captures.** Duranti's line holds: transmission and recomputation prove conformity, not genuineness ([[duranti-diplomatics-part-6-1991]]; `corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`, section 2). Sealed captures and an exact re-run would be two halves, as verified inference and anchored inputs were in the Bittensor trust test (`corpus/syntheses/PC62_BITTENSOR_TRUST_TEST.md`).
- **The binary search gives a record that locates a fault**, checkable by a judge who recomputes one step. That matches the foundations' finding that a machine record is judged by whether the machine worked properly ([[duranti-digital-diplomatics-records-forensics-2009]]), and it turns a dispute into evidence of a specific step.
- **The rounding log is a new record that must be kept and sealed.** Without it the re-run diverges. **For any reconstruction audit built this way, the log is part of the record of the procedure**, in Duranti's terms part of what makes the result reliable ([[duranti-diplomatics-part-4-1990]]).
- **The trust model is one honest auditor out of n.** That is Hadfield and Clark's question of who checks the checkers in a technical form ([[hadfield-clark-regulatory-markets-2026]]).

## Open questions

- Whether 3D Gaussian Splatting training (with its custom CUDA rasterizer, which accumulates gradients with atomic operations) and photogrammetry (COLMAP's bundle adjustment and multi-threaded matching) can be made deterministic on one GPU type, and across types; the next nodes in this batch.
- The appendices (Algorithm 3 for adaptive thresholds; Table 6 comparing GPU divergence with data-order divergence); not read.
- Later work citing this paper, on verifiable training at larger scale or for distributed training; not searched.
- Abbaszadeh et al. (2024), the zero-knowledge proof-of-training protocol it compares against (22 minutes per VGG-11 step); not read.
