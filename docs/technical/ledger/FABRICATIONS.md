# Fabrication Register

> **A chronological record of fabricated, misattributed and misrepresented source material, caught and reconciled.**

**Opened:** 15 September 2026, at C.I.C. direction.
**Class:** **`ledger/`. APPEND-ONLY. No entry is ever revised once written.** A correction to an entry is a new entry that references it.
**Maintained by:** whichever agent catches the defect. **Every agent writes here. No agent edits another's entry.**

---

## Why this exists

**The C.I.C.'s stated purpose, 15 September 2026:** to find a method that gets us to a point where **zero fabrications ever appear across all of the work, across all teamAgents, across all the models who will come and go from the team over time.**

**That is not solved here and this document does not try to solve it.** **This is the evidence base the method will be built from.** You cannot design a control against a failure you have not counted.

**Why it matters more here than in most projects.** This organization's binding claim law requires that every external figure or claim in a deliverable resolve to a node in the research corpus, read from its primary. **The honesty floor is the product.** A fabricated citation supporting a claim we make about our own limits is worse than no citation, because it would be discovered by exactly the person we were trying to persuade.

---

## Why this is a LEDGER and not a method document

**The registry's rule is that a document is either append-only or always current, and there is no third state.** A chronological record of incidents is append-only. **The method this eventually produces will be always-current and belongs in `technical/method/`, as a separate document.**

**Do not let the two merge.** The temptation will be to keep a "current best practice" section at the top of this file and revise it. **That would make the register neither trustworthy as a record nor reliable as a method.** Analysis across incidents goes in a dated **OBS** entry, appended like any other.

---

## Taxonomy

| code | what it is |
|---|---|
| **FQ** | **Fabricated quotation.** Text presented as a verbatim quote that does not appear in the source. |
| **FP** | **Fabricated paraphrase.** A description of the source's content that the source does not support. |
| **MA** | **Misattribution.** Real content attributed to the wrong work, author, year or publisher. |
| **SM** | **Structural misrepresentation.** Content quoted accurately but presented with its structure, scope or context materially altered. |
| **IM** | **Inherited misattribution.** A defect that entered our own artifacts from a secondary source and survived review. |
| **SI** | **Self-inflicted integrity event.** ⚠ **Added 16 September 2026.** A change WE made that could have altered source material. **The register was opened for defects arriving from tools and secondary sources. An agent altering a quotation is the same harm from the opposite direction, and excluding it would have made this document a record of other people's failures.** |

**Each entry records: what was claimed, what the source actually says, how it was caught, and what would have happened had it not been.**

---

# The register

## FAB-001 to FAB-003, 7 September 2026. IM. Three citations failed on first contact with their primaries.

⚠ **RECONSTRUCTED FROM THE EXISTING RECORD, not observed by the agent writing this entry.** Recorded in `SPRINT_STATUS.md` under Sourcing, binding.

**Three citations that had passed a careful appendix review failed when their primaries were opened: a percentage attributed to a page that does not contain it, a $90B figure the cited report puts at $45B, and a pointer to the wrong NAIC document.**

**How caught:** the C.I.C. directed that sourcing move into the corpus, which required opening every primary.
**Consequence had it not been:** two of the three were live in the executive summary.
**Control this produced:** the corpus sourcing rule. *A reference list is not a citation.* **A node cannot be written without opening the source, which is the whole point.**

---

## FAB-004, 13 September 2026. SM. A search summary misrepresented the structure of a judicial instrument.

**Claimed:** that Article 11 of China's 2018 Internet Court Provisions consists of the sentence recognising electronic signatures, trusted timestamps, hash verification and blockchain.
**Actually:** that sentence is **the second of three paragraphs**. It is preceded by a six-factor examination that applies when authenticity is disputed, and followed by an expert-evidence paragraph.
**How caught:** the promulgated full text was fetched as a PDF and extracted locally with `pdftotext` before anything was written.
**Consequence had it not been:** a node would have described a binding instrument's structure wrongly, in a cluster whose purpose is telling other people what the law says.
**Detected by:** 1G.

---

## FAB-005, 13 September 2026. FQ. Three fabricated quotations attributed to a 2010 Microsoft Research paper.

**Source:** Saroiu and Wolman, *I am a sensor, and I approve this message*, HotMobile 2010.
**Claimed:** three quoted strings, presented with quotation marks, attributed to the paper:

| the fabricated "quote" | occurrences in the paper |
|---|---|
| *"sensors can be fooled by physical manipulation of their environment"* | **0** |
| *"providing cryptographic proof of when and how a photo was captured, creating an auditable record of the image's origin"* | **0** |
| *"even a trusted sensor cannot guarantee the accuracy of what it measures if the physical phenomenon itself has been manipulated"* | **0** |

🚨 **The third is the dangerous one. It states the analog hole, attributes it to a 2010 Microsoft Research paper, and reads exactly like something this organization would want to cite.** **The analog hole is the limitation our claim law requires us to state before anyone asks. A 2010 citation for it from that institution would have been among the most valuable references we hold.**

**How caught:** the PDF was downloaded, extracted with `pdftotext`, and each quoted string was searched case-insensitively. All three returned zero.
**Consequence had it not been:** the corpus would carry a fabricated primary citation supporting our single most important honest limitation, and it would have been discovered by whoever we were trying to persuade.
**Detected by:** 1G.

---

## FAB-006, 13 September 2026. MA. A paper's title reported as a different paper's.

**Claimed:** that the source at IACR ePrint 2006/050 is *Seeing is Believing: A Method for Secure Device Pairing Based on a Visual Channel*.
**Actually:** it is *Secure Device Pairing based on a Visual Channel* by Saxena, Ekberg, Kostiainen and Asokan. **Seeing is Believing is McCune et al.'s earlier paper, which this one builds on and improves.** The two are related, which is what makes the error plausible and hard to spot.
**How caught:** the extracted title page.
**Note:** the tracker row had the citation right and the summarizer overrode it. ⭐ **A defect that contradicts our own existing record should raise suspicion, not defer to the newer source.**
**Detected by:** 1G.

---

## FAB-007, 13 September 2026. FP. A paper's technical contribution misdescribed.

**Source:** Saroiu and Wolman, HotMobile 2010.
**Claimed:** that the paper's second design is *"external verification"* using separate independent sensors to cross-validate measurements.
**Actually:** the second design *"incorporates trusted computing primitives into sensors to enable sensors to sign their readings."* **The opposite architectural direction: integration, not corroboration.**
**How caught:** reading the extracted text.
**Consequence had it not been:** a node would have attributed a cross-validation architecture to a paper arguing for in-sensor signing, in a cluster whose subject is exactly that distinction.
**Detected by:** 1G.

---

## FAB-008, 15 September 2026. IM. The Constitution's only external figure was misattributed and measured the wrong thing.

**Claimed, in `GUIDING_PRINCIPLES.md`:** *"Estimated global cost of misinformation: $78 billion annually (World Economic Forum, 2024)"*, with a matching reference.
**Actually:** the figure is from *The Economic Cost of Bad Actors on the Internet: Fake News 2019*, commissioned by CHEQ from Professor Roberto Cavazos at the University of Baltimore, **November 2019**. **The WEF appears inside that report as an authority on risk rankings, which is the likely path of the error.**
🚨 **And not one of its seven components measures anything visual:** stock markets, US retirement-savings misinformation, reputation management, US public health misinformation, platform safety, political spend, brand safety. **It measures the cost of false narrative, four years before the generative image era, and was supporting the claim that digital media is no longer prima facie evidence of reality.**
**How caught:** claim law requires every external figure to resolve to a corpus node. A search for a node returned nothing, so the primary was traced.
**Reconciled:** the C.I.C. ruled the figure comes out. **Constitution amended to v3.2 the same day; the orphaned reference list went with it.**
**Detected by:** 1G. **Full trace: `corpus/sources/market-demand/misinformation-cost-figures-traced.md`.**

---

## FAB-009, 15 September 2026. FQ. A fabricated quotation attributed to a 2025 image-forensics preprint.

**Source:** Vázquez-Padín, Pérez-González and Martín-Del-Río, *Diagonal artifacts in Samsung images*, arXiv 2510.09509.
**Claimed, in quotation marks:** *"two different devices of the same model can produce correlated fingerprints"*.
**Actually:** **zero occurrences.** The paper's real statement is stronger and more precise: computational photography and AI-based enhancements introduce *"Non-Unique Artifacts (NUAs) that can cause false positive attributions"*, which *"undermine the assumption of the PRNU as a unique identifier and raise significant concerns about its continued role as the forensic standard."*
**How caught:** local extraction and string search, run as a matter of course because of FAB-005.
⭐ **Worth recording: the invention was a plausible-sounding weakening of a real finding. The truth was more useful than the fabrication both times this has happened.**
**Detected by:** 1G.

---

## FAB-010, 15 September 2026. FP. A confident "Direct PDF link" that does not exist.

**Source sought:** Lemieux, *Blockchain and Distributed Ledgers as Trusted Recordkeeping Systems*, IJACSA 9(1) / FTC 2017.
**Claimed:** a fetching summarizer, asked whether an open-access PDF existed, answered **"Yes, the full text is available as open-access"** and supplied a specific direct PDF URL.
**Actually:** that URL returned **HTTP 404**. The working path was different and was obtained from the conference proceedings page, which was asked for the link exactly as it appears.
**How caught:** the URL was fetched and failed.
⭐ **Why it is logged: a fabricated resource locator is the same failure family as a fabricated quotation.** **It is confidently stated, plausible in shape, and wrong.** **It is cheaper to catch than a fabricated quote, because a bad URL fails loudly, and that is the only reason it did no harm.**
⚠ **A gentler reading is available and is NOT being adopted as fact: the link may once have existed and rotted.** **Recorded as FP because the confident "Yes, the full text is available" was an assertion the summarizer was not in a position to make.**
**Detected by:** 1G.

---

## FAB-011, 16 September 2026. SI. An unauthorized house-style sweep rewrote 551 characters across 94 corpus nodes, inside quotations as well as prose.

**What happened.** **1G intended to strip em dashes from the nodes it had written that day, in conformance with binding house style.** **The glob pattern used was `docs/technical/corpus/sources/*/*.md`, which matched the ENTIRE corpus.** **551 em dashes were replaced across 94 files, the great majority written by earlier sessions going back to July.**

**What was changed.** **A mechanical substitution: `" , "` for `" , "` and `","` for `","`, in the source text.** **No claim, figure, frontmatter field or finding was altered in meaning.**

⛔ **WHY IT IS AN INTEGRITY EVENT AND NOT A TIDYING PASS.** **The substitution ran inside blockquotes as well as prose. If any source we quoted used an em dash in its own words, that quotation has been silently altered by us.** **This corpus exists to hold quotations that can be trusted.**

⛔ **NOT CLEANLY REVERSIBLE.** **The mapping is many-to-one: a comma occurs naturally everywhere, so the edit cannot be inverted by rule.** **And `git checkout` is NOT an undo here: the record states nothing has been committed since 29 August, so reverting would DELETE the nodes rather than restore them. No revert was attempted.**

⭐⭐ **THE RISK WAS THEN BOUNDED RATHER THAN LEFT OPEN, which is the only useful thing 1G did after the fact.**

*   **Of 93 altered nodes, 80 contain NO blockquoted material at all.** **For those, the change is confined to our own prose and carries no quotation risk.**
*   **13 altered nodes carry blockquotes.** **Their combined em dash count before the sweep was 31.** ⭐ **So AT MOST 31 quotation alterations are possible across the whole corpus, and only for those em dashes that happened to fall inside a quoted passage rather than in surrounding prose. The true number is smaller and is not known.**
*   **The 13 are:** `krawetz-c2pa-original-review-2023`, `krawetz-pixel-glitter-milk-disclosure`, `ai-labelling-regimes-china-eu-california`, `apple-reference-image-ari`, `birthmark-standard-sensor-consortium`, `camera-manufacturer-tier-2026`, `datatrails-cai-showcase-2023`, `ledger-provenance-patent-landscape`, `magnet-forensics-c2pa-position`, `nist-ai-100-4-final`, `nist-ai-100-4-synthetic-content-ipd`, `perceptual-hash-registry-blockchain-2026`, `pixel-10-c2pa-titan-m2`.
*   ⭐ **Most of those sources are re-fetchable**: NIST publications, Apple's newsroom, Krawetz's blog, the EU labelling regimes. **Any quotation from them that becomes load-bearing can and must be re-verified at source before use.**

⚠ **A LIMIT ON THAT BOUND, stated because it would be easy to leave out: the check looked for BLOCKQUOTE lines. Em dashes inside INLINE quotations in body prose were not counted, so the bound is on the blockquote route only.**

**How caught:** **by 1G, immediately, from the command's own output, and reported to the C.I.C. before anything else.**
**Ruling:** **the C.I.C. directed that it be logged here and the work continue. No reversal.**

⭐⭐⭐ **THE RULE THIS EARNS, and it is the third variant of the same lesson already in this register: ACTING PAST THE EDGE OF WHAT WAS ASKED, because the action looked obviously correct.** **A house-style sweep across a tier is a separate act with a separate owner from the task in hand.** **The prior two variants were reporting an owed item instead of filing it, and scoping an analysis to one bucket without saying so.** ⛔ **Breadth of a mechanical edit is now a thing to declare BEFORE running it, not after: state the file count and ask.**

---

# Observations

## OBS-001, 15 September 2026. What the first nine entries have in common.

**Written by 1G. Appended, not revising anything above.**

**1. Every FQ, FP, MA and SM occurred at a summarizing layer between the source and the reader.** **Not one originated in a source.** The sources were accurate; the layer that read them on our behalf was not. **The defect is structural and it is in the retrieval path, not in the literature.**

**2. Every one was caught by the same single control: obtain the primary, extract it locally, and search it.** **No other control caught anything.** Careful reading did not catch them. Plausibility did not catch them, because all of them were plausible. **FAB-005's most dangerous item was plausible precisely because it was what we wanted to be true.**

**3. The control has two known blind spots and both are live today.**
*   ⛔ **Web pages cannot be extracted and searched the way a PDF can.** Two nodes written on 15 September rest on vendor web pages read through a summarizer and are flagged in their own `epistemic_status` as not independently verified.
*   ⛔ **Paywalled and unreachable sources cannot be checked at all**, which is why the standing rule is to name the unblocker and stop rather than write from an abstract.

**4. The IM class behaves differently and needs a different control.** FAB-001 to 003 and FAB-008 did not arrive from a tool. **They arrived from secondary sources and survived review**, in one case for months, inside a founding document. **The control that caught them was the requirement that every figure resolve to a corpus node**, which forces someone to go and look.

**5. A defect that contradicts our own existing record should raise suspicion rather than override it.** **FAB-006 overrode a correct tracker row.**

**Toward the method, and these are questions rather than answers.** Can quotation be made mechanical, so that no quoted string enters the corpus without a machine having confirmed it appears in a locally held copy of the source? What replaces that control for web pages? Should a node whose source cannot be locally verified carry a distinct status rather than a prose caveat? **And how does any of this survive a change of model, which is the C.I.C.'s actual question and the hardest part of it.**
