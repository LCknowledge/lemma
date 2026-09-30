# Synthesis 03 — Determinism as a Verification Substrate

> **Thematic rollup across `verification-stack` and `ai-futures`.** The argument: batch-invariant inference is not merely a reproducibility convenience for research. It is the precondition that converts the cheapest tier of computational verification from a heuristic into a proof. Without it, most of what the field currently calls "verifiable inference" is a similarity judgment wearing the language of a guarantee.

**Status:** ★ synthesis. Drafted July 23, 2026 from captured nodes. Written to be excerptable for external publication.
**Maintained by:** 1D Security/Quality (research advisory), under C.I.C. direction.
**Member nodes:** [[thinking-machines-determinism]] · [[zkml-ezkl-risczero]] · [[verillm]] · [[atoma-deterministic]] · [[nvidia-confidential-computing]] · [[ml-model-substitution-audit]] · [[ai-2040-verification-plan]] · [[zkllm-zkopml]] · [[proof-of-learning]]

---

## 1. The principle we start from

indelible was built around a single discipline, learned in media provenance, where the cost of being wrong is unusually legible: **a trust-bearing verdict may issue only from an anchor.**

An **anchor** is a verdict established by something unforgeable — a cryptographic hash over exact bytes, a hardware attestation rooted in a fused key. A **reach** is a probabilistic, correlational signal — a statistical watermark, a behavioral test, a plausible story. The discipline follows from a asymmetry: a false *"unverified"* is an inconvenience, while a false *"verified"* is a catastrophe, because it launders a fabrication into the record with institutional confidence behind it. So the trust-bearing verdict issues only from the anchor tier, the reach tier is capped and never promoted, and the system fails closed.

The load-bearing axiom underneath: **trust must be built into the function of the tool, not borrowed from the reputation of the organization providing it.**

## 2. The progression: the same primitive climbs the stack

That discipline was developed for records — proving a photograph came from a real device at a real place and time, unaltered. But the primitive is indifferent to its object. Applied layer by layer it produces a stack:

**capture → hardware → substrate → compute → supply chain → cognition**

indelible occupies the low layers natively: capture provenance at Layer 0, and a Layer 2 substrate built on decentralized storage, policy-governed access control, and TEE attestation. Walking upward through the deployed landscape, the question at each layer is the same one in different clothing: *what is the unforgeable thing that a verdict can rest on here, and what is merely correlated with it?*

At **Layer 3 — compute** — the question becomes: how do you know that this output is what this model actually produced from this input?

## 3. Three families of answer, and their true trust grades

**Zero-knowledge proofs of inference.** A cryptographic proof, checkable in milliseconds, that a specific computation ran correctly — requiring trust in neither the operator nor the hardware. This is an anchor in the strongest available sense, and it is the reference standard. It is also, at frontier scale, unaffordable: proving time scales super-linearly with circuit expansion factors commonly cited at 10³–10⁴, and LLM-scale approaches remain thousands of times slower than plain inference. Real, and out of reach for live workloads.

**Hardware attestation.** A TEE produces a signed report that an unmodified environment ran, rooted in a manufacturing-fused key. At *under 8% overhead* on modern accelerators, this is deployable today — the practical objection has collapsed. But note precisely what it attests: that a genuine, unmodified enclave executed *something*. It binds the environment, not the specific input-output pair, and its root of trust is a vendor's attestation service.

**Recomputation and consensus.** Re-run the computation, compare the results, and let agreement carry the verdict — optionally distributed across sampled nodes and settled on-chain. This is the cheap tier: one protocol validates at roughly 1% of the underlying inference cost by exploiting the prefill/decode split. It is also, in practice, what most systems marketed as "verifiable inference" actually do.

## 4. The dependency almost nobody states

Recomputation yields an anchor **only if re-running produces the same bytes.**

The standard assumption was that inference nondeterminism is an unavoidable consequence of GPU concurrency and floating-point non-associativity — an ambient fact to be tolerated. He et al. showed this is wrong, and the correction is the load-bearing insight: the dominant cause is the **lack of batch invariance in core kernels**. Matmul, RMSNorm, and attention change their numerics depending on the batch size they are executed within. Batch size, in a production server, varies with traffic. So two identical requests, submitted moments apart under different load, traverse different numerical paths and can diverge under greedy decoding.

The consequence for verification is direct and, as far as we can find, largely unstated in the verification literature:

> **If a system is not batch-invariant, "re-run and compare" cannot compare exactly. It must fall back to a similarity threshold. A similarity threshold is a reach signal. Therefore the entire recomputation family of verifiable inference is, today, reach dressed as anchor.**

This is not a marginal correction. It applies to sampling-consensus networks, to rerun-based verification protocols, and to the partial-recomputation schemes proposed for treaty-scale AI verification — all of which inherit a dependency on a property their designs do not establish and their marketing does not disclose.

## 5. Independent corroboration from the opposite direction

The dependency shows up again in a setting with commercial teeth. Auditing whether an API provider is serving the model it advertises, rather than a quantized or smaller substitute, is a "stated-versus-enacted" verification problem. The Berkeley study of model substitution found that software-only detection fails: statistical output tests are query-intensive and miss subtle swaps, and **log-probability methods are "defeated by inherent inference nondeterminism in production environments."** Its conclusion was to drop to a hardware anchor.

Two independent research programs — one in kernel numerics, one in API auditing — arrive at the same structural fact from opposite ends. **Nondeterminism is what forces verification off the cheap tier.** That convergence is the strongest evidence that this is a property of the problem rather than an artifact of either method.

## 6. What determinism actually buys

This reframes what batch-invariant kernels are *for*. Presented as a fix for reproducibility and RL correctness, their more consequential effect lies outside the domain they were published in:

**Batch invariance is what makes the cheapest verification tier sound.** It converts recomputation from a similarity heuristic into a bitwise anchor, without cryptographic overhead and without requiring trust in a hardware vendor's attestation service. It is the difference between "these outputs look close enough" and "these outputs are identical, and any divergence is evidence."

In the vocabulary of the discipline we started from: **determinism is what allows a recomputation verdict to be promoted from the reach tier to the anchor tier.** It is a trust primitive that arrived disguised as a performance-engineering result.

That has a further implication for the field's economics. If determinism is shipped and cheap, a large class of verification problems is solvable without zero-knowledge proofs *and* without inheriting a vendor root of trust — which is precisely the gap between what is affordable today and what is trustworthy today.

## 7. Open questions (where this argument is incomplete)

We hold these honestly; each is answerable, and none is answered here.

1. **Has batch invariance shipped in any production inference server, or does it remain a demonstration?** This is the decisive empirical question. If it has not shipped, then every current claim of recomputation-based "verifiable inference" rests on a property that is not in production.
2. **What is the throughput cost of batch-invariant kernels at scale, and does that cost change the verification economics** relative to TEE attestation (<8%) or zk proving (orders of magnitude)? A verification tier is only useful if its total cost is known.
3. **Does determinism compose across heterogeneous hardware?** Re-running on a different accelerator generation may reintroduce divergence, which would bound recomputation verification to homogeneous fleets.
4. **Does the same discipline extend to capture and transform pipelines** — the media path indelible itself operates — where a bounded, reproducible transform may be a more tractable target than LLM inference?

## 8. Scope and standing

This is an argument about what determinism *enables*, offered by people who build the verification layer rather than the kernels beneath it. We do not claim authorship of batch-invariant kernel implementations, nor frontier-scale training experience. The contribution we are making is the connection: taking a systems result and showing that it is load-bearing for a domain — provenance, attestation, trust-minimized verification — that it was not written to address, and that has not, to our knowledge, named the dependency out loud.

The claim we will defend: **you cannot cheaply prove what you cannot exactly reproduce.** Determinism is therefore not downstream of verification. It is underneath it.

---

## 9. Addendum, 18 September 2026: determinism is a LIABILITY property, not only an epistemic one

> **Added by 1G at the synthesis review, discharging the amendment recorded in the 16 September corpus review as connection 4.** **Nothing above is edited. This document was written as an epistemic argument and it has since acquired a legal and commercial dimension it does not mention.**

**The argument above establishes that a similarity threshold is a reach signal and an exact match is an anchor. That was offered as a matter of epistemic hygiene.** [[claims-handling-liability-and-deterministic-evidence]] shows it is also a matter of exposure.

**The 2026 AI-denial litigation against UnitedHealth's nH Predict and Cigna's PxDx attacks two properties by name**, and the reported theory reaches **the vendors** explicitly, not only the insurers:

*   *"a generic statistical prediction that didn't account for the specific patient's condition"*
*   *"a tool with a known high error rate, without meaningful individualized review"*

| | A similarity threshold | An exact match |
|---|---|---|
| Generic statistical prediction | **Yes.** A score against a cutoff somebody chose | ⭐ **No.** Identical or not |
| Known error rate | **Yes, and the rate is the product** | ⭐ **No error rate exists to have** |

⭐⭐⭐ **So the recomputation-family critique in section 4 is not only that these systems are reach dressed as anchor. It is that a verdict carrying a chosen threshold and a measurable error rate sits in the risk class now being litigated, and a bitwise comparison does not.** **Determinism is what moves a recomputation verdict out of that class.**

⛔ **And the limit, which is sharper than the finding and must travel with it.** **The PRESENCE of an exact match is a fact. The ABSENCE of one is an inference about why**, and inference is exactly where the liability lives. **This cuts the same way for inference verification as it does for media: a failed match tells you the bytes differ, never why they differ.**

⚠ **Section 7's open question 1 is still open and still decisive.** **Has batch invariance shipped in any production inference server, or does it remain a demonstration?** **It has been unanswered since July, and every claim in this document rests on it.** **Adding a commercial dimension to an argument does not answer its empirical precondition, and it raises the cost of getting it wrong.**

---

*Related: [[SYNTHESIS-02-applied-verification-stack]] situates this within the full six-layer landscape. ⚠ **02 now carries a correction block: it contains a factual error and its picture of our own stack is stale.** Read that block before citing it from here.*
