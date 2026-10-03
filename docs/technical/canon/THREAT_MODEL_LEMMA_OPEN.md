# Threat model: Lemma open research

> ⚠ **SCAFFOLD, NOT A THREAT MODEL.** **1G built the grounding; the threat model itself is 1D Security and Quality's deliverable.** **Nothing here rates a risk or recommends a control.**
> **Inherits:** [`THREAT_MODEL_GROUNDING.md`](THREAT_MODEL_GROUNDING.md), the shared adversary base A1 to A6. **Read that first; it is not repeated here.**
> **Author:** 1G, 12 September 2026, at the Steward's direction. **Owner: 1D.**
> **Status:** canon, always current.

---

## Scope

**Everything relevant to the shared infrastructure that is NOT tied to a named venture.** **Filed here so it is tracked rather than forced into a venture it does not belong to.**

⚠ **Lemma migrated to its own repository and agent structure on 7 September 2026, and S7 Lemma Liaison is the only interface.** **This document is a research-side map, not a deliverable on Lemma's behalf.**

## What differs from the shared base

**1. Sensor roots.** **The 42-node dive, walked to close-out 12 September.** **Its conclusion is that the formal literature's minimum physical assumption is one monotonic bit rather than unclonability, which reframes what this direction should ask for.**

**2. Formal foundations.** **Tamper-evident seals, virtual proofs of physical statements, physical zero-knowledge, tamper-proof hardware tokens.** **Base items A2, A3 and A4 all come from here.**

**3. Standards and policy.** **Proposal E: the ISO-IEC-ITU room where the rules get written, plus the evidentiary presumptions already in law.**

**4. The registrar problem, which recurs across every direction.** **Every PUF-sensor design needs a per-device enrolled database; the token line needs none; Gennaro et al. need one public parameter once, globally.** ⭐ **Those are different orders of trust and this corpus had been treating them as one problem.**

## Evidence this venture has, and where it is thin

⭐⭐ **The strongest-evidenced area in the whole corpus: sensor-roots at 42 nodes and adversarial-analysis at 33, almost all read from primaries.**

⚠ **And the least immediately applicable.** **Nothing here ships.**

## Open questions 1D will need answered

1. **PC-39: does the covert-adversary model fit an insurance claimant?** ⛔ **Not a reading task. Steward, 1D and eventually L0.**
2. **Is there a construction that needs no enrolled registrar AND senses something?** **The two properties have never been held together in anything this corpus has read.**
3. ⭐ **What is provable with only a monotonic counter?** **Cheap to ask, never asked, and the answer bounds how much of the sensor-roots direction is even necessary.**
