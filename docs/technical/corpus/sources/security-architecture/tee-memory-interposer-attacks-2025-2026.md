---
node: tee-memory-interposer-attacks-2025-2026
cluster: security-architecture
themes: [hardware-tee, threat-models, attested-computation]
status: analyzed
title: "Four physical attacks on server trusted execution environments: WireTap and Battering RAM (DDR4, 2025), TEE.fail (DDR5, 2025) and DDRop (DDR5, ACM CCS 2026), breaking Intel SGX and TDX, AMD SEV-SNP and, through extracted attestation keys, NVIDIA Confidential Computing"
author: "Georgia Tech, Purdue and Synkhronix (WireTap, TEE.fail); KU Leuven and University of Birmingham (Battering RAM); Demeulemeester, J. et al. (DDRop)"
url: https://tee.fail/
source_type: paper
date_published: "WireTap and Battering RAM 2025; TEE.fail October 2025; DDRop accepted at ACM CCS 2026 (site news dated September 2026)"
date_captured: 2026-11-30
epistemic_status: "**Primary: the researchers' own project pages, read in full: tee.fail (sha256 prefix 90d624a736d3adfc), wiretap.fail (018da146f3a128fc) and batteringram.eu (9b62976d86ec27f9); and DDRop's abstract on Google Research's publication page (ddrop-google, 2.0 kB of text; page captured 30 November 2026).** **The papers themselves were not read**; claims rest on the authors' summaries of their own work. DDRop's full abstract is cut off in the captured page after its mitigation sentence. **Intel's advisory INTEL-SA announcement of 11 August 2026 returned HTTP 403**; vendor positions are quoted as the researchers report them. News coverage (The Hacker News, SecurityWeek, BleepingComputer, Cloud Security Alliance) was seen in search results and not used. Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 3: the documented attacks on trusted execution environments, including TEE.fail and later work; who must be trusted when a TEE holds data or keys."
parents: [intel-tdx-amd-sev, nvidia-confidential-computing]
children: []
cite_authors: "Georgia Institute of Technology, Purdue University and Synkhronix"
cite_year: 2025
cite_title: "TEE.fail: Breaking trusted execution environments via DDR5 memory bus interposition"
cite_container: "tee.fail"
cite_url: "https://tee.fail/"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Server TEEs fall to a cheap device on the memory bus, and the vendors call it out of scope

## Summary

**Four research groups showed between 2025 and 2026 that a device placed between a server's processor and its memory breaks the confidential computing offered by Intel and AMD.** WireTap (DDR4) extracted an SGX attestation key; Battering RAM (DDR4, a $50 device) gave plaintext access to SGX memory and broke SEV-SNP attestation; **TEE.fail (DDR5, under $1,000) extracted keys from Intel TDX and AMD SEV-SNP, including Intel's per-CPU attestation key, and used it to forge attestation for NVIDIA's GPU confidential computing**; DDRop (DDR5, under $200, ACM CCS 2026) dropped memory writes to forge TDX attestation reports and force TDX guests into debug mode. **The root causes are design choices, not bugs**: the memory encryption is deterministic and has no freshness check. **Intel and AMD treat physical attacks as outside their threat model and, by the researchers' account, plan no fix.** Every attack needs physical access to the server.

## Key claims (with quotes)

**1. TEE.fail: cheap, DDR5, the current products.** *"In this work, we show that the security guarantees of modern TEE offerings by Intel and AMD can be broken cheaply and easily, by building a memory interposition device that allows attackers to physically inspect all memory traffic inside a DDR5 server."* *"it should cost you under $1000 to build a setup similar to ours."*

**2. Keys and attestation.** *"This allows us for the first time to extract cryptographic keys from Intel TDX and AMD SEV-SNP with Ciphertext Hiding, including in some cases secret attestation keys from fully updated machines in trusted status."* *"For Intel TEEs, properly forged SGX and TDX attestation quotes are cryptographically indistinguishable from legitimate ones."*

**3. The root cause.** *"However, this encryption is flawed and is deterministic, meaning that the same inputs can be matched to the same outputs."*

**4. No vendor fix.** For Intel: *"As interposer attacks are considered out of the threat model for Intel SGX and TDX, there is no current mitigation besides separately ensuring physical security of the TDX-enabled server."* For AMD: *"AMD does not plan to publish any updates to their SEV-SNP firmware."*

**5. GPUs inherit the break.** NVIDIA's attestation lets users *"not only verify  that they are running on genuine Intel or AMD servers but also that the server has a genuine Nvidia GPU installed"*; TEE.fail's extracted keys undo that chain.

**6. What the researchers advise.** *"We also recommend taking into account TEE compromises when designing your service's security practices."* *"Trusting just any attestation report without understanding"* where the server is located is the stated error (the source's sentence continues past the quotation).

**7. WireTap (DDR4).** *"Using our interposer device against SGX's attestation mechanism, we are able to extract an SGX secret attestation key from a machine in fully trusted status, thereby breaching SGX's security."* Its authors also showed *"end-to-end attacks on both confidentiality and integrity guarantees of deployments with multi-million dollar market caps"*, SGX-backed blockchains.

**8. Battering RAM (DDR4).** *"We built a simple, $50 interposer that sits quietly in the memory path, behaving transparently during startup and passing all trust checks."* *"It enables arbitrary plaintext access to SGX-protected memory, and breaks SEV’s attestation feature on fully patched systems."* *"Intel and AMD have acknowledged our findings, but defending against Battering RAM would require a fundamental redesign of memory encryption itself."*

**9. DDRop (DDR5, 2026).** *"modern TEEs omit cryptographic freshness guarantees, leaving them vulnerable to replay attacks by adversaries with physical memory access."* *"We present the first low-cost (<200$) DDR5 RDIMM interposer capable of active fault injection at native speeds."* *"We demonstrate end-to-end attacks on an up-to-date TDX platform, including forcing any TD into debug mode and forging attestation reports."*

## Relevance to indelible

- **A TEE's guarantee holds only against an attacker who cannot touch the server.** Whoever has physical access (the cloud operator, its staff, a data-centre intruder, or whoever runs a node) is outside the protection (claims 1, 4, 8). **So "trust the hardware" means trusting the operator's physical security after all.**
- **Remote attestation, the proof that code runs in a TEE, can be forged** (claims 2, 8, 9). A design that releases keys on attestation, as Lit's current network does ([[lit-protocol-chipotle-tee-key-release-2026]]), inherits this.
- **For CoBuild:** use a TEE as one layer, never as the only barrier around members' data; prefer designs whose confidentiality holds even if one TEE is opened (threshold key servers, [[seal-sui-access-policy-encryption-2026]]; MPC, [[arcium-mpc]]).

## Open questions

- Whether Intel's TDX Connect, AMD's next generation or memory integrity with freshness will close these attacks, and when.
- Whether Apple's, Google's and AWS's own server enclaves (Nitro, [[secure-hardware-apple-android-aws-nitro-2026]]) share the root cause; not established here.

## Child links to follow

- The four papers (USENIX, IEEE S&P 2026, ACM CCS 2026), unread.
- Intel security announcement 2026-08-11-001 (HTTP 403).
