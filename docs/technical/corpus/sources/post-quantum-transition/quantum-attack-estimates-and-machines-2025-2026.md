---
node: quantum-attack-estimates-and-machines-2025-2026
cluster: post-quantum-transition
themes: [post-quantum, paradigm-timeline]
status: analyzed
title: "What breaking today's public-key cryptography would take, and how close the machines are (November 2026): Google's 256-bit elliptic-curve estimate (March 2026), Gidney's RSA-2048 estimate (May 2025), IonQ's trapped-ion blueprint (September 2026), the Quantum Threat Timeline survey (March 2026), Quantinuum's 48 logical qubits and IBM's 2029 Starling"
author: "Babbush, R. et al.; Gidney, C. (Google Quantum AI); IonQ; Mosca, M. and Piani, M. (evolutionQ, for the Global Risk Institute); Quantinuum; IBM"
url: https://arxiv.org/abs/2603.28846
source_type: paper
date_published: "Babbush et al. 30 March 2026; Gidney 21 May 2025; IonQ 8 September 2026; GRI report page 9 March 2026; Quantinuum 4 March 2026; IBM 10 June 2025"
date_captured: 2026-11-30
epistemic_status: "**Primary, each read at its abstract or announcement:** arXiv 2603.28846 abstract page (sha256 prefix 19a451c9dc0fc178); arXiv 2505.15917 abstract page (2314b37de3c8fd5a); IonQ's press release (f2817d3217ea1324); the Global Risk Institute's report page (1973aaf176a97dcd; the full PDF not read); Quantinuum's blog *Skinny Logic* (5e05def586349fac); IBM's blog on large-scale fault tolerance (e0c1dae8a2eae9f7). **The papers' bodies were not read; IonQ's and Quantinuum's figures are the companies' own announcements.** A EUROCRYPT 2026 estimate (1,193 logical qubits) and a June 2026 open construction were seen in search results only. **The estimates rest on different hardware assumptions and are not directly comparable.** Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 7: the first quarterly brief on quantum computing (machine sizes; what breaking RSA-2048 and elliptic-curve keys would take); the baseline for later briefs."
parents: [nist-ir-8547-final-pqc-transition-2026]
children: []
cite_authors: "Babbush, R., Zalcman, A., Gidney, C., Broughton, M., Khattar, T., Neven, H., Bergamaschi, T., Drake, J., & Boneh, D."
cite_year: 2026
cite_title: "Securing elliptic curve cryptocurrencies against quantum vulnerabilities: Resource estimates and mitigations"
cite_container: "arXiv"
cite_identifier: "arXiv:2603.28846"
cite_url: "https://arxiv.org/abs/2603.28846"
cite_type: preprint
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Breaking elliptic-curve keys now looks like a machine of about half a million physical qubits; the largest machines have dozens of logical qubits

## Summary

**The estimates have fallen fast.** In 2019 breaking RSA-2048 was estimated at 20 million noisy qubits; **in May 2025 Gidney put it under a million, in under a week.** **In March 2026 Google's team put the 256-bit elliptic-curve problem (the cryptography of Sui, Bitcoin, Ethereum and most signatures) at under 1,200 to 1,450 logical qubits, minutes of runtime on fewer than half a million physical superconducting qubits**, and published its result with a zero-knowledge proof rather than the circuit. IonQ claims a trapped-ion design of 19,397 physical qubits taking about 26 days per attempt. **Elliptic curves fall before RSA.** **The machines are far from this**: Quantinuum reports 48 error-corrected logical qubits from 98 physical (March 2026); IBM plans 200 logical qubits by 2029. **Experts surveyed in 2025 put a cryptographically relevant quantum computer at 28 to 49% likely within ten years and 51 to 70% within fifteen.**

## Key claims (with quotes)

**1. Elliptic curves (Google, March 2026).** *"We demonstrate that Shor's algorithm for this problem can execute with either <1200 logical qubits and <90 million Toffoli gates or <1450 logical qubits and <70 million Toffoli gates."* *"On superconducting architectures with 1e-3 physical error rates and planar connectivity, those circuits can execute in minutes using fewer than half a million physical qubits."* *"In the interest of responsible disclosure, we use a zero-knowledge proof to validate these results without disclosing attack vectors."*

**2. Fast and slow machines.** *"We introduce a critical distinction between fast-clock (such as superconducting and photonic) and slow-clock (such as neutral atom and ion trap) architectures."* *"the first fast-clock CRQCs would enable on-spend attacks on public mempool transactions of some cryptocurrencies."*

**3. RSA-2048 (Gidney, May 2025).** *"I estimate that a 2048 bit RSA integer could be factored in less than a week by a quantum computer with less than a million noisy qubits."* His 2019 estimate: *"eight hours by a quantum computer with 20 million noisy qubits."*

**4. IonQ's blueprint (September 2026).** *"25.7 days: estimated time to solve the 256-bit ECDLP on secp256k1 per attempt"*; *"19,397 physical qubits: total device footprint"*; *"1,457 logical qubits and 39 million Toffoli gates at the logical level"*.

**5. The expert survey.** *"This year’s survey was answered by 26 experts from Canada and around the world, and those experts believe the timeline has accelerated from previous reports."* A CRQC is *"quite possible (28-49%) within the next 10 years, and likely (51-70%) in the next 15."*

**6. Machines today and planned.** Quantinuum: *"squeezing up to 94 error-detected qubits (and 48 error-corrected qubits) out of just 98 physical qubits"*. IBM: *"By 2029, we will deliver IBM Quantum Starling — a large-scale, fault-tolerant quantum computer capable of running quantum circuits comprising 100 million quantum gates on 200 logical qubits."*

## Relevance to indelible

- **Elliptic-curve signatures (Sui's Ed25519, secp256k1, secp256r1 passkeys) and the elliptic-curve encryption in Seal, Lit and Umbral are the first to fall** (claim 1 against claim 3). The gap between today's machines (dozens of logical qubits) and the estimate (over a thousand) is large, but the estimate fell by a factor of about 20 for RSA in six years (claim 3).
- **The survey's 28 to 49% within ten years** (claim 5) is inside the life of a record meant to last decades, which is why the corpus's durable-record work plans for migration now ([[nist-ir-8547-final-pqc-transition-2026]]).
- **Google withheld its circuit** (claim 1): estimates may now arrive as claims with proofs rather than open constructions, so later briefs should note which.

## Open questions

- The EUROCRYPT 2026 estimate and the June 2026 open construction (search results only).
- Google's own hardware milestones in 2026 (none read).
- The full GRI report's method.
