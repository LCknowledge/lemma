---
node: interpares2-glossary-2008
cluster: blockchain-recordkeeping
themes: [archival-science, anchor-vs-reach, claim-law, vocabulary, indelible-positioning]
status: analyzed
title: "The InterPARES 2 Project Book GLOSSARY: the project's own controlled vocabulary, which SETTLES the two-versus-three-component reliability discrepancy, defines the ARCHIVAL BOND in the exact language of aggregation, and does NOT contain the word we came looking for"
author: "InterPARES 2 Project, Terminology Cross-domain Task Force"
url: https://interpares.org/display_file/ip2_book_glossary.pdf
source_type: reference
date_published: 2008-01-01
date_captured: 2026-09-21
epistemic_status: "**Obtained from InterPARES's own site and extracted locally with `pdftotext -enc UTF-8 -layout`, 19,933 words, 50 pages.** **Marked `Status: Final (public)` on its own title page.** **Every definition quoted below was verified present in the extracted text and is reproduced verbatim including the `n.`, `v.` and `a.` part-of-speech markers.** ⚠ **A GLOSSARY IS NOT AN ARGUMENT.** **It states the project's controlled vocabulary and gives no reasoning, no citation per entry and no worked examples.** **Where a definition here disagrees with a paper, this tells you what the project meant by the word and not which reading is correct.** ⛔ **NOT read: the InterPARES 2 book the glossary belongs to, the Terminology Cross-domain Final Report, and the underlying diplomatics literature behind each term.** **Retrieval note: the PDF was located through a search result, fetched, and extracted locally; the fetcher's own summary of it was unusable binary and was discarded rather than relied on.**"
relevance: "Written to close a question the C.I.C. asked directly: what does archival science mean by NATURALNESS, and can we reach the answer without buying ISO 15489-1 or an Archivaria subscription. The answer to the second half is yes. The answer to the first half is that the word is not in this vocabulary at all, which is itself the finding. On the way it settled a live discrepancy between two corpus nodes about the components of reliability, and it supplied the definition of the archival bond in the precise language our aggregation question needs."
parents: [interpares-authenticity-reliability-duranti]
children: []
cite_authors: "InterPARES 2 Project"
cite_year: 2008
cite_title: "InterPARES 2 Project Book: Glossary"
cite_publisher: "InterPARES 2 Project, Terminology Cross-domain Task Force"
cite_type: report
cite_status: ratified
cite_provenance: external
---

# The InterPARES 2 Glossary: the controlled vocabulary itself

> ⭐ **BUCKET: claim law and vocabulary, so it reaches all four.** **It bears hardest on anything that describes what we prove, because this is the discipline's own wording for the two properties we claim and the one we do not.**

## 1. 🚨 It settles a live discrepancy between two nodes in this corpus, and the shorter version wins

**Verbatim:**

> **reliability**
> n., The trustworthiness of a record as a statement of fact. It exists when a record can stand for the fact it is about, and is established by examining **the completeness of the record's form and the amount of control exercised on the process of its creation**.

⭐ **TWO components: completeness of form, and the amount of control over the creation process.** **That matches [[lee-interpares-authenticity-accuracy-reliability-2008]] exactly and does NOT match [[lemieux-archival-evaluation-framework-2017]]**, which gives three: *"completeness at the point of creation; consistency with formal rules of creation; and 'naturalness'."*

⛔ **The discrepancy is resolved in favour of two, for the narrow purpose of saying what the project means by the word.** **The glossary is the project's own controlled vocabulary and Lemieux is a single author summarising the framework in a conference paper.** ⚠ **This does not make Lemieux wrong.** **"Consistency with formal rules of creation" is plausibly a restatement of "control exercised on the process of its creation", which would make her third component, naturalness, the only genuine addition, and it is the one this glossary does not carry.**

🚨 **CONSEQUENCE FOR THE NARRATIVE, and it is a correction rather than an enrichment.** **`NARRATIVE.md` §1.1 states the three-component version as established.** ⛔ **It must be restated as two components from the controlled vocabulary, with the third recorded as a single author's addition.** **S0 owns the edit.**

**Two neighbouring entries matter because they are routinely collapsed into each other and into reliability:**

> **completeness**
> n., The characteristic of a record that refers to the presence within it of all the elements required by the creator and the juridical system for it to be capable of generating consequences

> **effectiveness**
> a., The characteristic of a record that refers to the presence within it of all the elements required by the creator and the juridical system for it to be capable of reaching the [consequences or producing the effects for which it was intended]

⚠ **Completeness and effectiveness are separate characteristics here, and Lee 2008 writes "completeness (and thus effectiveness)" as though one entails the other.** **The glossary keeps them apart: one is about generating consequences, the other about reaching them.**

⭐⭐ **The design-relevant half, and it is per-domain rather than technical.** **Completeness asks what elements a JURIDICAL SYSTEM requires before a record can generate consequences, and the definition names signatures and dates elsewhere in the InterPARES literature.** **Nobody here has ever asked an insurance lawyer what those elements are for a claim record.** **That is a question for L0 and L4 and it is answerable, unlike most of the archival material.**

---

## 2. Authenticity, identity and integrity, in the project's own words

> **authenticity**
> n., The trustworthiness of a record as a record; i.e., the quality of a record that is what it purports to be and that is free from tampering or corruption. See also: identity; integrity.

> **identity**
> n., The whole of the characteristics of a document or a record that uniquely identify it and distinguish it from any other document or record. With integrity, a component of authenticity.

> **integrity**
> n., The quality of being complete and unaltered in all essential respects. With identity, a component of authenticity.

> **trustworthiness**
> n., The accuracy, reliability and authenticity of a record.

✅ **This confirms the pair we map onto from [[interpares-authenticity-reliability-duranti]]: authenticity is composed of identity and integrity, and we say origin and integrity.**

🚨 **AND IT SHARPENS THE MAPPING IN A DIRECTION NOBODY EXPECTED, because archival INTEGRITY IS WEAKER THAN OURS.** **"Complete and unaltered in all essential respects" is a judgement about which respects are essential.** ⛔ **Our integrity claim is an equality test over exact bytes, which admits no essential-respects judgement at all.** ⭐ **So we are not claiming less than archival integrity on this axis, we are claiming something stricter and narrower, and a re-encoding that preserves every essential respect still fails our check.** **That is worth saying plainly rather than letting a reader assume the two words mean the same thing.**

⚠ **On identity, the gap recorded in the parent node stands and this tightens it.** **Archival identity is "the whole of the characteristics that uniquely identify it and distinguish it from any other record."** **Our on-chain envelope carries some of those characteristics as self-reported fields.** **It does not establish them.**

---

## 3. Authentication is an act, and the glossary names who performs it

> **authentication**
> n., A declaration of a record's authenticity at a specific point in time by a juridical person entrusted with the authority to make such a declaration (e.g., **public officer, notary, certification authority**).

> **authenticate**
> v., To declare, either orally, in writing or by affixion of a seal, that an entity is what it purports to be, after having verified its identity.

⭐⭐ **This is the property-versus-act distinction with the actors named by the discipline itself, and one of the three examples is a certification authority.** **Every system in this corpus that issues a credential is performing this act: C2PA, a qualified trust service provider under eIDAS, a qualified person under the Vermont statute, and a certification mark.** ⭐ **An anchor is not on that list and cannot be, because there is no juridical person making a declaration.** **That is the cleanest support this corpus has for the framing in `NARRATIVE.md` §1.1.**

⚠ **The limit on how far that can be pushed is unchanged and belongs in the same breath.** **The glossary defines the act; it does not say that a system with no declarer establishes the property.** **Whether an anchor collapses the inference of authenticity into a proof remains open and still needs an archival scientist.**

---

## 4. ⭐⭐⭐ The archival bond, defined, and it uses the exact word our aggregation question turns on

> **archival bond**
> n., The network of relationships that each record has with the records belonging in the same **records aggregation**.

🚨 **"Records aggregation" is the discipline's own term, and a Merkle batch is one.** **[[lemieux-archival-evaluation-framework-2017]] objects that hashing a metadocument of hashes destroys the individual identity of its members; this definition explains what is destroyed in the discipline's vocabulary: the bond IS the network of relationships inside an aggregation, so an aggregation whose members cannot be individuated has no bond.**

⭐ **The design consequence is already recorded at `NARRATIVE.md` §2.6b and this strengthens it: retaining proof paths is what preserves the archival bond, not merely what preserves verifiability.** **A Merkle proof path is, in this vocabulary, the mechanism by which a record's relationship to its aggregation stays legible.**

⭐⭐ **AND THE UNUSED FIELD IN OUR OWN SCHEMA IS AN ARCHIVAL BOND BY THIS DEFINITION.** **The deployed `Capture` object carries `session_id`, on chain, in plaintext, consumed by nothing.** **A session is a records aggregation and `session_id` is the network of relationships among the captures in it.** ⛔ **We built an archival bond, published it, and use it for nothing.** **Delivered to EE and 1B.**

---

## 5. ⛔ NATURALNESS IS NOT IN THIS GLOSSARY, and the second candidate does not have it either

**The word does not appear as a headword.** **Six occurrences of the string "natural" exist in 19,933 words and all six are `natural hierarchy`, `natural person`, or the phrase "a natural accumulation of an interrelated group of records" inside the definition of a fonds.**

**The InterPARES Trust terminology database was checked the same day and has no entry either.** **Browsing `interparestrust.org/terminology/browse/N/en` returns six terms: National Institute of Standards and Technology, NIST, node, node-to-node, nonce, notice of intent to submit.**

✅ **So both free candidates named as remaining are now closed, negatively and definitively.** **That is a better outcome than leaving them open, because it stops the next agent looking.**

**Where the word actually lives, recorded so the trail is not lost.** ⚠ **Read through a fetcher and NOT extracted locally, so it is below this corpus's evidence bar and may not be cited:** the Society of American Archivists dictionary defines naturalness as *"accumulation of documents as a residue of their creator or functions"*, attributing it to Eastwood (1994, p. 127), and gives *organicity* and *involuntariness* as alternatives, with documents that "grow spontaneously from one another" as byproducts of activity.

⭐ **If that reading survives a proper capture, the design consequence is sharp and it lands on our beachhead.** **A record is natural when it accumulates as a residue of an activity rather than being produced for a purpose external to it.** 🚨 **A capture made BECAUSE a claim is being filed is produced for exactly such an external purpose, which would make claim photography weak on naturalness by construction.** ⛔ **This is a hypothesis about a word we have not properly sourced, it is NOT a finding, and no artifact may use it.** **UNBLOCKER: Eastwood (1994) in Archivaria, and Duranti and Franks (2015).**

---

## 6. What this changes in live documents

| Where | What changes | Owner |
|---|---|---|
| `NARRATIVE.md` §1.1 | Reliability is **two** components from the controlled vocabulary, not three. Naturalness is a single author's addition | **S0** |
| `NARRATIVE.md` §1.1 | The property-versus-act distinction gains the glossary's own actor list, including certification authority | **S0** |
| `NARRATIVE.md` §2.6b | The archival bond is definable in the vocabulary of aggregation, which is what a batch is | **S0** |
| Anywhere integrity is described | ⛔ **Archival integrity is "unaltered in all essential respects" and ours is byte equality. Do not let a reader assume they are the same word** | **claim law, for the C.I.C.** |
| `Capture` schema | `session_id` is an archival bond that nothing consumes | **EE and 1B** |
| Completeness question | What elements does a juridical system require for a claim record to generate consequences | **L0 and L4** |

## Connections

- **[[interpares-authenticity-reliability-duranti]]**, the parent. This is the controlled vocabulary behind the definitions that node reads off a presentation slide.
- **[[lemieux-archival-evaluation-framework-2017]]**, whose three-component reliability this narrows to two, and whose archival-bond argument this supplies the definition for.
- **[[lee-interpares-authenticity-accuracy-reliability-2008]]**, which agrees with this glossary on two components and conflates completeness with effectiveness, which this keeps separate.
- **The aggregation question at `NARRATIVE.md` §2.6b**, which is an archival-bond question in the discipline's own words.
- ⛔ **Unread and owed: the InterPARES 2 book itself; the Terminology Cross-domain Final Report; Eastwood (1994) for naturalness; ISO 15489-1, which remains paid and is not being purchased.**
