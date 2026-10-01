# Synthesis — The Applied Verification Stack

> **Thematic rollup across the deployed/production verification landscape.** Where the AI-futures cluster (AI 2027 / AI 2040 / LeCun) captures the *theory* and *stakes* of AI verification, this synthesis maps the *actually-being-built* stack: the labs, standards, and protocols shipping verification, provenance, and attestation across the AI supply chain today.

**Status:** ★ breadth-first synthesis. Assembled July 15, 2026 from live web search, *ahead* of individual node capture (inverting the usual raw→synthesis path). The sources named here are registered as ☐ queued nodes in the README master map; each should be captured in substance to back this map. Treat figures/dates as mid-2026 snapshots.
**Maintained by:** 1D Security/Quality (research advisory), under C.I.C. direction.

> ## 🚨🚨 CORRECTION BLOCK, added 18 September 2026 by 1G at the synthesis review. READ BEFORE CITING ANYTHING BELOW.
>
> **This is the most stale document on the slate and the only one with a demonstrable factual error in it.** **It is flagged rather than rewritten, because rewriting or relocating it is the C.I.C.'s call. Nothing below this block has been edited.**
>
> **1. ⛔ FACTUAL ERROR, AT THIS DOCUMENT'S HIGHEST CONFIDENCE RATING.** Layer 0 states that C2PA / Content Credentials is **"now ISO/IEC 22144"** and marks it ●●● *well-established*. **It is ISO/CD 22144, a Committee Draft.** [[amas-policy-paper-multimedia-authenticity-2025]] says Content Credentials *"is being accelerated to become an ISO standard"*, and [[jpeg-trust-iso-21617]] states the contrast directly: JPEG Trust **"is a published ISO/IEC standard, which C2PA is not yet."** 🚨 **A published standard and a committee draft are different things to a standards-literate reader, and asserting the wrong one at ●●● in a corpus whose whole discipline is sourcing costs more than the fact itself.**
>
> **2. ⛔ THE POSITIONING FACT IS STALE IN THREE WAYS.** *"indelible = Walrus + Seal + TEE on Sui"*, stated as settled. Since July, [[own-substrate-design-inputs-2026]] established from primary documentation that **Walrus blobs EXPIRE and must be renewed while the Sui anchor is permanent**; that **Seal's threshold is key derivation and NOT transaction signing**, which is what ADR-011's custody design actually needs; and that **an upgradeable Move package can change who may decrypt in sovereign mode.** **Sui's own docs also name the sponsor's power to delay or withhold.** ⭐ **See [`SYNTHESIS-12`](SYNTHESIS-12-durability.md) section 2.**
>
> **3. ⚠ THE METHOD CAVEAT IN THE STATUS LINE ABOVE IS LOAD-BEARING, NOT DECORATIVE.** This document says of itself that it was *"assembled from live web search, ahead of individual node capture (inverting the usual raw→synthesis path)."* 🚨 **It is the one synthesis written before the full-text discipline existed, and it is the one with an error in it.** **That is not a coincidence and it is the strongest internal evidence for the rule.** **[[ietf-scitt-rfc9943]] and the fabrication register both postdate it.**
>
> **4. ⚠ LAYER-NUMBERING COLLISION with [`SYNTHESIS-01`](SYNTHESIS-01-indelible-as-layer-1.md).** **This document places indelible at Layer 0 and Layer 2 of a six-layer stack. 01 says indelible IS Layer 1** of Sourbut's five-layer stack. **Both are live.** ⛔ **A reader citing "Layer 1" gets two answers. A positioning decision, flagged and not made. For the C.I.C.**
>
> ⭐ **1G's STANDING PROPOSAL, unchanged and unruled: this is a REFERENCE about our own stack, not a thesis.** **It probably belongs in `canon/` where always-current documents are maintained in place, rather than in `syntheses/` where it reads as an argument someone made once.** **Whichever way that goes, points 1 and 2 need repairing by someone who owns the technical picture, which is EE or 1B rather than 1G.**

**Confidence legend:** ●●● well-established / multiple sources · ●● credible, single strong source · ● emerging or promotional-source-heavy, verify independently.

---

## The organizing claim

Read through our verdict-ladder discipline ([[ai-2027-scenario]], [[ai-2027-ai-goals-forecast]]), a trust-bearing verdict issues only from an unforgeable **anchor**, never from a probabilistic **reach** signal; reach is capped; the system fails closed, the deployed field resolves into a single six-layer stack, all expressing **one primitive, trust-minimization for reality, applied layer by layer**:

**capture → hardware → substrate → compute → supply chain → cognition.**

The decisive finding: **almost no one integrates across layers.** Each layer has serious players; the *synthesis* is unclaimed. This is the applied-world confirmation of the corpus theme *"AI verification is an extremely young, tiny, highly tractable field"* ([[ai-2040-verification-plan]]). And indelible already occupies **Layer 0 (capture)** and **Layer 2 (its Walrus + Seal + TEE substrate)**, positioned to build the human/planetary-record instance of the stack, the counterpart to the model-facing instances everyone else races on.

---

## Layer 0 — Physical capture provenance (the source)
*indelible's home. Proving a record is an authentic, unaltered account of a real place and time, at creation.*

- **C2PA / Content Credentials** ●●● — now **ISO/IEC 22144** (C2PA 2.1, 2025). Signed JSON-LD manifest: device/model, edits, chain of signatures. **May 2026: OpenAI + Google aligned** on a C2PA + SynthID dual layer; C2PA verification + SynthID detection coming native to Google Search/Chrome. Regulatory teeth: CA SB 942 (Jan 2026), EU AI Act Art. 50 (Aug 2026). *Anchor-reach hybrid* — the manifest is anchor-ish (PKI, trust rooted in the **signer**), the watermark is reach. **Our critique lives here:** C2PA attests on behalf of the signer/institution, not the **producer**, and stops at metadata. url: c2paviewer.com/articles/openai-google-c2pa-synthid-2026
- **SynthID (DeepMind)** ●●● — watermarking of AI-*generated* media. Pure reach tier; the canonical "reach dressed as provenance" example.
- **Starling Lab** ●●● — **closest existing mission-kin to indelible.** Stanford EE + USC Shoah Foundation; ~$2M Protocol Labs / Filecoin. Framework: **Capture / Store / Verify.** Cryptographically preserved genocide-survivor testimony (Holocaust, Armenian, Rohingya); with Reuters, authenticated the 2021 US presidential-transition archive (C2PA + decentralized storage). **Study closely; outreach candidate.** url: starlinglab.org
- **Truepic / Numbers** ●● — controlled capture / on-chain registration (company-trust and token-trust respectively).

## Layer 1 — Hardware trust root (confidential compute / attestation)
*The physical-cyber anchor. Same primitive (hardware attestation) indelible uses at capture; here applied to computation. Ties to [[ai-2027-security-forecast]] "attested computation as loss-of-control defense."*

- **NVIDIA Confidential Computing** ●●● — TEE on Hopper/Blackwell. **B200 = first TEE-I/O GPU**; NVLink encryption; **NRAS** produces a **GPU-signed attestation report** (not VM-level). H100/H200/B200/GB200. **<8% overhead** on large-model inference, hardware-anchored inference is now near-free. url: developer.nvidia.com/blog/hardware-rooted-ai-security-that-wont-slow-you-down
- **Intel TDX/SGX, AMD SEV-SNP** ●●● — CPU TEEs. Confidential-computing market ~$54B by 2026, AI inference fastest-growing.
- *Honesty floor:* TEEs are the best commodity trust root, **not perfect** (side channels, vendor root-of-trust). The foundation is itself a research object.

## Layer 2 — Decentralized confidential compute + storage (indelible's substrate)
- **Walrus (Mysten)** ●●● — decentralized blob storage on Sui, 4–5× replication, explicitly for rich media **and AI training data**. *indelible's storage layer.* url: mystenlabs.com/blog/announcing-walrus
- **Seal (Mysten)** ●●● — decentralized access control; identity-based encryption governed by on-chain **Move policies**; MPC; **mainnet June 2026**; already a **Seal MPC prototype for AI-agent payments**. *indelible's access layer, and Mysten is independently steering it toward AI, directional validation.* url: mystenlabs.com/blog/seal-mainnet-launch-privacy-access-control
- **Arcium** ●● — decentralized **MPC "encrypted supercomputer"** (MXEs); no single node sees data; verifiable result; Solana; mainnet 2026. Confidential compute *without* hardware trust. url: arcium.com
- **Atoma** ●● — **the closest attempt at the synthesis we are circling:** TEE attestation + **sampling-based consensus for deterministic execution**, across TDX/SEV/NVIDIA-CC, settling **on-chain-verifiable inference receipts.** Study hard.
- **Phala** ●● — Confidential AI on GPU TEEs (TDX + H100/H200); sealed agents. url: phala.com
- **Gensyn** ●● — verifiable ML execution (train + inference); Delphi mainnet Apr 2026.

> **Positioning fact:** indelible = **Walrus + Seal + TEE on Sui.** We already sit inside the most credible stack of this layer. The differentiator is purpose (human/planetary records, capture-first, non-extractive governance) and the cross-layer synthesis, not the components.

## Layer 3 — Verifiable inference (proving the compute was correct)
*Strongest anchor, heaviest cost. Grounds the queued [[pearl-research-zkp]] and [[thinking-machines-determinism]] nodes.*

- **zkML** ●●● — proof-per-inference, checkable in ms. EZKL (ONNX→Halo2; strains past ~1M params), Risc Zero zkVM, ZKML (GPT-2 proof ~1hr), zkLLM (~1000× slower). Purest cryptographic anchor; **latency-prohibitive at frontier scale today.**
- **VeriLLM** ●● — lightweight publicly-verifiable decentralized inference (cheaper-than-zk path).
- **Determinism as enabling substrate ([[thinking-machines-determinism]])** ●●● — He et al., *Defeating Nondeterminism in LLM Inference* (Sep 2025): the cause is **batch-invariance failure in GPU kernels**, not just floating-point. **You cannot cheaply prove or reproduce an inference that isn't reproducible**, so determinism is the precondition for this entire layer. This is where our anchor-vs-reach frame meets frontier ML-systems work. url: thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference

## Layer 4 — Model & data supply-chain provenance (how it was built)
*Our FATE "stated-vs-enacted" move ([[ai-2040-verification-plan]] threat models), applied to the model itself. Grounds [[forethought-design-sketches]] "Provenance Tracing."*

- **OpenSSF Model Signing (OMS) + Sigstore + SLSA-for-models** ●●● — **now industry standard.** Cryptographic model provenance; append-only transparency log with proof-of-inclusion; **adopted by NVIDIA NGC + Google Kaggle**; mapped to EU AI Act, NIST AI 600-1. url: openssf.org/blog/2025/07/23/case-study-google-secures-machine-learning-models-with-sigstore
- **Atlas** ●● — ML lifecycle provenance framework.
- **Model-substitution auditing** ●● — *"Are You Getting What You Pay For?"* Verifying the **served** model is the **claimed** model (log-prob uniformity tests, fingerprinting, TEEs), providers are incentivized to quietly serve smaller/quantized variants. **Provenance of inference at the API boundary.** url: arxiv.org/abs/2504.04715
- **Proof-of-learning** ● — prove a model was trained as claimed; commit to training data to later prove (non-)inclusion. **Active but contested (published attacks); verify.**
- **Data Provenance Initiative** ● — training-data lineage/licensing. *Did not surface cleanly; verify status independently.*

## Layer 5 — Cognitive verification (what the model is doing, and why)
*The deepest, least-solved layer, an anchor for cognition. Where the corpus's "anchorless alignment" doom path lives ([[ai-2027-ai-goals-forecast]]). Grounds [[redwood-ai-futurism-readinglist]] and [[shlegeris-rogue-deployments]].*

- **ARC (Christiano) — ELK + Mechanistic Anomaly Detection (heuristic arguments)** ●●● — flag when an output is produced by an *abnormal mechanism*, without requiring human-legible understanding. In our terms, **provenance of a model's reasoning process**, the strongest candidate anchor at the cognition layer and the closest AI-native analogue of indelible's whole thesis. url: alignment.org/blog/mechanistic-anomaly-detection-and-elk
- **Redwood — AI Control** ●●● — safe work from **untrusted** models via trusted monitoring; studies policy/monitor **collusion**. TraceGuard, Factor(T,U), ControlArena. *"Trust in the function, not the reputation of the provider"* ([[ai-2027-scenario]] theme) made operational for agents, our axiom, their flagship agenda. url: blog.redwoodresearch.org/p/recent-redwood-research-project-proposals
- **Apollo** ●● — deception/scheming evals + interp.
- **Anthropic interpretability** ●●● — features/circuits/attribution graphs; the "candidate untrusted anchor" of [[ai-2027-ai-goals-forecast]].
- **Faithfulness frontier** ●● — causal scrubbing (Redwood) to *verify* interp hypotheses; Transluce (Steinhardt); David Bau lab (NDIF); CAIS RepEng; EleutherAI.

---

## The synthesis nobody owns (the contribution thesis)

Two groups come closest to cross-layer: **Atoma** (determinism + TEE + consensus, Layers 1–3) and **Starling Lab** (capture/store/verify, Layers 0–2). Neither spans capture → compute → cognition, and neither frames the whole as one primitive. The unifying map, *a trust-bearing verdict issues only from an unforgeable anchor, applied identically to media, computation, model supply chain, and cognition*, is what the field lacks and what indelible is uniquely positioned to draw and then instantiate.

Per the guiding-questions "strategic tension": a horizontal primitive is not built horizontally. The corpus does not need another framing; it needs **one vertical taken all the way to a real user who governs their own record.** The register that keeps this distinct from the capability race, and true to indelible's purpose, is **people's-and-planet's infrastructure: a verifiable floor under shared reality, governed by the people who produce records.** (Diagnostic: of six Thinking Machines papers, five are capability research; the one that resonates is verification. The fire is for the trust layer, not the race.)

## Priority study order (feeds the researcher-development plan)
1. ARC (ELK/MAD), Redwood (AI Control), Starling Lab, Atoma.
2. Mysten (Walrus/Seal, own stack), OpenSSF Model Signing, zkML (limits), NVIDIA CC.
3. Anthropic/Transluce/Bau/CAIS; C2PA / model-substitution audit.

## Open flags (honesty floor)
- Data Provenance Initiative status; proof-of-learning viability (contested); all dates mid-2026 snapshots; the decentralized-AI/crypto ● entries carry promotional-source noise, confirm against non-vendor sources before canon.
