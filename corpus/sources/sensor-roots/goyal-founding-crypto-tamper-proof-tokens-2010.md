---
node: goyal-founding-crypto-tamper-proof-tokens-2010
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, hardware-tee, trust-in-function-not-org]
status: analyzed
title: "Founding Cryptography on Tamper-Proof Hardware Tokens (Goyal, Ishai, Sahai, Venkatesan and Wadia, TCC 2010): unconditional security from tokens, security against the party who made the token, and mass-producible hardware that needs no enrollment"
author: "Vipul Goyal, Yuval Ishai, Amit Sahai, Ramarathnam Venkatesan and Akshay Wadia (MSR India; Technion and UCLA; UCLA)"
url: https://eprint.iacr.org/2010/153.pdf
source_type: paper
date_published: 2010-02-01
date_captured: 2026-09-12
epistemic_status: "**primary, peer-reviewed, read from the full IACR ePrint version 2010/153** (29,313 words extracted with `pdftotext -layout`, which is the long version carrying the appendices rather than the TCC proceedings extract). **Read directly and in full: the abstract, Section 1's introduction and its four motivating questions, Section 1.1's three results, the footnotes defining what security against a malicious sender means here, and the `Fwrap` stateful and stateless token functionalities in Section 3.** ⚠ **NOT read line by line: the protocol constructions, the OTM and ExtOTM compilers, the resettable-security machinery, and all proofs.** ⭐ **PC-36 named this and [[katz-tamper-proof-hardware-uc-2007]] as its two most relevant papers and recorded both as obtainable rather than blocked. Correct on both counts.**"
relevance: "it is the paper that hardens Katz's proposal into foundations, and three of its properties bear directly on our problems: unconditional security with no computational assumption, explicit security against a malicious token creator, and tokens whose code is independent of anyone's input and can therefore be mass-produced without per-device enrollment."
parents: [katz-tamper-proof-hardware-uc-2007, moran-naor-tamper-evident-seals]
children: [goldwasser-kalai-rothblum-one-time-programs-2008, goldreich-ostrovsky-oblivious-ram-1996]
cite_authors: Goyal, V., Ishai, Y., Sahai, A., Venkatesan, R., & Wadia, A.
cite_year: 2010
cite_title: "Founding cryptography on tamper-proof hardware tokens"
cite_container: "Theory of Cryptography, TCC 2010 (Lecture Notes in Computer Science, Vol. 5978)"
cite_publisher: Springer
cite_volume: 5978
cite_pages: 308-326
cite_identifier: "IACR ePrint 2010/153"
cite_doi: 10.1007/978-3-642-11799-2_19
cite_type: conference
cite_status: agent-verified
cite_provenance: external
---

# Founding cryptography on tamper-proof hardware tokens

## Summary

**The unification paper.** It takes three separate lines, Goldreich and Ostrovsky's oblivious RAM, Goldwasser, Kalai and Rothblum's one-time programs, and Katz's UC results, and presents them as instances of one goal: **realizing secure computation from tamper-proof hardware tokens.** It then closes several of the feasibility questions that line left open.

**Its working definition of a token is the whole assumption, and it is deliberately plain:**

> *"Informally, a tamper-proof hardware token provides the holder of the token with black-box access to the functionality of the token."*

## Key claims (with quotes)

### 1. ⭐⭐ Unconditional security, with no computational assumption at all

> *"We show that by exchanging simple stateful hardware tokens, any functionality can be realized with unconditional security against malicious parties... This improves over previous works on UC-secure computation based on hardware tokens, which provided computational security under cryptographic assumptions."*

**The physical assumption is doing work that no computational assumption can do.** ⭐ **This is the same shape as [[moran-naor-tamper-evident-seals]], where the physical primitive buys unconditional security**, and the same shape as Rührmair's virtual proofs. **Three independent routes to the same structural result: a physical property substitutes for a hardness assumption.**

### 2. 🚨 Security against a malicious sender, meaning the party who made the token

**The prior one-time-programs work assumed an honest token creator. This does not:**

> *"in the model of [GKR08], the sender is allowed to arbitrarily specify the functionality of the one-time program, and the receiver knows nothing about this functionality... (Thus, the issue of dishonest senders does not arise in their model.) In this work, by a one-time program tolerating a malicious sender, we mean that the receiver knows some partial specification of the functionality."*

**Their motivating example is exactly right and worth keeping:**

> *"consider the goal of obfuscating a poker-playing program. The receiver of the obfuscator program would like to be assured that the sender did not violate the rules of the game (and in particular cannot bias the choice of the cards)."*

⭐⭐ **A recipient can get a real guarantee from hardware whose manufacturer is adversarial.** **That is the formal answer to the objection that consuming many vendors' attestation roots means trusting many vendors.** ⚠ **It costs something: the receiver must know a partial specification of what the token does.** **You do not get a guarantee from a black box you know nothing about; you get one from a black box whose claimed behavior you can pin down.**

### 3. ⭐⭐⭐ The tokens are input-independent and therefore mass-producible

> *"We stress that in all results below, the code of our hardware tokens is independent of all parties' inputs."*

And in their own footnote:

> *"Thus, the tokens could theoretically be 'mass-produced' before being used in any particular protocol with any particular inputs."*

🚨 **This is a route around the registrar problem, and it is the first one in this cluster that is not a workaround.** **Every PUF-sensor design in the corpus requires a per-device enrolled challenge-response database held by a verifier forever**: [[gao-puf-sensor-unreliability-2017]], [[sensopuf-2026]], [[cmos-image-sensor-puf]]. **A token-based construction requires no enrollment at all**, because the secret is created inside the token at manufacture and the protocol is per-session.

⭐ **Stated as the contrast to carry: the PUF line buys unclonability and pays with a registrar. The token line buys opacity and pays with nothing per-device.** ⚠ **And it buys a weaker thing:** a token proves a computation was performed inside it; **it does not prove anything about the physical world outside it.** **For a sensor root that gap is the whole problem.**

### 4. The stateless-token limit, which is escalation 20 in one sentence

> *"One cannot hope for security against unbounded adversaries with stateless tokens since an unbounded adversary could query the token multiple times to 'learn' the functionality it contains."*

**And in the stateless functionality itself:** *"Since the token is stateless, Pj can run M multiple times on inputs of its choice."*

⚠ **A signing key in a secure element is a stateless token.** **The holder may run it as often as they like on inputs of their choice, and the model says so plainly.** ⭐ **Combined with [[katz-tamper-proof-hardware-uc-2007]], the reading is now firm: in this literature, possession of a stateless token is unrestricted authorization to invoke it, by construction.** **Statefulness is what buys a limit, which is why one-time memories self-destruct.**

### 5. The simplest sufficient token is startlingly small

**They ask what the minimum is and answer it:** an OTM token *"stores two strings s0 and s1, and takes a single bit b as input, then outputs sb and stops working (or self-destructs),"* and they achieve their unconditional result *"using only 'bit-OTM' tokens"*, where the two strings are single bits.

⭐ **Two bits in, one bit out, once.** **That is the entire physical assumption their strongest result rests on.**

## Relevance to indelible

**Three things transfer and one warning travels with them.**

⭐ **The vendor objection has a formal answer.** Security against a malicious sender means a design can consume hardware from manufacturers it does not trust, provided the claimed behavior is pinned down well enough to be checked. **That is a stronger and more precise version of the attestation-roots position than we have been stating**, and it names the price: a partial specification of behavior, which in practice means published, testable device semantics rather than a vendor's word.

⭐⭐ **The registrar contrast is the most useful finding.** This cluster has recorded the enrolled-CRP registrar as an apparently unavoidable feature of sensor roots, and [[fisch-freund-naor-physical-zk-2014]] says no general conversion to public setup is known. **The token line simply does not have the problem**, because its security never rested on a database of per-device measurements. ⚠ **It also never claimed to sense anything**, which is why this is a contrast rather than a solution.

⚠ **The warning: none of this is about the physical world.** A token proves things about computations. **Our problem is a claim about a scene in front of a lens**, and the token literature is silent on it by construction. **Do not let the elegance of these results migrate into a sensor claim.**

## Open questions

1. ⭐⭐ **What is the sensor analogue of "the receiver knows some partial specification of the functionality"?** **If a claimant's device is the untrusted token, what is the checkable partial specification a carrier can hold it to?** **This is the most transferable open question in the paper and it is an engineering question for EE and 1B rather than a reading one.**
2. **Can a stateful token bound how often a capture device will sign?** ⚠ **Rate limiting is not the same as refusing a forged input, so this probably does not answer escalation 20.** **Worth one pass before it is discarded.**
3. **What does the unconditional result cost in practice?** **The construction uses many simple stateful tokens.** **Whether a phone can be a source of stateful single-use tokens at capture rates is unexamined here and unexamined by us.**

## Child links to follow

- **[[goldwasser-kalai-rothblum-one-time-programs-2008]].** The OTM token this paper simplifies further. **Written 12 September.**
- **goldreich-ostrovsky-oblivious-ram-1996.** Goldreich and Ostrovsky's software protection via oblivious RAM, named here as the origin of the whole line and not captured. **Forward reference: spawned but unwritten.**
