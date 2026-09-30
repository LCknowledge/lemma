---
node: intel-tdx-amd-sev
cluster: verification-stack
themes: [hardware-tee, applied-stack]
status: analyzed
title: "Intel TDX / AMD SEV-SNP, CPU trusted execution environments"
author: Intel / AMD
url: https://docs.trustauthority.intel.com/main/articles/articles/ita/concept-gpu-attestation.html
source_type: org-site
date_published: "GA 2023–2025; ongoing"
date_captured: 2026-07-22
epistemic_status: well-established commodity hardware; vendor + independent security literature; side-channel limitations documented and ongoing.
relevance: the CPU half of the confidential-compute bundle indelible/NVIDIA-CC rely on (L1); the commodity hardware root of trust, and a research object in its own right (side channels).
parents: [nvidia-confidential-computing]
children: [nvidia-confidential-computing]
cite_title: Intel TDX and AMD SEV-SNP confidential computing documentation
cite_type: webpage
cite_status: agent-verified
cite_provenance: composite
---

# Intel TDX / AMD SEV-SNP, CPU trusted execution environments

## Summary

Intel TDX (Trust Domain Extensions) and AMD SEV-SNP (Secure Encrypted Virtualization–Secure Nested Paging) are the CPU-level TEEs that pair with NVIDIA Confidential Computing to form a full confidential VM: memory-encrypted, integrity-protected execution isolated from the host/hypervisor, with hardware-signed attestation of the launched state. They are the commodity foundation of the Layer-1 anchor.

## Key claims (with quotes / facts)

- The NRAS attestation bundle combines "the GPU's hardware report combined with CPU TEE measurements (AMD SEV-SNP or Intel TDX)", the CPU TEE measurement is half the evidence bundle.
- TDX/SEV-SNP provide VM-level confidential computing: encrypted memory, isolation from a compromised hypervisor, and remote attestation of the launched state.
- Confidential-computing market ~$54B by 2026 with AI inference the fastest-growing segment (prior synthesis capture; verify).

## Relevance to indelible

This is the "best commodity trust root, not perfect" node the honesty floor keeps pointing at. TDX/SEV-SNP are what make attested compute deployable on ordinary cloud hardware, indelible's TEE substrate and NVIDIA-CC both inherit them.

The critical, honest caveat: CPU TEEs have a real and active side-channel / threat-model literature (transient-execution attacks, vendor root-of-trust), so the foundation is itself a research object, not a settled guarantee. For indelible this cuts two ways, it enables the anchor tier at commodity cost, and it means indelible's strongest security claims are bounded by the strength of hardware it does not control. State the dependency; do not launder it into "cryptographically guaranteed."

## Open questions

- Which transient-execution / side-channel classes are unpatched as of 2026, and do any touch indelible's threat model?
- Vendor root-of-trust concentration (Intel/AMD/NVIDIA all operate attestation roots) vs. indelible's anti-concentration invariant, is multi-vendor attestation a mitigation?

## Child links to follow (paused)

- NVIDIA CC, the GPU half of the bundle → [[nvidia-confidential-computing]]
