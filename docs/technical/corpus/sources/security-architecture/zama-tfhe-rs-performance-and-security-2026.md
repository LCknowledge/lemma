---
node: zama-tfhe-rs-performance-and-security-2026
cluster: security-architecture
themes: [privacy, post-quantum, verifiable-computation]
status: analyzed
title: "Zama's TFHE-rs documentation: fully homomorphic encryption on lattices (LWE), at least 128 bits of security, and CPU timings of tens of milliseconds to seconds for one operation on encrypted integers"
author: "Zama"
url: https://docs.zama.org/tfhe-rs/get-started/benchmarks/cpu/cpu-integer-operations
source_type: org-site
date_published: "documentation current at capture"
date_captured: 2026-11-30
epistemic_status: "**Primary: TFHE-rs documentation in its own Markdown versions: *Security and cryptography* (a83cf9d13c66a4cb) and the CPU integer benchmarks page (2bca6d8cce531516), whose latency table is an SVG image read for its text (bd4c71b395f66842).** **The GPU and FPGA tables were not read.** Benchmarks are the vendor's own, on a two-socket 192-core server. **Who holds the decryption key in a deployment (Zama's threshold key management) was not read.** Quotations and figures machine-checked against the extracted texts."
relevance: "PC-65 question 3: fully homomorphic encryption (Zama) as a way to compute on data without decrypting it; maturity, speed, trust and post-quantum status."
parents: []
children: []
cite_authors: "Zama"
cite_year: 2026
cite_title: "TFHE-rs: Integer benchmarks (CPU)"
cite_container: "TFHE-rs documentation"
cite_url: "https://docs.zama.org/tfhe-rs/get-started/benchmarks/cpu/cpu-integer-operations"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Fully homomorphic encryption: post-quantum and real, at about a tenth of a second per addition

## Summary

**TFHE-rs computes on encrypted integers without decrypting them.** Its security rests on Learning With Errors, **a lattice problem the documentation calls resistant to quantum attacks**, with default parameters giving **at least 128 bits of security**. **It is slow**: on a 192-core server, adding two encrypted 64-bit integers takes 61.3 ms, multiplying them 262 ms, and dividing them 3.36 s. **Useful for small, high-value computations (a tally, a comparison, a threshold check); not for analysing large datasets.** The party that holds the decryption key still sees every result.

## Key claims (with quotes)

**1. Post-quantum basis.** *"The LWE problem forms the basis of TFHE's security and is considered resistant to quantum attacks."*

**2. Security level.** *"By default, the cryptographic parameters provided by **TFHE-rs** ensure at least 128 bits of security."* (Bold in the source.)

**3. Slower by nature.** *"By their nature, homomorphic operations run slower than their cleartext equivalents."* The benchmark machine: *"two 96-core `AMD EPYC 9R45 CPU @ 2.30GHz` and 768GB of RAM"*.

**4. Timings (encrypted with encrypted, CPU), from the latency table.** For FheUint64: negation 55.4 ms; add or subtract 61.3 ms; multiply 262 ms; equality 41.3 ms; comparison 49.7 ms; divide or remainder 3.36 s. For FheUint8, add 25.4 ms; for FheUint128, multiply 778 ms and divide 8.81 s.

## Relevance to indelible

- **FHE is the one technique in question 3 that is both post-quantum today and keeps data encrypted during use** (claims 1, 2). **Its cost is speed** (claim 4): tens of milliseconds where ordinary arithmetic takes nanoseconds, so it suits a vote tally or a "does this member meet the condition" check, not search or model training.
- **FHE moves the trust to whoever holds the decryption key**: the result must be decrypted for anyone to use it. A threshold of key holders (as Seal and Umbral do for their keys) is the usual answer; Zama's own version was not read.

## Open questions

- Zama's threshold decryption and key management, and its production users.
- GPU and FPGA timings.
