# Technical Directory: Registry

**This directory is organized by what a document *is*, not by what it is *about*.** Topic tells you where to browse. Class tells you whether to trust it, and that is the question that matters when many people and agents work here over a long time.

## The four classes *(inherited)*

| Class | What it holds | The rule |
|---|---|---|
| **`canon/`** | The current truth about the system | **Always current.** Revised in place. If it is here, it is what we believe today. |
| **`ledger/`** | What happened, and when | **Append-only. Never revised once written.** Correcting a ledger entry means adding a new one. |
| **`corpus/`** | What we learned from outside | Immutable source nodes plus syntheses. **In this family the corpus is held by Lemma**, at `lemma/docs/technical/corpus/` beside this repository, and nowhere else. |
| **`method/`** | How we do the work | Always current. |

**The one discipline that makes this durable:** a document is either **append-only** or **always current**. There is no third state. The ambiguous middle is where rot lives, because a reader stops being able to tell whether they are looking at a plan, a record, or a belief.

**No file needs a status header.** The directory it sits in is the declaration.

**Citing the corpus:** use the APA 7th citation copied from `lemma/docs/technical/corpus/CITATIONS.md`. **Only a `ratified` entry may appear in an external artifact.**

## Adding something new *(inherited)*

1. **Ask which class it is**, before asking what it is about. If you cannot tell, it is probably canon, and if it has a date in the title it is probably a ledger entry.
2. **Canon gets revised, never duplicated.** No `_v2`, no `_final`, no `_new`.
3. **Ledger entries are dated in the filename** and never edited afterward.
4. **Update this registry** when you add a canon document.
5. **Archive, never delete.**
6. **Security audits go in `ledger/audits/`**, which is gitignored at directory level because they enumerate live vulnerabilities.

---

## The registry *(owned)*

### `canon/`

| File | What it is |
|---|---|
| `RESEARCH_FRONTIERS.md` | RF-1 onward. Open research directions with stated limits |
| `THREAT_MODEL_LEMMA_OPEN.md` | Lemma open research. **A scaffold** |

### `ledger/`

`FABRICATIONS.md`, the fabrication register, and `2026-09-20_synthesis-coverage-audit.md`, frozen.

### `method/`

`INTERNAL_research-protocol.md` and `METHOD_design-informing-inquiry.md`. 
### `corpus/`

**The research corpus, held here for the whole family.** It has its own protocol in `corpus/README.md`, **which is read before anything is added**, its generators in `corpus/tools/`, and its work queue in the sprint file's Research register (`../coordination/SPRINT_STATUS.md`; the corpus tracker was retired 21 November 2026).

### Also in `canon/`

`CONTRIBUTION_PARADIGM_v1.md`: a working outline from 18 September 2026 on how contribution is recorded, **a spark to keep workshopping, not a design.** ⚠ **It does not fit canon cleanly**: its version suffix breaks canon's no-`_v1` rule, and a working outline is not "what we believe today". **Placed here on 30 September because canon was its home in `indelible-blob`; its class and name are the Steward's call.**
