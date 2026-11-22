# indelible Internal Research Protocol

> **Status:** v0, drafted July 11, 2026. The operating procedure for indelible's research corpus, for onboarding collaborators and researchers. Companion to the portable [`METHOD_design-informing-inquiry.md`](METHOD_design-informing-inquiry.md) (the *why*); this is the *how, here*.
> **Audience:** anyone joining indelible who will read, extend, or rely on the research corpus.

---

## 1. Orientation (read first)

The research corpus lives at [`docs/technical/corpus/`](../corpus/). It is a **knowledge graph** of the sources and evidence that inform indelible as epistemic / verification infrastructure. Its job is to keep indelible's design and strategy **grounded in the frontier rather than in assertion**.

- **Source of truth for structure:** `epistemic-stack/README.md` (the curated map + conventions + registries).
- **Exhaustive registry:** `epistemic-stack/INDEX.md` (GENERATED, never hand-edit).
- **The sources:** `epistemic-stack/sources/<cluster>/<slug>.md`.
- **The positioning:** `epistemic-stack/syntheses/SYNTHESIS-NN-*.md`.

Before adding anything, read the README's Conventions section and the current syntheses. Then read three or four existing nodes to internalize the voice and the "Relevance to indelible" discipline.

## 2. The one rule that makes it work

**Every node ends with an honest "Relevance to indelible" analysis.** We do not capture neutral summaries. We capture what a source *means for what we build and claim*, including where it **bounds or challenges** us. A boundary finding (something indelible cannot or should not do) is more valuable than another confirmation. If you cannot write a genuine relevance analysis, the source probably does not belong in the corpus yet.

## 3. The capture ritual (do this for every new node)

1. **Cluster.** Assign `cluster:` = the research walk you are on (its folder under `sources/`). It is **immutable and first-capture-wins**, a source never moves clusters, even if later relevant elsewhere (that is what themes are for).
2. **Themes.** Tag `themes:` from the **registered vocabulary** in the README. Add a new theme only deliberately (edit the README's vocabulary list), so tags do not rot into synonyms.
3. **Status.** Set `status:` (`queued` → `captured` → `analyzed` → `synthesized`).
4. **Capture substance.** Fill the five body sections (below) with real claims and quotes, so the knowledge survives if the link dies (the **permanence principle**).
5. **Reindex.** Run `python3 tools/reindex.py` from the `epistemic-stack/` directory to refresh `INDEX.md`. Never hand-edit `INDEX.md`.
6. **Update the map.** Mark the node done in the README tree; add its child links as new `☐` leaves.

### Node frontmatter (do not break field names)
```yaml
---
node: <kebab-slug>          # == filename basename; permanent ID, never reused
cluster: <cluster>          # immutable = folder
themes: [<from vocabulary>] # mutable
status: queued|captured|analyzed|synthesized
title: "<source title>"
author: <author/org>
url: <url>
source_type: scenario|article|paper|org-site|reading-list|video|forecast
date_published: <date or unknown>
date_captured: <date you pulled it>
epistemic_status: <one honest line + caveats>
relevance: <which indelible threads it touches>
parents: [<slugs that led here>]
children: [<slugs/urls it spawned>]
---
```

### Node body (fixed order)
1. **Summary** — what the source is, briefly.
2. **Key claims (with quotes)** — the substance; capture enough that the link can die.
3. **Relevance to indelible** — the analysis (the point of the whole exercise).
4. **Open questions** — what it leaves unresolved for us.
5. **Child links to follow** — the branches out.

## 4. Batching (to avoid a litter of stubs)

When a set of sources are **supporting citations** that reinforce one already-established point (rather than adding a new thesis), batch them into a single consolidated node with a short entry per source and one shared relevance analysis. Give full individual nodes only to sources that carry genuine new signal. (Precedent: the alignment-mechanism and timeline-calibration cluster nodes.)

## 5. Honesty floor (non-negotiable)

- Grade every claim: demonstrated / forecast / opinion / contested. Do not launder a forecast into a fact.
- Name what is unproven and where indelible's approach does **not** apply (the boundaries).
- Distinguish the **thesis** (load-bearing) from **supporting citations** (breadth).
- When a source is blocked or cannot be fetched, say so and mark it `⛔`; never fabricate its contents.

## 6. Synthesis and graduation

- **Synthesis** (`syntheses/SYNTHESIS-NN-<slug>.md`): when a walk closes, write the topical lens that turns nodes into a **positioning**, what indelible is, where it fits, its contribution, its boundaries, and its next moves. Register it in the README's synthesis registry.
- **Graduation:** when a conclusion hardens, promote it into the canon (`canon/DESIGN_HARDENING.md` for enforced invariants, `canon/RESEARCH_FRONTIERS.md` for indelible's own open research problems). Research feeds the canon; it does not live in the corpus forever. **Do not graduate without Steward sign-off.**

## 7. Scale and stability

- Shard `sources/` by cluster (immutable). Never folder by topic.
- Cross-references use **slugs, never paths** (`parents`/`children`/`[[wikilinks]]`), so files move freely and the graph never breaks.
- The README is the curated map; `INDEX.md` is the generated exhaustive companion; shard the README into per-cluster `MAP.md` files only when it grows unwieldy.

## 8. First task for a new researcher (onboarding path)

1. Read this protocol, the README conventions, and both syntheses.
2. Read four existing nodes across different clusters.
3. Pick one `☐` queued leaf from the README map, walk it, and file a node following the ritual. Have it reviewed against the honesty floor before it is considered `analyzed`.
4. Once comfortable, take a small vein (a cluster of related leaves) and close it, ending with a short written relevance summary to the reviewer.

---

*v0. This protocol is itself in the corpus's spirit: capture the how so the knowledge survives the person. Rework as the corpus and the team evolve.*

---

## Working method for the research register

*Moved here on 21 November 2026 from the corpus tracker, retired that day. The register itself is now in `docs/coordination/SPRINT_STATUS.md`.*

**One item at a time, and each one ends in a terminal state.** A node filed in its cluster, an answer recorded, a named blocker, or a killed row with its reason.

**No stone of relevance left unturned (C.I.C., 9 September 2026).** An item is not closed because it looked unpromising, and "we did not get to it" is not a reason.

**A contradiction is not resolved by picking.** If two sources disagree and no primary settles it, the item stays open and the node records the contradiction.

**Rules earned the hard way:**

*   **Count the rows after every batch edit.** It has caught every tracker defect so far.
*   **Build lines directly; do not generate batch edits from regex templates.** Twice, a template wrote control characters or misplaced quotes into many files.
*   **Check attribution against the paper, not the search result that found it**, and check the version.
*   **Two failed searches are not evidence of absence.**
*   **A live item must never live in prose.** Give it a line in the sprint file's Research register, or it disappears.
