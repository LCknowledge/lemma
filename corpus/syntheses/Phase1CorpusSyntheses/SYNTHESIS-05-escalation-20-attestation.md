# Synthesis 05, escalation 20: what device attestation can and cannot carry

> **Consolidates:** the `adversarial-analysis` cluster, **33 nodes**, plus the tamper-proof-hardware line in `sensor-roots`, the Seed Vault chain in `verification-stack`, and the certificate and specification thread. **Load-bearing nodes:** `buchanan-c2pa-android-broken-2026` · `vronicle-tee-video-provenance` · `krawetz-pixel-glitter-milk-disclosure` · **`c2pa-certificate-policy-v0.1`** · **`qualcomm-snapdragon-c2pa-strongbox`** · **`c2pa-spec-revocation-validation-2.4`** · **`synthid-image-gowal-2025`** · **`canon-authenticity-imaging-system-2026`** · **`non-adobe-validator-tier-2026`**.
> **Status:** research grounding for a ruling that belongs to EE, 1A and 1D with the C.I.C. **1G does not rule and has not tried.** Every factual claim below resolves to a node read from a primary source.
> **Author:** 1G Research & Dev Lead, 9 September 2026, at C.I.C. direction.
> **⭐ FINALIZED 10 September 2026, and the finalization is not cosmetic.** The brief was written when the `adversarial-analysis` cluster held **8 nodes**. It now holds **22**, and the additions are squarely about this question: the C2PA Certificate Policy was read in full, the Snapdragon platform's conformance was traced, specification 2.4's revocation path was read directly, and Canon's own disclaimers were captured. **Established findings 7 through 12 are new. Neither half of the ruling changes, and both are now better evidenced. Nothing in the original brief was retracted.**
> **⭐⭐ SECOND UPDATE, 12 September 2026, and this one changes the KIND of argument the brief makes.** The cluster went **22 nodes to 33**, and the tamper-proof-hardware literature was read for the first time. **Established findings 13 to 16 are new.** 🚨 **The headline: escalation 20 is not a 2026 Android story and not only a C2PA drafting story. It is a property of the formal model the entire field has used since 2007, stated in that model's founding papers.** **Neither half of the ruling changes. Nothing is retracted. The argument is now three-layered: an exploit, a specification, and a formal model, and only the first of those can be patched.**
> **Purpose:** escalation 20 has sat unruled at resume point 1 since 8 September, and it gates the Startup World Cup deck. This is the brief that makes the ruling possible.

---

## The question, stated plainly

`SPRINT_STATUS.md` records that deliverables are being written on the assumption that **TEE and TEEPIN per-capture attestation lands before presentation**. On 25 August a security researcher published working forgeries against exactly that class of attestation. **Escalation 20 asks whether the assumption is still safe.**

## The single most useful thing in this brief

**The ruling has two halves, and they have different urgencies. Conflating them is why it has sat for a day.**

| | The question | Who answers | Urgency |
|---|---|---|---|
| **Half one** | What may an artifact say **today**? | C.I.C., with EE confirming deployed state | **Gates the deck. Answerable now.** |
| **Half two** | Should we build B2 **at all**? | EE, 1A, 1D | **Genuinely open. Gates nothing this month.** |

**Half one is very close to already answered by rules we have written down.** Half two is a real engineering decision and should not be rushed to unblock a deck.

---

> **⚠ UPDATED 10 September 2026. Three things changed and none of them softens the brief.**
>
> **1. The mechanism has a formal name: a confused deputy attack.** *(Krawetz, 25 August 2026.)* A privileged component performs an action for a caller who should not be able to request it; the deputy is not compromised, it is confused about who is asking. **Use this term. It is precise, neutral, and it makes the boundary obvious in three words: hardware key protection answered custody and never answered authorization.**
>
> **2. Google was told in November 2025 and answered with exactly that category error.** PASAWG and Krawetz described the attack to Google and C2PA representatives ten months before publication. Per Krawetz's account, **"the Google representative was adamant that this type of attack was not possible. In particular, the signing keys are stored in a secure chip and cannot be extracted, and the Android architecture prevents unauthorized applications from accessing the keys."** **Both statements are true and neither is responsive**, because the attack extracts nothing and is not an unauthorized application.
>
> **The consequence for our own review, and it is the reason this update exists:** this confusion is easy for competent people to make, and it was made by the vendor with the most at stake in a meeting convened to discuss it. **A B2 design review must be structured so that the same answer cannot pass. The question is not "can the key be extracted." It is "what exactly can root ask the signer to sign, and how would anyone downstream know."**
>
> *(Krawetz's account of a meeting, not a Google statement. Do not quote it as Google's words externally.)*
>
> **3. It is very unlikely to be fixed.** "Fixing this part of the problem requires redesigning the entire Android security model. In other words, **there is no easy patch**," and the hardware root path "requires completely redesigning the hardware architecture." **Two further software-only root exploits appeared during the 90-day disclosure window.** An attacker does not patch their own device.
>
> **Also worth carrying to the deck conversation:** Google's on-device trusted timestamp, presented as an offline durability feature, **signed the forgery faithfully.** A trusted clock that certifies when a lie was signed is working perfectly and delivering nothing. **Our anchor's time binding does not require anyone to vouch, which is why root does not reach it.**
>
> Full record: [[krawetz-pixel-glitter-milk-disclosure]].

## What is established, and it is sourced end to end

**1. The attack is real, works, and its vendor declined to fix it.** An AI-generated image that C2PA reports as an unedited Pixel Camera photograph, against **Assurance Level 2, the highest rating defined**. Google paid a $7,500 bounty and closed the report **"Won't fix (infeasible)."**

**2. The mechanism does not require stealing a key, which is the part that surprises people.** Android Key Attestation cannot detect a device rooted **by exploit** rather than by bootloader unlock: the bootloader stays locked, the verified-boot keys are unmodified, so keys are provisioned to a compromised device. In Buchanan's words: *"an attacker does not need the raw key material! As root, they can ask StrongBox to use these keys to sign whatever data they like."* **Hardware key protection protects the key. It does not protect the meaning of the signature.**

**3. It is not an Android bug and not a vendor problem.** Krawetz stated the same structure from first principles in February 2024: *"In effect, the untrusted user has access to the private key."* **It is inherent to any design where the signing key lives on a device the adversary controls**, which includes TEEPIN, StrongBox, Titan M2 and the Secure Enclave alike.

**4. Our own path inherits it by construction, and the chain is sourced from vendor documentation rather than inferred.**

| Step | Source |
|---|---|
| Our capture signature comes from the wallet via Mobile Wallet Adapter | our code, `solana.ts` |
| On a Seeker that wallet uses Seed Vault | Solana Mobile vendor documentation |
| Seed Vault uses **Android Keystore** | Solana Mobile vendor documentation |
| Android Keystore signing survives root-by-exploit, undetected | Buchanan, August 2026 |
| Google will not fix it | Google, "Won't fix (infeasible)" |

**5. A defense exists, is known, and is expensive.** *Vronicle* (arXiv 2109.12712, UC Irvine and Microsoft, read in full 9 September) resists root-by-exploit **only** in the variant where **the camera application itself runs inside the TEE**. Its deployable variant explicitly does not. Buchanan independently reached the same conclusion from the attacker's side: fixing this requires that *"the entire image processing pipeline, including all the fancy AI stuff, would need to run inside a secure enclave."*

**6. And the constraint that binds us specifically, which is new as of today.** Vronicle declares physical attacks, side-channel key extraction and TEE vulnerabilities **out of scope**, while correctly treating the camera operator as malicious. **A malicious operator is the one party with unlimited physical possession of the device.** In insurance the fraudulent claimant **owns the phone**, has unlimited time with it, and has a motive proportional to the claim.

> **Vronicle's out-of-scope adversary is our actual adversary, and Vronicle is the strongest design in the literature. No published design addresses our threat model.** Not through carelessness: our beachhead inverts the field's standard assumption about who holds the device.

---

**7. 🚨 It is a property of the C2PA standard, not only of one vendor's implementation. Found 10 September and it is the strongest addition to this brief.** The **C2PA Certificate Policy v0.1** (OID `1.3.6.1.4.1.62558.1.1`, approved 2 June 2025, read in full) defines Assurance Level 2 entirely through Appendix A.2, and **every control in it is a check the CA performs at certificate enrollment.** *"CA SHALL verify that the platform ... has booted securely into authenticated software images."* *"CA SHALL verify that the key pair ... is generated and stored within a hardware-backed platform keystore service."*

**There is no signing-time control anywhere in the document.** The word SHALL attaches to the CA, never to the moment a claim is signed.

**A device rooted by exploit satisfies every one of them**: bootloader locked, AVB keys unmodified, key genuinely in StrongBox, nonce genuinely round-tripped, package name matched. **The CA does everything the policy requires, correctly, and issues a valid Assurance Level 2 certificate to a compromised device.**

**And the sharpest detail: the policy requires patch currency** within 90 days of a CRITICAL or HIGH CVSS finding. **That is the mitigation Google offered PASAWG and Krawetz in November 2025, encoded as a normative SHALL, and Buchanan's exploit works on fully patched devices.** Node: [[c2pa-certificate-policy-v0.1]].

**8. The scale of it, and this is why half two is not an abstract question.** The C2PA conformance registry lists **"Snapdragon 8 Elite Gen 5", Qualcomm Technologies Inc., Generator, Assurance Level 2, conformant 29 June 2026.** Qualcomm's own product brief for that platform lists a **"Secure Processing Unit (SPU) with support for the Android latest Strongbox software components"** and **"Truepic photo capture with C2PA-compliant certificate authority."**

⚠ **Labelled an inference and it must stay labelled.** A product brief is a feature list, not an architecture document, and Qualcomm does not say which key store signs a claim. **But if Snapdragon signing is enrolled the way the Certificate Policy specifies, the confused deputy is the default configuration of the premium Android fleet rather than a defect in one Pixel.** Node: [[qualcomm-snapdragon-c2pa-strongbox]].

**9. Time can be minted inside the same broken boundary.** Certificate Policy §6.7.3 permits an **On-Device Time-Stamping Authority** whose application and signing keys live in a Trusted Execution Environment, **with no assurance level stated**, while §6.7.2 holds a backend TSA to **EAL 4 or FIPS 140-2 level 3**. The on-device unit need only resync every 24 hours and **its trusted time source "MAY be a Backend TSA on the C2PA TSA Trust List"**, so the chain of time can close inside the same trust list.

**This matters here because revocation is evaluated against attested time.** A signature made before a revocation stays valid after it, and the attested time comes from the TSA. **Trufo, a conforming CA, has not built an on-device TSA**, so the exposure is permitted rather than demonstrated deployed. Nodes: [[c2pa-certificate-policy-v0.1]], [[trufo-c2pa-certificate-authority]].

**10. Revocation would not save the ecosystem even if a compromise were caught.** Specification 2.4, read directly: the online check is **optional by design**, with a stated privacy rationale, and skipping it emits an *informational* code while the manifest still validates. And a certificate that cannot be checked is defined as good: *"If a certificate does not support revocation status ... the validator shall treat the credential as not revoked."*

**So Buchanan's observation that most tools do not check revocation is conforming behavior rather than sloppy implementation**, and the UMBC measurements bear it out: **three of four validators called a forgery signed with a revoked Nikon certificate valid, and none of the four detected the revocation.** Nodes: [[c2pa-spec-revocation-validation-2.4]], [[non-adobe-validator-tier-2026]].

**11. The manufacturer tier does not claim what attestation is assumed to deliver.** Canon's Authenticity Imaging System, in Canon's own footnotes: the capture time is **"not guaranteed to exactly match the actual date and time of capture,"** and the record **"does not guarantee that the recorded time or photographer always matches the actual shooting time or person."**

**A camera manufacturer disclaiming both when and who, unprompted, in its own marketing.** What their signature establishes is tamper-evidence after capture. **That is worth holding beside any argument that device attestation delivers more.** Node: [[canon-authenticity-imaging-system-2026]].

**12. ⭐⭐ And the pattern finding, which is now three independent instances rather than one.** Point 6 recorded that Vronicle scopes out the adversary with physical possession. **Two more designs do the same thing.**

* **Vronicle** declares physical attacks, side channels and TEE vulnerabilities out of scope, while correctly treating the camera operator as malicious.
* **SynthID-Image**, Google DeepMind's deployed system at over ten billion images: *"we found that it is sufficient to enforce adversarial robustness only in settings where adversaries have **limited information** (e.g., black-box access) and **constrained compute**."*
* **The C2PA Certificate Policy** verifies the device at enrollment and has no mechanism to re-establish anything at signing.

> **This is the single most transferable finding in the brief. The published literature's assumed adversary is consistently weaker than ours, and the three strongest designs in the field say so in their own words. In insurance the claimant owns the phone, has unlimited physical possession, and can buy compute. Every one of these designs is scoped to somebody else's threat model.**

Nodes: [[vronicle-tee-video-provenance]], [[synthid-image-gowal-2025]], [[c2pa-certificate-policy-v0.1]].

### 🚨🚨 13. The mechanism is not a bug in the model. It IS the model, and it has been since 2007.

**Added 12 September 2026, from the tamper-proof-hardware literature, which this brief had never read.**

**Katz, EUROCRYPT 2007, the paper that made tamper-proof hardware a formal setup assumption, states the assumption in full:**

> *"an adversary given TF can do no more than observe the input/output characteristics of this token"*

⭐⭐⭐ **Choosing the inputs is not excluded. It is the entire purpose of a token.** **Goyal, Ishai, Sahai, Venkatesan and Wadia, TCC 2010, say it outright for the stateless case:** *"Since the token is stateless, Pj can run M multiple times on inputs of its choice."*

🚨 **So a secure element that signs whatever it is handed, in an adversary's possession, does not violate the model. It is exactly what the model grants the holder.** **"Hardware key protection answered custody and never answered authorization" is not an observation about Android in 2026. It is a reading of the formalism the field has used for nineteen years.**

⭐⭐ **Why this matters to the ruling specifically.** **The brief previously rested on an exploit, which invites *"it will be patched"*, and then on the C2PA Certificate Policy's text, which survives a patch.** **This rests on the definition of the primitive, which survives the standard being rewritten.** **Three independent layers now say the same thing and only the first can be fixed by a vendor.**

Nodes: [[katz-tamper-proof-hardware-uc-2007]], [[goyal-founding-crypto-tamper-proof-tokens-2010]].

### 🚨 14. Nobody models our actual adversary, and the gap is precise

**Gennaro, Lysyanskaya, Malkin, Micali and Rabin, TCC 2004, separate two assumptions everyone else bundles:** *"(1) Read-proof hardware... and (2) Tamper-proof hardware; that is, hardware that prevents an enemy from changing anything in the data stored within it."* **They then model an adversary who MODIFIES the key and cannot freely invoke it.**

**Katz and Goyal model the reverse: an adversary who freely INVOKES and cannot modify.**

⚠ **A rooted phone in a claimant's hands is both at once, and this corpus holds no paper that models both together.** ⭐ **That is a literature gap rather than a finding, and it is exactly the deployment we have.** **It should be stated as an open problem in any threat model rather than assumed away.**

Node: [[gennaro-algorithmic-tamper-proof-2004]].

### ⭐⭐ 15. If B2 is built, the literature says what it minimally needs, and it is less than anyone assumes

**Gennaro et al. prove ATP security is achievable *if and only if* the device has (1) a self-destruct capability and (2) hardwired public parameters from a separate untamperable source.** ⭐ **Without the self-destruct,** *"any cryptographic algorithm can be completely broken by a memory tampering attack."* **Detection must be wired to a consequence.**

**And Goldwasser, Kalai and Rothblum, CRYPTO 2008, reduce the physical requirement further than this cluster had assumed possible:** a one-time memory needs *"one additional tamper-proof bit"* plus the guarantee that unread memory does not leak, and from that *"any standard program (Turing machine) can be efficiently compiled into a functionally equivalent one-time program."*

⭐⭐⭐ **A monotonic counter is an ordinary feature of every shipping secure element.** ⚠ **This does NOT mean B2 is easy, and a one-time memory is a constraint on USE rather than an attestation about the world.** **It means the question "what would per-capture attestation minimally require" has a published answer that nobody in this discussion has been using.**

Nodes: [[gennaro-algorithmic-tamper-proof-2004]], [[goldwasser-kalai-rothblum-one-time-programs-2008]].

### ⚠ 16. The "safe path is optional" pattern is now three instances, and one of them is an attack

**Added 12 September.** **The brief already recorded that C2PA revocation checking is optional by design. Two more are now on the record from the standard's own text:**

*   **Indicating that a credential was RECOVERED by near-match rather than carried intact is a *should*, not a *shall*.** The recommended safeguard is *"human-in-the-loop checking via a thumbnail."*
*   **Declaring AI origin is an assertion that may simply be omitted**, and omitting it produces a cryptographically valid manifest asserting human authorship over pixels a watermark identifies as synthetic. **The authors of that attack note it requires** *"no cryptographic compromise, only the semantic omission of the AI origin assertion, which the C2PA specification does not mandate."*

⭐ **This is a characterisation of the standard's drafting philosophy rather than a list of bugs, and it is supportable entirely from C2PA's own documents.**

Nodes: [[c2pa-soft-binding-recovery-guidance]], [[integrity-clash-desynchronized-provenance-2026]].

---

## What is NOT affected, and the distinction is exact

**C2PA claims *this image came from this camera sensor*. That is the claim that breaks.**

**Our anchor-tier claim is narrower: these exact bytes existed at this time and have not changed since.** It never depended on device attestation, so root does not touch it. A rooted attacker can anchor a generated file, exactly as they can anchor any file. **What they cannot do is make it predate its own creation, or alter it afterward without the hash failing.**

**Stronger, and now checkable rather than asserted.** Vronicle enumerates eleven attacks against the capture device, from modifying the app through physical key extraction and TEE compromise. **Our anchor claim survives all eleven**, because every one of them concerns the signature over the frames and none concerns whether a record existed at a time and is unchanged since.

**That is a stronger statement than we have been making, it is defensible, and it belongs in the differentiation slide.**

---

## Claim law is vindicated and should not be relaxed

Claim law already forbids *signing at the sensor chip level*, *hardware-verified provenance*, *a certified hardware device*, *attested at capture*, and any phrase pairing a hardware word with a truth word. It already records that device grade is **self-reported by the capture client**.

**Every one of those prohibitions is now justified empirically rather than cautiously**, and from both directions: the offensive work falsifies the claim, and the strongest defensive work in the field declines to make it. **The organizations that made the hardware-word-plus-truth-word claim are the ones with forged demos on the public internet.**

**We should not be triumphant about this.** The same discipline that protects us also bounds what we may ever claim about our own secure-element work.

---

## Half one: what may an artifact say today

**The forward-built ruling contains its own answer, and this is the key point of the brief.**

The safeguard as written says: every forward-built claim carries a machine-checkable pending marker, and **no deliverable reaches an audience until every marker is cleared against verified deployment state**, where verified means checked against what is actually deployed, not against what is expected to be deployed.

**Deployed state, per the Executive Engineer's own tracing and confirmed three ways from the chain (blocker 14):** the TEEPIN signature is a **session-bind signature, not per-capture**; it is **stored as a String and not verified on-chain**; and `verify_teepin_signature` is **absent from the deployed contract**. **B2 is proven-in-code only and is NOT live.**

> **Therefore the per-capture attestation marker cannot clear before the deck ships, and by the safeguard already written, that claim reverts to roadmap language. No new rule is required for the deck to proceed honestly.**

**What is actually needed from EE is narrower than a ruling: confirmation that the deployed state is still as recorded above.** If it is, half one resolves itself and S4 is unblocked today.

**1G's recommendation on half one:** withdraw the forward-built assumption **for attestation specifically**, leaving it intact for everything else it covers. Write the deck on the anchor tier, which is stronger than we have been giving it credit for and survives all eleven Vronicle attacks. **Nothing in the deck's argument depends on attestation**, and per finding 6 the honest anchor claim is a better fit for an insurance room than an attestation claim would have been even if it worked.

---

## Half two: should B2 be built at all

**Genuinely open, and 1G has a view rather than an answer.**

**The case against:** Vronicle shows a session-scoped in-pipeline signing key is the shape that does **not** resist root-by-exploit. Our adversary owns the device. The engineering cost of the shape that does resist it is a full pipeline rearchitecture, which Buchanan argues nobody will do because it still does not stop a photograph of a screen.

**The case for:** **cost-raising has real value even when proof does not follow.** Most insurance fraud is opportunistic rather than sophisticated. A control that defeats the claimant with a photo library and defeats nothing else still moves a large fraction of the volume, provided **we never describe it as proof**. That is a product argument, not a security one, and it should be made honestly or not at all.

**The alternative use of the same effort, and 1G owns both frontiers so this is disclosed as self-interest:** **RF-6, cryptographic time binding, may be worth more per unit of engineering in this vertical specifically.** For insurance evidence, *when* is frequently the disputed fact: a claim turns on whether damage predates a policy date or a catastrophe event. **The cheap half of RF-6, proving a capture happened after a known instant by folding a public randomness beacon into the content hash, is buildable and is not built.** Unlike attestation, it does not degrade when the device is adversarial, because it constrains time rather than asserting origin.

**This is EE's call with 1A and 1D. 1G's contribution is the grounding, and the grounding says: build B2 if the cost-raising argument holds commercially, and never let it be described as proof.**

---

## What the 10 September evidence does to each half

**Neither recommendation changes. Both are now much harder to argue against, and one of them can be made without citing an attack at all.**

**On half one, what an artifact may say today.** The original argument ran through Buchanan's exploit: the attack is real, so the forward-built attestation claim cannot clear its marker. **That argument still holds and it now has a stronger form that needs no exploit.**

> **The C2PA Certificate Policy establishes Assurance Level 2 entirely through checks performed at certificate enrollment, and contains no control that operates at the moment a claim is signed. That is readable in the standard's own text.**

**Why the stronger form matters in a room.** An argument resting on one researcher's exploit invites the reply that it will be patched. **An argument resting on the structure of the normative document does not**, and it survives the patch. Google's rebuttal to PASAWG in November 2025 was that keys cannot be extracted, which is true and answers the wrong question. **The Certificate Policy makes the right question unavoidable: what can root ask the signer to sign, and which clause would catch it?**

**On half two, whether to build B2.** The case against is heavier than it was, for a reason that is about scale rather than principle. **Finding 8 puts the same enrollment-time model under the premium Android fleet.** If we build B2 on the same shape, we do not merely inherit a flaw, **we inherit the flaw that the largest deployment in the world will be judged on when somebody eventually breaks it publicly at scale.**

**And the cost-raising argument, which was the case for, is now bounded by its own strongest exponent.** Google says of SynthID that a perfectly robust scheme **"may be infeasible"** and that the focus shifts to **"making malicious attacks as difficult as possible."** **That is the cost-raising argument stated honestly by a party with more resources than we will ever have, and it is scoped to adversaries with limited information and constrained compute.** Our adversary has the device in hand. **The case for B2 therefore rests on opportunistic fraud only, and it should be made in those terms or not at all.**

**Nothing here converts either half into a recommendation 1G is entitled to make.** EE, 1A and 1D rule with the C.I.C.

---

## Where this points the engineering, which is new and is the useful part

**The brief originally closed by naming RF-6 as the alternative use of the same effort, disclosed as self-interest because 1G owns both frontiers. The 10 September evidence turns that into something more specific than a preference.**

**Three independent designs, examined closely, scope out the adversary with physical possession** (finding 12). **No published design in this literature addresses ours.** That is not a gap in our reading; it is a gap in the field.

**Every mechanism that fails here fails in the same place: a signature made by a component the adversary controls.** The key is protected, the enclave is genuine, the attestation is truthful, and none of it constrains what the holder of the device can ask it to sign. **Custody was solved. Authorization was never addressed.**

> **That is the case for sensor roots, stated without reference to us. The only direction that escapes the confused deputy is one where the attestation is not a signature the device chooses to make, but a physical property of the capture event itself.**

**RF-4's beacon challenge and RF-6's timing bound are both attempts at exactly that**, and the honest limits already written into both stay written: a liveness probe raises adversary cost and does not prove, and anything shipped must say *anchored no earlier than T and no later than the anchoring transaction*, never *captured at T*. **This synthesis does not weaken those limits. It explains why the direction is worth the cost anyway.**

---

## What this brief does not settle

- **Whether the deployed state is still as blocker 14 records it.** EE and 1A only.
- **Whether the TEE-camera shape ever became commercially available** on shipping hardware. Vronicle expected it "soon" in 2021; Buchanan's 2026 position implies not, but that is inference. **Open question on the node.**
- **Whether any 2022 to 2026 work addresses Vronicle's out-of-scope attacks (8) through (11)** rather than scoping them out. **This is the literature gap that matters to us most and nothing found so far fills it.**
- **Whether the cost-raising argument holds commercially.** C.I.C. and S3, not 1G.

## One further finding that compounds a blocker-era item

Buchanan notes that **most C2PA verification tools do not check for revocation.** Combined with Nikon revoking every certificate it ever issued, **Nikon-signed forgeries may still validate in common tools**, and the revocation that was supposed to contain the damage did not reach the verifiers. Relevant to any verdict-ladder design that consumes third-party credentials.
