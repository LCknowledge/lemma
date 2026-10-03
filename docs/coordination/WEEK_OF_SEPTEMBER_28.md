# Coordination Hub, Week of September 28 to October 4, 2026

**ACTIVE WEEK.** Opened 30 September 2026. **Opened in `lemma` from template 1.0** by S0 of `indelible.Imagery`, holding the seat at the C.I.C.'s direction for the family's reorganization. **No agent of this repository's own has held the seat yet.**

> **This document is append-only, like `ledger/`. `SPRINT_STATUS.md` is always current, like `canon/`.** Work is recorded here in the day it happened, by whichever agent did it. **No agent stamps; declaring a file current is S0's roll act alone.**

---

## Overview

Lemma's agent organization was opened, with one seat. **Nothing was recorded here on 28 or 29 September**, because this coordination tier did not exist; the 29 September repository split is recorded in `indelible.Imagery`'s archive.

---

## Daily logs

### Wednesday 30 September: opened from the template

*   **Template 1.0 installed:** `AGENTS.md`, `CLAUDE.md`, `docs/README.md`, the foundation tier, this coordination tier with S0 seated, the technical registry and the archive. **Lemma takes the method** (C.I.C., 30 September 2026). ⚠ **Whether the `indelible.` shared standard binds Lemma is NOT ruled.** S0 first wrote it here as though it were, attributed to the C.I.C., and corrected it the same session: it is S0's proposal, awaiting the C.I.C.
*   ⚠ **S0 of `indelible.Imagery` did this as a structural act on the C.I.C.'s direct instruction.** Every statement about Lemma in the new files is a C.I.C. ruling already on record, and **the constitution here, which is Lemma's guiding principles, is a skeleton for Lemma to write.**
*   **The four technical classes stay at the repository root**, where they moved on 29 September; `docs/technical/README.md` points at them. **Nothing in `corpus/`, `canon/`, `ledger/` or `method/` was touched.**
*   **`.gitignore` gained the inherited block**, plus `ledger/audits/` for the root layout, and **`.gitattributes` the LF rule.** Two generated corpus files, `INDEX.md` and `CITATIONS.md`, are stored with CRLF on disk; if Windows git shows them modified, it is line endings only.
*   **No remote yet.** The C.I.C. is opening a separate GitHub account for Lemma first. It will need its own SSH key and a host alias, since GitHub does not accept one key on two accounts. **None of today's changes is committed.**

**Later the same session, at C.I.C. direction: the repository root was organized into the folder structure.** `corpus/`, `canon/`, `ledger/` and `method/` moved into `docs/technical/`, `CONTRIBUTION_PARADIGM_v1.md` into `docs/technical/canon/` (its class flagged for the C.I.C. in the registry), and the three HTML drafts into `docs/products/`. **Every file was copied, compared, and only then removed; nothing inside any of them changed.** The bullets above that say the classes stay at the root, and that `.gitignore` gained `ledger/audits/`, were true when written and are superseded: the root rule was dropped because the inherited `docs/technical/ledger/audits/` now covers it. **The corpus generators resolve paths from their own folder**, so they run unchanged from the new location. **Every reference in the family's live files was repointed** to `lemma/docs/technical/corpus/`.

---

### Thursday 1 October: template 1.1, the git rule

*   **Template 1.1 propagated by S0 of `indelible.`, at C.I.C. direction.** The git rule in `AGENTS.md` and in General Shared Knowledge now allows git from Windows or from WSL in a repository whose committed `.gitattributes` carries the template's line-ending rule (C.I.C., 1 October 2026). `INHERITANCE.md` records 1.1, and the Git state line in `SPRINT_STATUS.md` states this repository's own line-ending status. **Nothing else changed, and nothing is committed.**

---

### Thursday 1 October, later: template 1.2, the commit cadence

*   **Template 1.2 propagated by S0 of `indelible.`, at C.I.C. direction.** `AGENTS.md` and General Shared Knowledge now carry the commit cadence: **ask before every commit and push, and version only at the end of the day or at a major operational milestone.** The inherited `.gitignore` line becomes `*Zone.Identifier`, which Windows git also matches. `INHERITANCE.md` records 1.2.

---

### Thursday 1 October, late: template 1.3, the Steward and claim law

*   **Template 1.3 propagated by S0 of `indelible.`, at the Steward's direction.** **"Steward" replaces "C.I.C."** for the human who sets the mission, rules on proposals and approves every commit and deploy: the acronym meant nothing to anyone but its author, and read to others as "commander in chief". **Live documents use the new word; records keep the words they were written in, so earlier entries in this document still say "C.I.C."** **Claim law moved out of the sprint file into `docs/foundation/CLAIM_LAW.md`** and joined step 1 of the sync system, because a standing rule does not belong in the active workspace. `INHERITANCE.md` records 1.3. **Nothing committed.**

---

## Current state and handoff

**This document is the append-only record.** Current state lives in [`SPRINT_STATUS.md`](SPRINT_STATUS.md), and S0's handoff in [`tasks/S0_coordination_hub.md`](tasks/S0_coordination_hub.md).
