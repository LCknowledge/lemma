# The Epistemic Stack — Research Corpus

> **A knowledge graph of the sources, arguments, and evidence that inform indelible.Systems as epistemic / verification infrastructure.** This corpus exists to capture *what is known* (and by whom, and how well-established) about verifiable trust, provenance, AI verification, and the epistemic conditions for coexistence, so that indelible's design is grounded in the frontier rather than in assertion.

**Maintained by:** R1 Research Lead, `Lemma Cooperative`, under the Steward's direction, from 3 October 2026, when the Steward opened the seat to hold the corpus. *(Read "1D Security/Quality (research advisory), under C.I.C. direction" until then, although 1G wrote every convention added after 6 September.)*
**Started:** July 11, 2026.

**Corpus at a glance.** ⚠ **Do not read a count from this file.** **Counts live in [`INDEX.md`](INDEX.md) and [`CITATIONS.md`](CITATIONS.md), both generated, and the cluster narrative lives in the Master map below.** **As of 17 September 2026, counted rather than remembered: 261 source nodes, 15 clusters, 262 citation entries with 0 ratified, and **10 written syntheses**: the consolidated slate of 7 (five theses, one survey, one brief) complete as of 17 September, plus 01, 02 and 03 which the consolidation did not retire.** *(This line read "223 source nodes, 9 clusters, 5 written syntheses" until 17 September. **It was stale by 38 nodes and 6 clusters within four days of being written**, which is the recurring cost of a hand-maintained count sitting above the warning that tells you not to trust hand-maintained counts.)*

```bash
cd docs/technical/corpus/tools && python3 reindex.py && python3 gen_citations.py
```

> 🚨 **A duplicated cluster table was removed from this spot on 12 September 2026, and it had drifted badly.** **It read 148 nodes against an actual 223, `sensor-roots` 4 against 42, `adversarial-analysis` 13 against 33, and `competitive-landscape` 37 against 46.** ⭐ **Its own instruction said "a stale count is the first sign the map has drifted from the filesystem," which is precisely what happened, because a hand-maintained count in a file nobody regenerates is a promise nobody keeps.** **There is now ONE cluster table in this document, in the Master map, and it carries narrative rather than authoritative counts.**
>
> ✅ **Resolved 3 October 2026, kept for the record: a second drift, flagged rather than fixed, was that the "Maintained by" line above said 1D Security/Quality.** **Every convention added since 6 September, the non-English rule, conception evidence, the citation methodology and this repair, was written by 1G at C.I.C. direction.** **1G has not changed the line, because who owns this document is the C.I.C.'s call and not an agent's.**

Update this table whenever a cluster is added. A stale count is the first sign the map has drifted from the filesystem.

---

## Why this is a graph, not a chronicle

The coordination system (`docs/coordination/`) is **chronological**: it records what happened when, and consolidates weekly → monthly → yearly. This corpus is **topical**: it records what is known and how sources relate. We keep the *philosophy* of the coordination process, progressive consolidation from raw to canonical, one index as source of truth, honest provenance on everything, but express it as a graph of source nodes rather than a time series.

## The permanence principle (why we capture substance, not just links)

**Links rot.** A corpus that is a list of URLs is dead within a decade. So every node captures the source's key claims and quotes **in-repo**, with the URL and an access date recorded as provenance. The knowledge survives the link. This is indelible's own thesis, permanence, provenance, and not trusting an intermediary to hold the record, applied reflexively to our own research. The archive practices what the protocol preaches.

---

## Structure

```
corpus/
  README.md      ← curated narrative map + conventions + registries (source of truth for logical structure)
  INDEX.md       ← GENERATED exhaustive registry (by tools/reindex.py) — never hand-edit
  CITATIONS.md   ← GENERATED single source of citable truth (by tools/gen_citations.py) — never hand-edit
  sources/
    <cluster>/   ← nodes sharded by DISCOVERY CLUSTER (immutable): ai-futures/, verification-stack/, market-demand/, ...
  syntheses/     ← SYNTHESIS-NN-<slug>.md — topical lenses that cut across clusters (the "rollup" analog)
  tools/
    reindex.py       ← regenerates INDEX.md + the theme index from frontmatter
    gen_citations.py ← regenerates CITATIONS.md from cite_* fields and ```refs blocks
```

**Organizing principle: shard by discovery-cluster, tag by theme, synthesize by topic.** Never folder by topic, most nodes belong to several topics at once, so a topical tree forces false single-parenthood and constant re-filing. A node's *discovery cluster* (the research walk that first captured it) never changes, so sharding on it is churn-free. All cross-cutting topics live in `themes:` tags and in `syntheses/`. This mirrors the coordination system sharding by time, not topic. (See [`INDEX.md`](INDEX.md) for the exhaustive generated registry.)

**Graduation path:** raw node capture (`sources/<cluster>/`) → thematic synthesis (`syntheses/`) → when a claim hardens into a settled indelible position, it graduates into the design canon (`../canon/DESIGN_HARDENING.md`, `../RESEARCH_FRONTIERS.md`). Research does not live here forever; it feeds the canon.

---

## Conventions

### Source node frontmatter (stable schema — do not break the field names)

```yaml
---
node: <kebab-slug>              # stable ID, never reused; == filename basename
cluster: <cluster>             # immutable: the discovery walk (= folder). First-capture wins; never moves.
themes: [<theme>, ...]         # mutable: cross-cutting tags from the REGISTERED VOCABULARY below
status: queued | captured | analyzed | synthesized
title: "<source title>"
author: <author / org>
url: <url>
source_type: scenario | article | paper | org-site | reading-list | video | forecast
date_published: <YYYY-MM-DD or "unknown">
date_captured: <YYYY-MM-DD>     # when WE pulled it (provenance)
epistemic_status: <one honest line: primary-source | forecast/scenario | opinion | peer-reviewed | secondary, + caveats>
relevance: <which indelible invariants/threads this touches>
parents: [<node slugs that led here>]     # slugs, never paths — so files move freely
children: [<node slugs or raw urls this spawned>]
---
```

### Stability contract
`node:` = permanent ID (never reused). `cluster:` = permanent (first-capture wins; a node never changes cluster even when cross-referenced elsewhere). `themes:` = mutable (absorb all re-categorization). All cross-references use **slugs, never paths** (`parents`/`children`/`[[wikilinks]]`), so files can move between clusters or the corpus can be reorganized without breaking links. Note: `[[slug]]` links are navigational aids for humans/grep, not a live-resolving layer; `INDEX.md`'s per-node paths are the real locator.

### Capture ritual (the archival protocol — mirrors the coordination sync-protocol)
For each new node: (1) assign `cluster` = the current research walk; (2) tag `themes` from the registered vocabulary; (3) set `status`; (4) capture the source's substance in-repo (permanence principle); (5) **fill the `cite_*` fields and any ` ```refs ` block, per Citations below**; (6) **for any source that is a web page rather than a fixed document, secure an archival snapshot per the section below**; (7) run `python3 tools/reindex.py` **and `python3 tools/gen_citations.py`** to refresh `INDEX.md` and `CITATIONS.md`.

### Archival snapshots for web sources. Adopted 21 September 2026 at C.I.C. direction.

**The problem this closes.** A PDF we extract locally cannot move under us. A web page can be edited or deleted tomorrow, and a citation pointing at it would then point at nothing. **Two of the sharpest quotations in this corpus are on vendor pages**, including a manufacturer conceding the analog hole about its own product, and a vendor naming authenticity as a quantity it trades. **Those are exactly the sentences a publisher might quietly revise.**

⭐ **This is our own trust-topology argument applied to our own citations, which is why it is a rule rather than a courtesy.** **We argue that an assertion by an interested party is worth less than a record anyone can check. A quotation resting only on our own copy is an assertion by an interested party.**

**Five things make a snapshot qualify. A capture missing any of them is not a snapshot.**

1. **Third-party custody.** The copy is held by an archive with no stake in us or in the source, such as the Internet Archive's Wayback Machine. ⛔ **A copy we host proves what we read and proves nothing about what the page said.**
2. **The archive fetched it; we did not supply it.** Use a save endpoint that makes the archive's own crawler request the live URL. ⛔ **Uploading a file we produced is our copy with somebody else's logo on it.**
3. **A dated, immutable, addressable URL**, of the form `web.archive.org/web/<14-digit timestamp>/<original url>`. **That timestamped URL is the citation's referent. Record it; do not cite the bare live URL alone.**
4. 🚨 **THE QUALIFYING TEST, and it is the one that will actually fail: fetch the snapshot and search it for the quoted text.** ⛔ **Do not assume. Many pages render their text with JavaScript and archive as an empty shell, so a snapshot can exist, return 200, and contain none of the words you are citing.** **If the quoted text is not in the snapshot, there is no snapshot.**
5. **Keep the local extraction as well, because it does a different job.** ⭐ **Our copy is evidence about OUR conduct: that we did not invent the quotation. The third-party snapshot is evidence about the SOURCE: that the page really said it.** **Neither substitutes for the other and a node should carry both.**

**Two preferences that strengthen a snapshot.**

*   ⭐ **A snapshot predating our own read is stronger than one we triggered**, because it cannot be an artifact of our retrieval. **Check the archive for an existing capture first and prefer the earliest one containing the text**, recording a fresh capture alongside it if the earliest is old.
*   **Where the material is load-bearing, take a second snapshot at a different archive.** Capture mechanics differ, and a page that archives poorly at one may archive cleanly at another.

**When it cannot be done, say so rather than leaving a silent gap.** Robots exclusions, paywalls, login walls and publisher opt-outs all block archiving. **The honest state is recorded in `epistemic_status`: no independent snapshot exists, and the quotation rests on our read alone.** ⛔ **That is a ratification flag, not a defect to hide.**

⛔ **What a snapshot does NOT do, stated because the word invites the error.** **It fixes the referent. It does not add evidentiary weight.** **"Archived" is not "verified" and is not "true."** **A permanent snapshot of a vendor's marketing page is a permanent record of marketing copy.**

⭐⭐ **And a check that turns the convention into an instrument rather than an insurance policy. At ratification, re-read the live page and compare it against the snapshot.** **A divergence is itself a finding.** **A vendor quietly revising an explanation of its own product is material to this corpus, and without the snapshot we would never know it happened.**

**Fields.** `cite_archived:` carries the timestamped snapshot URL and `cite_archived_date:` the capture date. ⚠ **The generators do not read these yet, so the enforcement point is RATIFICATION**, where a human is already required before anything external may cite the entry. **Adding a gap-report hook to `gen_citations.py` is a small, optional improvement and is not done.**

**Scope.** **Binding on new captures, and on any web-sourced node entering the ratification queue.** ⛔ **This is not a retroactive sweep of every `org-site` node in the corpus.**

⚠ **Steward ruling, 4 October 2026: the Wayback Machine is not a usable referent.** It returned errors to the Steward as well as to R1, so **a Wayback URL is not something other readers can reliably open. A source that readers cannot reliably reach by any other route cannot be used.** In practice: (1) a web source that is live and openly reachable is cited at its live URL, with `cite_archived: unavailable: <reason>` and the limitation stated in `epistemic_status`; (2) **a source reachable only through an archive capture is dropped**, like any other unreachable source (Steward, 4 October); (3) the third-party snapshot remains the stronger record wherever an archive a reader can actually open holds one. **The five qualifying conditions above still define what counts as a snapshot; this ruling says the Wayback Machine cannot currently supply one.** Recorded by R1.

⭐ **The test, as the Steward refined it later on 4 October 2026: if the URL listed in the node's citation is reachable and the information that substantiates the node is viewable on that page, the node is kept.** **Wayback errors are not a reason to drop or hold a source.** A source is dropped only when its own cited URL no longer shows the substantiating text and nothing else a reader can open does. **How to apply it:** re-fetch each cited URL (the node's `url` and every `refs` URL), search the page for every quotation the node takes from it, and record the date and result in `epistemic_status`, with `cite_archived: unavailable: ...` stating why there is no snapshot. **A page that blocks automated fetches but opens in a browser is still reachable**; say how it was read. Recorded by R1.

### Non-English sources, and how a translated quote is written. Binding, C.I.C., 10 September 2026.

**Do not exclude a source because it is not in English.** The sweep of non-Western vendors failed on 10 September precisely because it was run in English and returned SEO aggregations rather than primaries. **A language barrier is a research gap, not a boundary.**

**Every translated quote carries its original alongside it, with a locator precise enough that a reviewer finds the source text without searching.** The pattern:

> **[Translated text.]**
>
> *Original, [language], [precise locator: section, page, paragraph, figure, or clause]:* "[verbatim original-language text]"
>
> *Translation ours.*

**Four rules follow, and the reason for each.**

1. **The original is verbatim and is never paraphrased or transliterated away.** A reviewer who reads the language must be able to check our reading against the words, not against our summary of the words.
2. **The locator points into the source as published**, not into our copy of it. A page number in a PDF we extracted is useless if the published document paginates differently; name the section or clause as the document numbers it.
3. **Mark the translation as ours.** It is our work product and carries our errors. **This is the same discipline as `cite_provenance: ours` for figures we derived**: a reader must be able to tell where the source ends and we begin.
4. **Where an official translation exists, prefer it, cite it as its own source, and say that it is official.** A regulator's own English text is a primary document. Ours is an interpretation.

**Why this is a rule rather than a courtesy.** The corpus already holds a node whose Chinese material is **a law firm's analysis of a draft**, whose primaries are unread and in Chinese, and whose stated effective date came from a search summary rather than from any source we opened. **That is three degrees of separation from the law, inside a node that an artifact might cite.** Reading the primary is the fix; **carrying the original text beside the translation is what makes the fix checkable by somebody other than the agent who did it.**

### Full text or nothing. Binding, C.I.C., 7 September 2026.

**An abstract is not source material for a node.** Neither is a landing page, a search-result snippet, or a summary of a summary. **A node asserts that the source has been opened, and that assertion must be true of the whole thing being cited.**

**Three rules follow.**

1. **Say in `epistemic_status` exactly what was read**, in those words: read in full, abstract only, first N pages, landing page only, extracted from PDF, obtained via a rendering browser. **A reader must be able to tell what you actually opened without asking.**
2. **When full text is blocked, ask the C.I.C. rather than writing around it.** Paywalls, lead-capture forms, Cloudflare interstitials and script-rendered pages are the common cases. **Do not substitute an abstract and do not submit a form with the C.I.C.'s details.** Say what is blocked and what would unblock it.
3. **If a node was written from a partial source and the full source later arrives, replace the node and say so in `epistemic_status`.** The correction stays visible; it is not tidied away.

### Cohesion on edit. Binding, C.I.C., 9 September 2026.

**A node is one document, not a stack of appended sessions. When you add to a node, re-read the whole file and make it coherent before you call it done.**

**The frontmatter is a claim about the document, and appending silently falsifies it.** Check every one of these against what the node now actually contains:

`epistemic_status` (does it still describe what was read?) · `title` and `author` (do they still name all the sources?) · `relevance` · `themes` · `parents` and `children` · **the Summary**, which is usually written against the original scope · **and the fixed body-section order**, because new material appended to the end lands in whatever section happened to be last rather than in Key claims where source material belongs.

**Why this is a rule and not tidiness.** On 9 September a node was extended with a second body of primary research, and its `epistemic_status` was left reading *"this half is NOT sourced here... search-result summary only."* **A reader trusting the frontmatter would have been told the node was weaker than it was, by the node itself.** The same pass found a second node whose `relevance` field still carried a phrasing that a correction lower in the same file explicitly identifies as misleading.

**That is the same class of error as citing a source nobody opened, and in one way it is worse: a stale frontmatter line is authored by us, so a reader has no reason to doubt it.**

**Forward references are fine and are not this.** A slug in `children` with no node yet is spawned-but-unwritten and belongs on a tracker. **Say so where it could be mistaken for a broken link.**

**Why this is a rule and not a preference.** A corpus whose nodes are abstracts is a reference list wearing a costume, and the whole point of the registry is that a reference list is not a citation. **The Birthmark Standard node was written from an abstract on 7 September and replaced from the 32-page full text the same day.** The full text differed materially: it named a foundation, a validator joining fee, an on-chain edit-lineage design, and a robustness claim that does not obviously follow from its own mechanism. **None of that was in the abstract, and one of those four is a caution we would have missed.**

### Conception evidence. Binding, C.I.C., 10 September 2026.

**Why this exists.** The C.I.C. has recorded that **indelible is effectively Lemma's first test setup**, that work done inside this repository is where patentable subject matter is being generated, and that **the indelible-built IP portfolio is intended to transfer to Lemma** once legal and engineering settle patent eligibility across the directory. **That makes this corpus patent-relevant material rather than only research notes.**

**Conception evidence costs one section per node to record now and cannot be reconstructed later.** A reader must be able to tell, without asking anyone, **which sentences are the source, which are our analysis of the source, and which are an idea that originated here.** The corpus already draws the first half of that line: figures we derived get no external citation and are marked as ours. **This extends the same discipline to design ideas.**

**The section, placed after Relevance and before Open questions where it applies:**

```markdown
## Ours, and when

- **[The idea, stated in one or two sentences, specifically enough to be recognized later.]**
  - **Originated:** [name of the person] · [date]
  - **Written against:** [the prior art in hand at the time, by node slug]
  - **Status:** [idea only · specified · prototyped · tested]
```

**Four rules, and the reasons.**

1. **Name a person, never a role and never an agent.** ⚠ **Inventorship is a question about natural persons.** A conception record attributing an idea to "1G" or to any agent is **worse than no record**, because it puts a non-person in the place a filing needs a human and invites exactly the challenge it was written to prevent. **Where an agent's analysis prompted a human's idea, record the human as originator and the analysis as what it was written against.** **This is L1's call to refine and 1G has no standing in it; the rule here exists so the record is not actively misleading while L1 decides.**
2. **Record what the idea was written against.** This is the part with the value in it. **An idea recorded alongside the prior art its author had already read is a much stronger record than the idea alone**, and this corpus is unusually good at supplying exactly that.
3. **Do not write a conception section unless something was genuinely conceived.** Summarizing a source is not conception. **A corpus full of ceremonial conception blocks is worth less than one with six real ones**, and it would make the real ones harder to find.
4. **Status is honest and moves forward only.** *Idea only* is a perfectly good terminal state for most entries.

**⚠ And the open item that travels with all of this, routed and not answered here.** **Public disclosure can bar patentability.** The United States allows a twelve-month grace period; most other jurisdictions, the EPO among them, apply absolute novelty, where one public disclosure before filing ends the right. **This repository has an external teammate remote.** **Whether, when and to whom a node describing a candidate mechanism may be visible is an L1 and L0 question, flagged by 1G on 10 September 2026 and not decided by any agent.** Until it is decided, **write conception sections as though they will be read by a patent attorney and by nobody else.**

**Referring to the Steward's own recorded thinking. Steward ruling, 21 November 2026.** A node's analysis sections (Relevance, Open questions) **may refer to the insights and content of the Steward's listening sessions and other recorded reasoning where that connects the source to the Steward's thinking and makes the connection useful or actionable**, citing the record it comes from (for example `docs/foundation/transcriptions/2026HintonLecturesAndBittensorWhitepaperRead_listening-sessions-analysis.md`) and marking it as the Steward's. **That material is never entered as source material**: it does not go in Key claims, `refs` or `cite_*` fields, and a node is never written about it. A conceived idea is still recorded only under *Ours, and when*, and Blocker 9 (no disclosure decider) still governs anything describing a candidate mechanism. Recorded by R1.

**Two bodies of conception evidence already exist outside the corpus** and are recorded here so they are not lost: **the transcription text files** and **the translation lexicon**, both of which carry vision-level conception. **They are not superseded by this convention.** The corpus records what is conceived alongside the art it was conceived against; those files carry the earlier and broader record.

### Registered theme vocabulary
New themes are added here **deliberately** (keeps tags from rotting into synonyms). Current set:
`anchor-vs-reach` · `trust-in-function-not-org` · `attested-computation` · `unforgeability-vs-surveillance` · `interpretability` · `verification-rnd` · `threat-models` · `epistemic-infrastructure` · `ai-control` · `coordination-theory` · `paradigm-timeline` · `applied-stack` · `capture-provenance` · `hardware-tee` · `decentralized-substrate` · `verifiable-inference` · `verifiable-computation` · `model-supply-chain` · `market-demand` · `competitive-landscape` · `mission-kin` · `regulatory` · `standards-bodies` · `evidentiary` · `sensor-root-of-trust` · `key-custody` · `privacy` · `post-quantum` · `formal-models` · `public-goods-governance` · `organizational-form` · `patent-commons` · `certification-mark` · `insurance-economics` · `archival-science` · `computational-photography` · `reconstruction-provenance` · `remote-sensing` · `perception-spoofing` · `gnss` · `earth-observation` · `environmental-mrv` · `embodied-agents` · `software-licensing` · `consent` · `indigenous-data-sovereignty` · `metrology`

**`software-licensing` registered 17 November 2026 by R1, for the licenses of reconstruction code (Proposal I, thread 1).** **`consent` and `indigenous-data-sovereignty` registered 21 November 2026 by R1, for CoBuild's request (PC-64, area A).** **`metrology` registered 23 November 2026 by R1, for the walk's foundations (strand d): measurement, uncertainty, calibration and traceability.** **Cleaned 4 October 2026 by R1, on the Steward's direction (tracker D21, now closed): 43 themes, every one in use, and no tag in use outside this list.** **Theme tags name subjects, never house conventions** (Steward, 4 October 2026): no entity, venture or product names, no internal process labels (claim law, design inputs, ADR numbers). Eleven such tags were removed, `indelible-positioning` among them. Near-synonyms were merged into one registered tag each (for example `sensor-roots` into `sensor-root-of-trust`, `adversary-models` into `threat-models`, `veracity` into `certification-mark`). Fifteen subject tags already in use were registered. **To add a theme, add it here first.**

### Body sections (fixed order)
1. **Summary** — what the source is, in a few lines.
2. **Key claims (with quotes)** — the substance, captured so the link can die.
3. **Relevance to indelible** — our analysis: how it supports, complicates, or challenges the value proposition.
4. **Ours, and when** — *(optional, and only where something was genuinely conceived. See Conception evidence above.)*
5. **Open questions** — what it leaves unresolved for us.
6. **Child links to follow** — the branches out, fed into the map below.

### Node status legend (used in the map)
`☐ queued` · `◐ captured` (substance pulled) · `● analyzed` (relevance written) · `★ synthesized` (folded into a synthesis or canon)

---

## The research register

**Retired 21 November 2026, at the Steward's direction: the corpus no longer keeps its own tracker.** All held research work (the queue, partial and blocked items, citation and sourcing defects, findings owed to the narrative) is in **one place, the sprint file's Research register**, [`../../coordination/SPRINT_STATUS.md`](../../coordination/SPRINT_STATUS.md). **Read it before adding a node**, so work is not duplicated. The tracker is kept whole and read-only at [`../../archive/TRACKER_competitive-landscape_retired-2026-11-21.md`](../../archive/TRACKER_competitive-landscape_retired-2026-11-21.md), so every ID resolves; its working method is in [`../method/INTERNAL_research-protocol.md`](../method/INTERNAL_research-protocol.md).
---

## Citations. Binding, C.I.C., 9 September 2026.

> **⚠ SUPERSEDED BY [`CITATIONS.md`](CITATIONS.md), which is GENERATED.** The hand-maintained table below reached **25 entries against 144 nodes** and fell further behind on the day it was measured. **It is kept, not deleted**, because its 25 APA strings are hand-curated and correct; they are the **migration backlog**, to be moved into their nodes' `cite_*` fields and then removed from here. **Add nothing new to it.**

**`CITATIONS.md` is the single source of citable truth.** Every external claim in every artifact resolves to one entry in it, and each entry is **generated from the node rather than retyped alongside it**. Regenerate with `python3 tools/gen_citations.py` after any capture batch, alongside `reindex.py`.

**Why generated and not curated.** Every citation failure on record came from a representation drifting from the thing it represents: three dead citations on 7 September, a $90B that was $45B, a pointer to the wrong NAIC document. **One source, many derived views, verification by re-derivation.** It is the protocol's own thesis applied to our scholarship.

### A node is not one citation

**A node's own subject is one citation, and every source it quotes or points to inside its body is also a citation. All of them belong in the master list**, so that everything the corpus references is referenceable. *(C.I.C. direction, 9 September 2026.)*

**Primary citation:** flat `cite_*` fields in frontmatter. They are **additive and optional**, so the stable schema above is unchanged and the existing `reindex.py` parser is untouched.

`cite_authors` (APA form, `Surname, F.`, joined by `, & `) · `cite_year` · `cite_date` (`2026, March 17`) · `cite_title` (**the source's own title, without our framing**) · `cite_container` · `cite_publisher` · `cite_volume` · `cite_pages` · `cite_doi` · `cite_identifier` (arXiv, patent or standard number) · `cite_type` (`journal`/`preprint`/`report`/`webpage`/`patent`/`standard`/`legal`/`book`) · `cite_status` · `cite_provenance` (`external`, `ours`, or `composite`).

**Sources referenced inside the node:** a fenced ` ```refs ` block in the body, one entry per `- key:` line. See [`ledger-provenance-patent-landscape`](sources/competitive-landscape/ledger-provenance-patent-landscape.md), which references six patents and a specification section, none of which has a node of its own and all of which are separately citable.

**`cite_provenance` values.** `external` is the default. **`ours` excludes a node from the reference list entirely**, because claim law says figures we derived get no external citation and must be marked as ours. **`composite` means the node has no single primary source of its own** but its `refs` block still contributes.

### Two review gates, and only one of them is an agent's

| State | Meaning | Depth |
|---|---|---|
| `unverified` | **No agent has opened this source and judged it.** Carried over from existing frontmatter, or newly generated and not yet reviewed. | none |
| `agent-verified` | **An agent opened the source and judged it viewable and content-worthy for inclusion and consideration.** Set this where the node's `epistemic_status` already asserts what was actually read. **It does not assert a field-by-field check of the bibliography.** | **Layer 1: the landscape scanned and its seen geography understood.** |
| `ratified` | **Approved for external use.** Requires zero gaps **and the process below.** | **Layer 2: deep enough to speak on it publicly.** |

### What ratification actually requires. C.I.C. ruling, 24 September 2026, replacing the two-reviewer rule of 10 September.

**Ratification is done by the person working the material.** It is not a rubber stamp on an agent's reading. That person confirms, for each node:

1. **The node is a complete record.**
2. **Its link opens the source it names.**
3. **The source is openly accessible.**
4. **Every quotation and reference drawn from it matches the source**, checked in place and then in a second pass through the whole source.

**No second reviewer is required.** The 10 September rule paired the working human with 1D; the C.I.C. ruled on 24 September that ratification belongs to the person working the material. Deeper study of a source can continue after it is ratified; ratification certifies the four checks above.

The `agent-verified` state still records only that an agent opened one source and got its bibliography right: a landscape scan, not knowledge deep enough to be questioned on it in a room.

**The practical consequence, stated so nobody is surprised by it:** ratification is deliberately slower than verification, and **the ratified set will always be much smaller than the corpus.** That is correct. **Prioritize ratification by what artifacts actually need to cite**, never alphabetically and never by working through the list.

**The bibliographic field check belongs to this gate, and it was moved here on 10 September 2026.** Until that date the definition chart said `agent-verified` meant *"an agent confirmed every citation field."* **That disagreed with what the corpus was actually built on**, which is that a capturing agent opens a source and judges it viewable and content-worthy for inclusion and consideration. **The chart described a field audit nobody had run, and 128 of 170 entries sat in `unverified` because of a check that was never part of the capture ritual.** Corrected at C.I.C. direction so the states say what the work actually is.

**The check itself is not dropped, because it is the check that has caught real defects.** On 7 September three citations that had passed a careful appendix review failed on first contact with their primaries: a percentage attributed to a page that does not contain it, a $90B figure the cited report puts at $45B, and a pointer to the wrong NAIC document. **All three would have survived any amount of having-read-the-source, because they were field errors rather than reading errors.** So the field check now runs where it has the most leverage and the least cost: **at ratification, on the far smaller set that is actually going somewhere, with the two reviewers who are already working the source together.** **Checking 170 bibliographies to release perhaps a dozen is effort spent in the wrong place; checking the dozen is not.**

**BINDING: only a `ratified` entry may appear in an external artifact.** An artifact cites by **citation key**, which is the node slug for a node and the `key:` for a referenced source. **Copy the APA string from `CITATIONS.md` rather than retyping it, and carry the key alongside it** so any reader can trace the claim back to the captured source.

**A node claiming `ratified` while gaps remain is demoted to `agent-verified` by the generator and listed in the ratification queue**, because a ratification that outruns its evidence is the failure this whole apparatus exists to prevent.

**The generator also refuses to merge two node files claiming one slug**, and reports the collision instead. A citation key that resolves to two different sources is the worst thing this file could do.

---

## Citation registry — RETIRED 10 September 2026

**The hand-maintained registry that lived here is gone, and nothing was lost.** Its 25 APA strings were migrated into their nodes as `cite_*` fields, and [`CITATIONS.md`](CITATIONS.md) now generates the reference list from those. **Its corrections were migrated too**, which was the part that mattered: the dates it had corrected, the source it flagged as **not containing the claim attributed to it**, and a date discrepancy that existed nowhere else and is now resolved in `gartner-deepfake-cio-2025` (the deck appendix is the half that is wrong).

**Why it was retired rather than kept.** It reached **25 entries against 144 nodes** and fell further behind on the day it was measured. **A second hand-kept list describing things that already describe themselves is the drift this whole apparatus exists to prevent.**

**Read `CITATIONS.md`, not a reference list, when you want to know whether a claim holds.** A reference list is a set of plausible titles. A node has been opened.
## The 10 September 2026 alignment pass, and the one thing it left open


**Every node in the corpus was brought onto the current citation methodology on 10 September 2026**, at C.I.C. direction. **110 of 152 nodes carried no `cite_*` fields at all**, so the generator had been deriving their references from the legacy `author`, `title` and `date_published` fields. That derivation is why the reference list contained strings like *"multiple (Becker/Wahle/Ruas/Gipp, 2018)"* in the author position. **Field gaps fell from 544 to 96.**

**Two generator defects were found and fixed in the same pass, both in the APA rendering rather than in the data.** The in-text form named only the first author regardless of how many there were, so a four-author RFC read `(Adams, 2001)` where APA 7th requires `(Adams et al., 2001)`. **Counting authors is the hard part and the fix says why in its own docstring:** `cite_authors` is stored as `Surname, F. M.` joined by `, & `, so splitting on a comma separates a person from their initials and splitting on `, & ` counts a four-author list as two. Each author is now matched as a surname followed by initials. Two corporate authors also rendered with a stray comma before the ampersand.

### ⚠ The open item, and the first framing of it was wrong

**Written 10 September, corrected the same day, and the correction is the useful part.** The first version of this section said 31 nodes were composite, only one carried a `refs` block, and the work was therefore "write a `refs` block for each of the 30." **That was a count dressed up as a diagnosis.** Surveying what those 31 nodes actually opened showed they are three different problems, and only a few of them want a `refs` block at all.

**`composite` had been over-applied, by this role, in the same pass.** The rule is that a composite node has **no single primary source of its own**. A node with one opened primary and several sources merely mentioned around it is not composite; it is an ordinary node whose satellites belong in `refs`. Marking it composite removes it from the reference list and makes an opened source uncitable for no reason.

| Group | What it is | What it needs | Count |
|---|---|---|---|
| **A. Single primary, satellites around it** | One source opened and citable; others named in passing | **Recategorize to `external`**, with the primary's real fields, satellites to `refs` | **~21** |
| **B. Genuine multi-document read** | Several primaries, all opened, no single one on top | **Keep `composite`, write a `refs` block.** This is the real work | **4** |
| **C. Sources not yet opened** | Named in the node, and the node says outright they were never fetched | **Hold at `unverified` until the ratification review opens them** | **3** |

**Group C is not a category of node. It is a queue.** `alignment-mechanism-cluster`, `timeline-benchmark-calibration` and `schelling-coordination` each state in their own `epistemic_status` that they were *captured from established knowledge* rather than fetched. **All three were held at `unverified` on 10 September**, because the ruled meaning of `agent-verified` is that an agent opened the source.

**These are not written off, and an earlier draft of this section was wrong to imply they could be.** *(It called them a "breadth map" and described that as a legitimate thing to hold indefinitely. C.I.C., 10 September 2026: a list of things we noticed but never looked at with purpose is not useful.)* **Every one of them matters and every one of them gets opened and surveyed properly, at the ratification review**, which is where the source is worked until we can be questioned on it. `schelling-coordination` makes the point: it is load-bearing in [`SYNTHESIS-01`](syntheses/Phase1CorpusSyntheses/SYNTHESIS-01-indelible-as-layer-1.md), which grounds the civilizational thesis in it. **A synthesis argument resting on a source nobody opened is a debt, not a design.**

**What must never happen is writing them a `refs` block to make the queue disappear.** That manufactures citability for sources nobody opened, which is precisely the failure this apparatus exists to prevent. **The `unverified` state is the honest record that the work is owed.**

**Group B is the countable work.** [`ledger-provenance-patent-landscape`](sources/competitive-landscape/ledger-provenance-patent-landscape.md) is the worked example, carrying six patents and a specification section that have no nodes of their own. [`evidentiary-standing-hash-and-ledger`](sources/competitive-landscape/evidentiary-standing-hash-and-ledger.md) was given its block on 10 September, making FRE 902(13) to (14), 12 V.S.A. § 1913 and the Goljan PRNU paper individually citable for the first time. **Two remain:** `verisk-customer-facing-collateral`, four documents read in full from the PDFs, and `camera-manufacturer-tier-2026`, the manufacturer primaries.

**Group A carries a cost that has to be stated rather than absorbed.** Recategorizing is one line per node, but doing it honestly means **opening each primary to confirm its real title, author and date**, because the legacy `title` field usually carries our own framing and the legacy `author` field is often a description rather than a byline. **Guessing a title from a URL slug is exactly the class of error that produced three dead citations on 7 September.** So Group A is roughly 21 sources to open, and until that runs those nodes stay composite and uncitable, which is the safe direction to be wrong in.

**The rule to carry out of this:** `composite` is a statement that a node has no primary, and it should be rare. **If you find yourself marking many nodes composite at once, you are probably describing your own uncertainty about their bibliography rather than a property of the nodes.**

---

## Master map: the clusters, curated

> 🚨 **REBUILT 12 September 2026, and the reason matters more than the content.** **This section held a 147-line per-node ASCII tree of the July AI-futures walk.** **It covered roughly a quarter of the corpus, named no node captured after July, and was a hand-maintained duplicate of a generated artifact.**
>
> **`reindex.py` states the design in its own source: "INDEX.md is GENERATED, never hand-edit it. The README is the curated narrative map."** **The tree had drifted into being an exhaustive registry, which is INDEX.md's job, and a stale one, which is what hand-maintained duplicates become.**
>
> ⭐ **This is the corpus's own thesis applied to itself: one source, many derived views, verification by re-derivation.** **The per-node registry is [`INDEX.md`](INDEX.md), regenerated on every run and always current. What follows is what a generator cannot produce: why each cluster exists and what it settled.**

**Nine clusters, 223 nodes. Counts below are as of 12 September 2026 and are authoritative only in `INDEX.md`.**

| cluster | nodes | opened | why it exists, and what it settled |
|---|---|---|---|
| **`ai-futures`** | 37 | July 2026, via a Kokotajlo interview | **The theory and stakes layer.** AI 2027, AI 2040 Plan A, LeCun's world models, the verification-R&D field. **Source of the Layer 1 positioning thesis in Synthesis 01.** |
| **`verification-stack`** | 38 | July 2026 | **The deployed landscape, layers 0 to 5.** **Now also holds the 2026 arrivals: Apple Reference Image, Sony's depth check, DataTrails and SCITT, Anthropic's generation-side marking, and eIDAS Article 41.** |
| **`competitive-landscape`** | 46 | 7 September 2026, at C.I.C. direction | **The competitor walk.** **Settled that the ledger is not a differentiator: six independent instances, ending with Adobe and the CAI publishing Polygon-anchored provenance in IEEE in 2024.** **Closed at the 99-item checkpoint on 10 September.** |
| **`adversarial-analysis`** | 33 | 8 September 2026, seeded by the Buchanan forgeries | **Escalation 20's home, and the attack literature generally.** **Settled that the attestation gap is a property of the C2PA standard and of the formal model, not only of one exploit.** |
| **`sensor-roots`** | 42 | 10 September 2026, at C.I.C. direction | **The physical-root dive: can a sensor anchor a measurement?** **Walked to close-out 12 September.** **Settled that PUF-sensor resolution is five levels on one scalar, that the CIS PUF has a published break, and that the formal literature's minimum assumption is one monotonic bit rather than unclonability.** |
| **`insurance-beachhead`** | 11 | 7 September 2026 | **The sourcing-discipline cluster.** **Exists because three citations failed on first contact with their primaries; every figure in a deliverable now resolves to a node here or is not used.** |
| **`market-demand`** | 11 | — | **Sizing and demand evidence.** ⚠ **Commercial forecasts, opaque methodology, and claim law forbids any TAM-share claim built on them.** |
| **`governance`** | 4 | — | **Public-goods governance and the privacy critique of provenance**, including the World Privacy Forum's technical review. |
| **`agent-integrity`** | 1 | — | ⚠ **Barely opened. One node.** **Proposal D would be its natural home if the C.I.C. opens it.** |
| **`remote-sensing-integrity`** | 41 | 3 October 2026, the R-CON walk (R1) | **Perception spoofing and image manipulation:** LiDAR, camera-only and fused perception, GNSS spoofing and authentication, adversarial attacks on aerial and satellite analysis, fabricated satellite imagery. **Settled that a working sensor can record a false measurement (signal injection) and that the field's own SoK finds no defense aimed at prevention.** |
| **`embodied-agent-compromise`** | 18 | 3 October 2026, the R-CON walk (R1), via BT6 | **Robots and drones as compromised capture platforms:** command and state channels that trust any sender, from a 2015 surgical robot to 2026 quadrupeds; AI security tools and their overstated claims. |
| **`spatial-data-vendors`** | 19 | 4 October 2026, the R-CON walk (R1) | **What reality-capture, drone, BIM and Earth-observation vendors and forensic standards say about integrity**, and where they are silent. **Settled that signatures, where they exist, stop at the first processing step.** |
| **`environmental-mrv`** | 4 | 4 October 2026, the R-CON walk (R1) | **Satellite-measured carbon offsets (REDD+, California forests):** the dispute is over baselines and method, not the imagery. |
| **`wildfire-resilience`** | 6 | 4 October 2026, the R-CON walk (R1), for topic 1 | **The post-fire and pre-fire record:** CAL FIRE damage inspections, the xBD damage dataset, MTBS burn severity, utility inspection records (the Camp Fire report) and generated imagery during the 2025 Los Angeles fires. |
| **`mineral-resources`** | 6 | 4 October 2026, the R-CON walk (R1), for topic 2 | **Mineral reporting and site records:** NI 43-101, JORC and SEC S-K 1300 qualified-person regimes, the Brumadinho dam monitoring record, the tailings standard and the EU battery passport. |
| **`reconstruction-methods`** | — | 17 November 2026, Proposal I (R1), for `indelible.Infrastructure` | **Reconstruction methods and the licenses of their code and weights:** which may lawfully ship. **Opened by finding that Inria's research-only license travels inside repositories badged Apache-2.0** (Convex Splatting, 4D Gaussians). **Batch 3 found the same of Naver's non-commercial CroCo files, one dependency away from MapAnything, and that weights carry licenses of their own.** |
| **`consent-and-contribution`** | — | 21 November 2026, PC-64 (R1), for CoBuild Montana | **Consent, contribution and shared value:** how consent is given, recorded and withdrawn; how data's origin and contribution are credited; how value returns. **Opened with the sources of free, prior and informed consent and of Indigenous data sovereignty.** |
| **`trustworthy-record-foundations`** | — | 23 November 2026, the walk's strand (d) (R1) | **The foundations the trustworthy-record design rests on:** measurement and uncertainty (the VIM and the GUM), then diplomatics and the law of evidence beyond what `blockchain-recordkeeping` and `verification-stack` already hold, and the AI-governance primaries (PC-63). **Accuracy, as metrology defines it, is a closeness to a true value that is never given a number; what a record can carry is its uncertainty and its traceability.** |
| **`post-quantum-transition`** | — | 25 November 2026, Proposal G (R1), on the Steward's approval | **The post-quantum transition, read from the standards themselves:** FIPS 203, 204 and 205, NIST IR 8547 final, FN-DSA and HQC, SP 800-208, 800-227 and 800-230, NSA CNSA 2.0, the IETF's certificate and TLS RFCs and Executive Order 14412. **It asks what the transition means for a record meant to last: which half of a seal ages, by when, and how old anchors migrate.** |
| **`security-architecture`** | — | 28 November 2026, PC-65 (R1), for CoBuild Montana | **Security architecture for a small organization, read from primary sources:** keys that can be lost without losing the organization (threshold signatures, secret sharing, multisignature and recovery), sign-in, keeping data unusable except by contract, building a back end, constraining AI agents, the practice of threat modeling and vulnerability research, and a standing watch on computing changes. |

⚠ **Present on disk and not yet described in this map** (R1, 4 October 2026, counting rather than remembering): `blockchain-recordkeeping` (7), `computational-photography` (3), `network-ecosystems` (4), `reconstruction-provenance` (6), `standards-and-policy-bodies` (4). **The counts in this table drift; [`INDEX.md`](INDEX.md) is generated and current.**

### How to actually navigate this corpus

1. **For "what do we hold on X":** [`INDEX.md`](INDEX.md), which lists every node by cluster with themes and titles, and is regenerated on every run.
2. **For "what may I cite":** [`CITATIONS.md`](CITATIONS.md), generated, and **only a `ratified` entry may appear in an external artifact.**
3. **For "what did we conclude":** the **Synthesis registry** below.
4. **For "what is still owed":** the Research register in [`../../coordination/SPRINT_STATUS.md`](../../coordination/SPRINT_STATUS.md).
5. **For "is this current":** run both generators. **Never report a count from memory.**

```bash
cd docs/technical/corpus/tools && python3 reindex.py && python3 gen_citations.py
```


## Synthesis registry

`syntheses/` is always current: revised in place, with no correction blocks and no dated patches.

| File | What it is |
|---|---|
| [`syntheses/NARRATIVE.md`](syntheses/NARRATIVE.md) | The builder's narrative: the whole corpus as one argument in four movements (rails, infrastructure, applications, form), closing on an instrument another domain can use. Read once in order, then used as a design reference. Its citation set is the ratification priority list |
| [`syntheses/NARRATIVE_PART_2.md`](syntheses/NARRATIVE_PART_2.md) | Part 2 of the narrative: the lifecycle of a 3D or 4D spatial record (capture, processing, storage and custody, the capture platform, sharing and use), and where digital manipulation or generation can get in at each step. Points to part 1 rather than restating it |
| [`syntheses/THREAD_1_RECONSTRUCTION_LICENSES.md`](syntheses/THREAD_1_RECONSTRUCTION_LICENSES.md) | Proposal I, thread 1: which reconstruction code and weights may lawfully ship, as one table over the seventeen `reconstruction-methods` nodes (static splatting and photogrammetry, feed-forward, 4D), with the findings that cut across them and the questions left for counsel |
| [`syntheses/PC62_BITTENSOR_SUBNET_REGISTER.md`](syntheses/PC62_BITTENSOR_SUBNET_REGISTER.md) | PC-62, step 2 working register: every Bittensor subnet from mainnet chain state on 17 November 2026, with its self-declared identity, consensus mode, emission share and owner-held miner emission; what each measures and whether its verdict is an anchor or a reach are filled only as each subnet's own code is read |
| [`syntheses/PC62_BITTENSOR_TRUST_TEST.md`](syntheses/PC62_BITTENSOR_TRUST_TEST.md) | PC-62, step 3: whether any Bittensor subnet measures trust that reaches the ground. All 128 subnets by what their scores rest on; the commit-then-score loop (SN6, SN18, SN89) as the skeleton of C2, lacking an authenticated ground truth; verified inference and anchored inputs as two halves; operator-held judgment |
| [`syntheses/PC62_BITTENSOR_WHITEPAPER_COMPANION.md`](syntheses/PC62_BITTENSOR_WHITEPAPER_COMPANION.md) | PC-62, step 5: a plain-language companion to the bittensor.com whitepaper, section by section, keyed to the gaps the Steward named on the recordings, saying for each section whether it still runs on mainnet |
| [`syntheses/PC64_RESPONSE_TO_COBUILD.md`](syntheses/PC64_RESPONSE_TO_COBUILD.md) | PC-64: Lemma's single response to CoBuild Montana's research request on consent, contribution and shared value, with every deliverable as its own part (1 consent model and record; 2 data model for the chain; 3 measurement framework with Montana baselines; 4 value-sharing options; 5 money-flows map; 6 to 9 marked until written) and a generated reference list. **Deliverables are revised in this document only** |
| [`syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`](syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md) | Strand (d) of the trustworthy-record walk: what archival science and diplomatics, metrology, the law of evidence and AI governance (PC-63) say a record must be and carry to be trusted. Three independent properties (authentic, reliable, accurate); a seal answers for formation, not content; machine records judged by known error rate; no record form or capture standard read carries a result's uncertainty or calibration; Casey's certainty scale (sealing reaches C4, never C6); the OpenAI and Hugging Face incident; what the sources say a record would need to carry |
| [`syntheses/TRUSTWORTHY_SPATIAL_RECONSTRUCTION.md`](syntheses/TRUSTWORTHY_SPATIAL_RECONSTRUCTION.md) | Strand (e): Proposal I's threads 2 to 6 with sensors throughout and Proposal G, from sensor to anchor. Exact re-run against tolerance for 'built from these captures'; observed color against inferred geometry; reliability signals computed and discarded; accuracy at independent checkpoints as settled practice, unbound to the model; formats without provenance or uncertainty fields; rendered views as the most checkable step; sealing at the sensor needs the sensor; the anchor's history signatures unexamined. **Non-public under Blocker 9** |
| [`syntheses/POST_QUANTUM_DURABLE_RECORD.md`](syntheses/POST_QUANTUM_DURABLE_RECORD.md) | Proposal G, the `post-quantum-transition` cluster (13 nodes, 25 November 2026): the hash half of a seal holds; the signature half is deprecated after 2030 and disallowed after 2035 under NIST (EdDSA included), with federal signature deadlines in 2031; ML-DSA, SLH-DSA, LMS and XMSS replace it at 2,420 to 49,856 bytes a signature; **no source read says how a signature made before its algorithm is retired stays checkable**; Sui's migration covers future account signatures, not the validator signatures behind its history; two hash-only schemes leave the signer room to disown a signature. |
| [`syntheses/SECURITY_ARCHITECTURE_RESPONSE_TO_COBUILD.md`](syntheses/SECURITY_ARCHITECTURE_RESPONSE_TO_COBUILD.md) | PC-65: Lemma's single response to CoBuild Montana's security architecture request, round 2 (28 November 2026), answered question by question in CoBuild's order of urgency. **Questions 1 and 2 written**: payments (the three named cases against FIN-2019-G001, a decision map, rails with no percentage fee, fiscal sponsors' rules) and keys (five schemes compared with their failures and post-quantum status, what Sui supports natively, a custody pattern, post-quantum sign-in); **question 6** (threat-modeling methods and frameworks by size; how vulnerabilities are found; CVE, KEV, coordinated disclosure and security.txt; two example threat models; a learning path); **question 3** (each technique for keeping data unusable except by contract, by maturity, speed, trust, post-quantum status and documented attacks, including TEE.fail and DDRop; consumer devices; the honest limit); **question 4** (adopted software against a custom back end: CiviCRM's advisories, secure-by-design guidance, where flaws concentrate, a pattern); **question 5** (six building blocks for constraining AI agents, with sources and limits; what the agent-integrity cluster adds; a pattern for CoBuild's assistant); **question 7** (the first quarterly brief: elliptic-curve and RSA-2048 attack estimates, machines, the expert timeline, AI-found flaws and TEE attacks; a proposed format and sources). **All seven questions written; awaiting the Steward's review.** **Answers are revised in this document only** |
| [`syntheses/Phase1CorpusSyntheses/SYNTHESIS-05-escalation-20-attestation.md`](syntheses/Phase1CorpusSyntheses/SYNTHESIS-05-escalation-20-attestation.md) | The working brief for escalation 20, what device attestation can and cannot carry, for EE, 1A and 1D. The narrative does not carry its evidence. It moves to `superseded/` once escalation 20 is ruled |

Its companion is the Translation Lexicon, which carries the claims that may be said in a room, with the receipt behind each. The narrative carries the reasoning. Neither restates the other.

[`syntheses/Phase1CorpusSyntheses/`](syntheses/Phase1CorpusSyntheses/README.md) holds the nine numbered syntheses the narrative replaced as the maintained document, frozen and unmaintained. They were checked section by section against the narrative on 24 September 2026; the fifteen findings it does not yet carry are in the tracker, section 1, for the C.I.C. to place. Its README records what is known to be wrong in them and the numbered slate's own history, moved there from this README on 24 September 2026.

The numbered series is closed. Sourcing and citation defects go to the Research register in [`../../coordination/SPRINT_STATUS.md`](../../coordination/SPRINT_STATUS.md), item 8, and no claim in the narrative may rest on a node carrying `cite_status: unverified`.

---

## Recurring theme index (built as we go)

- **Verification-failure-as-catastrophe** — the doom path is an epistemic failure, not a capability failure: [[ai-2027-scenario]]
- **Verdict-ladder / false-VERIFIED-is-catastrophic** — [[ai-2027-scenario]]
- **Trust in the function, not the organization** — [[ai-2027-scenario]]
- **Interpretability limits under adversarial capability** — [[ai-2027-scenario]]
- **Attested computation as a loss-of-control defense** (model-to-ledger) — [[ai-2027-security-forecast]]
- **Security via unforgeability vs security via surveillance** (indelible's axiom vs the forecast's path) — [[ai-2027-security-forecast]]
- **The attestation gap** (verification/provenance under-explored in AI security) — [[ai-2027-security-forecast]]
- **Anchorless alignment** (behavior cannot distinguish aligned from faking; alignment has only a reach tier) — [[ai-2027-ai-goals-forecast]]
- **Interpretability as the candidate (untrusted) anchor** — [[ai-2027-ai-goals-forecast]]; the verified-interpretability project is the verdict-ladder applied to model internals
- **Paradigm disagreement / timeline is contested** — medians ~2030 not 2027, and paradigm-contingent: [[ai-2027-quant-forecasts]], [[lecun-world-models]]
- **Architecture-as-interpretability** (the "third lever": rebuild architecture for native legibility, not just data or methods) — [[lecun-world-models]]
- **indelible's thesis is robust across the LeCun-vs-Kokotajlo bet** — verification is valuable whether AI is assistant or scheming optimizer — [[lecun-world-models]]
- **Verification R&D as a pivot intervention** — CONFIRMED: the positive future is named "Verified Slowdown"; "invest in verification R&D" is an explicit now-item — [[ai-2040-plan-a]]
- **AI verification is "an extremely young and tiny, highly tractable field"** (the opportunity statement) — [[ai-2040-verification-plan]]
- **Two verifications wear the same word** — creator-authenticity (trust the cooperating device owner; indelible's home) vs treaty-enforcement (trust no adversary hardware; taps + recompute). A threat-model boundary, not a contradiction — [[ai-2040-verification-plan]]
- **The anchor-tier critique of "AI for epistemics"** — their epistemic tools lean on trusting a truth-seeking AI (reach dressed as anchor); the anchor tier should be unforgeable/cryptographic, not an AI you must trust — [[ai-2040-ai-for-epistemics]]
- **Independent convergence on epistemic infrastructure as civilizational intervention** ("basin of sanity", "provenance tracing") — [[ai-2040-ai-for-epistemics]], [[flf-org]] (three orgs now: AI Futures, Forethought, FLF)
- **indelible as the anchor layer of others' stacks** — beneath FLF's claim/citation layer; beneath AI-2040's AI-mediated epistemic tools; the recurring critique that these lean on trusting an AI-as-instrument (reach dressed as anchor) — [[flf-org]], [[ai-2040-ai-for-epistemics]]
- **AI Control = indelible's primitive aimed at AI behavior** — unforgeable/attested action logs as a control measure that does not depend on a colluding AI monitor — [[redwood-ai-futurism-readinglist]]
- **Schelling coordination theory as the shared spine** — verifiable trust widens the circle of cooperation (media/records and AI-agents/states, same root) — [[redwood-ai-futurism-readinglist]]
- **The applied verification stack is six layers, one primitive** (capture → hardware → substrate → compute → supply chain → cognition) — [`SYNTHESIS-02`](syntheses/Phase1CorpusSyntheses/SYNTHESIS-02-applied-verification-stack.md) *(a frozen synthesis, not a node)*
- **The synthesis nobody owns** (each layer has serious players; almost none integrate across layers; the unifying map is the opening) — [`SYNTHESIS-02`](syntheses/Phase1CorpusSyntheses/SYNTHESIS-02-applied-verification-stack.md) *(a frozen synthesis, not a node)*
- **indelible already occupies Layers 0 + 2** (capture provenance; Walrus+Seal+TEE substrate); the differentiator is purpose + synthesis, not components — [`SYNTHESIS-02`](syntheses/Phase1CorpusSyntheses/SYNTHESIS-02-applied-verification-stack.md) *(a frozen synthesis, not a node)*
- **Determinism is the precondition for verifiable inference** (batch-invariance, not floating-point) — [[thinking-machines-determinism]], [`SYNTHESIS-02`](syntheses/Phase1CorpusSyntheses/SYNTHESIS-02-applied-verification-stack.md) *(a frozen synthesis, not a node)*
- **Mission-kin already exists** — Starling Lab (capture/store/verify for human records) and Atoma (determinism+attestation+consensus); study/outreach targets — [`SYNTHESIS-02`](syntheses/Phase1CorpusSyntheses/SYNTHESIS-02-applied-verification-stack.md) *(a frozen synthesis, not a node)*
- **The demand side is now priced** — Gartner: $30B enterprise mis/disinformation spend by 2028, aimed mostly at reach-tier detection; the anchor tier (provenance) is the underserved slice, and the category risks forming as a site of extraction (Q1 live case) — [[gartner-misinformation-spend-2028]]
- **The legitimacy layer already states our theses as norms** — the UN DPI Safeguards Framework's F4 (avoid vendor lock-in), F6 (people can take control of their data) and O9 (open protocols, not proprietary lock-in) are indelible's positions as internationally sanctioned principles. Useful as design rubric and vocabulary, though stated-is-not-enacted still applies — [[un-dpi-safeguards-framework]]
- **Regulation is the forcing function** — EU AI Act Art. 50 (applies 2 Aug 2026; €15M / 3%-turnover penalties) mandates machine-readable marking of *synthetic* content; it drives the C2PA/SynthID market but regulates the synthetic side, leaving "prove the authentic" (indelible's half) open — [[eu-ai-act-art50]]
- **Detection loses; authentication is the wedge** — the deepfake-attack threat funds reach-tier detection (Gartner: 43% audio / 37% video incidents already), but the durable answer is anchor-tier authentication of the real — indelible's clearest market wedge — [[gartner-deepfake-cio-2025]]
- **Anchor marks the authentic; reach marks the synthetic** — SynthID (watermark the AI-generated) is the mirror of indelible (prove the real); complementary, not competing, and the cleanest anchor-vs-reach teaching pair — [[synthid-deepmind]]
- **The category has three pillars, and indelible is two of them** — disinformation security decomposes into content authenticity + impersonation prevention + narrative intelligence; indelible occupies the first two natively and should disclaim the third — [[disinformation-security-category]]
- **Category vocabulary is durable, except TrustOps** — "disinformation security" and "narrative intelligence" have independent sizing, vendors and quadrants; "TrustOps" is a collision term meaning five different things across vendors, so cite it as demand evidence but never as a self-label — [[disinformation-security-category]]
- **Market sizing in this space is not citable as fact** — 2026 deepfake-detection estimates span ~100x ($168.7M to $15.7B) on definitional differences; always name the source and its definition — [[deepfake-detection-vendors]]
- **Recomputation verification is reach dressed as anchor, unless kernels are batch-invariant** — without determinism, "re-run and compare" degrades to a similarity threshold; corroborated independently by kernel numerics and by API model-substitution auditing — [[thinking-machines-determinism]], [[ml-model-substitution-audit]]
- **A frontier lab published the anti-concentration thesis** — "a single locus of value alignment, however well run, becomes a locus of power to be captured"; indelible's GV1 and operating question, reached from model governance instead of infrastructure. Stated, not yet shown enacted — [[tml-future-worth-building]]
- **Always-on interaction creates a provenance problem at design time** — continuous multimodal streams stop producing discrete, anchorable artifacts; a log is asserted by the operator, provenance is verifiable without them; the 200ms chunk boundary may itself be the commitment primitive — [[tml-interaction-models]]
- **Distribution moves the risk to the supply chain** — open-weights release enacts the anti-concentration thesis, and multiplies the points at which the weights a user loads may not be the weights the lab produced; signing at creation is the answer the model card does not mention — [[tml-inkling]], [[openssf-model-signing-sigstore]]
- **"No evidence of tampering" is assurance; a signature is proof** — the July 2026 Hugging Face breach turned three theoretical threat models (supply chain, rogue deployment, control failure) into one reported event, at the repository hosting Inkling. The gap between an institution's word and a checkable artifact, instantiated — [[huggingface-breach-2026]], [[tml-inkling]]
- **Authenticating the agent is not authenticating the observation** — the entire 2026 agent-identity stack (W3C DID/VC, KYA-OS, TRAIL, Mastercard Agent Pay, Visa TAP, Google AP2) proves *who acted*; none of it proves *that the world was as reported*. The same anchor-vs-reach split, one layer up — [[multi-agent-observation-integrity]]
- **Debate mitigates misinformation only while uninformed agents hold a majority** — which is precisely the condition observation laundering removes, since every agent downstream of one unverified observation inherits it. The corpus's sharpest falsifiable prediction — [[multi-agent-observation-integrity]]
- **An unrelated field naming provenance as its missing piece beats us asserting it** — the multimodal prompt-injection literature independently prescribes "provenance tracking" as next-generation defence. Convergence from outside is the strongest form of demand evidence — [[multi-agent-observation-integrity]]
- **The trust-root spectrum reappears at the agent layer** — ECA's trusted roots are browser and OS metadata, position 1, exactly where indelible sits today at the capture layer. The same 1/2/3 argument governs where a capture's trust root sits and whether an agent's action gate can be bypassed — [[multi-agent-observation-integrity]], [[puf-sensor-securing-physical-measurements]]
