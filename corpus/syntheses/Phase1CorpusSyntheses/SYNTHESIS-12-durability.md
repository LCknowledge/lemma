# Synthesis 12, durability: what it takes for a record to still mean something later

> **Consolidates:** `verification-stack`, `blockchain-recordkeeping`, `network-ecosystems` and `adversarial-analysis`, on the one axis none of the other syntheses take as their subject: **time.**
> **Load-bearing nodes:** [[post-quantum-transition-anchor-durability]] · [[own-substrate-design-inputs-2026]] · [[interpares-authenticity-reliability-duranti]] · [[lemieux-help-or-hype-2016]] · [[nikon-c2pa-certificate-revocation-2025]] · [[privacy-ledgers-monero-midnight]] · [[rfc-3161-timestamp-protocol]] · [[mysten-walrus]] · [[c2pa-conformance-registry-2026]]
> **Status:** research synthesis, not settled canon. **Thesis 3 of the consolidated slate.** Reserved number 12 kept.
> **Author:** 1G Research & Dev Lead, 17 September 2026, at C.I.C. direction.
> ⛔ **RATIFICATION GATE. 0 of 262 citation entries are ratified.**
> ⚠ **Bucket: Lemma-wide.** **Durability is the axis on which every venture's records are judged, and the entity-level consequence in section 6 is about who keeps paying.**

---

## The claim

**Our claim is strongest exactly where the surrounding infrastructure is weakest, and weakest exactly where we have said least.**

**A provenance claim is not a thing you make once. It is a thing that has to still work in ten years, in front of somebody who was not there.** ⭐ **Six independent directions in this corpus say that the field's dominant design decays with time by construction, and that a hash comparison does not.** 🚨 **And one of those directions says our own storage layer decays too, which is the part we have not been saying.**

---

## 1. Six directions, and they were found separately

**1. ⭐⭐⭐ Hashes outlive signatures, and NIST says so in its own words.** [[post-quantum-transition-anchor-durability]], NIST IR 8547, verbatim: existing symmetric standards **"including hash functions... are significantly less vulnerable to known quantum attacks than the public-key cryptography standards."** **Grover gives a quadratic speedup against preimages, so a 256-bit hash retains on the order of 128 bits. Shor breaks the public-key schemes outright.** ⚠ **Halving is a manageable parameter problem. Breaking is not.**

**2. 🚨 C2PA claims have a hard expiry ceiling of 30 years**, per the UMBC analysis, **and the decay is already observable without any quantum computer.** The Arizona Secretary of State case: **a government election-records image validated in January 2025 and failed a year later, file unchanged**, against a statutory retention requirement of 22 months to two years.

**3. 🚨 A root can be withdrawn retroactively and take everything with it.** [[nikon-c2pa-certificate-revocation-2025]]: **Nikon revoked every certificate it had ever issued.** ⛔ **Every photograph bound to that root failed with it, including the honest ones.**

**4. ⚠ And most validators do not check revocation anyway**, which means the failure is silent in both directions: **Nikon-signed forgeries may still validate in common tools.** [[c2pa-conformance-registry-2026]] adds that the conformance programme's "Revoked, Vulnerability" status has never been used.

**5. ⭐ The problem is old enough to have a standard, and the standard says why.** [[rfc-3161-timestamp-protocol]] exists because **signatures rot**: when a certificate expires or is revoked, every signature made with it stops verifying, including the honest ones. **RFC 3161 asks "who do you trust to tell you when." We removed the question rather than answering it.** ⚠ **Do not claim we replace RFC 3161 or that timestamping authorities are broken. They are infrastructure that predates all of this and works. We use a different trust model, not a better implementation of the same one.**

**6. 🚨🚨 Privacy failures on permanent records are RETROACTIVE and unfixable.** [[privacy-ledgers-monero-midnight]]: Möser et al. (PETS 2018) found **62 percent of Monero inputs with mixins vulnerable to chain-reaction analysis.** **Those attacks hit a configuration Monero has since changed.** ⭐⭐⭐ **The lesson is not about Monero: records already published became traceable LATER.** ⛔ **Our chain data is permanent, so a privacy failure would reach backwards through every record we have ever written, and no future fix can reach them.**

---

## 2. The uncomfortable half: our own record has two lifetimes

🚨🚨 **This is the finding that stops this document being a list of other people's problems.**

[[own-substrate-design-inputs-2026]], from the Walrus whitepaper verbatim: *"Users with existing blobs can **extend the lifespan of those blobs from their current ending epoch to any later epoch**."* **Storage is a contract with an ending epoch, and epochs are two weeks on mainnet.**

⭐⭐⭐ **So the two halves of our record have different lifetimes. The Sui anchor is permanent. The Walrus blob expires and somebody has to keep paying.**

⛔ **This is a first-order design question and it is not an implementation detail.** **Who renews? On what schedule? What happens to a claim record when a policyholder stops paying, or when we do?** 🚨 **And the sharpest version: does an expired blob leave an anchor that now overstates what can be shown?** **A permanent record saying "these bytes existed" pointing at bytes nobody can retrieve is a true statement that has stopped being useful, and a carrier will experience that as a failure whatever we call it.**

---

## 3. What preservation actually is, from the discipline that owns the word

**Archival science has had this vocabulary for decades and it is more precise than ours.**

[[interpares-authenticity-reliability-duranti]], verbatim: **"we cannot maintain or preserve digital records, but only the ability to re-produce or re-create them."**

**And [[lemieux-help-or-hype-2016]], Key Message 3: solutions claiming to be "archival" "do not actually preserve or provide for long-term accessibility of records."**

⛔ **PROPOSED CLAIM LAW, and it is now supported from inside our own stack rather than by caution: no artifact of ours may describe what we do as ARCHIVAL or as PRESERVATION.** **Our storage layer is a renewable contract, which is precisely the thing that criticism was aimed at.** ⭐ **What we may say is narrower and still true: the anchor is permanent, and the ability to re-produce the record depends on a storage contract that someone maintains.**

⭐⭐⭐ **And the same source gives the cleanest available statement of what we do establish.** **InterPARES: "Authenticity: the trustworthiness of a record as a record... Authenticity is maintained by protecting a record identity and integrity."** **We say origin and integrity.** ⚠ **"Identity" and "origin" are not obviously identical and the mapping needs a specialist: archival identity covers what a record is, when it was created, by whom, and in what context, which is broader than device origin.** **But the shape is the same, and the shape is two properties that together constitute authenticity and stop short of truth.**

🚨 **The unifying observation, and it explains two months of claim-law rulings at once.** **InterPARES separates authenticity from RELIABILITY and ACCURACY.** ⭐⭐⭐ **Every phrase claim law had to rule out one at a time, by subtraction, is a phrase that claims RELIABILITY while sounding like AUTHENTICITY.** **"Hardware-verified provenance," "provable reality," "attested at capture": each one borrows the credibility of an integrity claim to make a reliability claim.** **The discipline had the distinction before we needed it.**

---

## 4. What actually survives, stated precisely

**Our claim has two parts and only one of them is a hash.**

| The part | What it rests on | Durability |
|---|---|---|
| **These bytes match this digest** | **a hash function** | ⭐ **Significantly less vulnerable, per NIST** |
| **This digest was published at this time and has not changed** | **the ledger's history: signatures, consensus, validator identity** | ⚠ **The same exposure as all public-key infrastructure** |

⛔ **So no artifact may say we are quantum safe.** **Half of our claim carries everyone's exposure.** ⭐ **What may be said: a hash comparison has no issuer, no certificate, no expiry and no revocation list, and that property was chosen for other reasons and happens to be the one that survives this too.**

---

## 5. Design consequences, at three levels

### Code level, for EE, 1B, 1C

*   🚨 **A blob renewal policy is owed before anything is sold on permanence.** **State who renews, on what schedule, what happens on non-payment, and what the verifier shows when the anchor resolves and the blob does not.** ⛔ **The verdict ladder needs a state for "anchor valid, content unavailable" that is distinct from both `not_found` and `tampered`, or the client will report a retrieval failure as an integrity failure.** ⭐ **That is the same discipline that already keeps `not_found` and `tampered` separate, extended one step.**
*   ⭐⭐ **Prefer hash-rooted constructions over signature-rooted ones wherever there is a choice**, because section 1 says the two are in different risk classes and the choice compounds over the life of the record.
*   ⛔ **Treat every on-chain field as permanent and public in the design review, not in the retrospective.** **Section 1 item 6 means a privacy decision made today cannot be revised later for records already written.** **This is the durability argument for blocker 42 and it is stronger than the privacy argument.**

### Hardware level, for Lemma research

*   ⚠ **Any sensor root that depends on an enrolled registry inherits that registry's lifetime.** **A per-device CRP database has to exist, be maintained and be trusted for as long as any photograph taken by that device might matter.** ⭐ **Gennaro et al.'s single untamperable public parameter has no such lifetime problem, which is a durability argument for the cheap assumption on top of the trust argument in `SYNTHESIS-09`.**
*   ⚠ **A physical root that decays is worse than no physical root**, because it fails silently and retroactively, exactly like a revoked certificate.

### Entity level, for L2, L5, S7 and the C.I.C.

*   🚨🚨 **Durability is a funding question before it is a technical one.** **Somebody renews the blobs. Somebody administers the commons. Somebody maintains the mark.** ⛔ **A commons, a certification mark and a steward-ownership lock each create an obligation that must be funded and staffed continuously, and the Eco-Patent Commons failed partly for want of exactly that.** **Lemma has no financial model and `veracity` has no operating model.**
*   ⭐⭐⭐ **And this is the strongest argument for the cooperative form that the corpus produces, which is not a values argument.** **A record that must outlive its maker needs an institution designed to outlive its founders.** **A venture can be sold, wound up, or acquired by someone with different incentives. The mission lock exists so the renewal obligation does not depend on who owns the company in 2040.**
*   ⚠ **The retention question is a contract question.** **A carrier's statutory retention runs to years, and the Arizona case shows an official record failing inside its own retention window.** **Whatever we promise on duration has to be written where a customer can enforce it.**

---

## The one-sentence version

**Everything in this field decays on a schedule somebody else controls, our anchor is the exception and our storage is not, and saying both is what makes the first one believable.**
