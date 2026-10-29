# SPRINT STATUS, Lemma Cooperative

> **The single source of truth for this repository's current state.** Every agent reads this at Step 3 of the sync system. If it contradicts your memory of the project, this file wins.
>
> **This file is always current, like `technical/canon/`: it says what is happening, what is blocked and what is next, and it is revised in place.** The week documents are the append-only record of what happened. **History does not accumulate here.** A closed item leaves this file and is recorded in the week document of the day it closed.

**Last updated:** 26 October 2026 by **S0 CoordinationHub**: records brought current after a gap (no Lemma work recorded 8 to 25 October); late roll of `WEEK_OF_OCTOBER_5.md`. ✅ **STAMPED CURRENT.**

**Active week:** [`WEEK_OF_OCTOBER_26.md`](WEEK_OF_OCTOBER_26.md).

---

## ▶ Read this first

**What this repository is, and what it is not.** The "is not" column is the load-bearing half: every recurring error in this family has been a conflation rather than a gap.

| Thing | What it is | What it is not |
|---|---|---|
| **Lemma Cooperative** (this repository) | Guiding principles, the community & capital pool, the patent commons, the research corpus. Forming | **Not a venture of `indelible.`**, not the root organization, and **does not hold the `veracity` mark** |
| **`veracity` Cooperative** | Its own cooperative: the standards council and the certification mark | **Not held by Lemma. There is no arrow between them** |
| **The `indelible.` ventures** | Separate legal entities that license from the commons on identical terms | **Nothing written here speaks for a venture, and no venture speaks for Lemma** |

---

## Claim law

**Claim law lives in [`../foundation/CLAIM_LAW.md`](../foundation/CLAIM_LAW.md)**, moved there on 1 October 2026. Read it in full at step 1 of every sync. **Proposed rules awaiting the Steward are listed here until ruled**, then move there.

*None proposed.*

---

## Priorities

1.  **After R-CON.** R-CON 2026 ran 12 to 16 October, where `indelible.Infrastructure` presented; **its outcome is not recorded in this repository, and the Steward's account of it is the first input this week.** The research walk behind it is complete (370 nodes; record in [`archive/weekly/WEEK_OF_SEPTEMBER_28.md`](../archive/weekly/WEEK_OF_SEPTEMBER_28.md)). **Open, for the Steward to re-rank:**
    *   ▶ **Part 2 of the technical narrative awaits the Steward's review** (`corpus/syntheses/NARRATIVE_PART_2.md`, with the Steward since 4 October): 96 nodes, all `agent-verified`; 134 quotations machine-checked against their nodes.
    *   ⚠ **Nothing from the walk is ratified**: part 2's nodes, the six gaps G9 to G14 in part 1's gaps table (which rest on them), and the Camp Fire node. **None may appear in an external artifact until ratified.** The Steward had sequenced the R-CON ratification list after the R-CON kit, with the D19 quotation re-checks (4 October); whether that list is still wanted now the event has passed is the Steward's call.
    *   **Slide 10 review:** R1 checked the deck's Camp Fire slide against the report and published a note for the Steward to share with `indelible.Infrastructure` (7 October): four details to change, two page citations to fix. **Whether it was shared or applied is not recorded here.**
    *   **Open for R1:** the empty `refs` entry `gsc-osnma-service-page` in `euspa-galileo-osnma-info-note-2021`.
    *   **Standing rulings (Steward, 3 and 4 October):** drone and GNSS spoofing material is written as findings, limits and implications, with method only where the source publishes it and it serves the landscape analysis; unreachable sources are dropped, not waited on; the Wayback Machine is unusable for readers, and a node whose cited URL is reachable and shows the substantiating text is kept (both recorded in the corpus README); verifiable mis-, dis- or generated information inside sources is logged in the fabrication register's SRC series; **narratives carry findings and sources only, never their own structuring decisions, drafting history or process notes**; part 2's scope is that no digital manipulation or generation enters the capture, processing, storage and sharing of a 3D or 4D model, and a faithfully captured staged scene is out of scope.
2.  **Lemma's own agent organization: S0 and R1** (R1 opened 3 October). Further seats are the Steward's to decide.
3.  **The corpus work queue** lives in `docs/technical/corpus/TRACKER_competitive-landscape.md`.

---

## Live blockers

> **Only what is live.** Numbers are permanent identifiers and are never reissued; a gap means the item closed and is recorded in a week document. **New items continue from 9.**

**2. The organizational form is uncosted** (`indelible.Imagery` blocker 57). A commons, a mark and a mission lock each require funded, continuous administration, and **Lemma has no financial model.**

**3. Paths inside the corpus were written for its old home.** On 30 September the corpus moved under `docs/technical/`, as it sat in `indelible-blob`, so its relative links to `canon/` and `ledger/` resolve again. **Links that name other repositories' files, such as `coordination/` or a venture's canon, do not.** The content pass repairs them; corpus nodes themselves stay immutable.

**4. FAB-012: a ratified node quoted text its source does not contain** (3 October). Repaired and lowered to `agent-verified`; **re-ratification is the Steward's**, and the other 24 September ratifications should be re-checked by searching each source for each quotation before any external use (tracker D19). **Whether any re-check was done for R-CON is not recorded here.**

**5. `indelible.Media` carries a stale copy of the corpus** (tracker D20), which still holds the FAB-012 error. **The corpus is held by Lemma alone; the Steward decides what happens to the copy.**

**7. FAB-014** (R1, 3 October): a second corpus quotation found to be a search summary's paraphrase rather than the source's words (`forensic-photogrammetry-admissibility`, now re-grounded). Together with FAB-012 it supports tracker D19: **check every quotation of any node an external artifact will cite against its source before use.**

---

## Git state

*   **Remote: `origin` is `git@github.com:LCknowledge/lemma.git`**, Lemma's own account. **Branch:** `main`. **Last pushed 4 October 2026** (`486c793`); the work of 7 and 26 October is committed with this roll, on the Steward's approval.
*   **Standing rule:** agents propose diffs, the Steward reviews, commits happen on approval.
*   ⚠ **Git runs from Windows or WSL** (Steward, 1 October 2026, template 1.1). `.gitattributes` is committed and no text is stored with CRLF. **Pushing from Windows needs an `LCknowledge` key and host alias there; today only WSL has them.**

---

## Archival state and cadence

*   `archive/weekly/` holds two weeks: `WEEK_OF_SEPTEMBER_28.md` (rolled 4 October) and `WEEK_OF_OCTOBER_5.md` (rolled late, 26 October). **No week documents exist for 12 to 18 or 19 to 25 October**: no Lemma work is recorded in them, and none is written after the fact. There is no September monthly: no September weeklies exist here. Originals leave `coordination/` in the same commit as their archive copies (Steward, 4 October).
*   **October closes with the week of 26 October**, which is six-sevenths October. **The October consolidation therefore runs at that week's roll**, at the end of Sunday 1 November, not at the end of 31 October: the month cannot be written before its last week is closed.

| Due | What |
|---|---|
| **End of Sunday 1 November 2026** | Weekly roll of `WEEK_OF_OCTOBER_26.md`; then October's consolidation (`archive/monthly/MONTH_OF_OCTOBER_2026.md`, weeklies filed into `archive/weekly/2026-10/` with a provenance README) and the first §4b review; open the next week document |
| **End of each week and month thereafter** | Weekly roll; month-end consolidation and the §4b review |
