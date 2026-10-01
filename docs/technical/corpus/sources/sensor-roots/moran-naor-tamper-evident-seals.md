---
node: moran-naor-tamper-evident-seals
cluster: sensor-roots
themes: [threat-models, verification-rnd, sensor-root-of-trust, anchor-vs-reach]
status: analyzed
title: "Basing Cryptographic Protocols on Tamper-Evident Seals (Moran and Naor, ICALP 2005, read in the 2010 journal version): relax impregnable to detectable, and a whole cryptography follows. The entry point to PC-36's literature on what a physical assumption buys you"
author: "Tal Moran and Moni Naor (Weizmann Institute of Science; Harvard)"
url: https://talmoran.net/papers/MN10-tamper-evident-full.pdf
source_type: paper
date_published: 2005-07-11
date_captured: 2026-09-12
epistemic_status: "**primary, peer-reviewed, read from the authors' own full journal version** (talmoran.net, 569,830 bytes, extracted with pdftotext -layout at 24,543 words). ⚠ **This is the extended 2010 Theoretical Computer Science version, not the ICALP 2005 conference paper**; the two were not diffed and the node cites the version actually read. **Read directly: the abstract, the full introduction including the sealed-envelope, locked-box and scratch-off-card models, the insufficiency argument for naive sealed envelopes, and the statement of which primitives are achievable.** ⚠ **NOT read: the three model definitions in formal detail, the protocol constructions, the separation proofs, or the coin-flipping bias analysis.** ⚠⚠ **PC-36 NAMES SIX PAPERS AND THIS IS ONE OF THEM.** ✅ **UPDATED 12 September 2026: the other five have now been obtained and read, and each has its own node.** [[katz-tamper-proof-hardware-uc-2007]], [[goyal-founding-crypto-tamper-proof-tokens-2010]], [[goldwasser-kalai-rothblum-one-time-programs-2008]], [[gennaro-algorithmic-tamper-proof-2004]] and [[moran-naor-polling-physical-envelopes-2006]]. **PC-36 is closed and its row is struck.** ⚠ **This line previously read that the five were unread; it is corrected rather than deleted, because the node's claim about its own scope changed and a reader should see that it did.**"
relevance: "the entry point to the literature PC-36 flagged, which asks what a physical assumption buys you cryptographically. Its central move, relaxing impregnability to detectability, is the same move our own architecture makes and we had not seen it named."
parents: [fisch-freund-naor-physical-zk-2014, brzuska-pufs-universal-composition-2011]
children: [katz-tamper-proof-hardware-uc-2007, goldwasser-kalai-rothblum-one-time-programs-2008, goyal-founding-crypto-tamper-proof-tokens-2010, gennaro-algorithmic-tamper-proof-2004, moran-naor-polling-physical-envelopes-2006]
cite_authors: Moran, T., & Naor, M.
cite_year: 2010
cite_title: Basing cryptographic protocols on tamper-evident seals
cite_container: Theoretical Computer Science (extended version of ICALP 2005)
cite_publisher: Elsevier
cite_type: journal
cite_status: ratified
cite_provenance: external
---

# Basing Cryptographic Protocols on Tamper-Evident Seals

## Summary

**Cryptography textbooks illustrate bit commitment with a sealed envelope and encryption with a locked box.** Moran and Naor ask what happens if you take the illustration literally, **and immediately hit the problem: a real envelope can be torn open.**

⭐ **Their move is to stop asking for impregnability and ask only for detectability.**

> *"We relax the security properties usually required from locked boxes... and require only that **a broken lock or torn envelope be identifiable to the original sender**. Unlike the completely impregnable locked box, **this functionality may be achievable in real life**."*

**On that weaker assumption they build oblivious transfer, bit commitment and coin flipping.**

## Key claims (with quotes)

### 1. ⭐⭐ Why the naive physical illustration fails

> *"a physical 'sealed envelope', used in the simple manner described, **is insufficient for bit-commitment: Bob can always tear open the envelope before Alice officially allows him to do so.** Even a locked box is unlikely to suffice; many protocols based on bit-commitment remain secure only if no adversary can ever open the box without a key."*

**And the weaker thing that is actually available:** *"an adversary may be able to tear open the envelope **but Alice will be able to recognize this when she sees the envelope again**."*

### 2. The physical instances are ordinary

**Tamper-evident seals** *"are used widely, from containers for food and medicines to high-security government applications."* ⭐ **And the scratch-off card**, where *"the text under the opaque coating cannot be read without scratching off the coating, but it is immediately evident that this has been done."*

### 3. What the assumption buys

**Three variations of tamper-evident seals**, and *"under some conditions they can be used to implement **oblivious transfer, bit-commitment and coin flipping**. We also show **a separation between the three models**."*

⭐ **The reach of that is large:** *"Oblivious transfer is sufficient by itself for secure function evaluation without additional complexity assumptions. Oblivious transfer implies bit-commitment, which in turn implies zero-knowledge proofs for any language in NP and (weakly-fair) coin flipping."*

**A concrete result:** *"a strongly-fair coin flipping protocol with bias bounded by O(1/r)"*, which was *"a stepping stone towards achieving such a protocol in the standard model."*

### 4. ⚠ The five papers in PC-36 that were NOT read

**Enumerated, unobtained, unread:**

- **Moran and Naor**, *Polling with physical envelopes*, EUROCRYPT 2006
- **Katz**, *Universally composable multi-party computation using tamper-proof hardware*, EUROCRYPT 2007
- **Goldwasser, Kalai and Rothblum**, *One-time programs*, CRYPTO 2008
- **Goyal, Ishai, Sahai, Venkatesan and Wadia**, *Founding cryptography on tamper-proof hardware tokens*, TCC 2010
- **Gennaro, Lysyanskaya, Malkin, Micali and Rabin**, *Algorithmic tamper-proof security*, TCC 2004

## Relevance to indelible

**All analysis in this section is 1G's.**

### ⭐⭐⭐ Their central move is our central move, and we had not seen it named

**Relax impregnable to detectable.** ⭐ **That is exactly what our architecture does.** **We do not prevent anyone from altering a file. We make alteration detectable, by anchoring a hash that stops matching.** **An anchor is a tamper-evident seal over bytes.**

⭐⭐ **Naming it that way is useful in two directions.** **It puts our design inside a formal literature with twenty years of results, rather than leaving it as an engineering choice.** **And it explains, in one sentence, why we do not claim to prevent anything: the primitive we built is evidentiary, not preventive, by construction.**

⚠ **The limits travel with it.** **Their tamper-evidence is about a container the sender gets back and inspects.** **Ours is about a record a third party checks.** **The analogy is structural and the threat models differ**, and the formal results do not transfer without doing that work.

### ⭐ It also sharpens the relationship to the rest of this cluster

**The sensor-roots dive has spent two days on unclonability, which is a preventive property: the adversary cannot make a copy.** ⭐ **This literature says a weaker, cheaper, more realistic property is enough for a surprising amount**, including oblivious transfer, which suffices for secure function evaluation.

⚠ **That is worth holding when the design conversation eventually happens.** **The cluster's candidate mechanisms have all been asked to be unclonable, and nobody has asked what could be built if they only had to be tamper-evident.** **1G is not proposing an answer** per the standing method ruling; **recording that the question has not been asked is a different act from answering it.**

### What this does not give us

⚠ **Nothing here concerns sensing, imaging or capture.** **These are two-party cryptographic protocols using physical containers.** ⭐ **Their value to us is conceptual vocabulary and a formal home for a design property we already have, not a mechanism we could adopt.**

## Open questions

1. ⛔ **What do the other five PC-36 papers establish?** **Not obtained.** ⚠ **The tracker row for PC-36 remains OPEN and says one of six was read.** **Katz 2007 and Goyal et al. 2010 are the two most relevant, because both concern tamper-proof hardware tokens rather than containers.**
2. ⭐ **What could be built from a merely tamper-evident sensor rather than an unclonable one?** **The question this node raises and does not answer.**
3. **Does the ICALP 2005 conference version differ materially from the 2010 journal version?** ⚠ **Not diffed.**

## Child links to follow

- ✅ **All five are now written, 12 September 2026, each read in full.** [[katz-tamper-proof-hardware-uc-2007]] · [[goyal-founding-crypto-tamper-proof-tokens-2010]] · [[goldwasser-kalai-rothblum-one-time-programs-2008]] · [[gennaro-algorithmic-tamper-proof-2004]] · [[moran-naor-polling-physical-envelopes-2006]]. **PC-36 is closed.**

  ⚠ **Three of these were forward-referenced here under slugs that differ from the ones the nodes actually carry**, `katz-uc-tamper-proof-hardware-2007`, `goyal-tamper-proof-hardware-tokens-2010` and `moran-naor-physical-envelopes-2006`. **The real node IDs are authoritative and the references above are corrected to them.** ⭐ **The lesson is small and worth keeping: check a parent's forward references before naming a new node**, because a guessed slug that nobody reconciles becomes a link to a file that will never exist.

  ⭐⭐ **What the five together establish, and it is more than the sum of them.** **This node's own move, relaxing impregnable to detectable, turns out to be the field's general direction rather than an outlier.** **Goldwasser, Kalai and Rothblum reduce the physical requirement to one monotonic bit; Goyal et al. reach unconditional security from two-bit tokens; Gennaro et al. prove a self-destruct is *necessary*, which is what wires detection to a consequence; and the polling paper carries unconditional UC security on nothing but a sealed envelope.** 🚨 **The cluster opened by asking whether a sensor can be made unclonable. The formal literature's own answer is that unclonability is not where the results come from.**
