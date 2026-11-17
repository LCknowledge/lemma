# Lemma Cooperative Documentation

**The documentation system for `Lemma Cooperative`**, run on the family method (template 1.3). **Agents start at [`../AGENTS.md`](../AGENTS.md)**, which sends them into the sync system.

## The tiers

| Directory | Purpose |
|---|---|
| **[foundation/](foundation/)** | **Tier 1, the *what* and *why*.** `GUIDING_PRINCIPLES.md` (this entity's constitution), `METHOD_TO_THE_MADNESS.md` (how the system works, inherited), `AGENT_PLAYBOOKS.md` (the sync system and the seats), `CLAIM_LAW.md` (what may be said, binding on every agent), `INHERITANCE.md` (which files are inherited) |
| **[coordination/](coordination/)** | **Tier 2, the active brain.** `SPRINT_STATUS.md` (always current), the active `WEEK_OF_*.md` (append-only), and `tasks/`, one file per seat |
| **[technical/](technical/)** | **Tier 3, organized by document class:** `canon/` (always current), `ledger/` (append-only), `method/` (how we work). See [technical/README.md](technical/README.md) |
| **[archive/](archive/)** | **The historical record:** `weekly/`, `monthly/`, `yearly/`. See [archive/README.md](archive/README.md) |

## Repository layout

> **Everything is under `docs/`.** `docs/technical/` holds `canon/`, `ledger/`, `method/` and **`corpus/`, the family's research corpus**. `docs/products/` holds three early presentation drafts from 31 August 2026: the hardware deck, its executive summary and the one-page structure map. *(Until 30 September the four classes and those drafts sat at the repository root.)*

**Security audits, if any are ever written here, go in `docs/technical/ledger/audits/`, which is gitignored at directory level.**
