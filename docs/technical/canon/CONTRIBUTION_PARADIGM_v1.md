# The Contribution Paradigm

### v1 working outline · 18 September 2026 · drafted by 1G at the Steward's direction

> **Status: a spark to keep workshopping, not a design and not a proposal.** It came out of a side conversation about a time-tracking spreadsheet and turned into something with more in it than the spreadsheet. **Nothing here is decided, costed, or reviewed by counsel.** How contribution converts to ownership is an L2 and L5 question.
>
> ⛔ **Filed in `docs/products/`, which is gitignored: no version history and no recovery.** Keep a copy elsewhere until blocker 61 is decided.

---

## The one-sentence version

**Separate the record of what happened from the judgement of what it was worth, because the first must be permanent and boring and the second will change for the life of the organization.**

---

## 1. The problem this is actually solving

**Time tracking measures presence. A cooperative needs to measure contribution.** Those are not the same thing and conflating them quietly decides who the organization rewards.

Three failures follow from the conflation, and all three are already visible:

*   **What you measure becomes what people do.** An hours log rewards being logged in. It is blind to the conversation that stopped a bad decision, and to the person who made someone else's week possible.
*   **A spreadsheet fuses record and judgement.** Editing a cell destroys history. You can never re-run last year under this year's policy, and you can never show someone how their number was derived.
*   **The output is a determination about a person.** Once contribution converts to ownership, every entry is a claim on the thing they helped build, and every calculation is something they may need to contest.

---

## 2. The core move: two layers, never fused

| | **The Record** | **The Valuation** |
|---|---|---|
| **What it is** | What happened. Who, when, what, how long | What that was worth |
| **Nature** | **Append-only. Never edited.** A correction is a new entry | **Policy. Expected to change** |
| **Should be** | Boring, complete, attributable | Explicit, versioned, arguable |
| **Test** | Could a stranger reconstruct the day? | Could you re-run 2026 under 2029's rules? |

⭐⭐⭐ **This is the anchor-and-reach discipline applied one layer in, to ourselves.** The organization sells the difference between a record and an assertion. **Its own contribution system should embody it, or the first person who asks how their stake was calculated gets an answer we cannot reproduce.**

---

## 3. What the record should capture, beyond hours

**Hours are one stream. A cooperative probably needs several, weighted by policy rather than by argument.**

*   **Time**, which is what exists today. Easy to log, easy to game, legible to everyone.
*   **Forgone income.** Unpaid labour at an agreed shadow rate. The stream that most resembles capital and is easiest to defend to counsel.
*   **Non-labour contribution.** Cash, equipment, IP, introductions, a room to work in.
*   **Peer-allocated credit.** Each member periodically distributes a fixed budget of recognition. ⭐ **This is the only stream that sees care work, coordination and unblocking**, none of which appear in a time log.
*   **Stewardship and accountability.** Value attaching to holding a responsibility, not to hours spent inside it.
*   ⭐⭐⭐ **Utilization. Was the contribution USED?** **The NBER post-mortem on the failed Eco-Patent Commons names no tracking of utilization as the most cogent critique: nobody could say whether anything contributed had ever been used.** **This is the axis nobody builds, it is cheap now, and it is impossible to reconstruct later.**

---

## 4. Non-negotiables for any instrument

1. **Append-only, with corrections as new entries.** If an admin can quietly edit history, the ledger cannot support an ownership claim.
2. **A contest mechanism, designed in from the start.** ⛔ **Not added when someone first disputes their number.** A determination about a person with no route to dispute it is the harm this organization exists to name, turned inward.
3. **Export that survives the vendor.** We are building something meant to outlive its founders. A contribution ledger locked in a SaaS account is a durability failure.
4. **Derivable, not asserted.** Anyone should be able to recompute their own number from the record and the published policy, without asking us. **Same property we sell.**
5. **Valuation policy is versioned and dated.** Every number carries which policy version produced it.

---

## 5. What not to do

⛔ **Do not put contribution records on a public ledger**, however well it fits the stack. **What is published is permanent, a stable identifier links every record from one person forever, and a privacy failure on a permanent record is retroactive and unfixable.** Möser et al. on Monero is the precedent: records already published became traceable later, after the protocol had moved on. ⭐ **Anchor a periodic hash of the ledger if tamper-evidence is wanted. Publish the contents of nobody's working life.**

⛔ **Do not let the instrument choose the policy.** Whatever tool is adopted will quietly encode an answer to "what counts" if nobody gives it one. **Decide the conversion question first.**

⛔ **Do not build this before it is needed.** ⭐ **The trigger is not headcount. It is the first time a contribution record determines money or ownership for someone who was not in the room when it was recorded.** That may arrive at eight people or at forty. Until then a spreadsheet is honest and sufficient.

---

## 6. Why this might matter beyond us

**Every cooperative, commons and steward-owned entity has this problem and most solve it badly or not at all.** The patterns above are not specific to imagery, insurance or even to software.

⚠ **Stated as a possibility and not as a plan: a contribution ledger with these properties is the same primitive the organization already builds, aimed at a different object.** **A record whose origin and integrity are provable, whose interpretation is explicit and contestable, and which nobody has to trust us to hold.**

**That is an observation about shape, not a product decision, and it sits closer to Lemma's shared research than to any venture.**

---

## 7. Open questions, none of them agent-decidable

1. **How does contribution convert to ownership?** L2 and L5, and it gates everything else.
2. **Who sets and amends the valuation policy, and by what majority?** A constitutional question.
3. **Does peer-allocated credit survive contact with a group that has power differences in it?** Honest answer: unknown, and it is the stream most likely to encode existing hierarchy.
4. **What is the contest mechanism, concretely?** Who hears it, on what timeline, and what can it overturn.
5. **Does utilization tracking of a commons become surveillance of licensees?** The tension is real and unresolved.
6. **Is any of this in scope for Lemma, or is it purely internal tooling?** S7 and the Steward.

---

*Spark preserved 18 September 2026. Related: `SYNTHESIS-11` on organizational form, `SYNTHESIS-12` on durability, `SPRINT_STATUS.md` blocker 42 on what goes on chain.*
