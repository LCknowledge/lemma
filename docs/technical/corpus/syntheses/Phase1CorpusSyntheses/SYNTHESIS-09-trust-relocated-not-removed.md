# Synthesis 09, trust relocated, not removed

> **Consolidates:** the thesis the C.I.C. named on 9 September, now carrying **three folded seeds**. Seed 06 *verification by admission*, seed 07 *below unclonability*, and proposed 13 *evaluation is not evidence*, plus the "alignment is anchorless" thread from `SYNTHESIS-01`. **Spans every cluster in the corpus, which is the test for deserving its own document.**
> **Load-bearing nodes:** [[evidentiary-presumptions-hash-ledger]] · [[china-spc-internet-court-provisions]] · [[lemieux-help-or-hype-2016]] · [[nikon-c2pa-certificate-revocation-2025]] · [[c2pa-conformance-registry-2026]] · [[apple-reference-image-2026]] · [[cmos-image-sensor-puf]] · [[goldwasser-kalai-rothblum-one-time-programs-2008]] · [[goyal-founding-crypto-tamper-proof-tokens-2010]] · [[gennaro-algorithmic-tamper-proof-2004]] · [[moran-naor-polling-physical-envelopes-2006]] · [[armknecht-formal-foundation-physical-functions-2011]] · [[bt6-kinetic-prompt-injection-2026]] · [[decentralized-compute-integrity-by-reputation]] · [[krawetz-seal-provenance-taxonomy]] · [[our-verifier-network-exposure]]
> **Status:** research synthesis, not settled canon. **Thesis 2 of the consolidated slate.** **Reserved number 09 kept rather than reissued.**
> **Author:** 1G Research & Dev Lead, 17 September 2026, at C.I.C. direction.
> ⛔ **RATIFICATION GATE. 0 of 262 citation entries are ratified.** **Nothing here may appear in an external artifact until the C.I.C. and 1D ratify.**
> ⚠ **Bucket: Lemma-wide.** The pattern holds across all five entities and the design consequences in section 6 are separated by level rather than by venture.
> ⭐ **Read [`SYNTHESIS-06`](SYNTHESIS-06-what-is-actually-being-attested.md) first.** This document is its continuation. **06 establishes that the field automated integrity, automated origin fragilely, and did not automate reliability at all. This one is about what the field put in reliability's place.**

---

## The claim

**Nearly every failure in two weeks of walking is one failure wearing different clothes.**

**A system removes the need to trust an institution, and then quietly reintroduces exactly one institution underneath it, usually without saying so.** The cryptography is real, the removal is real, and the reintroduction is almost never in the marketing.

🚨 **This is not an accusation of bad faith and no artifact may present it as one.** **In most cases the reintroduced party is documented, in the specification, in a threat model, or in a statute. It is simply not where a buyer looks.** ⭐ **The finding is structural: trust is conserved. You can relocate it, you can make it checkable, and the one thing nobody in this corpus has done is remove it.**

**And the honest form of the claim includes us. Section 5 is our own list.**

---

## 1. The pattern, instance by instance

| The system | What it removes | What it reintroduces underneath |
|---|---|---|
| **C2PA** | The need to trust a publisher's word about a file | **The certificate authority**, and every party in a seven-link chain |
| **Apple Reference Image** | The need to trust an editor | **Apple.** Private Cloud Compute builds the artifact per capture, and there is **no third-party verification path** |
| **PUF and sensor roots** | The need to trust a stored key | **The enrolled-CRP registrar**, holding per-device challenge-response pairs permanently |
| **Watermark detection** | The need for metadata to survive | **The detector vendor**, whom you must either upload to or distribute |
| **eIDAS Article 41(2)** | Nothing. It never claimed to | **The qualified trust service provider.** The presumption attaches to accreditation |
| **China's Online Litigation Rules** | The need for a notarized paper original | **The deposition platform.** All four review factors are about its qualification |
| **Ontario land registry** | Paper | **A lawyer carrying professional indemnity** |
| **Decentralized compute** | The need to trust one operator | **Reputation and stake**, which is an institution with extra steps |

**The three sharpest instances, in detail.**

**🚨 C2PA's reintroduction is a certificate authority, and it has already failed once at scale.** [[nikon-c2pa-certificate-revocation-2025]]: **Nikon revoked every certificate it had ever issued, and every photograph bound to that root failed with it.** ⭐ **A root of trust is a single point of failure wearing a cryptographic hat.** **And [[c2pa-conformance-registry-2026]] adds the institutional half: the programme defines a status called "Revoked, Vulnerability", and filtering the live public registry for it returns zero products**, in the same window that a researcher published working forgeries against its highest assurance level and the product he broke remained listed as conformant. ⛔ **State the fact and let the listener draw the inference. Do not call anyone dishonest; the structural argument wins without an accusation we cannot evidence.**

**🚨 Apple's reintroduction is Apple, and it is total.** [[apple-reference-image-2026]]: the reference image *"can be viewed in the Photos app alongside the main image"*, third-party APIs enable **viewing only**, and there is **no published signature a stranger can check, no public record and no revocation.** ⭐⭐⭐ **The artifact is unalterable because Apple produced it and Apple's app displays it.** ⚠ **And the complement must travel with it in any room: Apple ships on hundreds of millions of devices, needs no integration from anyone, and explains itself in one sentence. Ease of comprehension is a real advantage and pretending otherwise would be the overclaim.**

**🚨 The sensor-root literature's reintroduction is a registrar, and it is the inverse of a no-backend architecture.** [[cmos-image-sensor-puf]]: Cao's protocol assumes **a central enrolled-CRP registrar**. ⛔ **Every PUF-sensor design in this corpus needs a verifier holding per-device challenge-response pairs, permanently.** **So the paper validates our physics and not our design**, and that qualification must travel with every citation of it.

---

## 2. Verification by admission: whether you can check depends on who you are

*(Folded from seed 06.)*

**In 2026 the ability to check a provenance claim is generally a function of identity rather than of mathematics.** Apple's path is viewing-only for third parties. Camera manufacturers operate their own certificate authorities and hosted services. The C2PA trust list is an admission decision. **Somebody decides whether you are the kind of party who gets to verify.**

⭐⭐⭐ **Our anchor is checkable by anyone with no account, no permission and no server of ours in the path, and that is about ACCESS rather than about cryptography.** **It is the differentiator a carrier can test in the room, in front of us, on their own machine.**

⛔ **Two disciplines on saying it.** **Browser-side verification is table stakes and must never be presented as the feature**: Verifieddit does it, and Krawetz built SEAL-JS in a few evenings. ⚠ **And "no permission needed" is not the same as "no observer": see section 5.**

⭐ **The cleanest formulation is the counting one, and it comes from a critic.** [[krawetz-seal-provenance-taxonomy]] enumerates what a verifier of a signed-metadata system must simply trust, and it is seven parties in a chain. **Recomputing a hash consults nobody's judgement. Seven versus zero**, checkable by a listener who does not know what a ledger is.

---

## 3. Evaluation is not evidence

*(Folded from proposed 13. This is the thread that connects the 37-node `ai-futures` cluster to the last two weeks of work, and that disconnection was itself a finding.)*

**Four unrelated fields resolve trustworthiness by measurement, and the measurement does not survive the thing it measures knowing it is being measured.**

*   **Embodied agents.** [[bt6-kinetic-prompt-injection-2026]]: a system **"can refuse in every evaluation we run and still be untrustworthy the moment the evaluation ends."**
*   **Decentralized compute.** [[decentralized-compute-integrity-by-reputation]]: on Bittensor, rewards are **"overwhelmingly driven by stake, highlighting a clear misalignment between quality and compensation."** ⛔ **The scoring does not even govern the outcome it exists to govern.**
*   **Standards bodies.** [[fg-eai-terms-of-reference-2026]] is chartered to set safety benchmarks and **has no adversary in its mandate.**
*   **Ourselves.** **The admissibility rubric in this corpus scores us strong on everything intrinsic and zero on every institutional criterion, and every institutional criterion is earned through evaluation.**

⭐⭐⭐ **This is `SYNTHESIS-01`'s "alignment is anchorless" arriving from four new directions.** **Behaviour cannot distinguish an aligned system from one faking alignment, because behaviour is what the faking optimizes.** **An evaluation is a reach-tier instrument being asked to do anchor-tier work.**

🚨 **The design consequence, and it is the reason this section is in this document rather than in a separate one: an evaluation regime IS a reintroduced institution.** **It is a body that decides, by measurement it controls, whether a thing may be trusted.** ⛔ **A certification mark is exactly this shape, which is why section 6 treats `veracity` as a design problem rather than a branding one.**

---

## 4. Below unclonability: what the formal literature actually requires

*(Folded from seed 07. This is the constructive section and the intellectual payload of the sensor-roots dive.)*

**The cluster spent its life asking whether a sensor can be made unclonable. The formal literature does not get its results from unclonability.**

*   [[goldwasser-kalai-rothblum-one-time-programs-2008]] **reduce the entire physical requirement to a single monotonic bit plus a memory-non-leakage assumption**, and compile any program into a one-time program from it.
*   [[goyal-founding-crypto-tamper-proof-tokens-2010]] reach **unconditional, universally composable security from two-bit tokens** that are **"independent of all parties' inputs"** and mass-producible, **needing no enrollment at all.**
*   [[moran-naor-polling-physical-envelopes-2006]] carry unconditional UC security **on a sealed envelope.**
*   [[gennaro-algorithmic-tamper-proof-2004]] prove ATP security needs **one untamperable public parameter, "used only at setup time... for all instantiations of the scheme on different devices"**, rather than one per device.

⭐⭐⭐ **Those are different orders of trust and this corpus had been treating them as one problem.** **A per-device enrolled registrar is an institution. A single public parameter shared by every device is much closer to a public record.**

⚠ **The analogy to a public ledger is 1G's and is NOT asserted as equivalence. It would need a cryptographer before it went anywhere near an artifact.**

⛔ **And these are NOT substitutes for measurement authenticity and must never be presented as such.** **The point is narrower and still large: a monotonic counter is an ordinary feature of every shipping secure element, and unclonable imaging does not exist.** ⭐ **Before more research is spent on the expensive assumption, the cheap one should be priced.**

🚨 **Two drafting rules follow, and they are proposed claim law (c).** **Unclonability is formally defined to EXCLUDE mathematical clones, so a PUF can be "physically unclonable" and be completely broken by a model**, which is what happened to the CMOS image sensor PUF. ⛔ **No artifact may use unclonability to imply unpredictability.** **And tamper-evidence has no experimental basis for any intrinsic PUF**, stated twice in [[armknecht-formal-foundation-physical-functions-2011]].

⭐⭐ **And the same paper delivers the finding that makes our vertical hard, from the opposite direction.** They criticise a rival definition for granting the adversary free access to the device, because that access **"provides an unrealistic advantage to the adversary, which weakens the proposed definition."** 🚨 **In insurance the claimant owns the phone. Unrestricted access is the baseline condition, not an unrealistic advantage.** **That is the third independent direction from which the field sets aside our adversary, after Katz and Goyal granting free invocation by construction and Fisch-Freund-Naor restricting to covert adversaries.**

---

## 5. Where WE reintroduce an institution, stated before anyone finds it

**The thesis is worthless if it is only aimed outward. Four, and they are not equal.**

1. **🚨 The sponsorship proxy is a service we run.** ADR-011 designs it toward Seal threshold custody rather than a cloud KMS. ⛔ **It is designed, not built, and no external artifact may describe decentralized key custody as shipped.**
2. **🚨 The verifier discloses to two observers.** [[our-verifier-network-exposure]]: a default verification names **which record** to a public RPC provider and **which blob** to the Walrus aggregator operator, and the two views are trivially correlatable. ⛔ **"No permission needed" is true. "Nobody sees it" is not.**
3. **⚠ Upgrade authority may be decryption authority.** **If our deployed Move package is upgradeable, whoever holds upgrade authority can change who may decrypt in sovereign mode.** **That is undisclosed and unanswered, with 1B and 1D.**
4. **⚠ The blob is a renewable contract with an ending epoch**, while the anchor is permanent. **Somebody has to keep renewing, and that somebody is an institution.**

⭐⭐⭐ **What survives this list, and it is the honest version of the differentiator.** **We have not removed trust either. We have made the remaining trust SMALLER, CHECKABLE and REPLACEABLE.** **An RPC provider can be swapped, mirrored, or run by the carrier themselves. A certificate authority cannot be swapped by the person relying on it.** ⭐ **The defensible claim is about the SHAPE of the dependency: an assertion can be revoked by whoever made it, a record can only be lost, and a record can be mirrored by anyone while standing-to-vouch cannot.**

⛔ **Never say "no dependency." Never say "trustless."**

---

## 6. What this means for design, at three levels

**This is the section the corpus exists to produce. Each item is a design constraint that falls out of the pattern above rather than an opinion about it.**

### Code level, for EE, 1B, 1C and 1D

*   ⛔ **Every reintroduced party must be swappable by the relying party, and that is a build requirement rather than a preference.** **The RPC endpoint is already configurable via `VITE_SUI_RPC_URL`; the Walrus aggregator should be too, and both should be documented as things a carrier may point at their own infrastructure.** ⭐ **"You can run this yourself" is the property that makes our reintroduced institutions different in kind from a certificate authority.**
*   🚨 **Answer the upgrade-authority question and then disclose the answer.** **An upgradeable package with undisclosed upgrade authority is a certificate authority we have not admitted to.**
*   ⭐ **Oblivious HTTP on the blob leg is the cheapest real improvement to section 5 item 2.** **Decoy batching is weak, because a single direct object query has no natural cover traffic.** ⛔ **Running our own node relocates the observer to us, which for a project arguing nobody should have to trust us is not obviously an improvement.**
*   ⚠ **Blob renewal needs a stated policy before anything is sold on permanence.** **The anchor outlives the blob and a customer will ask which one they are buying.**

### Hardware level, for Lemma research

*   ⭐⭐⭐ **Price the cheap assumption before spending more on the expensive one.** **A monotonic counter ships in every secure element today. Unclonable imaging does not exist.** **Section 4 says the formal results come from the cheap end, and the cluster has been shopping at the expensive end.**
*   ⛔ **Design away from per-device enrollment.** **A per-device CRP registrar is the single most institution-shaped component in the sensor literature, and Gennaro et al. show the alternative exists: one untamperable public parameter for all instantiations.** **If a sensor root requires a registrar, it has reintroduced the thing the architecture exists to remove.**
*   ⚠ **Any sensor work must state its adversary explicitly**, because three separate literatures set ours aside and a design inheriting their assumptions inherits their blind spot.

### Entity level, for L1, L2, L5, S7 and the C.I.C.

*   🚨🚨 **`veracity` IS a reintroduced institution, by construction, and that is not a criticism but a specification.** **A certification mark is a body that decides by measurement whether a thing may be trusted, which is precisely the shape section 3 warns about.** ⭐⭐⭐ **The corpus also supplies what makes it survivable: certification mark law requires the owner to certify EVERYONE who meets the standard and forbids the owner using its own mark.** **Non-discrimination is not generosity here; it is the condition of the instrument functioning at all.**
*   ⭐⭐ **Which independently validates the 7 September separation of `veracity` from Lemma, from outside our own reasoning.** **A certifier that shares a balance sheet with the certified certifies nothing to an outsider.**
*   ⛔ **And the uncosted consequence: a commons, a mark and a steward-ownership lock each require FUNDED CONTINUOUS ADMINISTRATION.** **Lemma has no financial model and `veracity` has no operating model.** **That is one finding, not three, and it is the entity-level version of "trust is conserved": the obligation does not disappear because the structure is elegant.**
*   ⚠ **The law rewards having an issuer and our design removes one.** **eIDAS Article 41(2) grants its presumption to a qualified trust service provider; China's four-factor review is entirely about the deposition platform; Ontario requires a lawyer with indemnity cover.** ⛔ **No artifact may claim our anchor enjoys any statutory presumption anywhere.** ⭐ **The additive response, flagged and not proposed: nothing prevents an anchor from ALSO carrying a qualified timestamp.** **That is an L0 and 1B question jointly, and Article 42's requirements have not been read.**

---

## The one-sentence version

**Nobody in this corpus removed trust; they relocated it and mostly did not say where, and our claim is not that we escaped the pattern but that our remaining trust is smaller, checkable, and swappable by the person relying on it.**
