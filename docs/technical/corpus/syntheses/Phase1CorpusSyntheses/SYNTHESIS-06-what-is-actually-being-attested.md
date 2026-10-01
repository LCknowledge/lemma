# Synthesis 06, what is actually being attested

> **Consolidates:** the largest body of hanging questions in the corpus, which until now had **no home in any synthesis**. Spans `adversarial-analysis`, `verification-stack`, `sensor-roots`, `competitive-landscape`, `standards-and-policy-bodies` and `governance`.
> **Load-bearing nodes:** [[friedman-trustworthy-digital-camera-1993]] · [[zk-image-transformation-proofs-2022-2024]] · [[buchanan-c2pa-android-broken-2026]] · [[saroiu-wolman-trusted-sensors-2010]] · [[saxena-visual-channel-device-pairing-2006]] · [[apple-reference-image-2026]] · [[chen-fridrich-prnu-origin-integrity-2008]] · [[prnu-court-error-rates-off-nominal-2024]] · [[birthmark-standard-sensor-consortium]] · [[ietf-scitt-rfc9943]] · [[evidentiary-presumptions-hash-ledger]]
> **Status:** research synthesis, not settled canon. **Thesis 1 of the consolidated slate** proposed to the C.I.C. on 16 September 2026 and begun on 17 September.
> **Author:** 1G Research & Dev Lead, 17 September 2026, at C.I.C. direction.
> **⭐ REVISED THE SAME DAY, and the revision is not cosmetic.** **The C.I.C. supplied a year of working interjections and the Translation Lexicon after the first draft was written.** **Section 0 is entirely new and is the frame the draft was missing: the four claims below are not a taxonomy, they are what is left after the human witness stopped scaling.** **Section 4 gained a critic's own taxonomy, which states our position better than we had.** 🚨 **And section 5's PRNU finding was UNDERSTATED IN OUR OWN FAVOUR in the first draft and is corrected: non-unique artifacts cause attribution to the WRONG DEVICE, not merely a failure to match.** **Two lines that would not have survived a room are caught in sections 4 and 7.**
> ⛔ **RATIFICATION GATE. 0 of 262 citation entries are ratified.** **Nothing in this document may appear in an external artifact until the C.I.C. and 1D ratify the entries it rests on.** **It is an internal document and is written as one.**
> ⚠ **Bucket, stated rather than assumed: this synthesis is Lemma-wide.** The question it answers belongs to any venture built on the shared research, and its worked example is `indelible.Imagery` because that is the venture with a deployed system to be precise about.

---

## The question, stated plainly

**Four different claims are being made about photographs in 2026, and the field calls all four of them "authenticity."**

They are not the same claim. They have different adversaries, different failure modes, different error rates, and in two cases they are not provable at all. **Almost every confusion in this corpus, including the one that broke the incumbent standard, resolves to somebody asserting one of them and being heard to assert another.**

**The thesis: our strongest and most durable position is not that we prove more than anyone else. It is that we are exact about which of the four we prove, and the exactness is itself the product.** ⭐ **That is a claim we can hold under adversarial reading, which is the only kind of claim worth building an organization on.**

---

## 0. Why there are four claims at all: the witness stopped scaling

**This section was added on 17 September 2026 after the C.I.C. supplied a year of working interjections and the Translation Lexicon. It is the frame the first draft was missing, and without it the four claims below read as a taxonomy rather than as a consequence.**

**Reliability has always been a person.** [[lemieux-help-or-hype-2016]] establishes it from archival science rather than from cryptography: in Ontario's land registry, **only a lawyer holding professional indemnity coverage may approve electronic land documents.** **"A trusted party (a lawyer) must certify the reliability of the record in order to enter it into the system."** And then the sentence that completes the argument:

> Such a system could theoretically employ blockchain technology to improve its authenticity, but **the value of the records as a trustworthy memory of land rights needs both the trust of a reliable record and the trustless preservation of the blockchain.**

⭐⭐⭐ **The C.I.C.'s reading of this, on 14 September, and it is the historical claim this whole document rests on:** **a record's authenticity has always required a reliable mechanism attesting that the record truthfully represents what it records, and that mechanism has always been a human. A lawyer. A scribe. A notary.** **When lawyers and scribes can no longer bear witness to everything that needs recording, authenticity breaks down.** **That is not a technology problem arriving in 2026. It is a scaling failure of an institution that worked for centuries and then met a volume it cannot meet.**

🚨🚨 **And here is what makes it a finding rather than a framing. THE FIELD HAS NOT ESCAPED THE SCRIBE. IT HAS STOPPED ADMITTING THAT IS WHAT IT IS DOING.**

**Three separate systems, at their last line of defense, fall back to a human looking at a picture:**
*   **C2PA on soft-binding recovery.** [[c2pa-soft-binding-recovery-guidance]]: when a credential is recovered by near-match rather than by exact match, **the recommended safeguard is a person comparing a thumbnail.**
*   **Apple on edits.** [[apple-reference-image-2026]]: the reference image *"can be viewed in the Photos app alongside the main image, like a digital negative, **to visually compare the two assets and determine if any edits were made**."*
*   **Sony behind its validation verdict.**

⛔ **That faculty is the one the threat has already defeated.** **A human eye is the exact instrument generative imagery was built to fool**, and it is what three of the most serious deployments in the field have underneath them when their cryptography reaches its limit. ⚠ **Stated carefully, because it is an observation and not an accusation: these systems do not fail because they include a human check. They are revealing where the unautomated residue sits.**

⭐⭐ **The C.I.C.'s objection to it is the useful part and belongs in any artifact built from this document.** **It passes responsibility to individuals and groups who had no influence over the design of the systems, in a digital reality ordinary people have no capacity to navigate.** **An honest account of what a system cannot do is more useful to a person than a final filter of human judgement presented as a safeguard.**

🚨 **So the four claims below are not an academic taxonomy.** **They are what is left when you ask, precisely, which part of the scribe's job each modern mechanism has actually taken over.** ⭐ **The answer, and it is the spine of this synthesis: the field has automated INTEGRITY almost completely, has automated ORIGIN conditionally and fragilely, and has automated RELIABILITY not at all, while frequently speaking as though it had.**

---

## 1. Four claims wearing one word

| The claim | In plain words | Who asserts it | Provable? |
|---|---|---|---|
| **Scene truth** | What the image depicts really happened | Nobody, on the record. It is implied constantly | ⛔ **No, and never.** A photograph of a screen defeats it |
| **Origin** | These bytes came from a real capture device, not from software pretending to be one | C2PA, Apple, every camera maker, us | ⚠ **Conditionally**, and the condition is the one escalation 20 falsified |
| **Integrity** | These exact bytes have not changed since a stated moment | Hash-and-ledger designs, including ours | ✅ **Yes.** An equality test over bytes |
| **Presence** | Something able to respond to a challenge did respond | The device-pairing and liveness literature | ✅ **Yes, and it is formally weaker than authentication** |

⭐⭐⭐ **And the discipline that owns records had these names before we needed them, which retires the idea that this is our own careful vocabulary.** [[interpares-authenticity-reliability-duranti]], from InterPARES, separates three things our table has been reconstructing from scratch:

> • **Authenticity: the trustworthiness of a record as a record.** An authentic record is one that has not been tampered with or otherwise corrupted. **Authenticity is maintained by protecting a record identity and integrity.** It differs from **Authentication: a means of declaring authenticity at a point in time**

**Authenticity, then, is identity plus integrity. We say origin plus integrity.** ⚠ **The mapping needs a specialist and is not asserted here: archival "identity" covers what a record is, when it was created, by whom and in what context, which is broader than device origin.** **But the shape is the same, and the shape is two properties that together constitute authenticity and stop short of truth.**

🚨🚨 **AND THE SENTENCE THAT EXPLAINS TWO MONTHS OF CLAIM-LAW RULINGS AT ONCE.** **InterPARES separates authenticity from RELIABILITY and from ACCURACY.** ⭐⭐⭐ **Every phrase claim law had to retire, one at a time and by subtraction, is a phrase that claims RELIABILITY while sounding like AUTHENTICITY.** *"Hardware-verified provenance." "Provable reality." "Attested at capture."* **Each borrows the credibility of an integrity claim in order to make a reliability claim.** **We arrived at the rule empirically, by being wrong in public and correcting; the discipline had the distinction waiting.**

**The fourth row is the one the field keeps reaching for without naming.** [[saxena-visual-channel-device-pairing-2006]] defines **presence** as knowing that *something able to see the challenge* responded, and states plainly that it is *"a weaker security notion than authentication."* ⭐ **Every active-probe idea in `RESEARCH_FRONTIERS.md` RF-4 buys presence, not authentication, and saying so costs us nothing and buys precision.** *(This is proposed claim law item (e) and is not yet binding.)*

**Row one is the analog hole and it is permanent.** It is not a gap in our engineering, it is a property of photography. ⭐⭐ **The remarkable thing is how many serious people have written it down, independently, over thirty-three years:**

*   **Friedman, 1993**, at NASA JPL, in his conclusion: *"Although it will always be possible to lie with a photograph (using such time-honored techniques as false perspective and misleading captions)..."*
*   **IETF RFC 9943**, Standards Track, June 2026: *"registering a Statement only proves it was produced by an Issuer."*
*   **Vermont 12 V.S.A. § 1913**, which presumes integrity and time and explicitly not the truth of contents.
*   **A C2PA co-founder at Microsoft Research**, saying the same thing about the standard he helped build.

🚨 **The honesty floor is not our invention and not our modesty. It is the settled position of everyone who has thought carefully about this, stated in a standards RFC, a state statute, an IEEE paper and the mouth of a competitor's founder.** ⭐ **Which means stating it first does not weaken our position. It locates us with the people who understand the problem, against the marketing of everyone who does not.**

---

## 2. The origin claim is where the field actually lives, and it is the one that broke

**Row two is what the incumbent standard asserts.** C2PA's claim is *this image came from this camera sensor*, and the entire trust architecture exists to support it.

**It broke in August 2026 and it broke at the top of its own assurance ladder.** [[buchanan-c2pa-android-broken-2026]]: an AI-generated image that C2PA reports as an unedited Pixel Camera photograph, attacking **Assurance Level 2 deliberately**. The mechanism is that Android Key Attestation cannot detect a device rooted **by exploit** rather than by bootloader unlock, so keys are provisioned to a compromised device, and, verbatim, **"an attacker does not need the raw key material! As root, they can ask StrongBox to use these keys to sign whatever data they like."** Google closed the report **"Won't fix (infeasible)."**

⭐⭐⭐ **And the corpus now shows this was never a 2026 Android story.** [[saroiu-wolman-trusted-sensors-2010]], Microsoft Research, sixteen years earlier, about their own design, verbatim:

> **"If the attacker has compromised the hardware by making the sensor faulty (i.e., provide incorrect readings) or by adding a modified sensor that can provide forged readings, our design does not detect such attacks: the attester will still sign."**

**The formal model says the same thing by construction.** Katz (2007) assumes only that a token holder *"can do no more than observe the input/output characteristics of this token"*, and **choosing the inputs is not excluded; it is what a token is for.** ⛔ **So a secure element that signs what it is handed, in an attacker's hands, does not violate the model. It is exactly what the model grants the holder.**

🚨 **The consequence for how we speak: "hardware key protection" answered custody and never answered authorization.** That is not a 2026 observation about Android. **It is a reading of the model the whole field has used since 2007, written down by the designers in 2010, encoded as a normative SHALL in the C2PA Certificate Policy, and demonstrated with working forgeries in 2026.** ⭐ **"It will be patched" is not available as a reply.**

---

## 3. The derivative problem made the origin assumption visible, and nobody noticed

**This is the connection the corpus surfaced last and it is the most important argument in this document.**

**A signature on an original photograph cannot be verified against the edited photograph that actually gets published.** That is the derivative problem, and an excellent line of cryptography has been built to solve it. From [[zk-image-transformation-proofs-2022-2024]], VerITAS verbatim:

> the Coalition for Content Provenance and Authenticity (C2PA) developed a standard to verify image provenance that relies on digital signatures produced by cameras. **However, photos are usually edited before being published, and a signature on an original photo cannot be verified given only the published edited image.** In this work, we describe VerITAS, a system that uses zero-knowledge proofs (zk-SNARKs) **to prove that only certain edits have been applied to a signed photo.**

**The work is real and the numbers are real:** a proof of valid edits for a 90 MB image in just over thirteen minutes at about **$0.54 on AWS**, verified in **under a second**.

🚨🚨 **And then ZK-IMG states its own threat model, verbatim:**

> ZK-IMG assumes the existence of tamper-resistant attested cameras. Namely, we assume these cameras produce attested images that are signed with a digital signature. **We further assume that the cameras cannot be tampered with**

⭐⭐⭐ **That assumption is the exact thing Buchanan falsified, Saroiu and Wolman documented, and Katz grants the adversary by construction.**

**And the line is thirty-three years long. Friedman 1993 → PhotoProof 2016 → ZK-IMG 2022 → VerITAS 2024, each more capable than the last, every single one anchored to a trustworthy camera signature.** **PhotoProof cites Friedman explicitly**, so the oldest precedent in our competitive record is the acknowledged root of the modern zero-knowledge line.

🚨 **Stated as sharply as the evidence allows: thirty-three years of increasingly excellent cryptography, resting on one assumption, and that assumption does not hold against an adversary who owns the device.** ⛔ **In insurance the claimant owns the device. That is not an edge case in our vertical; it is the baseline condition.**

⚠ **What this is NOT.** It is not a claim that this literature is worthless, and no artifact may say so. **The edit-proof work solves a genuinely hard problem and solves it well.** **The finding is narrower and larger at once: the whole line inherits its origin layer rather than proving it, and it says so itself in its own threat models.**

---

## 4. What our anchor actually does, at the precision this document demands

**We make exactly two of the four claims, and one of them is conditional.**

✅ **Integrity: unconditional.** The content hash is computed over the exact stored bytes and anchored publicly. **A verifier re-derives it and compares. There is no issuer in the path, no repository to be operated, no certificate to expire and no authority to be revoked.** ⭐ **The check is an equality test over bytes, which is decisive for a black frame and a sunlit one alike.**

⚠ **Origin: conditional, and we label the condition.** Capture is blocked on emulators and software-only environments, which is a real control against a software-only adversary. **Device grade is self-reported by the capture client. Per-capture signing in the secure element is written, unit-tested and not deployed.** ⛔ **And even when it is deployed, section 2 applies to us exactly as it applies to Google.**

⭐⭐⭐ **The structural difference, and it is the line worth carrying into any room.** **Friedman named the circularity in 1993, as a feature of his own design:**

> *"credibility of the camera's output becomes an extension of that of the manufacturer; a digital signature from the camera can be considered to be just as reliable and secure as if the signature had been generated by the manufacturer."*

**That is what C2PA inherited. An assertion is only as good as the party who made it, and that party can be compromised, can go out of business, and can revoke.** **When Nikon revoked every certificate it ever issued, every photograph bound to that root failed with it.**

**Our anchor has no issuer whose reputation a verifier must price.** ⭐ **The defensible formulation, and claim law already binds it: an assertion can be REVOKED by the party who made it; a record can only be LOST. And a record can be mirrored by anyone, while standing-to-vouch cannot.** ⛔ **Never phrase this as having "no dependency." We depend on Sui's history remaining available and unrewritten, and the sponsorship proxy is a service we run.**

### ⭐⭐⭐ The sharpest available statement of the difference comes from a critic, in four words

[[krawetz-seal-provenance-taxonomy]] files us in a category and defines it almost in our own words. His five-method taxonomy puts blockchain notaries, C2PA and his own SEAL together:

> **"the notary attests that the data was signed by a trusted service. Notary systems make no attempt to authenticate the content itself. Instead, they denote that the data existed from a point of authority."**

**Strip the last four words and that is our anchor claim exactly.** ⭐⭐⭐ **Those four words are also the entire difference.** **His category presumes a point of authority that signs. Ours is a public record with no signer whose authority anyone has to accept.** **That framing is more useful than any sentence we have written ourselves, because it comes from somebody with no interest in flattering us.**

**And the same author gives the counting version, which a non-technical listener can check.** He enumerates what a verifier of a signed-metadata system must simply trust: that the metadata reflects the content, that the inserter was honest, that each signer checked the last, that no signer altered what came before, that the certificate came from a real authority, that the authority issued it to who it says, that the validation tool validates properly, and that somebody will notice a bad actor. **His conclusion: *"Putting strong cryptography around unverified data does not make the data suddenly trustworthy."***

⭐ **Seven versus zero. Their model asks you to trust seven parties in a chain; recomputing a hash consults nobody's judgement.** **That converts an architecture argument into a counting argument, and a counting argument is checkable by someone who does not know what a ledger is.**

### ⚠ And the C.I.C.'s "Yes, And" on this, which needs one correction to survive a room

**The C.I.C. extended the notary framing on 13 September in two moves. The first is sound and the second crosses a line this document exists to hold.**

✅ **Sound:** we move the point of authority from a single trusted entity **to a consensus of many.** That is accurate and it is the substance of section 4.

⛔ **Crosses the line:** that the notary additionally attests the signed data was *"an accurate and undistorted, physics based, present moment in time on the physical planet Earth."* **That is scene truth, row one of the table above, and it is the one claim nobody can make.** **A photograph of a screen passes every check we have and always will.**

⭐⭐⭐ **But the instinct is not wrong, it is under-named, and the field already has the word: PRESENCE.** **Something able to respond to a physical challenge did respond, at that instant, in front of that lens.** **That is what the RF-4 beacon work buys, it is real, and [[saxena-visual-channel-device-pairing-2006]] establishes it is formally weaker than authentication.** 🚨 **The gap between "presence" and "an accurate undistorted representation of a moment on Earth" is precisely where claim law lives.** **Recorded here because the distinction is the difference between a roadmap direction we can defend and a claim a researcher would break in public.**

---

## 5. What we do not attest, stated before anyone asks

⛔ **We do not attest scene truth, and no technology settles it.**
⛔ **We do not attest that the person who filed is who they say they are.** Anchoring answers whether the evidence has a capture record. **It says nothing about who filed.** Verisk's own documented cases make the boundary concrete: in one, a policyholder was a **victim of identity theft**, and no property of the imagery would have revealed it.
⛔ **We do not attest which sensor produced an image that carries no anchor record.** **That question belongs to PRNU, and PRNU answers it with error rates that depend on what was photographed.** [[prnu-court-error-rates-off-nominal-2024]] measures roughly **one in two hundred** false positives on under-exposed questioned images, against the **one in a million** presented to a federal jury. [[chen-fridrich-prnu-origin-integrity-2008]] names the same failure condition sixteen years earlier: heavily textured scenes with saturated and dark areas. ⚠ **A flooded basement, a fire-damaged interior and a roof shot against bright sky are the normal case in claims photography.**
⛔ **And the absence of an anchor is not evidence of anything.** **The presence of a matching anchor is a fact. The absence of one is an inference**, and it lands squarely in the liability zone the 2026 AI-denial litigation is opening. *(Proposed claim law item (d).)*

> ⭐⭐⭐ **The harm case for that rule, and it is better than the litigation citation. Supplied by the C.I.C. from direct experience, 14 September 2026.**
>
> **An AI tool flagged a student's coursework as AI-written. Three consecutive flags, each followed by the student writing to contest it. Points were deducted.** ⛔ **There was no established framework for contesting the platform's determination.** **At no point was the student offered the obvious remedy, which was to sit down and work through an assignment together so the false flag could be witnessed in real time. The institution deferred to the tool.**
>
> 🚨 **Transpose it one field over and it is a claims decision.** **A policyholder is doubted by an automated determination, contests it, and finds there is no mechanism through which contesting means anything.** **The tool's output was treated as the finding rather than as an input to one.**
>
> **The C.I.C.'s rule, and it is a design constraint rather than a sentiment:** **without explicit consent and continuous collaboration with the people a system's determinations fall on, the system is not worthy of implementation.** ⛔ **This is why proposed claim law (d) forbids our output being a basis for DENYING a claim.** **We are not neutral about how a carrier uses what we produce, and the moment absence of an anchor becomes a triage criterion we have built the thing in this paragraph.**

🚨🚨 **AND THE FIRST DRAFT OF THIS SECTION UNDERSTATED IT, IN OUR FAVOUR. Corrected 17 September.** **The exposure finding above is about a fingerprint that FAILS TO MATCH. [[prnu-non-unique-artifacts-2025]] establishes something worse: computational photography introduces NON-UNIQUE ARTIFACTS that cause false-positive attributions, documented across Samsung, Huawei, Apple and Xiaomi.** **The authors, October 2025, verbatim:**

> These phenomena undermine the assumption of the PRNU as a unique identifier and raise significant concerns about **its continued role as the forensic standard.**

⛔ **A degraded fingerprint fails to match. A NON-UNIQUE one matches the WRONG DEVICE.** **Raw images are clean, with a false-positive rate of zero at the recommended threshold. A claim photograph is not raw.**

⭐⭐ **The complement that must travel with every PRNU paragraph, because it cuts against us and the first draft soft-pedalled it:** **PRNU answers the one question our anchor cannot, which is which sensor produced an image carrying no anchor record at all, and most claim images will carry none.** 🚨 **On modern smartphone output that fallback now produces confident wrong answers, through the technique a carrier or a court is most likely to reach for.** ⛔ **That is the harm the mission names, arriving by the forensic route: a mechanism for wrongly doubting a genuine claim.** **It is bad news for the vertical and it is not a point scored against a competitor.**

---

## 6. Where this leaves the derivative problem for us, honestly

**It is open, and our current answer is weaker than the best outside idea.**

**Our verdict ladder routes a wild copy back to the anchor through the reach tier, without recording the edit as a first-class object.** [[birthmark-standard-sensor-consortium]] does better: it records **`modification_level` (0 raw, 1 validated, 2 modified) and `parent_image_hash`** on every record, so **edited images create new records linking to the parent, forming verifiable custody chains.**

⭐ **And the zero-knowledge line above is a second answer we do not have, at a price that is now known rather than guessed.**

🚨 **The finding that makes this tractable rather than discouraging: the derivative work needs from the origin layer exactly what we already produce.** Both systems need **a commitment to the original image's bytes that a verifier can check**: ZK-IMG computes a Poseidon hash inside the SNARK, VerITAS proves knowledge of a valid signature over the original. ⭐⭐⭐ **A public anchor performs that commitment function without an issuer.** **We are not competing with the edit-proof literature. We are the layer it assumes and does not build.**

⚠ **That is a design direction and a hypothesis, not a result.** **It has not been worked through by anyone qualified to evaluate the proof systems, and 1G is not that person.** **For EE and 1B.**

---

## 7. What may and may not be said, collected

**May be said:**
*   **We prove two things and we name them: origin and integrity.**
*   **The anchor is the content hash itself, not a pointer to it.**
*   **An assertion can be revoked; a record can only be lost.**
*   **Our error rate does not depend on what was photographed.**
*   **We put zero bytes in the file.**

**Must be said in the same breath:**
*   **A photograph of a screen passes both of our checks.**
*   **Device grade is self-reported today.**
*   **We survive metadata stripping perfectly and re-encoding not at all.**
*   **We depend on Sui's history remaining available, and the sponsorship proxy is a service we run.**

⛔ **May not be said:** anything pairing a hardware word with a truth word · that we are first or alone at capture · that capture-time signing, detached signatures, in-camera keys or secret-free verification are new · that browser-side verification distinguishes us · that the ledger distinguishes us · that absence of an anchor is a risk signal.

### 🚨 One line from the working notes that must NOT become copy, caught 17 September

**The detection-by-upload argument is strong and one sentence of it is wrong.**

⭐ **The strong part, from [[krawetz-watermark-false-positives-2026]], and it costs us nothing because it is not about us.** **Detection by upload fails for sensitive material, proven by extremity: submitting known CSAM to a vendor for watermark detection is distribution, a felony, so even law enforcement cannot do it. And local detection is closed too, because distributing the detector enables removal and forgery.** ⛔ **Upload and lose confidentiality, or distribute and lose the secret.** **A carrier cannot upload claim imagery to a third party to ask whether it is synthetic.**

⛔ **The wrong sentence: "our verification sends nothing to anyone."** **Blocker 24 establishes the opposite from our own source code.** **A default verification discloses WHICH RECORD to a public RPC provider and WHICH BLOB to the Walrus aggregator operator, and the two views are trivially correlatable.** **[[our-verifier-network-exposure]] has it in detail.**

✅ **The accurate version, which keeps the whole argument:** **we send no CONTENT to anyone for judgement. Nobody receives the image, and there is no vendor forming an opinion about it.** ⚠ **We do disclose which record is being checked to whoever serves the chain data, and that is a real exposure we have not closed.** 🚨 **The difference between "sends nothing" and "sends no content" is the difference between a claim that survives a technical reader and one that a technical reader disproves by opening our repository.**

---

## 8. And at the level of the field, the question is not answered badly. It is not asked

🚨🚨 **This section was added on 17 September during a cluster-coverage check, and it is the largest finding in the corpus that was sitting in no synthesis.** ⭐ **It was found by asking which clusters no synthesis cited, rather than by reading anything new.**

**Four independent measurements, in four unrelated fields, of the same absence.**

*   **International standards.** [[amas-technical-report-standards-landscape-2026]], the IEC, ISO and ITU technical report that is the **official map of this entire landscape**: **hardware 0, attestation 0, sensor 0, device 0, capture time 0.** ⭐ **Ledgers appear, filed under "Related Standards" as "a well-established approach"**, which supports the ledger-is-not-a-differentiator rule from the highest-authority source in the field.
*   **The other international standard in our exact space.** [[jpeg-trust-iso-21617]], published as Part 1 in January 2025: **its own overview addresses no capture-time provenance, no device attestation and no hardware root.**
*   **3D and spatial provenance.** [[gaussian-splatting-watermarking-position-2026]]: the field is **an intellectual-property field**, where "forensic" means Hollywood-style traitor tracing, and **authenticity appears zero times.**
*   **Embodied and multi-agent systems.** [[multi-agent-observation-integrity]] and the quadruped security survey: **eight named open defense gaps and not one of them authenticating the sensor reading**, with "unsigned" appearing zero times in 2,613 lines.

⭐⭐⭐ **This is not "we have a differentiator."** **It is that the layer which asks WHERE THE BYTES CAME FROM is structurally absent from how these fields are constituted, in standards, in academia and in industry simultaneously.** **Four fields, four measurements, no coordination between them.**

⚠ **And the discipline that makes it usable rather than grandiose.** **An absence measured by keyword search is weaker evidence than a presence quoted from text.** **Two failed searches are not evidence of absence, and these are four documents rather than four fields.** ⛔ **The claim that survives is about THESE DOCUMENTS: the official standards map, the parallel ISO standard, the 3D position paper and the robotics survey do not address the capture layer.** **Say that, and let the listener generalize.**

🚨 **The commercial consequence, for S3 and the C.I.C.** **Blocker 18 asks why anchoring did not sell. This is a different and more uncomfortable answer than the ones already on the board: it may not have sold because the bodies that define the field have no slot for it.** ⛔ **C2PA is being accelerated into ISO/CD 22144, so the slot that does exist is being standardized around a design escalation 20 falsified.** ⭐ **The room to make is not "we are better at the layer." It is "there is a layer here, and here is what it would mean."**

⭐⭐ **And one sentence from that same ISO-led policy paper states our mission's second failure mode better than most of our own artifacts:** the risk is *"especially if **legitimate evidence is wrongly perceived as fabricated**. The risk is in no longer just being fooled, **it's in becoming cynical of everything, including the truth**."* **From [[amas-policy-paper-multimedia-authenticity-2025]], written for regulators by people with no interest in us.**

---

## The one-sentence version

**Four claims are called authenticity; we make two of them, one is conditional, and being the only party in the room who can say which is which is a more durable position than being the party who claims the most.**
