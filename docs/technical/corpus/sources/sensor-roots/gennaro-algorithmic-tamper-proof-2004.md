---
node: gennaro-algorithmic-tamper-proof-2004
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, hardware-tee]
status: analyzed
title: "Algorithmic Tamper-Proof (ATP) Security (Gennaro, Lysyanskaya, Malkin, Micali and Rabin, TCC 2004): security against an adversary who modifies the key is impossible in general, and the two additions that make it possible are a self-destruct and one shared public parameter"
author: "Rosario Gennaro, Anna Lysyanskaya, Tal Malkin, Silvio Micali and Tal Rabin (IBM T.J. Watson; Brown; Columbia; MIT)"
url: https://cs.brown.edu/people/alysyans/papers/glmmr04.pdf
source_type: paper
date_published: 2004-02-19
date_captured: 2026-09-12
epistemic_status: "**primary, peer-reviewed, read from the author-hosted PDF on Anna Lysyanskaya's Brown University page** (9,783 words extracted with `pdftotext -layout`). **Read directly and in full: the abstract, Section 1's motivation and the read-proof versus tamper-proof decomposition, the statement of the general impossibility result, the necessity and sufficiency of the two model additions, the interpretation paragraph on where the trusted component has to sit, and the restricted-tampering discussion.** ⚠ **NOT read line by line: the ATP definitions in Section 2, the constructions, and the proofs.** ⚠ **Two failed retrievals preceded this one**, a Brown research-repository path and a Semantic Scholar page that returned nothing; **the third search found the author's own copy.** ⭐ **The cluster's standing rule held again: two failed searches are not evidence of absence.**"
relevance: "it is the only paper in this cluster whose adversary does what an insurance claimant does, which is hold the device and change what is inside it. Its impossibility result and its two necessary additions bear directly on what a capture device could ever prove while in the hands of the person whose claim depends on the answer."
parents: [moran-naor-tamper-evident-seals, katz-tamper-proof-hardware-uc-2007]
children: [ishai-sadeghi-wagner-private-circuits-2003, boneh-demillo-lipton-fault-analysis]
cite_authors: Gennaro, R., Lysyanskaya, A., Malkin, T., Micali, S., & Rabin, T.
cite_year: 2004
cite_title: "Algorithmic tamper-proof (ATP) security: Theoretical foundations for security against hardware tampering"
cite_container: "Theory of Cryptography, TCC 2004 (Lecture Notes in Computer Science, Vol. 2951)"
cite_publisher: Springer
cite_volume: 2951
cite_pages: 258-277
cite_doi: 10.1007/978-3-540-24638-1_15
cite_type: conference
cite_status: agent-verified
cite_provenance: external
---

# Algorithmic tamper-proof (ATP) security

## Summary

**The paper that separates two things everybody else bundles.** The "secure hardware" assumption, they observe, is really two assumptions:

> *"(1) Read-proof hardware; that is, hardware that prevents an enemy from reading anything about the data stored within it; and (2) Tamper-proof hardware; that is, hardware that prevents an enemy from changing anything in the data stored within it."*

**They then ask what survives when the second one fails**, giving the adversary the power to apply any feasible function f to the secret key and run the device on the modified key. **The general answer is nothing**, and the paper is about the minimum needed to recover security.

## Key claims (with quotes)

### 1. 🚨 The impossibility, and then the exact price of escaping it

> *"We prove that in the most general setting it is impossible to achieve this strong notion of security. We then show minimal additions to the model, which are needed in order to obtain provable security."*

**The two additions, stated as an equivalence:**

> *"We show that ATP security in the above model can be achieved iff the device is enhanced with: (1) a self-destructing capability, and (2) some hardwired data (public parameter) which is produced by a separate server that cannot be tampered with."*

**And what each one is load-bearing against:**

> *"without (1), any cryptographic algorithm can be completely broken by a memory tampering attack, and... without (2), there are signature and encryption schemes that cannot be implemented securely in the face of a tampering attack."*

⭐⭐ **Self-destruct is necessary, not optional.** **That is the sharpest available answer to the question [[moran-naor-tamper-evident-seals]] left open and PC-36 carried forward: what can be built from merely tamper-EVIDENT hardware rather than tamper-proof hardware?** **Detection alone is not enough. Detection must be wired to a consequence**, and in this model the only consequence strong enough is the device refusing to continue.

### 2. ⭐⭐⭐ The trusted component is needed once, globally, not once per device

**This is the most important paragraph in the paper for this cluster, and it is their own interpretation rather than ours:**

> *"to achieve general ATP for cryptographic schemes (e.g., signature or decryption), we do need a component which is both read-proof and tamper-proof (the memory of the server used for condition 2). However, this component need not be part of every device instantiating the scheme, as assumed in traditional models... Rather, it is sufficient to have one such component, used only at setup time, in order to provide algorithmic tamper-proof security for all instantiations of the scheme on different devices."*

🚨 **Compare the registrar this cluster keeps meeting.** **The PUF-sensor line needs a verifier holding per-device enrolled challenge-response pairs, permanently**: [[gao-puf-sensor-unreliability-2017]], [[sensopuf-2026]], [[cmos-image-sensor-puf]]. **ATP needs one untamperable setup, once, shared by every device ever made.**

⭐ **Those are different orders of trust and the corpus has been treating them as one problem.** **A single public parameter shared across all devices is close to what a public ledger already is**, and it is the shape our own architecture has: no per-device secret held by anyone, one public thing everybody can read. ⚠ **The analogy is ours and should not be pushed**: their public parameter is produced by a trusted server and ours is a public record with no issuer. **The point is the order of magnitude of trust, not an equivalence.**

### 3. Restricted tampering gets you security without either addition

> *"we show how to achieve ATP security when the adversary is limited to choosing functions f from some restricted, yet useful, classes of functions... they address precisely such classes of functions that were successfully used"* in practice, naming differential fault analysis.

⚠ **Recorded with its limit attached.** **This is the good news only if the adversary's tampering really is restricted**, and the paper is careful that the restriction is an empirical claim about known attacks rather than a structural guarantee.

## Relevance to indelible

⭐⭐⭐ **This is the closest adversary match in the whole tamper-proof-hardware literature to ours.** [[ruhrmair-virtual-proofs-of-reality]] hands the prover the hardware and is about proving physical facts. **This paper hands the adversary the key and is about what a device can still do correctly.** **In insurance the claimant owns the phone and has both powers.**

🚨 **The finding that matters for escalation 20.** **Buchanan's Android attack is root-by-exploit, which is not key extraction and not key modification: it is unrestricted invocation of an intact key.** ⭐ **So it sits outside this paper's model, and that is informative rather than a gap.** **Gennaro et al. assume the adversary changes the key and cannot invoke it freely; Katz and Goyal assume the adversary invokes freely and cannot change anything.** ⚠ **A rooted phone in a claimant's hands is both adversaries at once, and this corpus holds no paper that models both together.** **That is a genuine hole in the literature and it is exactly our deployment.**

⭐ **What may be said, carefully:** the formal literature establishes that a device in a tampering adversary's hands needs a self-destruct and one shared public setup to prove anything at all. **Our anchor tier needs neither**, because it never asks the device to hold a secret or to attest anything: **it asserts that bytes existed at a time and are unchanged, which no amount of device tampering retroactively alters.** **That is a real and defensible separation and it is the same one [[sensopuf-2026]] and Vronicle each produce from their own direction.**

⛔ **What may not be said:** that our capture path is tamper-resistant, or that device compromise is handled. **It is not handled. It is routed around, at the cost of the narrower claim**, and the narrower claim is the honest one.

## Open questions

1. 🚨 **Is there any work modelling an adversary who both tampers with the key and invokes it freely?** **Neither this line nor the token line does, and a rooted device in the owner's hands is both.** **This is a specific, answerable literature question and it belongs to the threat-model mapping.** **Raised here and parked rather than chased, per the frozen-queue ruling.**
2. ⭐ **What is our self-destruct?** **If detection must be wired to a consequence, and a capture client detects a compromised environment, what does it do?** **ADR-008's fail-closed verdict ladder is the nearest thing we have and it acts at verification rather than at capture.** **A question for 1D and 1A.**
3. **Does the once-globally public parameter result have a real analogue in a ledger anchor?** ⚠ **1G is not asserting one.** **It is the kind of claim that would need a cryptographer to check before it appeared anywhere outside this corpus.**

## Child links to follow

- **ishai-sadeghi-wagner-private-circuits-2003.** The private-circuits line on tampering, adjacent and uncaptured. **Forward reference: spawned but unwritten.**
- **boneh-demillo-lipton-fault-analysis.** The original fault-analysis attack that motivates the restricted-tampering results here. **Forward reference: spawned but unwritten.**
