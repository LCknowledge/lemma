---
node: qkd-security-paradox-szymanski-2026
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, hardware-tee, verification-rnd, decentralized-substrate]
status: analyzed
title: "The Quantum Security Paradox (Szymanski, IEEE CCNC 2026): a physics-based security proof whose assumptions the deployment cannot satisfy"
author: "Ted H. Szymanski, Professor Emeritus, Department of Electrical and Computer Engineering, McMaster University, Canada"
url: https://doi.org/10.1109/CCNC65079.2026.11366320
source_type: paper
date_published: 2026-01-01
date_captured: 2026-09-10
epistemic_status: "**peer-reviewed conference paper, IEEE Consumer Communications and Networking Conference 2026, read from the version of record supplied by the C.I.C.** and extracted locally with `pdftotext -layout`. **Read directly: the abstract, the introduction, the Quantum Security Paradox section, Table I of QKD drawbacks in full, the BB84 and ETSI assumption analysis with Lemmas 1 and 2, and the insider-attack and backdoor section.** **Not read line by line: the Det-IIoT architecture proposal in the later sections**, which is the author's own constructive answer and is adjacent to our interest rather than on it. **Table I's first five rows are the US-NSA's stated positions as the author reproduces them, not the author's own claims**, and the node marks which is which."
relevance: "read for the quantum thread, and it turned out to be the clearest statement in the corpus of the failure mode our own sensor-roots work is most exposed to: a security argument that is mathematically sound and whose physical premises the deployment does not meet."
parents: []
children: [nsa-qkd-position-statement]
cite_authors: Szymanski, T. H.
cite_year: 2026
cite_title: A cybersecurity paradox on quantum key distribution (QKD) and a deterministic industrial Internet of Things (IIoT) with AI-based zero trust
cite_container: 2026 IEEE 23rd Consumer Communications and Networking Conference (CCNC)
cite_publisher: Institute of Electrical and Electronics Engineers
cite_doi: 10.1109/CCNC65079.2026.11366320
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# The Quantum Security Paradox

## Summary

Quantum Key Distribution is proved unconditionally secure by the laws of physics. Security agencies say it is weak in practice. **Both are correct, and the paper's contribution is explaining why that is not a contradiction.**

> "the paradox is caused by the **two sets of incompatible assumptions**: (i) Ideal QKD assumptions (with zero information leakage), versus (ii) Practical US-NSA assumptions (with information leakage)."

**The proofs are sound. Their premises are not satisfied by anything anyone has built.**

## Key claims (with quotes)

### ⭐⭐⭐ The sentence to carry out of this paper

From Table I, reproducing the **US-NSA's** stated position:

> "The actual security provided by a QKD system is **not the theoretical unconditional security from the laws of physics**, but rather **the more limited security that can be achieved by hardware and engineering designs.** The tolerance for design errors is **orders of magnitude smaller** than for traditional systems."

**A national security agency, about a physics-grounded security claim, saying that physics bounds the ideal and engineering determines the reality.**

### The assumption that fails, traced to the protocol text

The author shows by implication that BB84 and the ETSI specifications **assume ideal nodes with zero information leakage**:

> "**Lemma 1:** BB84 explicitly assumes only authorized traffic between Alice and Bob exists. As a consequence, ideal QKD nodes have **full immunity to classical insider and outsider attacks that leak information.**"

Two ETSI assumptions do the same work: that data interfaces leak nothing to an adversary, and that adversaries cannot access those interfaces. **The first eliminates insider leakage by assumption, the second eliminates outsider leakage by assumption.** Neither is an engineering guarantee.

### The drawbacks, five from the NSA and two from the author

**NSA positions as reproduced:**

1. **"QKD cannot authenticate the source."** Authentication still requires pre-shared keys or post-quantum cryptography.
2. QKD needs special-purpose physical-layer equipment: dedicated fiber or satellite links.
3. **"QKD requires trusted relays, which increases costs and security risks from insider cyber-attacks. This prospect eliminates many use-cases of QKD."**
4. The engineering-versus-physics point quoted above.
5. Denial of service is a significant risk, and photon-number-splitting is a live attack.

**The author's two additions:**

6. **Global-scale QKD "requires millions of trusted computers" that must all leak zero secret information.**
7. **"Most Nation-States have laws requiring that telecommunication equipment has backdoors"**, so global-scale QKD is exposed to targeted and global surveillance.

### ⚠ The supply chain is inside the trust boundary

> "a typical IC may contain up to 5 trillion transistors. ICs may be **designed in one country, and fabricated by trusted contractors in another.**"

Citing Intel's *Supply Chain Threats Against Integrated Circuits*: malicious hardware, software or firmware can be inserted at the **"conceptual, design, integration, fabrication, testing, provisioning and deployment"** stages.

## Relevance to indelible

**1. ⭐⭐⭐ This is the failure mode our own sensor-roots work is most exposed to, described by somebody else about somebody else's technology.** The corpus already holds the same shape twice: **C2PA Assurance Level 2** verifies the device at enrollment and assumes it stays trustworthy at signing, which Buchanan falsified; **Google's rebuttal** that keys cannot be extracted is true and answers the wrong question. **This paper is the third instance and the cleanest, because the proof being undermined is a proof from physics rather than from computational hardness.**

> **The pattern, now three for three: the mathematics is sound, the physical premise is not met by the deployment, and the gap between them is where the attacker lives. A sensor-root design will produce a proof of exactly this kind, and it will be judged on its premises rather than its theorem.**

**2. ⚠ It aims directly at a sentence we might be tempted to write.** If a sensor root ever works, the phrasing within reach is *guaranteed by the laws of physics*. **The NSA's formulation is the correction, pre-emptively: what you get is the security achievable by hardware and engineering design, and the tolerance for design error is orders of magnitude smaller.** That belongs in RF-4 and RF-6 as a stated limit, and it is consistent with what both already say.

**3. "QKD cannot authenticate the source" is the same boundary we draw.** A physics-grounded mechanism that distributes keys does not establish who sent anything. **Physics-grounded does not mean question-answering**, and it is useful to have an independent field learning that lesson in public.

**4. 🚨 The fabrication supply chain must be in any sensor-root threat model from the first day.** A PUF's security rests on manufacturing randomness that the fab produces and could in principle characterize. **[[cmos-image-sensor-puf]] requires a sensor vendor to add a bypass transistor, and its node already records that fabrication is a partnership question.** This paper makes it a security question as well. **Any claim that a sensor root removes trusted parties has to say what it assumes about the foundry.**

**5. It is not an argument against physics-based approaches and must not be used as one.** The author's conclusion is that unconditional security **"requires complimentary methods to ensure zero information leakage in the classical network"**, and he proposes an architecture to supply them. **The lesson is about premises, not about abandoning the direction.**

## Open questions

1. **Does the NSA have an equivalent published position on sensor-level or PUF-based attestation?** The QKD position is unusually direct and the same office may have said something about hardware roots of trust. **Worth one check.**
2. **What is the analogue of "zero information leakage" for a sensor root?** For QKD it is the classical channel. **For an in-sensor PUF it is probably the readout path and the enrollment interface**, and naming it precisely is a design task rather than a research one.
3. **How does a foundry-level adversary change the PUF story?** The PUF literature treats manufacturing variation as unpredictable to everyone including the manufacturer. **Whether that survives a characterizing foundry is not settled in anything this corpus holds.**
4. Is the author's Det-IIoT proposal relevant to us at all, or is it an industrial-networking answer to an industrial-networking problem? **Not read, so not judged.**

## Child links to follow

- **The US-NSA's own QKD position statement**, cited here as reference [12] and reproduced rather than read at source. **Reading it directly would let us quote the engineering-versus-physics line from the primary.**
- **Intel, *Supply Chain Threats Against Integrated Circuits***, for the fabrication threat model.
- **Fisch, Freund and Naor, physical zero-knowledge**, and **Rührmair's virtual proofs**, which are the same question asked constructively rather than critically.
