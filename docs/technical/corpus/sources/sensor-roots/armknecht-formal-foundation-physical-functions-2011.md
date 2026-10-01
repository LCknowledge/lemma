---
node: armknecht-formal-foundation-physical-functions-2011
cluster: sensor-roots
themes: [formal-models, puf-limits, adversary-models, sensor-roots]
status: analyzed
title: "Armknecht, Maes, Sadeghi, Standaert and Wachsmann, A Formal Foundation for the Security Features of Physical Functions (IEEE S&P 2011): the other 2011 formalization, and it explicitly deprecates the one adversary model that matches our deployment"
author: "Frederik Armknecht, Roel Maes, Ahmad-Reza Sadeghi, François-Xavier Standaert, Christian Wachsmann"
url: https://www.ieee-security.org/TC/SP2011/PAPERS/2011/paper025.pdf
source_type: academic
date_published: 2011-05-22
date_captured: 2026-09-13
epistemic_status: "**Read in full from the IEEE Security and Privacy conference's own open proceedings copy**, fetched and extracted locally with `pdftotext -enc UTF-8`. **Not from a summarizer, not from a repository mirror.** ⚠ **The figures and the formal experiment diagrams do not survive text extraction, so the security experiments are read through their surrounding definitions and prose rather than through the figures themselves.** **Every quotation below was verified present in the extracted text.**"
relevance: "PTM-7 asked what the other 2011 attempt to formalize PUFs guarantees, read against Brzuska et al. for where they disagree. They disagree on exactly the point this organization keeps arriving at from other directions: whether to model an adversary with unrestricted access to the device. Armknecht et al. argue that modeling one is unrealistic. In insurance the claimant owns the phone, so it is the normal case."
parents: [brzuska-pufs-universal-composition-2011]
children: []
cite_authors: "Armknecht, F., Maes, R., Sadeghi, A.-R., Standaert, F.-X., & Wachsmann, C."
cite_year: 2011
cite_title: "A formal foundation for the security features of physical functions"
cite_container: "2011 IEEE Symposium on Security and Privacy"
cite_pages: "397-412"
cite_type: conference-paper
cite_status: agent-verified
cite_provenance: external
---

# A Formal Foundation for the Security Features of Physical Functions

## Summary

**The paper's own framing of why it exists, verbatim:** *"currently only rudimentary security models for PUFs exist, limiting the confidence in the security claims of PUF-based security primitives."* It formalizes three properties and states it *"requires as little as possible from the physics"*: **robustness (generation of stable answers), unclonability (not provided by algorithmic solutions), and unpredictability.**

🚨 **The finding that matters to us is not in the definitions. It is in what the authors rule OUT of the model.**

---

## 1. The field deprecates our adversary, explicitly and in writing

**Armknecht et al. criticize Rührmair et al.'s definition for granting the adversary an oracle with free access to the PUF. Verbatim:**

> It is argued that this oracle is introduced to circumvent any kind of practical access restriction to the PUF. However, if a PUF-based system is secured against any attacks possible "by the current state of technology", the access to such an oracle provides an unrealistic advantage to the adversary, which weakens the proposed definition.

🚨🚨 **Read that against our deployment. The claimant owns the phone.** **Unrestricted access to the device is not an "unrealistic advantage" in an insurance claim; it is the baseline condition.** ⭐⭐⭐ **The 2011 formal foundation of this field treats the adversary we actually face as an artifact that weakens a definition.**

⭐⭐ **This is the same structural finding this corpus reached from two other directions and it is now three-sided.** [[katz-tamper-proof-hardware-2007]] and Goyal et al. grant the token holder free invocation **by construction**. Fisch, Freund and Naor restrict to **covert** adversaries. **Armknecht et al. go further and argue the unrestricted-access adversary should not be modeled at all.** ⛔ **No paper in this corpus models a possessing adversary who both invokes freely and tampers, which is exactly a rooted phone in a claimant's hands.**

---

## 2. Unclonability is defined to exclude mathematical clones, and that is a large carve-out

**Verbatim:**

> We stress that we consider only clones on the physical level and exclude mathematical clones.

🚨 **A physical function can therefore satisfy this paper's unclonability definition while being completely broken by a model.** ⭐ **That is not hypothetical for us:** [[yamada-cis-puf-modeling-attacks-2021]] breaks the CMOS image sensor PUF by **modeling**, and the break gets stronger as the pixel array grows. **Under this definition that PUF remains formally unclonable.**

⛔ **Consequence, and it is a drafting rule rather than an opinion: "physically unclonable" is a term of art that does not mean "cannot be predicted."** **No artifact of ours may use unclonability to imply unpredictability, and the two are separately defined properties in this paper for exactly that reason.**

**The paper splits unclonability into existential and selective**, on an explicit analogy to the security notions for digital signatures and MACs, where selective gives the adversary a target system to clone and existential lets the adversary pick.

---

## 3. Tamper-evidence has no experimental basis, stated twice

**On Guajardo et al.'s assumptions, verbatim:**

> It can be argued that some of the assumptions made in this description do not have a solid experimental basis, in particular regarding the tamper-evidence assumption, which has not been tested in practice for any of the intrinsic PUF proposals.

**And again a few paragraphs later:** *"We already pointed out the lack of experimental evidence for tamper-evidence of intrinsic PUFs in practice, and the same argument applies to this definition."*

⚠ **This is directly load-bearing for the sensor-roots direction.** **Tamper-evidence is the property that would let a sensor root detect an adversary in possession**, and the 2011 formalization says it was assumed rather than demonstrated for every intrinsic PUF proposal. ⛔ **No artifact may describe a silicon PUF as tamper-evident on the strength of this literature.** ⭐ **Pappu's optical PUF is the exception the paper names as actually demonstrated, and optical PUFs are the construction the paper also describes as impractical for cryptographic use.**

---

## 4. Robustness costs entropy, and the paper quantifies it

**Robustness is defined as reconstructability:** *"the property that former outputs of a PF system can be reconstructed at a later time"*, measured as *"the probability that an output generated by Extract in reconstruction mode matches the output generated earlier by Extract in setup mode."*

🚨 **The worked SRAM example is the number to keep.** A 255-bit response carries roughly **204 bits of min-entropy**. After the fuzzy extractor publishes helper data, *"the effective uncertainty of the adversary about z is at most 13 bits"*, estimated at **10.4 bits**. The authors' own words:

> This is a significant reduction, which illustrates the cost we have to pay for achieving high robustness.

⭐⭐ **204 bits of physical entropy becomes about 10 bits of usable unpredictability, and the loss is the price of making a noisy physical measurement behave like a function.** ⚠ **Read this beside [[sensopuf-2026]]'s three-bits-in-128 margin between adjacent levels: both are the same tax, that a physical quantity has to be quantized coarsely enough to be stable, and both bound how much a sensor root can ever carry.**

---

## 5. Terminology the paper says the field gets wrong

⚠ **"Strong" and "weak" PUF do not mean what a cryptographer would assume.** Verbatim: *"the terms weak and strong PUFs are confusing w.r.t. the classical cryptographic notions of weak and strong pseudorandom functions, where weak and strong do not refer to an amount of CRPs but to the ability of the adversary to select his queries adaptively."*

⭐ **Per the C.I.C.'s standing ruling that the literature's citable terminology prevails, this is a case where the literature itself flags its own term as a collision.** **If we ever use strong or weak PUF in an artifact, the sense has to be stated.**

---

## 6. What this does not settle

*   ⛔ **Whether Brzuska et al. and Armknecht et al. can be reconciled.** **They were concurrent, and this paper cites the other.** **Read together they disagree on the adversary's access, which is the question our deployment turns on, and no later paper in this corpus resolves it.**
*   ⛔ **Whether any of this reaches a sensor rather than an identifier.** **The paper is about PUFs as identity primitives. PTM-11 asks a different question.**
*   ⚠ **The formal experiment figures were not read**, only the definitions and prose around them.

## Connections

- **[[brzuska-pufs-universal-composition-2011]]**, the concurrent formalization. **The disagreement over adversary access is the point of contact.**
- **[[yamada-cis-puf-modeling-attacks-2021]]**, a successful modeling attack, which this paper's unclonability definition does not cover.
- **[[sensopuf-2026]]**, whose stability margin is the same robustness-versus-entropy tax measured on a different axis.
- **Escalation 20**, which this node strengthens from a third independent direction.
