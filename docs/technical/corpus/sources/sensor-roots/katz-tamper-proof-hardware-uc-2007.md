---
node: katz-tamper-proof-hardware-uc-2007
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, hardware-tee, trust-in-function-not-org]
status: analyzed
title: "Universally Composable Multi-Party Computation Using Tamper-Proof Hardware (Katz, EUROCRYPT 2007): a physical assumption offered explicitly as a replacement for a trusted party, and the falsifiability argument that comes with it"
author: "Jonathan Katz (University of Maryland)"
url: https://iacr.org/archive/eurocrypt2007/45150115/45150115.pdf
source_type: paper
date_published: 2007-05-20
date_captured: 2026-09-12
epistemic_status: "**primary, peer-reviewed, obtained free from the IACR's own EUROCRYPT 2007 archive** (152,811 bytes, 14 pages, extracted with `pdftotext -layout` at 7,020 words). **Read directly and in full: the abstract, Section 1 Motivation, Section 1.1 the review of existing setup assumptions, Section 1.2 the tamper-proof hardware proposal, Section 1.3 *Have we Gained Anything?* with its three arguments, and Section 2's modelling discussion including the `Fwrap` functionality.** ⚠ **NOT read line by line: the commitment protocol construction and its security proof.** ⭐ **PC-36 recorded this as unread and *obtainable with more retrieval effort rather than blocked*. That assessment was correct: it was one search and one fetch from the IACR archive.**"
relevance: "it is the paper that put a physical hardware assumption into the UC framework explicitly as a substitute for a trusted party, which is the registrar problem this cluster keeps hitting. Its three arguments for why hardware beats a trusted string are close to our own attestation-roots position, and its model quietly contains the confused-deputy gap that escalation 20 is about."
parents: [moran-naor-tamper-evident-seals, fisch-freund-naor-physical-zk-2014]
children: [goyal-founding-crypto-tamper-proof-tokens-2010, goldwasser-kalai-rothblum-one-time-programs-2008, canetti-uc-framework]
cite_authors: Katz, J.
cite_year: 2007
cite_title: "Universally composable multi-party computation using tamper-proof hardware"
cite_container: "Advances in Cryptology, EUROCRYPT 2007 (Lecture Notes in Computer Science, Vol. 4515)"
cite_publisher: Springer
cite_volume: 4515
cite_pages: 115-128
cite_doi: 10.1007/978-3-540-72540-4_7
cite_type: conference
cite_status: agent-verified
cite_provenance: external
---

# Universally composable multi-party computation using tamper-proof hardware

## Summary

**The paper that made tamper-proof hardware a formal setup assumption.** Secure computation without an honest majority is impossible in the plain UC model. Every existing escape from that impossibility, a common reference string, a public-key registration service, a government signature card, **requires somebody to be trusted to initialize it.** Katz proposes replacing that trusted party with **a physical assumption** and shows it suffices.

⭐ **The motivating sentence is the one this cluster has been circling for two weeks:**

> *"It might be possible, however, to replace this trust with some physical assumption about the environment in which the protocol is run."*

## Key claims (with quotes)

### 1. The assumption, stated precisely, and it is weaker than unclonability

> *"Our assumption is that tamper-proof hardware exists, in the sense that (1) an honest user can construct a hardware token TF implementing any desired (poly-time) functionality F but (2) an adversary given TF can do no more than observe the input/output characteristics of this token."*

**And the honest party receiving a token from an adversary is given nothing at all:**

> *"An honest player given a token TF by an adversary has no guarantee whatsoever regarding the function F that this token implements (other than what the honest user can deduce from the input/output of this device)."*

⭐ **Note what is NOT assumed: not unclonability, not unforgeability of the physical object, not a PUF.** **Only that the internals stay opaque.** **This cluster has been asking every candidate to be unclonable; the foundational paper in the token line asks for opacity and nothing more.**

### 2. 🚨 The three arguments for hardware over a trusted string, and all three are ours

**Elimination of trust:**

> *"in theory, each user could construct the hardware token itself (or, more likely, buy a 'blank' token and program it itself) without having to rely on anyone else."*

**Reduction of trust, and this is the one that matters most to us:**

> *"under our approach each party could choose to buy pre-programmed tokens from any vendor of their choice; other parties executing the protocol do not need to approve of this choice, and can in turn buy from any vendors of their choice. This is not the case for any of the other setup assumptions... parties must agree on which CRS to use; must approve of the registration authorities used by other parties; or must be sure that other parties use signature cards produced by a trusted entity."*

⭐⭐ **That is the formal statement of the attestation-roots ruling of 7 September**, which says we design for every available hardware attestation element and that maximum versatility is the solve for vendor dependency. ⚠ **The analogy is ours, not Katz's**, and it is an analogy rather than a citation of our design: he is describing who chooses a token in a two-party protocol, not a verdict ladder over device roots. **But the structural argument is the same one, made in 2007, in the UC framework.**

**Accountability, and it is a falsifiability argument:**

> *"one could imagine independent labs demonstrating that hardware sold by some vendor is not tamper-proof, or that supposedly blank tokens contained some (hidden) embedded code."*

Against a CRS, by contrast:

> *"it seems impossible to prove that a CRS generated by some party is 'bad'."*

⭐⭐ **A hardware assumption can be publicly falsified and an issuer's honesty cannot.** **That is the same distinction claim law draws between a record and an assertion**, arriving from cryptographic foundations rather than from our own reasoning.

### 3. ⚠ The model permits the confused deputy, and this is the sharpest finding in the paper for us

**Read the assumption again: an adversary holding the token may *observe its input/output characteristics*. Choosing the inputs is not excluded; it is the whole of what a token is for.**

🚨 **So a device that signs whatever it is handed, held by an adversary, is not a violation of Katz's model. It is exactly what the model grants the holder.** **The `Fwrap` functionality makes this explicit: any party in possession may send `run` with a message of its choosing and receive the output.**

⭐ **Escalation 20 therefore has a formal home.** Android's StrongBox satisfies Katz's tamper-proof assumption essentially perfectly: the key never leaves, the internals stay opaque. **And the security property C2PA needed was never in the assumption.** **Possession of a token is authorization to invoke it, in the foundational paper of the field, in 2007.** **"Hardware key protection answered custody and never answered authorization" is not a 2026 observation about Android. It is a reading of the model everyone has been using for nineteen years.**

### 4. He says himself that the formalization may be wrong

> *"We do not claim to have found the 'right' formalization. Instead, we intend this work only to serve as an indication of what might be possible."*

⚠ **Recorded because this cluster should not cite Katz as a settled foundation.** **He offers it as a direction, and [[goyal-founding-crypto-tamper-proof-tokens-2010]] is the paper that hardens it.**

### 5. The residual trust he concedes

> *"we still assume secure channels and also secure distribution of tokens, and so trust has not been completely eliminated."*

**His answer is that a physical meeting suffices to distribute tokens and bootstrap channels.** ⚠ **In a consumer insurance deployment there is no physical meeting**, and the device reaches the claimant through retail. **The gap he concedes is wider in our setting than in his.**

## Relevance to indelible

**This is the cleanest formal precedent in the corpus for what we are arguing about device roots**, and it cuts in two directions at once.

⭐ **In our favor:** the argument that a self-chosen, vendor-heterogeneous, publicly testable hardware assumption is *better* than a single trusted issuer is not our marketing. It is the stated motivation of the paper that founded the field, and the accountability argument is a falsifiability argument of the kind claim law already prefers.

⚠ **Against us, and it is the more important half:** the model's tamper-proofness is about **opacity**, and opacity does not bound what the holder may ask the device to do. **Every capture-provenance design that binds to a device signing key inherits this**, ours included if per-capture signing ever ships. **The anchor tier does not inherit it**, because it asserts only that bytes existed and have not changed, which requires no token to refuse anything.

⛔ **What may not be said:** that tamper-proof hardware is a solved foundation, or that a hardware root removes trust. **Katz says it relocates and reduces trust and concedes what remains.**

## Open questions

1. ⭐ **Does the vendor-choice argument survive when one party is a carrier and the other is a claimant?** **Katz assumes both parties choose their own tokens freely. In insurance, the carrier will want to constrain what the claimant's device is.** **That asymmetry is not in his model and it is our actual deployment.**
2. **Is there a token model where possession is not authorization?** **That is the exact question escalation 20 raises, phrased in this literature's terms**, and it is the question to carry into [[goyal-founding-crypto-tamper-proof-tokens-2010]] and the one-time-memory line.

## Child links to follow

- **[[goyal-founding-crypto-tamper-proof-tokens-2010]].** The paper that unifies and strengthens this line, including security against a malicious token creator. **Written 12 September.**
- **[[goldwasser-kalai-rothblum-one-time-programs-2008]].** The minimal-token end of the same literature. **Written 12 September.**
- **canetti-uc-framework.** Canetti's UC framework, the setting everything here is stated in, cited throughout and not captured. **Forward reference: spawned but unwritten.**
