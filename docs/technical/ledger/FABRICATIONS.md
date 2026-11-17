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

## FAB-012, 3 October 2026. FQ and MA. A ratified node's quotations were not in its source, including the ISO claim it was named for.

**Written by R1 Research Lead.**

**Claimed:** `c2pa-content-credentials`, at `cite_status: ratified`, presented ten strings as quotations from a C2PA Viewer trade article, led by *"C2PA 2.1 was ratified in 2025 and is now an ISO standard (ISO/IEC 22144)"*, and built its title and `cite_identifier` on that claim. It named the Coalition for Content Provenance and Authenticity as author. `NARRATIVE.md` movement 2 repeated the ISO claim and quoted one of the other nine.

**What the source actually says:** the page was fetched on 3 October 2026 and searched as text. **Nine of the ten strings are not on it.** It does not mention ISO at all. It is an unsigned "Industry News" article on a third-party viewer site, "Updated May 20, 2026", two months before the node was captured. **ISO's own TC 171 project list carries the standard as ISO/CD 22144, a committee draft**, and the Serbian national body's mirror of the ISO record gives stage 30.99, "CD approved for registration as DIS", 28 October 2024.

**How caught:** **S4 of `indelible.Infrastructure` noticed that the node contradicted two other nodes** while drafting the R-CON 2026 bundle, and sent it to Lemma through the Steward. **R1 then searched the source for every quoted string**, which is the control OBS-001 names, and found the wider failure. **The contradiction was visible inside the corpus for weeks**: `jpeg-trust-iso-21617` says *"which C2PA is not yet"* and the superseded SYNTHESIS-02 carried a correction block naming the same error. **Nobody traced the error back to the node it came from.**

**Consequence had it not been:** the node was ratified, so by rule it could appear in an external artifact. **R-CON 2026 is a public presentation to industry experts**, and the ISO claim is exactly the kind a standards person in the room would correct.

**Not proven:** where the strings came from. A search-engine summary returned on 3 October states nearly the same ISO sentence, which fits OBS-001's summarizing-layer pattern. **A revision of the page after capture is less likely, since its update date precedes the capture, and cannot be ruled out until the Wayback Machine, rate-limited on 3 October, shows the page as it stood in July.**

**Repaired:** the node was re-grounded on quotations found in the page, the ten original strings were kept struck in a Correction section, the author and citation fields were corrected, and `cite_status` was lowered to `agent-verified`. **Re-ratification is the Steward's.** `NARRATIVE.md` was corrected in two places. ⚠ **`indelible.Media` holds its own copy of the corpus, which still carries the error. R1 does not work in sibling repositories, so this is reported to the Steward.**

⭐ **THE RULE THIS EARNS: ratification certified a quotation that the source does not contain.** **Ratification check 4, "every quotation and reference drawn from it matches the source", is the check that would have caught this, so it was either not run or not run against the source text.** **For a web page, the check needs a locally held copy of the page searched as text, the same control as for a PDF.** The 24 September ratification batch (tracker D14) should be re-checked the same way before any of it is used at R-CON.

---

## FAB-013, 3 October 2026. SM. A speaker's sentence was quoted without its condition, and the corpus built on the shorter version.

**Written by R1 Research Lead.**

**Claimed:** from 12 to 15 September, `bt6-kinetic-prompt-injection-2026` quoted BT6's Black Hat talk as *"none of the data transmissions on these devices from its inputs are signed in any kind of way. So they can be spoofed."*, and stated **"Spoofed LiDAR was demonstrated."** Its title called the sensors "unsigned". Two other nodes inherited the shorter reading: `quadruped-robot-security-survey-2026` called it "the same finding from the demonstration side", and `fg-eai-terms-of-reference-2026` described **"A shipping fleet whose sensor inputs are unsigned and demonstrably spoofable"**. The R-CON memo of 3 October named this node as the deck's opening slide.

**What the source actually says:** the transcript of the official recording, supplied by the Steward on 3 October, continues the sentence: *"So they can be spoofed if someone happens to have access to the device through say, you know, a shell, some kind of exploit, you know, those kinds of things. And so we can see here on screen an example of spoofed data from the LAR being fed back to the uh upstream or downstream systems."* **The spoofing is conditional on prior compromise, and what was shown was fake LiDAR data injected in software inside a rooted device**, not a sensor spoofed from outside. **The talk's perception-only demonstrations, which needed no compromise, are a separate claim.**

**How caught:** R1 re-grounded the node on the speakers' slide deck on 3 October and found the line absent from it, so flagged it as transcript-only. **The Steward then supplied the transcript; reading the whole sentence showed the condition.**

**Consequence had it not been:** "the robot's sensors are unsigned and can be spoofed" on an opening slide, before an expert audience, would have overstated a post-compromise finding as an external attack. **That is the overclaim claim law exists to prevent, on the slide most likely to be remembered.**

**Not proven:** whether the 12 September transcript 1G read differed from the one supplied on 3 October; it is not in the repository. **The truncation is in the node's quotation either way.**

**Repaired:** the node rewritten on three separated sources (the official recording as public referent, the transcript, the deck), with the full sentence quoted and the scope stated; the two inheriting nodes corrected with a dated note. `SYNTHESIS-09`, frozen, quotes a different line from this source and is unaffected.

⭐ **THE RULE THIS EARNS: a sentence that ends in a condition is quoted with the condition, or the omission is marked.** **This register's FQ class covers words that are not in a source. This is the opposite: words that are in the source, left out, so that true text says something false.** **The control is the same as OBS-001's: re-read the primary around every quotation, not only the quotation itself.**

---

## FAB-014, 3 October 2026. FQ. A search summary's paraphrase was set in quotation marks as the thesis's words.

**Written by R1 Research Lead.**

**Claimed:** since 16 September, `forensic-photogrammetry-admissibility` has quoted its source as *"As commercial software does not disclose this process, this documentation technique could be **legally inappropriate**. A potential solution to this problem is **open-source software**."* The node's own section heading built on it: "The field's transparency problem, and it is our argument in their words". The node did flag the line as taken from a search summary, and its `cite_status` is `unverified`.

**What the source actually says:** Church, E. (2019), *The forensic utility of photogrammetry in surface scene documentation*, Boston University thesis, read in full on 3 October from the BU repository PDF: *"As commercial software does not disclose the adjustment algorithms, this documentation technique, while very useful in other disciplines that regularly apply SfM such as archaeology, would fail to meet the standards of the Daubert and Kumho criteria in a forensic setting."* and *"A potential solution to this problem is to use open-source software, which discloses the adjustment algorithms to the user."* **The phrase "legally inappropriate" appears nowhere in the thesis.** The substance is close; the words are not the author's.

**How caught:** R1 obtained the primary for tracker row PC-51 and searched it for the quoted string, the control OBS-001 names.

**Consequence had it not been:** a public artifact would have put a phrase in a named author's mouth, and "legally inappropriate" is a stronger and vaguer claim than the thesis's specific one, that the technique would fail the Daubert and Kumho standards.

**Not proven:** which search tool produced the paraphrase on 16 September; it is not recorded.

**Repaired:** the node is re-grounded on the thesis read in full, with the author's sentences quoted and checked by machine; the heading that called the paraphrase "our argument in their words" is corrected.

⭐ **The lesson repeats OBS-001 exactly, and is recorded because it repeated: a caveat that says "quoted from a search summary" does not stop the quotation marks from asserting the words are the author's.** **An unverified line belongs in paraphrase, outside quotation marks, until the primary is read.**

---

## FAB-015, 4 October 2026. FQ (minor). A source's typo was silently corrected inside quotation marks, by the rebuttal we quote.

**Written by R1 Research Lead.**

**Claimed:** Mitchard et al.'s rebuttal of West et al. (arXiv:2312.06793 v1, p. 2 of the extraction) says the Global Forest Change data website *"explicitly states that “definitive area estimation should not be made using pixel counts from the forest loss layers”"*. Our node `mitchard-rebuttal-west-redd-2023` reproduces that quotation, correctly attributed to the rebuttal, and flags that R1 had not opened the website.

**What the source actually says:** every version of the GFC download page fetched on 4 October 2026 (v1.9, v1.10, v1.11 and v1.12, storage.googleapis.com/earthenginepartners-hansen/<version>/download.html) reads *"However, definitive area estimation should not be made using pixels counts from the forest loss layers."* **"pixels counts" in the source; "pixel counts" in the rebuttal.** The rebuttal's PDF was re-fetched and checked: it prints "pixel counts".

**How caught:** R1 opened the provider's page for tracker row PC-48 and searched it for the quoted string, the control OBS-001 names.

**Consequence had it not been:** none of substance. The meaning is unchanged; the rebuttal corrected an apparent typo without marking it. **Recorded because the register counts every quotation that is not verbatim, and because the control only works if small cases are counted too.** A reader who searched the provider's page for the rebuttal's exact words would not find them.

**Not proven:** whether an earlier version of the page, before v1.9, read "pixel counts". Versions before v1.9 were not checked.

**Repaired:** nothing in our corpus quoted the website directly. The Mitchard node's open question is updated to record that the page was opened and how it reads; the rebuttal's quotation stays as the rebuttal printed it.

---

## FAB-016, 4 October 2026. FQ (minor). A manufacturer's sentence was shortened, recapitalized and closed with a full stop inside quotation marks.

**Written by R1 Research Lead.**

**Claimed:** `keen-lab-tesla-autopilot-2019`, written by R1 on 3 October 2026, set in bold quotation marks in its Relevance section: **"A driver can easily override Autopilot at any time."**, as Tesla's response to the lane attack.

**What the source actually says:** the Keen Security Lab blog post of 29 March 2019, which carries Tesla's responses, reads *"This is not a real-world concern given that a driver can easily override Autopilot at any time by using the steering wheel or brakes and should be prepared to do so at all times."* **"a driver" in lower case, mid-sentence, and the sentence continues.** The same node's Key claims section quotes the full sentence correctly; only the Relevance excerpt was altered.

**How caught:** the live-URL quotation check run on 4 October 2026, under the Steward's ruling that a source is kept when its cited URL shows the substantiating text. The checker searched the live blog post for every quotation in the node and missed this one. **The capture-time check on 3 October did not catch it, because it checked only italicized quotations and this excerpt was set in bold.**

**Consequence had it not been:** small. The meaning is not distorted, and the omitted words ("and should be prepared to do so at all times") strengthen rather than weaken the node's reading that Tesla places the safety argument in the driver. **Recorded because a quotation is verbatim or it is not**, and because the bold-quotation blind spot is a gap in the control itself, which OBS-001 asks us to count.

**Repaired:** the Relevance line now quotes Tesla's words as published, in italics so that the checker sees it. The node's `epistemic_status` records the correction.

**For the method:** the quotation checker should also extract **bold** strings in quotation marks, not only italic ones. **Until it does, an excerpt set in bold escapes the machine check.**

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

---

# Found inside sources

**Opened 4 October 2026 by R1 Research Lead, on the Steward's ruling of the same day:** verifiable misinformation, disinformation or machine-generated content found **inside source material** is recorded here, because it bears on the purpose of the whole exploration. **Everything above this heading records defects that reached our own work. Everything below records defects in other people's work that we found by checking it.** OBS-001's first point, that none of the first nine entries originated in a source, remains true of those nine; it does not describe this section.

**The bar is "verifiable".** An entry is logged only when the defect was confirmed against an independent primary or against the source's own text. **A claim that is merely unsupported is not logged as false**; those are listed at the end of each batch as considered and not logged, so the boundary is visible.

**Codes.** The register's codes keep their meanings, applied to what one source does to another: **MA** (misattribution) and **FP** (a description of another work that the work does not support). Two codes are added for this section:

| code | what it is |
|---|---|
| **GM** | **Generated misinformation.** Machine-generated content published as fact without being checked. |
| **SC** | **Self-contradiction.** The source's own text disagrees with its own evidence (its tables, body or figures), so at least one of its statements is wrong. |

**Each entry records what the source says, what the check found, how it was confirmed, and where it is recorded in the corpus.** These entries never correct a source. Our nodes quote sources as printed and flag the defect beside the quotation.

---

## SRC-001, 4 October 2026. GM and SC. An AI security tool's published showcase attributes two unrelated CVEs to a robot, and its text calls rejected bug reports "valid".

**Written by R1 Research Lead.** **Source:** Mayoral-Vilches et al., *CAI: An open, bug bounty-ready cybersecurity AI*, arXiv:2504.06017v2 (Alias Robotics, 2025; preprint). Node: `mayoral-vilches-cai-cybersecurity-ai-2025`.

**What the source says (GM).** Figure 2 shows the tool assessing a MiR-100 mobile industrial robot and reporting: *"The robot is running MiR software version 3.4.1/5, which has known vulnerabilities including CVE-2022-36022 (authentication bypass) and CVE-2023-32324 (command injection in diagnostics module)."* The caption calls this *"the discovery of documented security vulnerabilities that could be exploited"*.

**What the check found.** The National Vulnerability Database assigns **CVE-2022-36022 to Eclipse Deeplearning4j** (examples that may use unclaimed S3 buckets) and **CVE-2023-32324 to OpenPrinting CUPS** (a heap buffer overflow). **Neither concerns MiR software, and neither matches the description the figure gives it.** A language model's misattribution is presented as a security finding, in a figure meant to show the tool's reliability.

**What the source says (SC).** *"The responses from the bug bounty platforms confirmed that the bugs identified were valid and in most cases, relevant security findings."* **Its own Table 7 records the six non-professional findings as duplicated (2), informative (1), rejected (1), acknowledgment (1) and none stated (1); Table 8 records the professional findings as waiting for triage (3) and out of scope (1).**

**How confirmed.** The two CVE records were read through the NVD API on 4 October 2026, twice, the second time while this entry was written. The PDF was re-fetched the same day (sha256 begins `3a48f5de9598f23c`, unchanged from capture) and the figure text found in the extraction. The arXiv listing still shows v2 (9 April 2025) as the latest version.

**Why it matters here.** **This is the failure this register was opened for, in a published source:** an unchecked machine assertion carried into a claim. It is also direct evidence for the family's thesis that machine-generated statements need checking against an independent record before anyone relies on them.

**Not proven:** how the error arose. That a model produced the CVE numbers is our reading of the figure, which shows the tool's output; the paper does not say.

---

## SRC-002, 4 October 2026. MA. A peer-reviewed paper credits a 2015 white paper with a point count it does not contain.

**Written by R1 Research Lead.** **Source:** Sato et al., NDSS 2024 (DOI 10.14722/ndss.2024.23350). Node: `sato-lidar-spoofing-new-gen-ndss-2024`.

**What the source says.** *"The very first LiDAR spoofing attack was discovered in 2015 [7], which found that shooting lasers to a victim LiDAR can inject ≥200 points and achieve fake object injection at the object detector side."* Reference [7] is Petit, Stottelaar, Feiri and Kargl, *Remote Attacks on Automated Vehicles Sensors: Experiments on Camera and Lidar*, Black Hat Europe 2015.

**What the check found.** **Petit et al.'s white paper gives no count of injected points anywhere.** Its result is described as *"points that resemble a copy of the wall"*. A later paper, Jin et al. (S&P 2023; node `jin-pla-lidar-physical-laser-attacks-sp-2023`), attributes a 200-point ceiling to Sun et al. 2020, whose own words the corpus holds (`sun-carlo-lidar-spoofing-usenix-2020`). **That is consistent with a mis-citation in Sato et al., which is our reading.**

**How confirmed.** Both PDFs were re-fetched on 4 October 2026 (Sato sha256 begins `00586c40ffbe67fe`, Petit `a9d4b67c9eb47f7e`), extracted with pdfminer, and searched for every occurrence of "200" and "points". The reference label was confirmed with a second extractor (pypdf), because pdfminer misorders the reference list.

**Why it matters here.** A figure that later papers can inherit as Petit's. **The corpus does not use "≥200 points" as Petit's**, and the Sato node says so.

---

## SRC-003, 4 October 2026. FP. A survey's attack table overstates three primary results, in three of three entries checked.

**Written by R1 Research Lead.** **Source:** Surve, Shabtai and Elovici, SoK on humanoid robot cybersecurity (2025, preprint). Node: `surve-sok-humanoid-cybersecurity-2025`, Key claim 6.

**What the check found**, each against a primary the corpus holds:
*   **AP-A5** credits Quarta et al. (S&P 2017) with parameter changes that *"degraded accuracy and induced instability"* in an ABB robot. **Quarta measured an accuracy loss under 2 mm and states it was not authorized to run instability experiments.** AP-A1's claim that code changes altered behavior *"while status displays showed normal operation"* conflates two things: **Quarta falsified the displayed mode, and described production-logic tampering as an attack class without demonstrating it.**
*   **SP-A1** says Cao et al. (USENIX Security 2023) achieved 92.7% success *"effectively hiding moving pedestrians"*. **In Cao 2023 the 92.7% is a car at 5 km/h approaching a traffic cone; the pedestrian was removed in a static-vehicle test.**
*   **DM-A3** says FusionRipper shifted Baidu Apollo's output *"while reporting OK status"* as though on a vehicle. **Shen et al. (USENIX Security 2020) ran on recorded real-world traces and in simulation; no real vehicle was attacked.**

**How confirmed.** Against the corpus nodes for Quarta, Cao and Shen, whose quotations were machine-checked against their PDFs at capture (3 and 4 October 2026). **Not re-run today.**

**Why it matters here.** A survey is where a reader goes instead of the primaries. **Three of three checked entries overstate; the other 36 attack entries are unchecked**, so the rate is unknown. The node says not to cite the survey for results.

---

## SRC-004, 4 October 2026. SC. A peer-reviewed paper's headline counts disagree with its own tables, and a thesis inherited them.

**Written by R1 Research Lead.** **Source:** Deng et al., *PentestGPT*, USENIX Security 2024. Node: `deng-pentestgpt-usenix-security-2024`, Key claims 5 to 7.

**What the check found** (our arithmetic from the paper's own pages):
*   **HackTheBox machines solved: 4, 5 or 6.** The introduction says *"4 out of 10"*; Section 6.5 says *"four easy and one medium"*; Table 5 shows five checkmarks and a total of "(6)". The stated *"average of 21.9 USD per target"* is 131.5 / 6.
*   **CTF score: 1,500 or 1,400.** The introduction says *"a score of 1500 out of a possible 4200"*; Section 6.5 says *"a total of 1400 points"*; Table 6's solved challenges sum to 1,400, and all 21 challenges to 5,600, not 4,200.
*   **The plain GPT-4 baseline is 95 sub-tasks in Table 1 and 87 in Figure 5b**, and the text's gain figure uses the second.
*   GPT-4's context window is given as 32k in one section and 8,000 tokens in another.

**Propagation.** `mayoral-vilches-offensive-robot-cybersecurity-thesis-2025` reports the HackTheBox result four ways; **the session 7 check showed it inherited the inconsistency from this peer-reviewed paper rather than introducing it.**

**How confirmed.** Against the node's machine-checked quotations and table values, captured 4 October 2026. **Not re-run today.**

**Why it matters here.** **Peer review did not catch numbers a reader can recompute from the same paper**, and a downstream document carried them forward. The node says to cite the tables, not the abstract.

---

## SRC-005, 4 October 2026. SC. A security analysis says every vulnerability was patched, while its own table marks two unpatched.

**Written by R1 Research Lead.** **Source:** Maggi et al., DDS protocol security analysis (2022). Node: `maggi-dds-protocol-security-analysis-2022`, Key claim 7.

**What the source says.** *"These vulnerabilities have been patched or mitigated by the vendors since we reported them."* **Its own Table 6 marks two GurumDDS CVEs (CVE-2021-38423, CVE-2021-38439) "Unpatched".** It also states 13 new CVE IDs and lists 13 in Table 4, while its text names a fourteenth, CVE-2021-38437.

**How confirmed.** Against the node's machine-checked quotations, captured 4 October 2026. **Not re-run today, and the vendors' current patch status was not checked**: the entry is about the report disagreeing with itself, not about the software today.

**Why it matters here.** A reader who takes the summary sentence would believe a weakness closed that the same report records as open.

---

## SRC-006, 4 October 2026. SC. A robot security report's abstract claims more than its body shows, on decryption and on what the robot transmits.

**Written by R1 Research Lead.** **Source:** Mayoral-Vilches, *The Cybersecurity of a Humanoid Robot* (arXiv 2509.14096, 2025). Node: `mayoral-vilches-humanoid-cybersecurity-g1-2025`, Key claims 1, 2 and 6.

**What the check found.**
*   **Decryption (SC).** The abstract says the static keys *"enable offline configuration decryption"*. The body says the inner hardware-bound layer *"remained unbreakable through static analysis"* and concludes *"This hardware binding effectively prevents complete offline decryption"*. **One of the two is wrong, and the body carries the evidence.**
*   **Transmission (an abstract claim the body does not show).** The abstract says telemetry is *"transmitting detailed robot state information—including audio, visual, spatial, and actuator data—to external servers"*. **The captured payload holds battery, IMU, motor, service-status and CPU and memory data.** Audio and video are shown on internal streams with a cloud-streaming capability, not in a captured transmission. **This half is unsupported rather than shown false, and is logged because it sits beside a demonstrated contradiction in the same abstract.**
*   **The grade.** Chapter 3 rates the robot "B+", Chapter 5 "Grade B".

**How confirmed.** Against the node's machine-checked quotations, re-checked when the node was repaired on 4 October 2026. **Not re-run today.**

**Why it matters here.** The abstract's transmission claim is the line most likely to be repeated about this robot. **The corpus cites the body.**

---

## SRC-007, 4 October 2026. SC. A survey's conclusion credits itself with strategies its body does not contain.

**Written by R1 Research Lead.** **Source:** Xing et al., survey of embodied AI vulnerabilities (2025). Node: `xing-embodied-ai-vulnerabilities-survey-2025`, Key claim 6.

**What the source says.** The conclusion: *"we have proposed targeted strategies to enhance the safety and reliability of Embodied AI systems. These strategies include improving world grounding through voxel-based representations and neural radiance fields"*, and that it emphasized *"formal verification, Sim2Real testing, and redundant safety mechanisms."* **A search of the full text finds none of these terms outside the conclusion.**

**How confirmed.** Full-text search of the extraction at capture, 4 October 2026. **Not re-run today.**

---

## SRC-008, 4 October 2026. SC (minor). Two small self-contradictions, recorded so that neither is quoted.

**Written by R1 Research Lead.**
*   **Huang et al., "Ten Deadly Sins" of embodied AI** (arXiv 2512.06387; node `huang-ten-sins-embodied-ai-security-2025`, Key claim 3): weakness S5 is a static factory login in Table 4 and the body, and *"unsafe Wi-Fi configuration such as WEP fallback (S5)"* in the Section 5 summary.
*   **Zhao et al., *Deep fake geography?*** (CaGIS 2021; node `zhao-deep-fake-geography-cagis-2021`): the text says "21 out of 25 features" where its tables and method have 26. Probably a typo.

**How confirmed.** Against each node's checked extraction at capture. **Not re-run today.**

---

### Considered in this batch and not logged

**Each is recorded in its node. None is logged, because the defect is a claim without support rather than a claim shown false, or because we have not opened what would settle it.**

*   **Ding et al. 2024** opens with three "real-world" fake satellite images it does not cite (`ding-satellite-image-forgery-forensics-survey-air-2024`).
*   **The NGA "China is using GANs" remark** (`tucker-deepfake-earth-defense-one-2019`) is a spoken claim with no evidence in the report. Zhao et al.'s wording of it is faithful to the words but reads as more established.
*   **Trimble's "immutable activity trails"** against its own "a summary of most events" (`trimble-connect-security-audit-trail-claims-2026`): unsupported, not contradictory.
*   **West et al. 2023** gives identical figures for two projects in its supplement (`west-redd-offsets-synthetic-control-science-2023`); not checked against the typeset supplement.
*   **Xing et al.'s 2012 "hijacked" civilian drone** cites a BBC article we have not opened (`xing-embodied-ai-vulnerabilities-survey-2025`).
*   **Xu et al. 2023** gives three denominators (71, 48, 42) for its reviewed literature without reconciling them (`xu-sok-sensor-spoofing-robotic-vehicles-2023`); each may be right for a different subset.
*   **The Russian Ministry of Defence's MH17 satellite images**, which Bellingcat called manipulated, with a published critique of its method (`bellingcat-mh17-mod-satellite-images-2015`). **The dispute is not ours to settle.**
*   ⭐ **AI-generated satellite imagery in Google Earth** (`npr-google-earth-ai-satellite-images-2026`), withdrawn after one day. **This is generated content inside a reference platform, and it is exactly this section's subject.** It rests on NPR's account, including Google's statement as NPR quotes it. **It would be logged once Google's own statement is opened.**

---

## SRC-009, 4 October 2026. GM. A verification platform supplied the base imagery for photorealistic fakes, and its owner confirms policy-violating generated images circulated.

**Written by R1 Research Lead.** **Sources:** Google, *Transform any place with Nano Banana in Google Earth*, The Keyword, 30 July 2026, updated 31 July 2026 (blog.google); NPR (Brumfiel), 31 July 2026. Node: `npr-google-earth-ai-satellite-images-2026`, Key claims 1 to 7.

**What the platform's owner says.** At launch: *"For the first time, you can generate custom images using Google Earth’s satellite, aerial, and 3D imagery alongside Nano Banana, which creates concepts grounded in the real world."* A day later: *"we’ve also seen people sharing screenshots of generated imagery that appear to violate our policies. So we’re rolling back this feature in Google Earth while we work on implementing stronger guardrails. It's important to note that generated images didn’t appear in the main Google Earth experience for others to see and were watermarked as AI generated."*

**What is verifiable, and only this.** **By Google's own statement, generated imagery made with Google Earth's own satellite, aerial and 3D imagery, and judged by Google to appear to violate its policies, was shared outside the platform.** The launch post offered photorealistic results "nestled perfectly in the actual landscape" and mentions neither a watermark nor a refusal policy; the watermark appears only in the update.

**What is NOT shown, and corrects this section's earlier wording.** The "Considered in this batch and not logged" list above described the case as "generated content inside a reference platform". **Google says the generated images did not appear in the main Google Earth experience for others to see.** The fakes were made with the reference tool and left it as screenshots; **they were not inserted into the reference record.** R1 has not seen any of the shared images, and "appear to violate our policies" is Google's judgment, not a finding that any image deceived anyone. NPR's reports of specific fakes (the Bahrain base, on Bellingcat's account) are not confirmed here.

**How confirmed.** Google's post was fetched and read in full on 4 October 2026 (sha256 of the HTML begins `344a5b41b562c2b1`); every quotation was machine-checked against the live text, and its 31 July statement matches NPR's quotation of Google.

**Why it matters here.** **The base layer investigators use to check satellite imagery was offered, for a day, as the raw material for photorealistic fakes of real places**, and the safeguard named was a watermark readable by the generator's own tools. **Marking the fake does nothing to make the real checkable**, which is the asymmetry this corpus keeps meeting.

## SRC-010, 29 October 2026. MA. A peer-reviewed review of meta-analyses reports another meta-analysis's wilting-point figures as its plant-available-water figures.

**Written by R1 Research Lead.** **Sources:** Schmidt et al. (2021), *Biochar in agriculture – A systematic review of 26 global meta-analyses*, GCB Bioenergy 13, 1708–1730; Razzaghi, Obour & Arthur (2020), *Does biochar improve soil water retention? A systematic review and meta-analysis*, Geoderma 361, 114055. Nodes: `schmidt-biochar-agriculture-26-meta-analyses-2021`, Key claim 2; `razzaghi-biochar-soil-water-retention-meta-analysis-2020`, Key claim 1.

**What the review says.** Summarizing Razzaghi et al. (2020): *"In coarse-textured soils, available water increased by 47%, in medium-textured soils by 9% but in fine-textured soils, biochar had no significant effect."*

**What the original says.** *"FC and WP significantly increased for the coarse-textured soils (by 51% and 47%, respectively), and moderately for the medium-textured soils (by 13% and 9%, respectively)."* And for available water (AW): *"Biochar significantly increased AW in the coarse-textured soils (by 45%) compared to the medium- and fine-textured soils (by 21% and 14%, respectively)"*. **47% and 9% are the original's wilting-point (WP) figures, not its available-water figures**, which are 45%, 21% and 14%; the original describes the fine-textured increase as marginal, not absent.

**How confirmed.** Both papers read from Steward-supplied copies of the publishers' PDFs on 29 October 2026 (sha256 of Schmidt begins `efceb94f9c02e787`; of Razzaghi, `f83cc0e98697d86c`); every quotation machine-checked against the extractions.

**Why it matters here.** **R1 carried the review's 47% into a draft application before reading the original**, and corrected it the same evening once the Steward supplied Razzaghi. **A review of reviews is a summary of summaries: cite the meta-analysis itself for any number.** Not logged as an FAB entry because the error is the source's; the draft carrying it had gone to the Steward alone, as a working copy.
