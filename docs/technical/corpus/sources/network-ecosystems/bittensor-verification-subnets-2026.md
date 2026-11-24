---
node: bittensor-verification-subnets-2026
cluster: network-ecosystems
themes: [decentralized-substrate, anchor-vs-reach, verifiable-inference, hardware-tee]
status: analyzed
title: "Bittensor's 'verified' subnets, read in their own code: three check computation by recomputing it (SN53 engy, SN92 REAX, SN96 Verathos), one by Intel TDX hardware attestation of a pinned harness (SN70 Fugal), one does not yet use the attestation it advertises (SN90 KubeTEE), and one has no public code (SN87 Provenonce). Every anchor found is digital: it proves which model or code ran, never what is true of the world"
author: "hanlin.ai (SN53); REAX Labs (SN92); Verathos (SN96); Fugal (SN70); KubeTEE AI (SN90)"
url: https://github.com/hanlinai/engy
source_type: org-site
date_published: "SN53 at 7b50c900e1 (19 Nov 2026); SN92 at b790c39a52 (21 Nov 2026); SN96 verathos-decide at 0c0e8ece91 (14 Oct 2026); SN70 at a9f0aba71c (19 Nov 2026); SN90 at ce851f8684 (21 Nov 2026)"
date_captured: 2026-11-21
epistemic_status: "**Primary: each subnet's own repository, fetched through the GitHub API on 21 November 2026; read at the README level, plus SN70's `docs/VALIDATOR_GUIDE.md` for its attestation checks.** The mechanisms below are as each project describes them; the verification code itself was not audited line by line. **SN96's declared repository (`verathos-ai/verathos`) says the subnet moved on 15 October 2026 to `verathos-ai/verathos-decide`, which was read instead.** SN87 declares no repository, so nothing was read. **SN70's README describes protocol v2; its validator guide sets the Finney activation block at 9,485,640, before the chain state read on 17 November (block 9,530,955), so v2 is taken as live.** Chain figures from [[bittensor-mainnet-rules-2026-11]]. Quotations machine-checked against the fetched files."
relevance: "PC-62 step 2, second batch: the subnets whose identities claim verification. 'Verified' is the word `indelible.` must test before building on or beside any of them."
parents: [bittensor-mainnet-rules-2026-11]
children: []
cite_authors: "hanlin.ai; REAX Labs; Verathos; Fugal; KubeTEE AI"
cite_year: 2026
cite_title: "Bittensor verification subnets 53, 70, 90, 92 and 96 [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/hanlinai/engy"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); commits cited"
cite_status: agent-verified
cite_provenance: external
---

# Bittensor's "verified" subnets: what each one actually verifies

## Summary

**Six subnets claim verification.**
- **Three really do check computation, by recomputing it:** SN53 (engy), SN92 (REAX) and SN96 (Verathos).
- **One checks it with hardware attestation:** SN70 (Fugal).
- **One does not yet use the attestation it advertises:** SN90 (KubeTEE).
- **One has no public code:** SN87 (Provenonce).

**Every anchor found is digital.** It proves which model or which code produced an output. It never proves that an input describes the world truly. That is the layer `indelible.` works on, and none of them reaches it.

## Key claims (with quotes)

**1. SN53 (engy) pins the model's math, not the machine.** *"Each model's weights and quantization are pinned by a published Merkle root"*. Every response carries an activation fingerprint (TOPLOC), and a recompute audit is rolling out: *"a failed opening is proof of cheating, not bad luck. No TEEs, no trusted hardware. The proof pins the math, not the machine."* **Its validators relay the operator's result:** the light validator *"syncs the master-signed epoch result from the engy provider API"* and submits *"that weight vector on chain"*. Its audit verifier and full incentive mechanism are still to come: they *"follow"*.

**2. SN92 (REAX) validators recompute independently.** Validators check miners *"by recomputing fresh decision answers on their own runtime of the same pinned model and comparing in logit space."* MIT-licensed, with a published threat model.

**3. SN96 (Verathos) offers both modes.** Validators *"recompute a hidden sample of requests in fp32 and compare the full probability vectors, which fingerprint the exact weights"*. A throughput audit checks that *"one machine cannot pose as many."* **There are two kinds of validator:** *"Light validators follow the auditor's results; full validators check answers independently"*.

**4. SN70 (Fugal) binds a benchmark run to Intel TDX hardware, and says what that does not prove.** Miners run the benchmark *"inside an Intel TDX enclave"* and produce *"a hardware-attested `BenchmarkProof`."* Validators *"never call a model"*. They check the quote against Intel and the measurement registers against an approved image. The guide is explicit about the limit: *"DCAP proves the hardware is real; it says nothing about the code inside it, so an attacker with a genuine TDX machine can run a modified harness and still produce a valid quote."* The measurement register is what closes that gap, *"which they cannot choose"*.

**5. SN90 (KubeTEE) advertises attestation that its live scoring does not yet use.** Live scoring (v1) is a *"binary infrastructure-readiness gate"* plus USD pricing from outside feeds. *"fresh TEE attestation"* is listed under work designed but not yet built. **The referee is the owner's:** the validator runs *"as a container on the operator's machine"*.

**6. SN87 (Provenonce) cannot be read.** Its identity claims *"verified execution of agentic workflows for enterprise, delivering Proof of Assurance"*, but it declares no repository. In a single snapshot (one tempo (a single payout period of roughly 20 to 72 minutes, depending on the subnet's tempo setting) ending before block 9,530,997, read on 17 November 2026) it received no TAO-side emission, and that period's miner emission went wholly to owner-held keys; one period is not a history.

## Relevance to indelible

**These are the most useful subnets read so far, and the most precise test of the Steward's thesis.** SN92 and SN96 (in full mode) are true re-derivation: an independent party recomputes and compares, which is the corpus's verification-by-equality line applied to inference. **SN70 is the closest in shape to `indelible.`'s own trust question**: a hardware root binds an output to a measured environment, and its guide states the limit plainly, as `indelible.Imagery`'s attestation work had to (Blocker 20; *"the attester will still sign"*).

**Every one stops at the edge of the machine.**
- **What they prove:** that a stated model or harness produced an output.
- **What they cannot prove:** that what went in was true of the world. SN70's graders check answers against fixed keys; SN53 to SN96 check that the right weights ran on whatever input arrived.
- **That gap is C1 exactly:** inputs physically tethered to the measurements they represent. Verifiable inference over unanchored inputs is still a reach about the world. **A subnet that anchors inputs, combined with one that verifies inference, would cover both halves.** That combination is a design question for the Steward, recorded in the sprint file's surfaced list, not here.

**The light-validator pattern recurs.** On SN53 and SN96 (light mode), validators relay an operator's signed result, as on SN23. Where a full mode exists, as on SN96, independence is available but optional.

## Open questions

1. **How many SN96 validators run in full mode.** Independence is only as real as the number who use it.
2. **When SN53's audit verifier goes live**, and whether anyone besides the operator can run it.
3. **What SN70's approved images contain**, and who approves them.

## Sources read, with links

*Every file this node quotes or relies on, pinned to the commit or page as read, so a reader can return to it.*

**SN53:**
*   https://github.com/hanlinai/engy/blob/7b50c900e1/README.md
**SN92:**
*   https://github.com/reaxlabs/reax-subnet/blob/b790c39a52/README.md
**SN96** (declared repository, then the one it moved to):
*   https://github.com/verathos-ai/verathos/blob/0230a1a835/README.md
*   https://github.com/verathos-ai/verathos-decide/blob/0c0e8ece91/README.md
**SN70:**
*   https://github.com/fugal-ai/fugal-subnet/blob/a9f0aba71c/README.md
*   https://github.com/fugal-ai/fugal-subnet/blob/a9f0aba71c/docs/VALIDATOR_GUIDE.md
**SN90:**
*   https://github.com/KubeTEE-AI/kubetee-subnet/blob/ce851f8684/README.md
**SN87:** no repository declared; its identity text is in the register, read from chain state.

```refs
- key: engy-7b50c900e1
  authors: "hanlin.ai"
  title: "engy, commit 7b50c900e1 [Computer software]"
  year: 2026
  url: https://github.com/hanlinai/engy/tree/7b50c900e1
  type: webpage
  status: agent-verified
- key: reax-subnet-b790c39a52
  authors: "REAX Labs"
  title: "reax-subnet, commit b790c39a52 [Computer software]"
  year: 2026
  url: https://github.com/reaxlabs/reax-subnet/tree/b790c39a52
  type: webpage
  status: agent-verified
- key: verathos-decide-0c0e8ece91
  authors: "Verathos"
  title: "verathos-decide, commit 0c0e8ece91 [Computer software]"
  year: 2026
  url: https://github.com/verathos-ai/verathos-decide/tree/0c0e8ece91
  type: webpage
  status: agent-verified
- key: fugal-subnet-a9f0aba71c
  authors: "Fugal"
  title: "fugal-subnet, commit a9f0aba71c [Computer software]"
  year: 2026
  url: https://github.com/fugal-ai/fugal-subnet/tree/a9f0aba71c
  type: webpage
  status: agent-verified
- key: kubetee-subnet-ce851f8684
  authors: "KubeTEE AI"
  title: "kubetee-subnet, commit ce851f8684 [Computer software]"
  year: 2026
  url: https://github.com/KubeTEE-AI/kubetee-subnet/tree/ce851f8684
  type: webpage
  status: agent-verified
```
