---
node: nvidia-confidential-computing
cluster: verification-stack
themes: [hardware-tee, applied-stack]
status: analyzed
title: "NVIDIA Confidential Computing, GPU hardware root of trust + NRAS attestation"
author: NVIDIA
url: https://developer.nvidia.com/blog/hardware-rooted-ai-security-that-wont-slow-you-down
source_type: article
date_published: "2025–2026 (Hopper GA; Blackwell rollout)"
date_captured: 2026-07-22
epistemic_status: primary vendor engineering blog + whitepapers + third-party (Spheron, Corvex, Intel Trust Authority). Performance/attestation claims are vendor-measured; the primitive is well-established, specific figures are vendor-sourced.
relevance: Layer 1, the physical-cyber anchor the user asked the map to cover, the SAME hardware-attestation primitive indelible uses at capture, applied to computation.
parents: [applied-verification-stack, ai-2027-security-forecast]
children: [intel-tdx-amd-sev, atoma-deterministic, ai-2040-verification-plan]
cite_authors: NVIDIA
cite_title: Hardware-rooted AI security that will not slow you down
cite_publisher: NVIDIA
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# NVIDIA Confidential Computing, GPU hardware root of trust + NRAS attestation

## Summary

NVIDIA Confidential Computing turns the GPU itself into a hardware root of trust: models and data are processed inside a TEE spanning CPU (AMD SEV-SNP / Intel TDX) and GPU (Hopper H100/H200, Blackwell B200/GB200), with encrypted memory and, on Blackwell, encrypted NVLink / TEE-I/O across the fabric. The **NVIDIA Remote Attestation Service (NRAS)** produces a GPU-signed proof that a specific, unmodified environment is running *before* any secret (e.g., a model-decryption key) is released. This is **Layer 1**, the same hardware-attestation primitive indelible uses at capture, applied to computation.

## Key claims (with quotes)

- **Hardware root of trust:** "At the silicon level, the GPU maintains a private signing key that is fused at the time of manufacturing and never exposed to software, firmware, or the host system."
- **NRAS:** "The NVIDIA Remote Attestation Service (NRAS) verifies a signed evidence bundle, the GPU's hardware report combined with CPU TEE measurements (AMD SEV-SNP or Intel TDX), against a known-good reference integrity manifest (RIM)." "This attestation demonstrates that a Confidential VM is in a verified, unmodified state before secrets like model decryption keys are deployed."
- **Performance:** "Enabling CC incurs minimal throughput and per-token latency overhead (typically under 8%) across varying concurrency, batch sizes, and token lengths." (Hardware-anchored inference is now near-free.)
- **Blackwell / TEE-I/O (third-party):** TEE-I/O "extends protection across NVLink and NVSwitch fabrics, eliminating the PCIe I/O bottlenecks that constrained previous generations"; B200 preserves roughly "2× training and 2.5× inference" advantage over H200 even with CC fully enabled.

## Relevance to indelible

This is the **physical-cyber anchor** the map was asked to cover, and the cleanest illustration that indelible's core primitive generalizes: a fused, non-exportable hardware key signing an attestation over an unmodified environment. That is exactly what indelible relies on at the *capture* device; NVIDIA CC is the same move at the *compute* end of the stack.

Two consequences matter:

1. **The Layer-1 anchor is deployable today, not aspirational.** At <8% overhead, the main practical objection to attested compute (too slow, too costly) is gone. Any indelible claim that "hardware attestation is too expensive to be real" is now false, and the map should reflect that the anchor tier at Layer 1 is production-grade.

2. **It is precisely the primitive AI 2040's verification plan *declines* to lean on** ([[ai-2040-verification-plan]] rejects standard TEEs as load-bearing for adversarial treaty verification, preferring passive optical taps). That contrast is the honesty boundary indelible must hold: NVIDIA CC is a **strong anchor when the device owner *wants* to prove integrity** (indelible's cooperating-producer setting) and a **weak one against an adversary who controls the hardware and wants to hide** (the treaty setting). Same technology, opposite trust grade, depending on incentive alignment. indelible claims the former and never the latter.

## Open questions

- **Vendor root-of-trust concentration:** NRAS is NVIDIA-operated, so attestation verification currently trusts NVIDIA's service. Is there a decentralized-verification path? (Atoma/Linera already verify NVIDIA attestations on-chain, [[atoma-deterministic]].)
- Side-channel and threat-model limits of GPU TEEs, the foundation is itself a research object, and the honesty floor requires saying "best commodity trust root, not perfect."
- Does indelible's capture-side attestation compose with NVIDIA's compute-side attestation into one end-to-end chain, or are they separate trust islands that need bridging?

## Child links to follow (paused, not yet captured)

- Intel TDX / AMD SEV-SNP, the CPU TEE half of the bundle → [[intel-tdx-amd-sev]]
- Atoma, decentralized on-chain verification of NVIDIA attestations → [[atoma-deterministic]]
- AI-2040 Verification Plan, the deliberate *non-use* of TEEs, and why → [[ai-2040-verification-plan]]
