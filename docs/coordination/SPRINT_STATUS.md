# SPRINT STATUS, Lemma Cooperative

> **The single source of truth for this repository's current state.** Every agent reads this at Step 3 of the sync system. If it contradicts your memory of the project, this file wins.
>
> **This file is always current, like `technical/canon/`: it says what is happening, what is blocked and what is next, and it is revised in place.** The week documents are the append-only record of what happened. **History does not accumulate here.** A closed item leaves this file and is recorded in the week document of the day it closed.

**Last updated:** 30 September 2026 by **S0 CoordinationHub**, at the opening of this repository from template 1.0. ✅ **STAMPED CURRENT.**

**Active week:** [`WEEK_OF_SEPTEMBER_28.md`](WEEK_OF_SEPTEMBER_28.md).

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

1.  **Lemma's own agent organization.** It starts with S0 here. **Which seats it needs, including the Research Corpus Liaison named in `README.md`, is the Steward's to decide.**
2.  **Its own GitHub account, then this repository's remote** (Steward, 30 September 2026).
3.  **The corpus work queue is unchanged** and lives in `docs/technical/corpus/TRACKER_competitive-landscape.md`.

---

## Live blockers

> **Only what is live.** Numbers are permanent identifiers and are never reissued; a gap means the item closed and is recorded in a week document. **New items continue from 4.**

**1. No remote.** Lemma's own GitHub account comes first. It needs its own SSH key, since GitHub will not accept one key on two accounts, and a host alias in the Windows SSH config.

**2. The organizational form is uncosted** (`indelible.Imagery` blocker 57). A commons, a mark and a mission lock each require funded, continuous administration, and **Lemma has no financial model.**

**3. Paths inside the corpus were written for its old home.** On 30 September the corpus moved under `docs/technical/`, as it sat in `indelible-blob`, so its relative links to `canon/` and `ledger/` resolve again. **Links that name other repositories' files, such as `coordination/` or a venture's canon, do not.** The content pass repairs them; corpus nodes themselves stay immutable.

---

## Git state

*   **Remote: none yet.** Lemma gets its own GitHub account first (Steward, 30 September 2026), and the repository will be private. **Branch:** `main`.
*   **Standing rule:** agents propose diffs, the Steward reviews, commits happen on approval.
*   ⚠ **Git runs from Windows or WSL** (Steward, 1 October 2026, template 1.1). `.gitattributes` is committed and no text is stored with CRLF. **Pushing from Windows needs an `LCknowledge` key and host alias there; today only WSL has them.**

---

## Archival state and cadence

*   `archive/` is empty. The first weekly rolls at the end of the active week's last day.

| Due | What |
|---|---|
| **End of Sunday 4 October 2026** | Weekly roll of `WEEK_OF_SEPTEMBER_28.md` to `archive/weekly/`; open the next week document |
| **End of each month** | Month-end consolidation and the §4b review |
