---
node: post-quantum-transition-anchor-durability
cluster: verification-stack
themes: [post-quantum, anchor-vs-reach, design-inputs, claim-law, indelible-imagery, lemma-open-research]
status: analyzed
title: "NIST IR 8547, Transition to Post-Quantum Cryptography Standards: hash functions are SIGNIFICANTLY LESS VULNERABLE to quantum attack than public-key cryptography, in NIST's own words. Our claim rests on a hash; C2PA's rests on a signature"
author: "Dustin Moody, Ray Perlner, Andrew Regenscheid, Angela Robinson, David Cooper (NIST)"
url: https://nvlpubs.nist.gov/nistpubs/ir/2024/NIST.IR.8547.ipd.pdf
source_type: report
date_published: 2024
date_captured: 2026-09-16
epistemic_status: "**Read from NIST's own hosted PDF, extracted locally with `pdftotext -enc UTF-8`, 1,326 lines.** **The quotation below was verified present in the extracted text.** ⚠ **THIS IS AN INITIAL PUBLIC DRAFT (`ipd`). A final version may differ and was NOT located. Anything quoted must be attributed to the draft.** ⚠ **Read at framing depth: the specific deprecation and disallowance dates live in tables that did not survive extraction cleanly, so NO timeline dates are asserted here.** ⛔ **NOT read: FIPS 203, 204 or 205 themselves; Sui's or Walrus's own post-quantum posture; any analysis of ledger history under a quantum adversary.** ⭐ **FP-10, opened because we invoke long horizons and archival science thinks in centuries, and because the C.I.C.'s own sensor-roots ruling scoped post-quantum standards and it was never finished.**"
relevance: "Every claim we make is meant to outlive the moment it is made. This establishes which half of our architecture ages well under the quantum transition and which half does not, and the answer favours us in a way nobody in this corpus had articulated."
parents: []
children: []
cite_authors: "Moody, D., Perlner, R., Regenscheid, A., Robinson, A., & Cooper, D."
cite_year: 2024
cite_title: "Transition to post-quantum cryptography standards (Initial Public Draft)"
cite_container: "NIST Internal Report 8547 ipd"
cite_publisher: "National Institute of Standards and Technology"
cite_type: report
cite_status: ratified
cite_provenance: external
---

# Post-quantum transition and the durability of an anchor

> ⭐ **BUCKET: all four. `indelible.Imagery` first because it ships, Lemma open research because the durability argument is architectural.**

## 1. 🚨🚨🚨 NIST's own sentence, and it is the finding

> existing standards in symmetric cryptography, including **hash functions**, XOFs, block ciphers, KDFs, and DRBGs, are **significantly less vulnerable to known quantum attacks** than the public-key cryptography standards

⭐⭐⭐ **Our integrity claim is a hash comparison. C2PA's provenance claim is a signature verification.** **On NIST's own assessment those two are in different risk classes, and ours is the durable one.**

**The mechanism, from the general literature rather than from this draft: Grover's algorithm gives a quadratic speedup against preimages, so a hash loses roughly half its effective security and a 256-bit hash retains on the order of 128 bits.** **Shor's algorithm breaks the public-key schemes outright.** ⚠ **Halving is a manageable parameter problem. Breaking is not.**

---

## 2. ⛔ And the honest half, because "we are quantum safe" would be an overclaim and is not true

**Our claim has two parts and only one of them is a hash.**

| the claim | what secures it | quantum exposure |
|---|---|---|
| **These bytes match this digest** | **a hash function** | ⭐ **Significantly less vulnerable, per NIST** |
| **This digest was published at this time and has not changed** | **the ledger's history: signatures, consensus, validator identity** | ⚠ **The same exposure as all public-key infrastructure** |

⛔ **So the correct statement is NOT that our architecture is quantum resistant.** **It is that the part which is OURS rests on the most quantum-resistant primitive in the stack, and the part that is SHARED INFRASTRUCTURE carries the same transition risk as everyone else's.**

⭐⭐ **That is a stronger position than a blanket claim and it is defensible in a room.** **It is also consistent with claim law's dependency rule, which forbids saying we have no dependency and requires conceding that we depend on Sui's history remaining available and unrewritten.** **Post-quantum is that dependency, seen on a longer clock.**

---

## 3. ⭐⭐ Why this matters more to a provenance system than to most software

**This corpus already holds two real-world instances of signature-based provenance decaying, before any quantum computer exists:**

*   **Nikon revoked every certificate it ever issued**, and Buchanan notes that *"most C2PA verification tools do not check for revocation"*, so Nikon-signed forgeries may still validate.
*   **The UMBC study establishes a hard 30-year expiry ceiling on every C2PA claim**, and the Arizona Secretary of State case shows an image that validated in January 2025 and failed a year later, file unchanged.

🚨 **The quantum transition is the same failure mode arriving on a longer timescale and for everyone at once: a claim made today whose verification depends on a scheme that is later deprecated.** ⭐⭐⭐ **A hash comparison has no issuer, no certificate, no expiry and no revocation list. That property was chosen for other reasons and it happens to be the property that survives this too.**

⚠ **And it is exactly the point archival science makes.** **[[interpares-authenticity-reliability-duranti]]: preservation is the maintained ability to RE-PRODUCE a record, and technology obsolescence is named as one of the core digital-records challenges.** **A verification scheme is part of what has to survive.**

⭐ **Note also that NIST's hash-based signature standard, SLH-DSA (FIPS 205), is characterised in the general literature as the option for data that must stay verifiably secure for decades.** ⚠ **Not read at source and not asserted as NIST's framing.**

---

## 4. What this does NOT settle, and three of these are real work

⛔ **The deprecation and disallowance TIMELINE is not recorded here.** **The dates live in tables that did not extract cleanly and no date is asserted.** **UNBLOCKER: the final version of NIST IR 8547, read as rendered.**
⛔ **Sui's and Walrus's post-quantum posture is entirely unexamined.** **Sui signs with Ed25519 and related schemes; what a migration would mean for previously anchored records is unknown.** **A question for 1B and EE.**
⛔ **What actually happens to an OLD anchor when a chain migrates signature schemes is the real question and this node does not answer it.** **Does a 2026 record remain verifiable on a post-quantum Sui? Nobody here knows.**
⛔ **No artifact may claim we are post-quantum secure, quantum resistant, or future proof.** **What may be said, carefully: the integrity primitive we depend on is the one NIST assesses as significantly less vulnerable, and we depend on shared infrastructure for the rest.**

## Connections

- **Claim law's dependency rule**, which this extends onto a longer clock.
- **The C2PA 30-year expiry ceiling and the Nikon revocation**, the same failure mode arriving early.
- **[[interpares-authenticity-reliability-duranti]]**, on technology obsolescence as a core recordkeeping challenge.
- ⛔ **Owed: NIST IR 8547 final; FIPS 203, 204, 205; Sui and Walrus post-quantum posture; the fate of old anchors across a scheme migration.**
