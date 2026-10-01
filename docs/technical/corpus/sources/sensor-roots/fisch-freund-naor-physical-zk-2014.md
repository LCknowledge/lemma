---
node: fisch-freund-naor-physical-zk-2014
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, unforgeability-vs-surveillance, anchor-vs-reach]
status: analyzed
title: "Physical Zero-Knowledge Proofs of Physical Properties (Fisch, Freund and Naor, CRYPTO 2014): the formal framework for proving a physical fact, and what it assumes to get there"
author: "Ben Fisch (Columbia University), Daniel Freund (Cornell University), Moni Naor (Weizmann Institute of Science)"
url: https://doi.org/10.1007/978-3-662-44381-1_18
source_type: paper
date_published: 2014-08-17
date_captured: 2026-09-11
epistemic_status: "**primary, peer-reviewed at CRYPTO, read in full from the publisher PDF supplied by the C.I.C., extracted locally with `pdftotext -layout`. The complete reference list was supplied separately as RIS and read in full.** **This node was blocked as PC-33 on 11 September because the Springer paywall and a refused Weizmann mirror left only the abstract, and the corpus forbids substituting an abstract for a source. The C.I.C. supplied the PDF the same day and the block is cleared.** **Read directly: abstract, the PhysicalZK definition and its asymmetry argument, the threat model, the Universal Composability translation and its physical-assumption caveat, the neutron radiography application, and Section 6 on public observation proofs in full.** **Not read line by line: the DNA profiling protocols in Sections 3 and 5, and Appendix A's full UC analysis.**"
relevance: "the formal foundation under the whole virtual-proofs line, and the place where public observation proofs are defined. It also states, more plainly than anything else in this cluster, that the asymmetry a physical proof rests on is access rather than secrecy, which is the distinction our architecture needs."
parents: [ruhrmair-virtual-proofs-of-reality, puf-sensor-securing-physical-measurements]
children: [gradwohl-naor-sudoku-physical-zk, moran-naor-tamper-evident-seals, glaser-barak-goldston-warhead-zk-2012, brands-chaum-distance-bounding-1993]
cite_authors: Fisch, B., Freund, D., & Naor, M.
cite_year: 2014
cite_title: Physical zero-knowledge proofs of physical properties
cite_container: Advances in Cryptology (CRYPTO 2014), Lecture Notes in Computer Science 8617
cite_publisher: Springer
cite_pages: 313-336
cite_doi: 10.1007/978-3-662-44381-1_18
cite_type: journal
cite_status: ratified
cite_provenance: external
---

# Physical Zero-Knowledge Proofs of Physical Properties

## Summary

The formal framework the virtual-proofs line sits on. **A prover convinces a verifier that a physical object has a physical property, and the verifier learns nothing else.** The paper gives *"the first paradigm for formally defining, modeling, and analyzing physical zero-knowledge (PhysicalZK) protocols, using the Universal Composability framework."*

Applications worked: **DNA profiling** and **neutron radiography for nuclear warhead verification**.

## Key claims (with quotes)

### ⭐⭐ The asymmetry is access, not secrecy

> "A physical measurement M verifies [the property], possibly requiring the assistance of a measurement device D. **Asymmetry between the prover and the verifier arises not from secret knowledge or computational power, but from access permissions to the object and measurement device.**"

**That single sentence reframes the whole cluster.** Conventional cryptography builds asymmetry from a secret one party holds. **Here it comes from who can physically touch what.** It is the formal statement of the same instinct behind Rivest's *"calling a key 'secret' does not make it so."*

### The threat model is covert adversaries, and the limit is stated rather than hidden

> "**Since a verifier might forcefully break its restricted access, the threat model we consider only addresses adversaries that avoid being caught** (similar to the covert adversary model)."

⚠ **This is a real and important limit.** The framework protects against an adversary who will not risk detection. **It does not protect against one who will simply smash the apparatus.**

### ⭐ The honest caveat on what UC proofs buy you here

> "A proof that [the hybrid model] UC-emulates FZK captures **(up to physical assumptions)** that the protocol is secure against any adversary in the real physical world **whose behavior is restricted to operations in C.**"

And in a footnote, with unusual candour for a CRYPTO paper:

> "Ideally, C should define a sufficient set of operations such that any action outside this set will either be recognized as malicious or irrelevant to the protocol. **This is not a formal mathematical notion, but a physical assumption.**"

> **The formal machinery is sound, and it terminates in an assumption about physics that mathematics does not discharge. That is the third instance in this cluster of the same shape**, after the C2PA Certificate Policy and the QKD paradox. **Here the authors say it themselves, in the paper, in a footnote.**

### ⭐⭐ Public observation proofs, and why they do not come free

Section 6 defines the analog of public-coin proofs:

> "Public-coin physical protocols are **publicly observable** in the sense that **the verifier can sit behind a glass screen throughout the protocol's execution**, sending messages to the prover, and observing the prover's physical operations. Thus, unlike general physical zero-knowledge protocols, **public observation physical zero-knowledge protocols do not rely on tamper-evident functionalities or (as heavily) on a covert threat model.**"

**⚠ And the negative result that matters most to us:**

> "In the digital setting, public-coin ZK equals private-coin ZK. **In contrast, we don't know of a general method for converting any physical zero-knowledge protocol into a public observation zero-knowledge protocol.** The known constructions... involve simulating the private-coin verifier and applying universal hash functions to its messages. **We do not know of any general analogous method for hashing physical messages.**"

### The nuclear application, and a name we have seen

Section 4 applies the framework to **"authenticating nuclear warheads without revealing"** their design, via **template matching** against a reference warhead. The reference list contains **Glaser, Barak and Goldston, *A new approach to nuclear warhead verification using a zero-knowledge protocol*, 53rd INMM Meeting, 2012.**

**Glaser and Barak are two of the eight authors of [[remote-inspection-adversary-controlled-environments-2023]].** This is the origin of that thread, eleven years earlier.

## Relevance to indelible

**1. ⭐⭐ It settles what the registrar problem actually is, and it is worse news than hoped.** Every node in this cluster hits an enrolled-CRP database, and [[ruhrmair-virtual-proofs-of-reality]] recorded the public-setup variant as the candidate escape. **This paper defines the formal version of that escape and then says no general conversion is known**, because there is no physical analogue of hashing a message.

> **So the public-setup escape is not a technique we can apply. It is a property a protocol either has by construction or does not have, and it must be designed in from the start. That is a materially different and more demanding finding than the one the cluster was carrying.**

**2. The access-not-secrecy framing is the one to adopt.** Our architecture already avoids resting on a secret: the anchor is a public record anyone can re-derive. **What we lack is a stated basis for prover-verifier asymmetry at capture time.** This paper says that basis can be **access permissions to the object and the measurement device**. ⚠ **In insurance the claimant has full access to both**, which is exactly why our case is hard, and now we can say so in the field's own vocabulary rather than ours.

**3. ⚠ The covert-adversary limit is the sharpest constraint yet found on the whole direction.** PhysicalZK protects against a prover who will not risk being caught. **An insurance claimant filing a fraudulent claim is, by definition, already willing to be caught doing something.** **Whether the covert model fits our adversary is now an open question that must be answered before any sensor-root design rests on this framework**, and it is not a detail.

**4. It supplies the formal vocabulary the cluster needs to be taken seriously.** Universal Composability, covert adversaries, public observation, physical assumptions as an explicit residual. **Any design we produce will be read by people who know these terms, and a design that does not state its physical assumption set C will be dismissed.**

**5. And the honesty floor is in it.** The footnote conceding that the operation set is *"not a formal mathematical notion, but a physical assumption"* is precisely the discipline claim law demands of us. **Two of the field's most careful authors, at its best venue, drawing the line between what the proof covers and what it assumes.** That is worth copying and worth citing when we draw the same line.

## Open questions

1. **⭐ Does the covert-adversary model fit an insurance claimant?** **The most consequential open question this cluster now holds.** If it does not, a large part of the PhysicalZK literature does not apply to us, and that should be established early rather than discovered late.
2. **Is there a physical analogue of hashing a message?** The authors say they know of none. **If one existed, private-setup physical proofs could be converted to public-setup ones, and the registrar problem would dissolve.** Eleven years have passed and it is worth a forward search.
3. **What operation set C would a capture protocol need to assume?** Writing that down honestly is a concrete design task and it would expose immediately whether a sensor root is plausible.
4. **What did the tamper-evident-seal and tamper-proof-token literature achieve?** Moran and Naor, Katz, Goyal et al., Goldwasser et al. on one-time programs. **An entire formal literature on building cryptography from physical assumptions, and this corpus holds none of it.**

## Child links to follow

- ⭐ **Glaser, Barak & Goldston (2012)**, nuclear warhead verification by zero-knowledge protocol. **The origin of the thread that reaches [[remote-inspection-adversary-controlled-environments-2023]].**
- **Gradwohl, Naor, Pinkas & Rothblum**, physical zero-knowledge for Sudoku. The accessible precursor.
- **Moran & Naor**, *Basing cryptographic protocols on tamper-evident seals* (ICALP 2005) and *Polling with physical envelopes* (EUROCRYPT 2006).
- **Brzuska, Fischlin, Schroder & Katzenbeisser**, *Physically uncloneable functions in the universal composition framework* (CRYPTO 2011). **PUFs inside UC, which is the formal bridge between this paper and the PUF nodes.**
- **Brands & Chaum**, *Distance-bounding protocols* (EUROCRYPT 1993). **RF-6 already names distance bounding as the missing import; it is in this paper's reference list.**
- **Goyal, Ishai, Sahai, Venkatesan & Wadia**, *Founding cryptography on tamper-proof hardware tokens* (TCC 2010), and **Katz** (EUROCRYPT 2007).
