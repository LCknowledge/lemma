# The rails, the infrastructure, and what can be built on them

> What this is, and what it is for. A research corpus with breadth and depth does not become useful by default, and making it useful is this document's whole job. It carries an interdisciplinary landscape that has to be understood as one thing before anybody can build against it: cryptography, physics, archival science, computational imaging, evidence law, and the organizational forms that hold infrastructure. What it produces is a map of what the current stack does not provide, what the research establishes about each of those gaps, and what that means for anyone building into them.
>
> Who it is for. Everyone who has to act on it, and they do not share a background. An engineer choosing a design, a lawyer assessing exposure, a cooperative member deciding what to join, a founder mapping a new domain onto this work. The document does not average across them. Every unusual element gets one plain sentence saying what it is and one saying why, before any sentence that assumes it. A reader who already knows it loses five seconds; a reader who does not keeps access to the argument.
>
> How to use it. Read it once, in order, because the order is the argument. Keep it afterwards as the thing you return to when you are making a design decision and need to know what the evidence actually supports rather than what the technology suggests.
>
> The companion document. This is the builder's half. The claim register that external artifacts are drawn from is the Translation Lexicon, which carries what may be said in a room, with the receipt behind each line. This document carries the reasoning; that one carries the claims. Neither restates the other.
>
> One rule before anything else. Nothing here may appear in an external artifact until the entries it rests on are ratified. The gate, the citation discipline and the document's own provenance are stated in full at the back, under Provenance and status.

---

## The thing itself, in plain terms

A capture client computes a cryptographic hash over the exact bytes it stores, and writes that digest to a public ledger alongside the context the client observed. Afterwards anyone can fetch the stored bytes, recompute the hash, and compare it against the published one. Equal means the bytes have not changed since the digest was published. Unequal means something changed. That published digest is what this document calls the anchor, and checking it requires no account, no permission and no server of ours.

Three pieces of shared infrastructure carry it and are named throughout. Sui is the public ledger the digest is published to. Walrus is the decentralized storage the bytes live on. Seal is the encryption layer that can encrypt those bytes on the device before they are stored. All three are run by networks we do not operate, which is deliberate and is also the subject of movement 2.

What the deployed system establishes is exactly two things. Origin: capture is blocked on emulators and software-only environments, so the record came from a real device rather than from software pretending to be one. Integrity: the hash covers the exact stored bytes, so any later change to them is detectable. Everything else in this document is what those two are worth, what they cost, what they do not reach, or somebody else's claim.

---

## How to read this

The narrative runs in four movements, and the order is the argument.

| | Movement | The question it answers |
|---|---|---|
| 1 | The rails | What do mathematics and physics actually give you, before anyone builds a product? |
| 2 | The infrastructure | What does a shared layer built on those rails cost, and who still has to be trusted? |
| 3 | The applications | What happens when it meets a real domain, and how does another domain bring its own workflow onto the same infrastructure? |
| 4 | The form | What kind of organization can hold this without breaking it? |

Movement 3 works one venture through one domain in detail, and says at its head why that domain. The instrument that generalizes it is the closing part, after movement 4.

Each movement ends with the decisions it forces on anyone building, at three levels: code, hardware and entity. They are questions rather than a recap, because the findings are in the body and the job of the close is to turn them into choices a builder has to make.

---

## The gaps

A builder's index, and the fastest way back into this document once you have read it.

Fourteen things the current stack does not provide. For each: what is missing, who pays for its absence, and where the material sits. G1 to G8 come from this document. G9 to G14 are gaps between the physical world and its digital record, found by following one kind of record, a 3D or 4D model of a place, from capture to use in [part 2](NARRATIVE_PART_2.md).

| | The gap | Who pays while it is open | Where |
|---|---|---|---|
| G1 | Origin that rests on no issuer. Every deployed system binds its claim to a party: a certificate authority, an identity provider, a research lab, an operator's signing key | Anyone outside that party's trust circle, and everyone at once when the party fails. A camera manufacturer revoked every credential it had issued and every photograph bound to it failed with it | 1.2, 1.4, 2.1 |
| G2 | Integrity that survives stripping. Manifest and sidecar designs lose the claim when a platform strips the file, which platforms do by default | The honest record. A file that was never altered becomes unverifiable in transit, and the person relying on it cannot tell that from tampering | 1.6, 2.1, 2.6 |
| G3 | Context bound to content without self-report. Location, time and device grade are values the capture client writes. Nobody has closed this | Anyone who needs to know where or when rather than merely what. The strongest attempt moves the anchor off the handset to the carrier, and it is one lab's prototype | 2.2 |
| G4 | Verification that does not disclose. Checking a record reveals which record, to at least one observer, in every architecture in this corpus | The verifier and the subject both. The incumbent standard reached the same tension and resolved it the other way, deliberately | 2.4 |
| G5 | Provenance through a non-deterministic transform. Cropping, re-encoding, multi-frame merge and 3D reconstruction all break byte-exactness. Source-level lineage works; documenting the pipeline between source and output does not | Every legitimate derivative of an authentic record, which in practice means most records. The people furthest into the 3D case say the manifest problem is open | 2.5, 2.6, 2.7 |
| G6 | Durable readability, not only durable checkability. An anchor keeps a record checkable and does nothing to keep it renderable | Whoever needs the record in twenty years. Archival science is explicit that what can be maintained is the ability to reproduce a record, not the record | 1.8, 2.3 |
| G7 | Reliability. No deployed technology supplies it. Reliability comes from a controlled procedure of creation; part of that control could be built into capture itself, and the rest belongs to the workflow the record serves. Nobody has designed the interface between the two | Every user who needs the record to stand for the fact it is about, which is every user who matters | 1.1, 1.9, 3.8, and the instrument |
| G8 | A form that can hold a commons without failing. The nearest precedent failed, for four reasons that are all live decisions here | Everyone downstream of the holder, permanently, because a commons that collapses does not fail gracefully | Movement 4 |
| G9 | True record, false reading. A signature can prove what a sensor recorded. Nothing yet proves that what reached the sensor was real: laser pulses can add or remove points in a scan, forged satellite signals can move a position, and a sample can be falsified before it is measured | Anyone relying on a measurement, because the falsified record passes every check of origin and integrity. The sensor research's own survey finds no defense aimed at prevention | Part 2, movement 1 |
| G10 | Seen or filled in. A processed 3D model does not say which parts were measured, which were estimated, and when each part was captured. Reconstruction fills holes silently, and newer methods fill more | Courts, insurers and investigators shown the model rather than the capture. A model merged from two days' captures has already been used in a prosecution | Part 2, 2.4 and 2.5 |
| G11 | Who decided. A damage label, a burn-severity class or a qualified person's opinion is a decision, and who judged, by what rule, from which image is not kept with it | Everyone who acts on the label: aid, insurance, permitting. The programs name the judgment as subjective; the products do not carry it | Part 2, 2.7 and 3.7 |
| G12 | Which copy is the record. Copies are held at every level, records are revised in place, and nobody can say which copy is the original or which version a decision relied on | Anyone who relied on an earlier version and has to show it later. One national record tells users to always download the most recent | Part 2, 3.3 and 3.4 |
| G13 | Kept by the people it is about. The record is held by the party it describes or the platform that hosts it, and in the cases read, what held up was a record someone else made | The public and the injured party, whenever the holder's record is wrong. A court has drawn the line: a record a company kept is not thereby one it made | Part 2, 3.1, 3.5 and 3.6 |
| G14 | The machine's word for itself. A drone or robot's report of its own state, position and path is one more message on a network that trusts any sender | Anyone relying on what the capture platform says it did. One industrial robot showed its operator a safe state while it was live | Part 2, movement 4 |

G1 is what the anchor closes by construction. G2 and G6 are storage and format commitments somebody has to fund and keep. G3, G4 and G5 are open research or open design in the field at large. G7 is split: a domain's existing workflow supplies most of it, and control of the capture procedure itself is what the sensor research in 1.5 aims at, as a direction rather than an achievement. G8 is a governance question with a documented failure behind it.

G9 to G14 are about the distance between a place and its record. G9 and G14 sit at capture, before anything can be signed. G10 and G11 sit at processing, where estimation and judgment enter. G12 and G13 are custody questions, and part 2 finds them answered in practice by whoever holds the record. Each rests on part 2 and its nodes, which are agent-verified, not ratified.

---

# Movement 1. The rails

This movement is domain-independent on purpose. Nothing in it is about insurance, or imagery, or any particular venture. It is what is true before a product exists, and therefore what every spinout inherits.

## 1.1 Archival science already has the vocabulary, and it separates three things

Archival science studies what makes a record trustworthy over time. It is not a branch of cryptography and it predates computing.

Three definitions, from the InterPARES research program [[interpares-authenticity-reliability-duranti]]:

> Reliability: the trustworthiness of a record as a statement of fact. A reliable record is complete and generated according to a controlled procedure
>
> Accuracy: the exactness and correctness of a record content, dependent on the competence of the author and the controls on the process by which data are recorded and transmitted
>
> Authenticity: the trustworthiness of a record as a record. An authentic record is one that has not been tampered with or otherwise corrupted. Authenticity is maintained by protecting a record identity and integrity.

Read the first and the third together. Trustworthiness as a *record*, against trustworthiness as a *statement of fact*. We establish authenticity. We do not establish reliability or accuracy, and no deployed technology in this corpus establishes them either.

Reliability has exactly two parts, settled in the canonical paper [[duranti-reliability-authenticity-1995]] and repeated in the project's own glossary [[interpares2-glossary-2008]] and in a later peer-reviewed treatment [[lemieux-archival-evaluation-framework-2017]]:

> Degree of completeness and degree of control of the procedure of creation are the only two factors that determine the reliability of records.

Completeness means the record has every element the domain's legal system requires for it to have consequences. What those elements are is a question for a lawyer in that domain. Control means the procedure that produced the record was governed: defined steps, performed by someone authorized to perform them, with checks along the way. Part of that control can be designed into a capture system itself, and part of it belongs to the workflow the record serves, which is why gap G7 is split between the two.

Archival completeness is about a record having legal consequences, not about whether its bytes are whole, so it is not a synonym for our integrity claim.

Two tests follow.

The first: a claim that reaches past what we prove is almost always a claim of reliability phrased as a claim of authenticity. Apply it to any sentence before it goes out. It catches phrasings no list of banned words has anticipated.

The second: authenticity is a property of a record, and authentication is an act, performed by somebody at a moment, whose worth depends on that somebody's standing [[interpares-authenticity-reliability-duranti]]:

> It differs from Authentication: a means of declaring authenticity at a point in time.

C2PA, eIDAS Article 41's qualified trust service provider, Vermont's qualified person, China's filed deposition platform and the veracity mark are all acts. An anchor is not an act. It publishes a value that makes any later change to the bytes detectable, so the property stays checkable with no issuer in the path.

> A warning: our two best sources use one of these words in opposite directions.
>
> The independent security analysis of C2PA writes [[c2pa-formal-security-analysis-2026]]: *"Provenance describes the history of a file, whereas authenticity concerns, for example, whether the content truthfully represents real-world events."*
>
> Map that against the definitions above and the terms cross. Their "provenance" is the archival "authenticity". Their "authenticity" is the archival "reliability". Neither is wrong; they are two disciplines that named the same pair of ideas in opposite order.
>
> This document uses the archival scheme throughout, because it is older, more precise, and distinguishes three things where the other distinguishes two. Where the security literature is quoted, the quote stays verbatim and a note maps the terms. Never silently translate another author's words into our scheme, and never put the two vocabularies in one paragraph without the mapping, which would produce a self-contradicting sentence out of two correct sources.

### 1.1a The open question underneath

Three positions pull in different directions.

Toward the anchor being sufficient. Duranti defines what proving authenticity buys: it "only warrants that the record does not result from any manipulation, substitution, or falsification occurring after the completion of its procedure of creation, and that it is therefore what it purports to be." The first clause is close to a description of what an anchor does.

Against. Eastwood, writing a year earlier in the same journal [[eastwood-what-is-archival-theory-1994]], holds that the contingencies which confer authenticity "are observable not in the document itself but rather in the procedures."

Whether that objection lands depends on what an anchor is evidence of, and it is evidence of two things. The anchor is stored separately from the document, but what it attests is a property of the document's bytes: that they have not changed. On that face it is evidence about the object, and Eastwood's objection applies to it. The anchor is also the record of an event: a specific client published this digest, with this context, in one transaction, at a time the ledger fixes. On that face it is evidence about one step of the procedure, registration, and the objection does not apply. What the anchor does not document is the capture procedure before registration, which the client reports about itself.

That narrows the gap to identity. Duranti's definition also requires that a record be "what it purports to be," and today the capture envelope reports its own device identity. Where a device supports hardware attestation, that identity claim could be checked against the device vendor's attestation root rather than taken on the device's word. That is roadmap, not deployed, and it relocates trust to the vendor's root, which the verdict ladder, the graded set of results a verification can return, has to weigh without ever asserting more than that root supports. Devices without hardware attestation can still capture, with a self-reported identity that could be falsified. The capture still came from a real device rather than from software pretending to be one, which already narrows what can enter circulation compared with generated imagery.

So the open question is this. Can a record be treated as authentic in the archival sense when its bytes are anchored and its registration is a public event, but the procedure before registration is reported by the capturing device itself? Or does authenticity require that the capture procedure be documented by something other than the device?

Our counter to Eastwood: custody matters because a break in it leaves no way to tell whether the record changed, and a published hash gives exactly that way. He names internal analysis as a repair route for a broken chain, and he wrote in 1994, before the mechanism existed. That makes the question open; it does not settle it in our favor.

Until somebody qualified closes it, the drafting rule is: do not write that an anchor proves authenticity. Write that it makes the record checkable, and that the check is an equality test anyone can run. Closing it needs an archival scientist.

## 1.2 What a hash gives you

A cryptographic hash turns any quantity of data into a short fixed-length value, such that changing any part of the data changes the value. Comparing two hashes is therefore an equality test over bytes: either these are the same bytes or they are not. It has no author, no issuer and no opinion.

RFC 3161, the internet standard for trusted timestamps, in force since 2001 [[rfc-3161-timestamp-protocol]]:

> Time-stamping services provide proof that data existed before a particular moment.

The standard requires the timestamping service to receive only a hash of your data, never to inspect what it is given, and never to record who asked. The service that vouches for when your data existed never sees your data, and hashing is what makes that possible.

RFC 3161 exists because signatures rot. When a signing certificate expires or is revoked, every signature made with it becomes unverifiable, including the honest ones. A timestamp proving the signature predates the expiry is what lets it survive.

Time is treated as a range, not a point, because a timestamping service cannot be more precise than its own clock. Every timestamp carries its own margin of error, and the standard is explicit about what follows: two timestamps can be put in order only when the gap between them *"is greater than the sum of the accuracies"*, unless both come from one service that guarantees ordering. A system that presents a timestamp as an exact instant is claiming more than the standard provides, and one that claims a record came first without doing that arithmetic is claiming more again.

## 1.3 The durability asymmetry

Hashes and signatures do not age the same way. NIST, in its own assessment of the post-quantum transition [[post-quantum-transition-anchor-durability]]:

> existing standards in symmetric cryptography, including hash functions, XOFs, block ciphers, KDFs, and DRBGs, are significantly less vulnerable to known quantum attacks than the public-key cryptography standards

Our claim has two parts and only one of them is a hash. The encryption layer adds a third.

| The claim | What secures it | Quantum exposure |
|---|---|---|
| These bytes match this digest | a hash function | Significantly less vulnerable, per NIST |
| This digest was published at this time and has not changed | the ledger's history: signatures, consensus, validator identity | The same exposure as all public-key infrastructure |
| Only an authorized party can read these bytes | Seal: AES-256-GCM encrypts the data, and identity-based encryption protects the data key | The AES layer is a symmetric block cipher and shares the hash's resilience. The key layer is public-key cryptography and shares the ledger's exposure |

One consequence is specific to encryption. Encrypted captures sit in public storage today. An adversary can copy them now and decrypt them later, once the public-key layer protecting their keys can be broken. For a record that has to stay confidential for decades, the encryption is only as durable as its weaker layer. This is ours, from our own client code, which pairs Seal's identity-based key encryption with AES-256-GCM, read against the NIST passage above.

So the correct statement is not that the architecture is quantum resistant. The part that is ours rests on the most durable primitive in the stack, and the parts that are shared infrastructure carry the same transition risk as everybody else. The design consequence is composability: keep the hash independent of any one ledger, track each ledger's own post-quantum transition, and be able to move to the rails that handle it best. Where no available rail meets the standard, that absence is itself a gap worth working on.

## 1.4 Nobody removes trust. The question is where it went

Victoria Lemieux, an archival scientist working on blockchain recordkeeping, quoted in a report she was the investigator of [[lemieux-help-or-hype-2016]]:

> Does using the Bitcoin Blockchain ensure the trustworthiness of the records? No. Trustworthiness is only guaranteed if the records are both reliable and authentic. Blockchain solutions do not address the reliability of records

The report scopes that answer immediately before it: it applies *"at least with regards to systems where the records themselves are created and maintained outside of the blockchain."* Our records today are created outside the ledger, so the objection applies to us as written. The case the report leaves open, where more of a record's creation happens under the ledger's rules, is the design space this work occupies. A ledger that can execute rules can encode parts of the procedure of creation, such as who may register a record, in what order, with which fields and within what window, rather than only holding its output. What it cannot encode is anything that happens before the bytes reach it.

Where reliability comes from in a working registry, from the same report's legal appendix: under Ontario's Land Registration Reform Act, only lawyers holding a specific professional indemnity coverage may approve electronic documents. Reliability is a procedure, performed by a person who is insured for performing it.

> the value of the records as a trustworthy memory of land rights needs both the trust of a reliable record and the trustless preservation of the blockchain.

Both, not one replacing the other. A single human certifier does not scale to everything that now needs a reliable record, which is why encoding the procedure matters. Encoding changes which steps need a person who answers for them. It does not remove the need for one.

## 1.5 What physics adds that mathematics cannot

Cryptography assumes an adversary who does not hold your secrets. In many real deployments the adversary holds everything, including the device. Two literatures address that directly.

First, a physical constant can do work no key can do. Brands and Chaum, EUROCRYPT 1993 [[brands-chaum-distance-bounding-1993]]: a verifier learns an upper bound on how far away a prover physically is, by timing single-bit challenges and responses. The speed of light does the rest.

> today's electronics can easily handle timings of a few nanoseconds, and light can only travel about 30cm during one nanosecond

The half that matters most to us is not the impostor case. The paper also covers frauds *"in which a party having access to the secret keys convinces a verifying party that he is within a certain distance whereas he is not."* The adversary is the legitimate key holder, lying about where it is. Possession of the correct key is not the property being tested. Any design that treats a valid signature as proof of a physical circumstance has confused the two.

Second, the framework our own deployment sits inside. Rührmair named the question in 2014 [[ruhrmair-virtual-proofs-of-reality]]:

> how physical statements can be proven remotely over digital communication channels without using classical secret keys, and without assuming tamper-resistant and trusted measurement hardware in the location of the prover

And the adversary it assumes is ours:

> The prover is allowed to open, inspect and alter these objects in our adversarial model, only being limited by current technology, while he shall still be unable to prove false claims to the verifier.

This corpus records four independent literatures that scope the physically-present adversary out. This one hands the adversary the hardware, lets them take it apart, and asks what can still be proven. Wherever the person making a claim owns the device that makes it, this is the only model that describes reality.

The ancestor of this whole family is Pappu's physical one-way functions [[pappu-physical-one-way-functions-2002]], which established that a disordered physical structure can behave as a function that is easy to evaluate and hard to reproduce.

Pappu requires three properties of such a system, and the third is not what its name suggests. Unique means many independent degrees of freedom in the output. Unforgeable means it is very hard to build a clone that answers every probe identically. And tamper-resistant means *"the output of the physical system must be very sensitive to changes in the state of the probe or the system itself."*

That is a detectability requirement, not a prevention requirement. A tampered system still answers; it answers differently, and the difference shows. Section 1.6 builds on detectability, and the founding paper of this family had already separated it from unforgeability and required both.

The formal framework under both of them names where the asymmetry comes from [[fisch-freund-naor-physical-zk-2014]]:

> A physical measurement M verifies [the property], possibly requiring the assistance of a measurement device D. Asymmetry between the prover and the verifier arises not from secret knowledge or computational power, but from access permissions to the object and measurement device.

Conventional cryptography builds asymmetry from a secret one party holds. This builds it from who can physically touch what. That is the only foundation available when users hold their own devices.

The same paper states its own limit, in a footnote. The set of permitted physical operations *"is not a formal mathematical notion, but a physical assumption."*

The proof is valid, and it is valid only for adversaries who stick to the operations the designers assumed. Deciding which operations those are is a judgment about the physical world, and no amount of mathematics settles it. Every design on these rails inherits that boundary, so every design has to write down which physical operations it assumes and treat that list as part of its security argument.

The takeaway for a builder: a proof of physical presence is only ever a proof about the specific physical property being measured, against an adversary limited to the operations the designers assumed. Those are narrow choices, and they have to be made early, because they set what the whole system can ever claim.

## 1.6 Tamper-evidence, and what it makes possible

An anchor is a tamper-evident seal over bytes. The formal literature for that primitive is twenty years old.

Cryptography textbooks illustrate commitment with a sealed envelope. Moran and Naor took the illustration literally and hit the obvious problem: a real envelope can be torn open [[moran-naor-tamper-evident-seals]]. Their move was to stop asking for impregnability:

> We relax the security properties usually required from locked boxes... and require only that a broken lock or torn envelope be identifiable to the original sender. Unlike the completely impregnable locked box, this functionality may be achievable in real life.

On that weaker assumption they build oblivious transfer, bit commitment and coin flipping, and oblivious transfer alone is sufficient for secure function evaluation.

That is what an anchor does. It does not stop anyone altering a copy of a file. It makes any alteration detectable, because the published hash stops matching. Naming it a tamper-evident seal places it inside a formal literature with twenty years of results.

The stored copy is a different layer with different properties. The storage network spreads each blob across many operators, so no single operator can withhold it, and any altered bytes it serves fail the anchor check (2.2 sets out what each layer prevents). Together, that means a copy of a file found anywhere can be submitted for verification and compared against the anchor. A single changed bit, visible or buried in metadata, fails the check. No human judgment enters the verification itself, which is the difference from detection tools that hand the final call back to whoever is looking.

One limit depends on the mode. In sovereign mode the anchor covers the encrypted bytes, so checking a plain copy of an image requires an authorized party to decrypt the stored original first, and the current client does not yet implement decryption. In public mode any copy can be checked directly.

One limit on the analogy itself. Moran and Naor's tamper-evidence concerns a container the sender gets back and inspects. Ours concerns a record a third party checks. The analogy holds at the level of the property; the formal results do not transfer without doing that work.

Every candidate hardware mechanism in this corpus has been asked to be unclonable, which is a preventive property. The design goal is not to choose between prevention and detection. It is to combine them across layers, so each mechanism covers what the others cannot and no single failure removes the guarantee.

## 1.7 What this literature does to a threat model

A threat model is a written statement of who the adversary is, what they can do, and what the system still guarantees against them. Everything in this movement constrains that statement, and three constraints come from the deterrence literature specifically.

Constraint one: the adversary's willingness to be caught is a parameter, not a fact about them.

Aumann and Lindell formalized this in 2007 as an epsilon-deterrent [[aumann-lindell-covert-adversaries-2007]]. Any attempt to cheat is detected with probability at least epsilon, and epsilon is bought with communication and computation at a stated price: their construction reaches one half at one setting and roughly nine tenths at another. They are explicit that this holds regardless of how much risk the adversary will accept:

> our definition provides security guarantees even for adversaries that are willing to be caught with high probability. Thus, we do not assume anything about the adversary's willingness or lack of willingness to be caught.

That matters for us because the obvious objection to the whole covert-security line is that someone filing a fraudulent claim has already accepted the risk of being caught. Against this definition, that objection fails.

Constraint two: a threat model inherits the narrowing of whichever paper it cites, and papers narrow silently.

The physical zero-knowledge framework restricts itself to adversaries *"who avoid being caught"* [[fisch-freund-naor-physical-zk-2014]]. That is narrower than the model it builds on, and the narrowing is the authors' own. So a design citing that paper has a weaker guarantee than a design citing Aumann and Lindell, even though both are correctly citing "the covert adversary model." The question a threat model has to answer is not whether the covert model fits our adversary. It is which paper's version we are relying on, and whether that paper narrowed it.

Constraint three: what the guarantee does not cover has to be written into the threat model, not assumed away. The authors state that the guarantee *"does not preclude successful cheating"*; what it provides is a fair chance of detection.

So this literature provides detection, not prevention, and for a commercial deployment detection is enough. No carrier needs fraud to be impossible. They need it detected often enough to change behavior, and a record good enough to act on. A threat model built on this literature should claim detection and nothing more.

Two design rules follow, and both belong in the threat model.

Deterrence depends on what detection costs the adversary, not on detection alone. If a detected attempt simply fails and leaves the attempter where they started, the deterrent is near zero however good the detection is. That is a product, contract and policy question. A threat model that omits the consequence layer is describing a mechanism rather than a defense.

Detection has to be the protocol's job. Aumann and Lindell *"place the onus of detecting any cheating by an adversary on the protocol"*, because an honest party may be unable or unwilling to notice. A scheme that leaves detection to the judgment of whoever receives the file has not delivered a deterrent or solution. It has delegated responsibility, under the shroud of solutions, ultimately with the end user, their eyes, their judgment. This is despite awareness that not every user of technology is a computer scientist.

## 1.8 What archival science requires that a hash alone does not give

Archival science disagrees with how a byte-oriented system describes its own object, and the disagreement is correct [[interpares-authenticity-reliability-duranti]]:

> Their original manifestation disappears after being saved: we cannot maintain or preserve digital records, but only the ability to re-produce or re-create them

The distinction is between the stored record and the manifested record. The stored record is the bytes on disk. The manifested record is what a person sees when those bytes are rendered by some software on some device. A hash covers the first. What anyone actually relies on is the second, and the step between them is its own attack surface: a verification result shown beside an image is a claim about bytes the viewer cannot see, and the rendering in front of them may not be the rendering of those bytes.

Until the first two obligations below are met, no artifact built on these rails may describe what it does as archival or as preservation.

The gap is closable. Archival science asks for a maintained ability to re-produce the record, which decomposes into three obligations a system can actually meet:

First, the bytes have to still be there. That is a storage commitment. The anchor is permanent, and the storage is a renewable contract with an ending epoch, per 2.3. That is a design consideration rather than a dead end: renewal can be programmed to run before each epoch expires, sized to each application's required time horizon. No renewal policy for our own captures has yet been defined.

Second, the bytes have to still be renderable. That is a format and software commitment: a container format, a codec and enough specification that something can turn those bytes back into the manifested record in twenty years. Nothing in a hash provides it, and nothing in this corpus currently addresses it. Therefore, this is an imperative area of research and design integration work to be done prior to any production system.

Third, the relationship between the two has to remain checkable. That is the anchor, and it is the obligation we already meet. An equality test over the exact stored bytes is precisely what tells a future reader that the bytes they are about to render are the bytes that were captured.

So the answer to whether recall plus integrity closes the gap is yes, with a caveat that changes the design. Integrity of the stored bytes plus a maintained ability to reproduce the manifested record from them is what archival science is asking for. Integrity is the part we have, and it is the cheap part. The expensive parts are the durable availability of the bytes and the durable renderability of the format, and neither is solved by anchoring.

Stated as a design imperative: the anchor makes the record checkable forever, and it does not make the record readable forever. A system that wants to claim longevity has to carry a storage renewal commitment and a format commitment alongside the anchor, and those two are operational promises rather than mathematical ones.

## 1.9 The hardest objection in the discipline

From the discipline's leading figure, aimed at everything above [[duranti-reliability-authenticity-1995]]:

> an electronic message whose formal components are not predetermined, and whose creation is not procedurally controlled does not become reliable when electronically sealed or time stamped: it can be called an authentic record but cannot be treated as the fact it stands for

> Authentic, unreliable records are of no use to present and future users, and this means that the primary thing we need to guarantee is the reliability of the records.

Sealing and time-stamping produce authenticity and not reliability. That is our own limit, written in 1995 about our exact class of mechanism.

The objection goes further: what users need is that the record "was made under controlled circumstances as part of the regular workflow, that it was made within a reasonable time after the occurrence of the facts it is about, and that it was generated by somebody who was competent to make that specific record." An anchor supplies none of the three. The position is that our half is the less important half.

The answer is not to dispute it. Those three requirements are supplied by a procedure, which makes them somebody's to supply rather than nobody's. Most of that procedure belongs to the workflow a record serves, and movement 3 answers the objection in a domain where that workflow already exists, at 3.8. Part of it, control of the capture procedure itself, is what the sensor research in 1.5 aims at, as a direction and not an achievement. That is gap G7.

One asymmetry runs the other way. Archival integrity is "complete and unaltered in all essential respects," a judgment about which respects are essential. An equality test admits no such judgment. Our integrity claim is the stricter of the two, and a re-encoding that preserves every essential respect still fails our check.

## Movement 1: what to decide before building

Code level.

*   Can your hash move to a new ledger without re-hashing anything, and which of your ledger's signature schemes will have to be replaced in the post-quantum transition?
*   How long must your encrypted records stay confidential, and does the weaker layer of your encryption last that long?
*   Where in your protocol does detection happen, so that no recipient has to notice anything?
*   Does your system state time as a range, and does it do the ordering arithmetic before claiming one record came first?

Hardware level.

*   Which physical operations are you assuming an adversary cannot perform, and is that list written into your threat model?
*   Does any part of your design treat a valid signature as proof of a physical circumstance?

Entity level.

*   Who performs the reliability procedure for your records, and what are they accountable for if it fails?
*   What does being caught cost an adversary in your system, and who sets that cost?
*   Who owns storage renewal and the format commitment, and on what schedule?

## Movement 1 in short

Mathematics gives an equality test with no issuer. Physics gives a way to test a claim made by someone who holds the device and may take it apart. The formal literature gives tamper-evidence, and deterrence as a parameter with a price on it. Archival science gives the words for how much of trustworthiness that buys, authenticity and not reliability, and it gives the limit with them: an anchor makes a record checkable forever and does nothing to keep it readable. Reliability is a procedure somebody performs, and a ledger can encode parts of it. A venture on these rails inherits all of that before it has chosen a domain.

---

# Movement 2. The infrastructure

Movement 1 ended on a question. Reliability is a procedure a person or institution performs, so who performs yours, and have you named them? This movement puts that question to everyone, ourselves included.

## 2.1 Everybody relocates trust, and most systems do not say where it went

The pattern is not a criticism of any particular design. It is what building on shared infrastructure does, and the only real distinction between systems is whether they state it.

The dominant standard roots trust in the signing institution. C2PA, which ISO lists as a committee draft (ISO/CD 22144) rather than a published standard, binds a signed manifest to a file recording "who created the file, which tool produced it, when it was created, and what edits were applied" [[c2pa-content-credentials]]. The resulting attestation is "Adobe signed this" or "OpenAI signed this." It is a strong claim and it is a claim about an institution. The same source records the durability problem in plain terms: "Take a screenshot of an AI-generated image, save it as a new PNG, and the manifest is gone."

An independent formal analysis locates where that construction fails [[c2pa-technical-study-full-2026]]:

> Assuming valid public-key certificates, our formal-methods symbolic analysis proves strong agreement on a claim signature, but not on the signature's trusted timestamp. In practice, however, neither this tamper-evident property of claims, nor any of the security goals, holds because conforming validators accept revoked, malicious certificates.

The cryptography is sound. The certificate handling is not. The authors put it directly: *"the underlying cryptography in C2PA is battle tested, its integration in the specifications is not."* Anyone using this argument has to name the layer that fails; the headline without the mechanism is an overclaim. The critique's provenance matters too: the group performing it states that it wants the standard to succeed [[pasawg-umbc-working-group]], and a co-founder of C2PA commissioned its own candid assessment [[msr-media-integrity-authentication-2026]].

That analysis also supplies the most reusable instrument in the corpus, because it assesses any provenance system including ours. Five goals: claim integrity; weak file integrity, which C2PA scopes explicitly to bits "only outside the 'exclusion range'"; timestamp agreement; validator consistency; and strong file integrity, meaning detection of any changed bit including non-C2PA metadata.

An anchor over exact stored bytes meets the fifth by construction, and the incumbent standard does not claim it. The third is where we owe ourselves an answer rather than an argument: what establishes our time, and how much of it rests on the ledger's own clock.

The most elegant relocation in the corpus is Sigstore [[sigstore-transparency-log]]:

> The transparency log replaces long-lived keys as the source of trust, instead of trusting that a key has not been compromised over months or years, verifiers trust that the signing event was recorded in Rekor at a specific time

That is a genuine improvement: a secret you must protect forever becomes a public record of an event. And the trust did not leave. Sigstore's identity anchor is OIDC plus a certificate authority, so the question moves from "was this key stolen" to "do you trust the identity provider." A better question, asked of a different party, and still a party.

Neither of those two systems does what we do. C2PA is a format and Sigstore signs software. The systems that sign media at the moment of capture are a smaller set, and they bracket the same spectrum at our own layer.

Truepic runs what it describes as the first purpose-built certificate authority for C2PA, with a capture SDK and device attestation [[truepic-numbers]]. It relocates trust to a certificate authority it operates, which is the conventional answer, is stated plainly, and is a real procurement advantage in an enterprise sale. A buyer who wants somebody accountable has somebody accountable. This does not, however, give the buyer a sturdier foundation for stopping the problem they are now holding someone else accountable for. Arguably an improvement, yet the problem persists.

Numbers Protocol takes the other branch, and it is the closest architectural sibling this corpus contains. It runs a capture app on its own chain with content-addressed storage, authored the Ethereum standard for media indexing that it uses, and emits C2PA credentials readable in Adobe's and Microsoft's interfaces [[numbers-protocol-architecture]].

Their own documentation shows where the trust went. The chain is permissioned by its issuer, and the stated reason is not temporary scaling: the rationale given for running their own chain includes *"greater control over the network and its governance. This includes the ability to set policies and rules and manage disputes."* Governance is priced on top of that. Voting burns their token on a quadratic curve and proposing requires staking five thousand of them, burned if the proposal is rejected. A verification network whose operator sets policy and adjudicates disputes is a system you must trust an operator to run, which is the shape of the problem verification exists to remove.

Starling Lab is the third position and it is not a vendor. A Stanford and USC research lab assembling capture, storage and verification per engagement, on content-addressed storage with on-chain registration, funded by grants, publishing most of its work under open licenses [[starling-lab]]. Its trust sits in an institution and in the integration judgment of the people doing the work, and it also runs its own certificate authority, so it carries the same relocation Truepic does in addition to the institutional one.

Their pipeline is public. It is a Go monorepo under an open license, and its own setup documentation names the centerpiece: a metadata store called Authenticated Attributes, built on a peer-to-peer key-value database, run as a service, signing attributes with an ED25519 key the operator generates at install time. So the authenticity of the metadata rests on a signature from whoever runs the instance. It is a conventional relocation, the same shape as the others in this section.

They have also built a fourth answer that the positions above do not contain. Their Witness Servers prototype exists, in their words, to "replicate social trust in digital capture by involving reputable institutions as simultaneous observers": a capture dispatches simultaneous independent crawls to partner institutions, each using its own infrastructure, producing a multi-perspective record of the same content at the same moment. Truepic concentrates trust in one issuer. We try to remove the issuer. Starling multiplies independent observers until no single one of them matters. Three strategies, not two, and ours is not obviously the best of them.

These are not four unrelated actors. Numbers Protocol appears as a named partner on two of Starling's secure-enclave prototypes, and Numbers is named again among the ledger partners in their timestamping work. Counting them as independent data points would overstate how many distinct answers the field actually contains.

Numbers shares one weakness with us. They sign locally on the phone, and nothing in their documentation names hardware attestation of any kind. Their own product page concedes that time and place verification *"relies on optional GPS and trusted timestamps, not independent verification of actual capture conditions."* That is app-layer signing of whatever bytes the operating system hands over, and our device identity is self-reported by our capture client, which is the same position. What differs is direction: hardware attestation of device identity is on our roadmap (1.1a), and the sensor research in 1.5 aims below the application layer, while nothing in their material suggests work at the physical layer. Neither of ours is deployed, and a direction is not an achievement.

They are also deployed, and we are not: a free consumer capture app on two platforms, a browser extension, an SDK, a public verification API, an authored and adopted standard, and an ISO 27001 certification. Being deployed is not the same as solving the problem, and the problem, not the field, is the measure this work sets itself. But any sentence implying we are first or alone at capture is false, and these are the counterexamples that make it false.

## 2.2 Our own reintroductions

The same accounting, applied to us. Five places where we reintroduce something we otherwise argue against.

One. Our privacy layer is not trust-minimizing on mainnet today. Seal enforces decryption policy on chain in Move, which is the mechanism that makes creator-directed access concrete rather than promised [[mysten-seal]]. But its committee and MPC mode, the trust-minimizing one, is testnet-only. In the permissioned mode that runs on mainnet, you are trusting the key-server operator not to defect. Any claim that our encryption removes an intermediary is, today, an overclaim.

Two. We inherit whatever the settlement layer is. Walrus availability and Seal policies both execute on Sui, so our integrity and access guarantees inherit its properties [[sui-move]]. What we inherit is a different kind of dependency from an issuer's, and the difference is consensus. Sui orders and finalizes transactions through a consensus protocol, Mysticeti, run by a set of independently operated validators, so no single operator, including us, can rewrite a finalized record alone. An issuer fails when one party fails, is coerced or is compromised. A consensus record fails only if enough independent validators fail or collude at once. That is why the accurate claim is a different kind of dependency, not the absence of one.

Three. The sponsorship path is a service we run. ADR-011 designs it toward Seal threshold custody rather than a cloud key-management service. Designed is not built, and no external artifact may describe decentralized key custody as shipped.

Four. A default verification has two observers. `website/src/services/verifyCapture.ts` queries Sui through a public full node and then fetches the blob from a Walrus aggregator over plain HTTP. The RPC provider learns which record, the aggregator operator learns which blob, and the two views correlate trivially because the object query returns the blob ID and the fetch follows in the same verification from the same client. This is ours, derived from our own code, and carries no external citation.

Five. The context traveling beside the hash is self-reported by the capture client, and a reader has to trust it. Device grade, location, time and sensor readings are values the client writes. They are recorded in one atomic on-chain transaction alongside the hash, which binds them to it, and binding is not verification. Nothing in the deployed path attests any of them independently, so none of them proves where, when or on which device the capture happened.

Somebody else already treats this as a problem worth engineering. Starling's network-attestation work, field tested in 2024 with three carriers, starts from the observation that phones are controlled by their users and therefore permit manipulation of every form of metadata, including spoofed location, and concludes that device-reported location "must be cross-referenced against the data signals transmitted and received by GPS, WiFi, cell towers, and/or beacons so that there is third-party attestations" [[starling-lab]]. Their answer moves the trust anchor off the handset and treats the mobile carrier as an independent witness. Ours does not move it anywhere yet. An anchor over exact bytes is untouched by this, and every claim about where or when or on what remains a claim about what the client said.

Compared with the closest sibling in 2.1, the lists do not resolve cleanly in our favor. The sibling carries a chain permissioned by its own issuer, a governance process that costs money to participate in, and a metadata layer whose availability depends on content-addressed storage staying pinned. We carry a settlement layer we do not operate, a key server we currently rely on, a sponsorship service we run, a verification path that discloses to two parties, and context the client reports about itself. Neither list is empty and neither is shorter in any way that settles an argument.

The difference is narrow: it is about who sets the rules, not how many dependencies there are. We do not operate the chain we settle on and cannot set its policies or adjudicate its disputes, and that is the distinction their own documentation draws for us. It has a limit this corpus has not yet measured. A consensus is only as independent as its validators are, and how concentrated Sui's validator set is in practice, including how much of it runs on the same few cloud providers, is not yet sourced here. Until it is, the claim is a different kind of dependency, and not a smaller one.

This accounting also settles which verbs each layer may take.

A preventative verb is a claim about a mechanism: a named party cannot bring about a named outcome, and a reader can ask what is prevented, against whom, and on what assumption. A protective verb is a claim about an asset being kept safe. It names no threat and no actor, so it generalizes silently from the one axis where the mechanism works to every axis the reader cares about. That is the road by which a hardware word ends up beside a truth word. "Protects your photograph" is heard as "keeps it true."

The two are not interchangeable, and prevention on these rails is real. It is also layered, and the layers do not prevent the same thing.

| Layer | What it prevents | What comes with it |
|---|---|---|
| Seal | Reading without the key. Confidentiality is prevented rather than detected, which is what makes a protective verb correct here | Reintroduction one above. In the permissioned mode that runs on mainnet, the key-server operator is trusted not to defect |
| Walrus | Any one operator withholding the bytes. Erasure coding splits a blob across storage nodes so that *"only a fraction of fragments are needed to reconstruct the original blob"* [[mysten-walrus]], so one node withholding is routed around. Whatever bytes are served, altered ones fail the anchor check | It prevents unilateral loss, never lapse. The storage contract still ends, per 2.3. The property is downstream of Walrus's own decentralization rather than something we built. And on the privacy axis this layer is an exposure rather than a protection, per reintroduction four |
| The settlement layer | Any one party rewriting or deleting the record that publication happened [[sui-move]] | Conditional on the consensus assumption, and on the validator set staying independent, which is not yet measured here, per reintroduction two |
| The anchor | Nothing. It detects, as 1.6 sets out | Publishes, makes detectable, keeps checkable. Never protects, secures or upholds |

So the rule is not a list of forbidden words. A verb attaches to the property its own mechanism governs, and a preventative verb names what is prevented and by whom. Three layers preventing three different things is the no-single-point-of-failure commitment made tangible, and it is why the detection-only claim at the anchor costs nothing to state plainly. The redundancy carrying the other properties is real, and none of it is doing the anchor's job for it.

One verb is unavailable at every layer, including the storage layer where it is most tempting. Nothing here preserves anything quite yet, for the reason 1.8 gives.

## 2.3 What decays, and on whose schedule

Movement 1 established that hashes outlive signatures. The complement is that our own record has two lifetimes and only one of them is permanent.

The anchor is a public record that persists as long as the chain's history does. The blob is a renewable storage contract with an ending epoch. The verification client already encodes this: `blob_unavailable` is a distinct state meaning the on-chain proof exists and the bytes have expired off storage. Collapsing that into a failure would blame a claimant for our storage lapsing.

The reason RFC 3161 exists at all is the same asymmetry seen from the other side [[rfc-3161-timestamp-protocol]]: signatures rot when certificates expire or are revoked, and a timestamp is what lets an honest signature survive its own certificate. A system whose proof is a signature is on a decay schedule set by a certificate authority. A system whose proof is a published digest is not. It is on one set by whoever keeps the storage renewed.

## 2.4 Checking a record reveals what you checked

To verify a record, a verifier has to ask the network for it, and asking reveals what it is interested in. The light-client literature has measured this problem [[light-client-privacy-and-pir-2024]]:

> To be able to keep track of the updated state of their addresses, light clients rely on full nodes to provide them with the required information. To do so, they must reveal information about the addresses they are interested in.

The paper lays out the options. Asking directly, which is what our verifier does today, discloses the record fully. Filter-based approaches disclose less, by amounts that have been measured. Downloading compact filters and matching them locally keeps the question private at the cost of bandwidth. Private information retrieval hides the question almost entirely, at far less cost than downloading everything. Every option buys privacy with bandwidth, and none is free.

Our verifier makes a one-shot lookup of a known record, where a light client follows addresses over time, so the disclosure has the same shape without the same linkability over time.

The incumbent standard faced the same choice from the other side. Checking whether a signing certificate has been revoked means asking the authority that issued it, which tells that authority what is being verified. C2PA made the check optional and wrote the privacy reason into the specification. That keeps the verifier's question private, at the cost of the weakness the formal analysis in 2.1 found: conforming validators accept revoked certificates. Our default makes the opposite trade. It always checks, so it always discloses. Neither answer is free, and ours is not obviously the better one.

## 2.5 What "the exact bytes" means when the camera is computational

This constraint comes from imaging, not cryptography.

A modern phone photograph is not an exposure. It is a merge of a burst [[hasinoff-hdr-plus-burst-photography-2016]], aligning and combining up to eight frames, processing as much as 104 megapixels per output image.

Three findings follow, and each one moves a "moment of capture" claim:

*   The frame that becomes the photograph is chosen by an algorithm, after the fact, for sharpness. The authors select the reference frame *"according to a simple metric based on gradients in the green channel of the raw input."* Not by time, and not by the user.
*   That selection introduces a variable delay that depends on the scene, listed by the authors among their own drawbacks.
*   And under zero shutter lag, the exposure precedes the shutter press. The camera *"continuously captures full-resolution frames, stores them in a circular buffer, and responds to shutter press by selecting one image from this buffer."* In 2016 this was already "many mobile phones."

Read that against movement 1. RFC 3161 treats time as a range rather than a point because a timestamping service cannot be more precise than its clock. Computational photography makes the capture instant an interval for an entirely unrelated reason. Two independent disciplines arrive at the same constraint: "the moment of capture" is an interval, and any design that binds a challenge or a freshness proof to an instant must say which instant it means.

What this does not do is weaken the integrity claim. The hash is computed over the exact stored bytes, and the stored bytes are whatever the pipeline produced. The claim is unaffected; what is affected is any claim about when, and any design that assumes a single privileged exposure.

The pipeline has since moved past merging exposures, and the vendors describe the move in their own words [[shipping-phone-semantic-processing-2023-2026]]. Google's group-photo feature composites faces from different frames into one image and defends it on the ground that the frames were close together: the result *"feels true to their memory, by drawing from pictures taken in quick succession, it's essentially the same moment."* The sentence after it is the one that matters: *"The feature balances authenticity with helpfulness to solve a real pain point."* Authenticity is being treated as a quantity to trade, by the vendor, at their discretion, with no threshold stated and nothing marking the output. Samsung's account of moon photography runs multi-frame synthesis into a *"deep-learning-based AI detail enhancement engine"* that eliminates noise and enhances detail further, without saying whether the enhancement recovers detail that was present or produces detail that was not.

So there is no authority defining the boundary between processing and generation. Each vendor draws it, per feature, in its own marketing copy, in its own favor, and the line moves. Two consequences follow, in opposite directions.

Against us: no artifact of ours may say or imply that an anchored file shows what the camera saw. On a shipping phone the file may contain a face from a different instant and detail from a model. Our claim is about the file, survives all of this untouched, and must be stated as a claim about the file.

For us: when nobody can say what a photograph is a record of, the one thing still establishable is that this file existed at this time and has not changed since. The modesty of the anchor tier is the reason it survives the problem, not a concession made despite it. That is an argument for the anchor's scope, never an argument that the anchor addresses the processing question. It does not. Yet.

One line on Samsung's same page concedes the underlying limit from outside: *"Samsung continues to improve Scene Optimizer to reduce any potential confusion that may occur between the act of taking a picture of the real moon and an image of the moon."* That is a manufacturer stating that its camera cannot reliably distinguish photographing a thing from photographing a picture of that thing. It is the analog hole, and here it has a precise meaning: a real camera on a real device photographs a high-fidelity screen showing generated imagery convincing enough to pass for reality. The capture is genuine, so it passes origin and integrity, and those two checks are all the system performs today. Here a vendor names the same limit about their own shipping product, which makes it a property of the category rather than a limitation of our design. It does not excuse our limit. "Everyone has this problem" is not an answer to "you have this problem." Recognizing a screen at the moment of capture is a research direction, not something the system does today.

## 2.6 The derivative problem, and it now has prices

The hardest unsolved question for any byte-exact system: the moment someone crops a photograph, the hash stops matching, and cropping is a thing honest people do constantly.

The corpus holds four answers and they differ by orders of magnitude [[croppable-signatures-bls-2025]]:

| Approach | What it establishes | Cost |
|---|---|---|
| Nothing, today's design | the altered copy routes back through the weaker tier; the edit is not recorded | free, and weak |
| Recorded lineage, a parent hash on the record | an assertion that this derives from that | near free, and it is a claim rather than a proof |
| Croppable BLS signature | a proof that only cropping happened | O(1), no proof generation, no trust in the cropper |
| Zero-knowledge edit proofs | a proof that only declared transforms happened | $0.13 to $0.54 and 3 to 13 minutes per proof at 30 megapixels, verification under a second |

The second row has a name in archival science and a warning attached to it. The relationship linking records created in the course of the same activity is the archival bond, and Lemieux observes that blockchain recordkeeping systems *"generally lack such functionality"*, so that *"the data content of transactions alone is insufficient to distinguish the purpose of the data and the real world effects that it has been created to generate"* [[lemieux-archival-evaluation-framework-2017]]. Her warning about the usual implementation: sidechain-based linking *"relies upon the continued existence and operation of the sidechain. If the sidechain goes, so does the archival bond."* A lineage claim that depends on somebody continuing to operate something is a relocated dependency, not a property of the record.

The third row matters because cropping is both the most common edit and the one with the most innocent motive: removing a bystander, a license plate, a neighboring property.

Its limit is sharp. It handles cropping, and not rotation, resizing, re-encoding, or the multi-frame merge that 2.5 shows a phone photograph already is. A scheme that survives one edit and breaks on the others has to say so wherever it is described, or it will be heard as a general answer to editing.

## 2.7 Aggregation

Anchoring many captures under one root, rather than each on its own, is what makes high-volume deployments economic, by enough to change a business rather than a line item. It is not decided here.

Lemieux's objection is that aggregation can destroy exactly what an anchor is for [[lemieux-archival-evaluation-framework-2017]]:

> the hashing of the metadocument transforms the encapsulated hashes into a new document which destroys (since the hash cannot be reverse engineered) the individual identities of the documents within the metadocument that have contributed to the formation of the new hash. As a result, subsequent determination of the identity (and authenticity) of all those documents that contributed to the formation of the metadocument may become impossible.

That objection lands on a flat digest of digests. It does not land on a Merkle tree, where the proof path from a single capture up to the root reconstructs the individual identity she says is lost.

Only if the proof paths survive. If they are not durably retained and available, a Merkle design becomes the construction she criticizes and the identity of a single capture is gone. Publishing the proof path is therefore an obligation, not a convenience.

Proof paths live off the ledger, so retaining them is a storage commitment, on the same footing as the blob in 2.3 and subject to the same expiry. Aggregation trades a per-record cost for a second storage dependency that can lapse. A design that takes that trade has moved a cost, not removed one.

One of her objections does not transfer. She also argues it is inefficient to wait for all logically related transactions before anchoring, since a land sale runs for months or years. Aggregating a short window of unrelated captures is a different operation: the archival bond she is protecting, the link between records of the same activity, is not the relation being batched.

## Movement 2: what to decide before building

Code level.

*   Which of your dependencies are protocols, and which are services somebody has to keep running?
*   What does a verification reveal, and to whom, and is that written where your users will see it?
*   Which instant does your design mean by "the moment of capture"?
*   If you aggregate anchors, where do the proof paths live, and who renews them?

Hardware level.

*   How many attestation roots will you accept, and can your verdict ever rest on the weakest of them?
*   Which edits must a record survive, and which mechanism covers each one?

Entity level.

*   For each dependency you reintroduce, who is accountable, and for how long?
*   Who sets the rules of the layer you settle on, and could they change them under you?
*   How independent is the validator set you rely on, and how would you know?

## Movement 2 in short

Every system on this stack moved its trust somewhere, and most did not say where. Ours sits in a settlement layer we inherit, a key server we currently rely on, a sponsorship service we run, two observers a default verification reveals itself to, and context the client reports about itself. What we inherit rests on consensus rather than on an issuer, which is a different kind of dependency and not the absence of one.

# Movement 3. The applications

Movements 1 and 2 are true for anything built on these rails. This movement is one domain worked all the way down.

Insurance is the worked example because it is the only domain where we have a testable prototype, a counted market and an incumbent who has published what they think. The five questions in the instrument, at the end of this document, are the transferable part; this movement shows that answering them produces something a buyer recognizes.

## 3.1 The domain, counted

The first discipline of entering a field is to know its size from its own records rather than from a market-research summary.

The US property and casualty industry, from the regulator's own registry [[naic-listing-of-companies-2026]]: 4,099 P&C legal entities, of which 2,440 sit inside 501 distinct groups and 1,659 are unaffiliated. That gives 2,160 buying units, and that figure is ours: derived by parsing the listing and deduplicating on company code, not quoted from anyone. It must be marked as ours wherever it appears.

Scale, from the regulator's annual results [[naic-annual-pc-2025]]: net premiums written of $934.8 billion in 2024, with the first underwriting profit in four years and the highest in ten, at a combined ratio of 96.9 percent.

The money we would displace is not a category we invented; it is a statutory accounting line insurers are required to report [[naic-issue-paper-55-lae]]. Loss adjustment expense divides into Defense and Cost Containment, and Adjusting and Other, and what sits inside them is enumerated: defense, litigation, medical cost containment, surveillance, appraisers, investigators.

A carrier does not have to be persuaded that this budget exists. They file it.

On the cost of fraud, the figure and its scope [[caif-insurance-fraud-2022]]: $308.6 billion annually across all lines, replacing a 1995 property-and-casualty estimate of $80 billion that was never inflation-adjusted, and corroborated in the industry's standing explainer [[iii-background-insurance-fraud]]. The property and casualty share is not the headline number, and any artifact that presents the all-lines figure as a P&C figure is overstating by roughly seven times.

## 3.2 The incumbent

In an insurance room the incumbent is Verisk, and pretending otherwise fails in the first two minutes.

Digital Media Forensics is not a startup product. It runs inside ClaimSearch [[verisk-digital-media-forensics]], analyzing images and documents *"for manipulation, duplication, and reuse."* And ClaimSearch is the reason it matters [[verisk-claimsearch-network]]: *"the largest and most trusted P&C insurance claims intelligence network"*, capturing over 95 percent of carrier claims data.

On 8 September 2026 they unified everything they do on fraud into one platform [[verisk-fraud-discovery-2026]], with named adopters including Hiscox and Allianz. Capture-time provenance is not in it.

That is not an oversight. Across four separate publications addressing exactly this problem, capture-time provenance is never mentioned [[verisk-published-strategy-no-provenance]]. Their published answer is detection, internal training, cross-carrier data sharing and AI.

Their own white paper states the case against detection [[verisk-deepfakes-white-paper-2026]]:

> Detection tools will continue to improve, but they will always be in a reactive position, playing catch-up to generation techniques.

And on the alternative they currently rely on: manual review *"is not a sustainable long-term solution"*, while *"what serves as a reliable detection method today may become obsolete within months."*

## 3.3 What a contributory network can and cannot answer

The difference is in which question each can answer, not in quality.

A contributory database answers *"have I seen this image before?"* superbly, and at 95 percent of carrier claims data nobody will answer it better. It cannot answer *"is this a genuine capture?"* about an image it has never seen, and a novel synthetic image is by definition one it has never seen.

Their own base rates show where the network earns its keep [[verisk-digital-media-forensics]], vendor-stated and unaudited: *"one in every 100 images contains suspicious metadata"* and *"five in every 1,000 images are found duplicated in various claims."*

Read that against the core-systems vendor's taxonomy [[guidewire-synthetic-media-four-pillars-2026]], which classes *"cropping, splicing, or reusing images from prior claims"* as shallow fakes. Reuse is exactly what a contributory network catches and exactly what an anchor catches, by different means and with different failure modes. The genuinely novel fabrication is what neither a duplicate check nor a detector handles well, and it is the case an origin record addresses directly.

## 3.4 The platform layer is already asking for this, and the standard it names cannot carry it

The strongest demand signal in the corpus does not come from a carrier or from a point vendor. It comes from the core claims system a large share of the market runs on [[guidewire-synthetic-media-four-pillars-2026]]:

> Content Provenance and C2PA Verification. C2PA content credentials help adjusters validate where and how a photo, document, audio or video was captured. By encouraging or requiring credentialed submissions through portals and partner ecosystems, insurers...

That is a platform vendor describing capture provenance as an intake requirement, in January 2026.

It is also the gap. The standard they name is the one movement 2 showed is stripped by a screenshot or a platform's re-encode [[c2pa-content-credentials]], whose answer to stripping takes the proof off the file and puts it in a database [[durable-content-credentials]].

Verisk's own guidance to frontline claims staff [[verisk-customer-facing-collateral]]:

> Keep media in its original state. Editing files, even something as small as changing a file name or clicking "Save" on a PDF, can have a major impact on the ability to provide accurate forensics.

They are asking human beings to preserve byte-exactness by discipline. That is precisely the property a content hash tests by construction, and the fragility they are warning adjusters about is the fragility an anchor makes visible rather than fatal.

One caution from the same document applies to us as much as to them. In 2023 Verisk stated there is *"no hard data on the scope of digital media fraud in claims"*, and then in the same publication used a fraud-prevalence figure this corpus has traced to a 1980 adjuster-interview artifact. Nobody in this market has the numbers, including the incumbent, and any artifact of ours that implies otherwise is doing what we criticize.

## 3.5 What this does not solve

The case our architecture does not address comes from the incumbent's own flagship example.

A coordinated e-scooter scheme spanned 13 states over 10 months and reached six carriers in a single month [[verisk-escooter-fraud-network-case]]. It worked by taking over an active, longstanding policy, creating a synthetic claimant to serve as the victim, and using photographs taken from the open web. The fraudster posed as the policyholder and admitted fault, so the submission *"fit a familiar, low-friction pattern."*

Capture provenance does not solve that case. The identity takeover is the mechanism, and an origin record says nothing about who filed. What caught it was cross-carrier network analysis, which is the incumbent's strength and not ours.

Nor may absence of an anchor be used as a risk signal. The presence of a matching anchor is a fact; the absence of one is an inference, and for a long time most claim images will carry no anchor at all for entirely innocent reasons.

There is also a liability argument available in this domain that does not survive its own sources. The argument holds that a statistical classifier with a known error rate sits in a different liability class from a deterministic equality test, so a detection vendor carries exposure a provenance vendor does not [[claims-handling-liability-and-deterministic-evidence]].

The primaries say otherwise. In *Estate of Lokken v. UnitedHealth Group* [[lokken-v-unitedhealth-nh-predict-2025]], only breach of contract and breach of the implied covenant survived; five other counts were dismissed with prejudice. They survived as a pure contract question, and the court said why: the issue is *"whether UHC complied with its statement that claim decisions would be made by 'clinical services staff' and 'physicians'"*, requiring the court *"to only apply basic contract principles."* The error rate appears once, in the recital of what plaintiffs allege, and the analysis does not rest on it. *Kisting-Leung v. Cigna* converges [[kisting-leung-v-cigna-pxdx-2025]]: the surviving theory is ERISA fiduciary breach, and three plaintiffs lost on standing because the insurer showed their claims never went through the tool at all.

So exposure is agnostic to whether a tool is statistical or deterministic. A carrier that promises human review and substitutes any automated step, including a deterministic hash check, stands in the same place. "Deterministic, therefore safer" is not available, until proven otherwise.

What holds instead is narrower and better evidenced. Exposure attaches to the gap between a carrier's disclosed process and its actual process. That is precisely why absence of an anchor must never become a triage criterion: a carrier that quietly routes on it has created a gap between what its policy documents say and what it does. We must therefore consider the adaptation of company policies throughout integration testing with pilot companies.

## 3.6 What the rules of evidence already say about a hash

There is a stronger argument in the same territory, and its strength is that it does not require predicting what a court will do to anybody. It rests on what the rules of evidence already say [[evidentiary-standing-hash-and-ledger]].

*   Hash authentication is written into the Federal Rules of Evidence and is self-authenticating, not merely admissible after a fight about methodology, with the Advisory Committee Note naming hash values as the ordinary mechanism.
*   Ledger-recorded facts carry a statutory presumption of authenticity in Vermont, and that statute states its own limit in language close to our own.
*   PRNU, the incumbent forensic technique, is a different evidentiary animal, and the decisive property is not its accuracy but that its error rate is chosen rather than discovered.

The argument in 3.5 required a theory, a pending case and a prediction. This one requires a rule that already exists and already names the mechanism we use. It is gated behind ratification like everything else.

## 3.7 Where provenance has already been used as evidence

A civil-society coalition including Starling Lab and Hala Systems built evidentiary dossiers on the Russian invasion of Ukraine using decentralized storage and on-chain registration, and filed them with the International Criminal Court and with UN bodies [[project-dokaz-icc]]. The same lab's framework had already been used for a genocide-testimony archive of fifty-six thousand records and for authenticating a presidential transition archive with a wire service [[starling-lab]].

What was filed at the ICC are Article 15 communications, two of them, concerning the destruction of schools. Article 15 of the Rome Statute lets any party send information to the Prosecutor inviting an investigation. It is a request that the Prosecutor consider opening one, not evidence admitted in a proceeding.

The filings rested on open-source intelligence rather than on capture-time provenance. In the project's own words, "All investigations relied on open source intelligence (social media) using decentralized storage and blockchain registration." That is the deposition pattern: material registered after the fact. Authenticated field photography appears once in their timeline, in June 2022, described as "further corroborating previous ICC investigation, notably regarding munitions used." A supporting role.

No admissibility ruling is claimed anywhere. Nobody here knows what evidentiary standard was applied, which cryptographic properties were load-bearing, or which were ignored.

What it supports is narrower than the headline, and still worth having. It answers the question a skeptical buyer asks, which is not whether the cryptography works but whether anyone has relied on it when something was at stake. A coalition of a Stanford and USC lab and its partners built dossiers this way and filed them with an international court, which is further than anyone else in this corpus has taken it. What it does not show is capture-time provenance reaching a courtroom. That has still not happened anywhere we can document.

It also sets the ceiling on what we may claim in any legal setting. Authenticated capture supports authentication and integrity. It does not establish the truth of what is depicted. The most serious deployment in the field did not reach past that line, so neither do we.

This is an antecedent rather than a rival, and it extends the rule from 2.1 out of the capture layer and into the evidentiary one. Any claim that we are first to bring provenance to records that matter is false, and this is the counterexample that makes it false.

## 3.8 What archival science says about this domain

This is where the objection in 1.9 gets its answer, in one domain. The objection was that authenticity is the less important half, because what users need is that a record was made under controlled circumstances in a regular workflow, within a reasonable time of the facts, by somebody competent to make it [[duranti-reliability-authenticity-1995]]. An anchor supplies none of those three.

A carrier's claims process supplies all three, and it supplies them already, before we arrive. There is a defined procedure, a filing window measured against the date of loss, and an adjuster whose competence is the thing they are employed for. What the process cannot do for itself is establish that the file it received is the file that was captured, because that is the one property a workflow cannot verify from inside itself. So the division is: reliability is the carrier's, established by procedure; authenticity is ours, established by an equality test against a published anchor, over bytes held in storage that no single operator can withhold; and the discipline's own account is that trustworthiness needs both and that they are separate things.

That reframes what is being sold. We are not offering trustworthiness. We are supplying the half a workflow cannot supply for itself, to a buyer who already owns the other half.

One snag. Duranti's third requirement is a maker with "the duty or the direct interest to make it accurate." A claimant has a direct interest in the outcome, which is not an interest in accuracy, and in the fraud case the two are opposed. The requirement is satisfied by the carrier's side of the process and not by the claimant's, which is an argument for where the credentialed capture step belongs rather than an argument against it.

One further property, which another domain should check for in its own. Archival theory calls a record natural when it is *"not collected for some purpose outside the administrative needs generating them"*, the contrast being an object gathered for a museum or a library [[eastwood-what-is-archival-theory-1994]]. A claim photograph is generated by the administrative need it serves, which makes it the paradigm case of a natural record rather than an edge case. That fit between this domain and the discipline's account of a trustworthy record holds for a reason that has nothing to do with our technology. A venture whose records are produced for study, display or publication rather than by the business process they serve does not inherit it, and should design for this gap rather than assuming the fit transfers.

## Movement 3: what to decide before building

Code level.

*   Where in the domain's existing workflow does capture happen, and how early can it move?
*   Which case are you solving, reuse of an existing image or a new fabrication? They need different mechanisms, and a product that offers one answer to both will be caught out by whichever it handles worse.

Hardware level.

*   Does the claim your domain needs require device attestation, or only an anchor? If only an anchor, the product does not have to wait for the hardware research.

Entity level.

*   Which budget line pays for this, and is it already reported to someone?
*   What is the buyer's own metric, and does your value show up in it?
*   Who in the domain already performs the reliability procedure, and does the person making the record have a duty to accuracy or an interest in the outcome?
*   How will the buyer's disclosed policies change on adoption, so that the absence of an anchor is never used against anyone?
*   What is the most serious deployment in your field, and does your legal language stay beneath its ceiling?

## Movement 3 in short

The incumbent owns "have I seen this image before" at 95 percent of the market, and has published that detection is structurally reactive. The platform layer is already telling carriers to require credentialed capture, using a standard that does not survive the trip. The budget is a statutory line carriers already file. We answer a different question than the network does, not a better version of the same one.

# Movement 4. The form

The first three movements are about what can be proved and what it is worth in one domain. This one is about what kind of organization can hold that without breaking it.

The organizational form is downstream of the proofs rather than a legal wrapper around them. Movement 2 named five places where we reintroduce trust, two of which are services rather than protocols. A service is a promise somebody has to keep for as long as the records matter, and no amount of cryptography answers who keeps it. If other domains are to bring their workflows onto shared infrastructure rather than rebuild it, whoever holds that infrastructure, and on what terms, decides whether they can rely on it.

## 4.1 A commons of our shape has already failed

The Eco-Patent Commons was established in January 2008 by several large multinationals, offering royalty-free access to 248 patents covering 94 green inventions. It was discontinued in 2016 [[eco-patent-commons-post-mortem-2018]].

The finding, verbatim:

> Our updated results now show that the commons did not increase the diffusion of pledged inventions, and that the EcoPC suffered from several structural and organizational issues.

An earlier paper by two of the same authors had suggested the pledged patents could encourage diffusion; this is those researchers revising their own conclusion against later evidence.

Four causes, and each is a decision Lemma has not yet made:

1. It was designed by the suppliers of technology without consulting the demand side. Who is the demand side of our commons, and has anyone asked them?
2. Patent non-assertion is not technology transfer. The authors: *"effective technology diffusion requires more than patent non-assertion... Technical assistance and know-how are essential."* Does the commons license rights, or transfer capability? A commons that grants permission and hands over a specification has done the cheap half.
3. Uncoordinated contributions produce no working stack, so an implementer could not necessarily build anything from what was pledged. Can a licensee build a working system from what we hold, or will they hit a patent we do not have? That risk is concrete: a family of at least three granted, active US patents held by one company covers ledger-anchored media provenance in our own beachhead, the lead one to 2041 [[ledger-provenance-patent-landscape]].
4. Nobody tracked usage, which the authors call "perhaps the most cogent critique." Without knowing whether patents were used, contributors could not justify further effort. Is there any mechanism by which we would know who is using what?

## 4.2 Who may hold a certification mark

A certifier that shares a balance sheet with what it certifies certifies nothing to an outsider. Certification-mark law reaches the same place by a different road [[certification-mark-law-requirements]]. TMEP 1306.01(a), verbatim:

> A certification mark may not be used, in the trademark sense of "used," by the owner of the mark; it may be used only by a person or persons other than the owner of the mark.

The second requirement binds operations rather than structure: the mark must be granted to everyone who qualifies. A certifier may not choose its licensees, including when a licensee is a competitor.

For legal counsel: the settled convention is "veracity Cooperative" for the entity and lowercase `veracity` for the mark. An owner whose own name is the mark is in tension with a rule that the owner may not use the mark, and that is a naming question with legal consequences rather than a style question. The working idea to bring to counsel is that veracity Cooperative is the standards council and alignment organization that creates the standards, certifies against them, and holds those operating under the `veracity` certification mark to them.

## 4.3 The patent regime converges on the same constraint

Being adopted as a standard and collecting a license royalty can look like an either/or. Read at source, it is not [[itu-iso-iec-common-patent-policy-guidelines-2022]].

The declaration options are free-of-charge, or a license "on a worldwide, non-discriminatory basis and on reasonable terms and conditions" to "an unrestricted number of applicants", or exclusion of the patented provision from the standard. Reasonable terms include monetary compensation. The binding constraint is non-discrimination and unrestricted availability, not zero price.

So both of the regimes this organization is forming under say the same thing. Certification-mark law: certify everyone who meets the standard. Patent policy: license an unrestricted number, non-discriminatorily. Neither forbids charging. Both forbid choosing who gets in. That is one design constraint arriving twice.

And one finding a commons actually needs:

> Licensing declarations made pursuant to Clause 2.1 or 2.2 shall be interpreted as encumbrances that bind all successors-in-interest as to the transferred Patents.

With the two qualifications the same document states: the interpretation "may not apply in all jurisdictions", so the commitment must be written into each transfer; and once it has been, the transferor "has discharged in full" and need not police the transferee. And the Guidelines are silent on irrevocability; the word does not appear once in the document. Durability is asserted by policy and delivered by drafting, in every jurisdiction, by every successive holder.

## 4.4 The success case is the risk case

Every other critic in the corpus attacks whether provenance works. One attacks what happens when it does [[world-privacy-forum-c2pa-review-2025]].

The argument in one line: a provenance manifest is a record about a person attached to a file, and the better it travels the better it tracks. The review quotes the standard's own documentation acknowledging that claim generators "may automatically add information to manifests that may be sensitive" and the potential for inadvertent disclosure and human-rights harm.

It is the strongest argument for a property we already have: we put zero bytes in the file. The complement: we survive metadata stripping perfectly and re-encoding not at all, and the sidecar designs are the reverse.

The same argument lands on us harder in one place. A manifest can be stripped; a ledger record cannot. Every capture the deployed client makes, sovereign or not, publishes its GPS position, time, sensor readings, device key and a stable creator address to a public ledger in plaintext, permanently. Only the image is encrypted. That is the field set the review names as a tracking surface, and nobody, including the person photographed, can remove it. This is ours, from our own client code.

This is a development build, and it will not reach production in this form. Closing this disclosure is a precondition of the mainnet transition: no production deployment publishes this field set in the clear. The repair starts from something that already exists. The ledger layer holds a sovereign record type that omits location, sensor readings and the device key, and the client has not yet been wired to use it. That record still carries a stable creator address and a timestamp, so linking every capture from one account is the harder half of the repair, and it remains open.

Movement 2's two-observer finding adds a second disclosure at verification time. So we have moved disclosure from the file to the ledger record and the verification request. That is better for a photograph that travels, and worse in one respect that matters: what the ledger publishes can never be withdrawn.

For any venture positioning itself as public infrastructure, there is a reference framework for exactly this class of risk [[un-dpi-safeguards-framework]], convened by the UN Secretary-General's Envoy on Technology and UNDP: thirteen risks, eighteen principles, five life-cycle stages. Its framing is the useful part: risks in digital public infrastructure "do not arise purely from technology", because such infrastructure sits between individuals and the entities that hold power over them.

## 4.5 One finding, not three

A patent commons, a certification mark and a mission lock each require funded, continuous administration.

The commons must track usage or it cannot justify its own continuation. The mark must be policed and granted non-discriminatorily or it is lost. The declarations must be written into every transfer, in every jurisdiction, forever. None of that is a one-time legal cost, and none of it is optional.

Lemma has no financial model and `veracity` has no operating model. That is one problem, not three, and it belongs in front of the people who can answer it.

## 4.6 The form we are choosing does not supply the properties we describe

The Constitution describes a mission lock and capped-return capital. Those are steward-ownership properties, and the peer-reviewed literature defines the form by exactly two of them [[manelli-steward-ownership-management-research-2026]]:

> Two main principles distinguish it from traditional models of ownership: (1) decoupling control rights and economic rights and (2) asset lock, whereby company resources cannot be privatized by shareholders.

The comparison table is the part that applies to us. Against the corporation and the benefit corporation, both principles are absent. Against the cooperative, both are "usually not present, but possible."

Lemma and `veracity` are cooperatives. Neither property arrives with the form. That is a drafting instruction rather than a criticism: what we describe has to be written into the instruments, and the paper names jurisdictions where it has been, including the UK Community Interest Company for asset lock and Italian cooperative reinvestment minimums.

The precedent is also longer than the discourse suggests. Enterprise foundations have run these structures for a very long time, with Novo Nordisk on a single-foundation model and Bosch on a double one, where 93 percent of control rights sit with a stewards' trust and 92 percent of economic rights with a charitable foundation. Roughly 1,400 enterprise foundations exist in Denmark alone.

More useful than the endorsement are three weaknesses, named from inside the literature that advocates the form, by Steen Thomsen:

> How... are failing boards and managers in steward-owned organizations to be replaced when they underperform if they are self-elected?

> What motivates steward owners? The negation (or diminution) of the profit motive... could limit the incentive to compete successfully.

> How can capital be reallocated from steward-owned organizations? The absence of a (takeover) market for corporate control... could potentially lead to socially unproductive overinvestment in existing businesses

All three apply to us almost without translation. A certifier that cannot remove its own stewards has a control requirement that exists only on paper, and certification-mark law requires continuous control or the mark is lost. Thomsen's proposed answer is "owner governance", meaning checks and balances on the use of owner power, which is a body of work rather than a clause.

What this movement still does not assert. The US legal position on steward-ownership is unread and belongs to legal counsel: the corpus records that EU countries have no dedicated legal form and assemble structures from existing national ones, and this paper does not settle the American case. And every instance it studies is a company that makes something. A certifier that makes nothing and must police others is a different object, and the literature does not cover it.

## Movement 4: what to decide before building

Code level.

*   Where does disclosure live in your design, in the file, the ledger record or the verification request, and what does each one publish permanently?

Hardware level.

*   Are the terms you offer a competitor the terms you offer a partner?

Entity level.

*   Who is the demand side of your commons, and has anyone asked them?
*   Does the commons transfer capability, or only rights?
*   Can a licensee build a working system from what you hold, or will they hit a patent you do not hold?
*   How would you know who is using what?
*   Who funds the continuous administration that a commons, a mark and a mission lock each require?
*   Are the steward-ownership properties you describe written into the legal instruments, and who can remove a steward who fails?

## Movement 4 in short

The form is a consequence of the technology, not a wrapper around it. The proofs leave services running that somebody must keep running. Both legal regimes forbid choosing who gets in, not charging a price. A commons of this exact shape has already failed, for four reasons that are still open decisions here. Every one of those obligations needs somebody funded to discharge it permanently.

---

# The instrument: bringing another domain onto this infrastructure

Everything above is one venture's answers in one domain. What generalizes is not the answers. It is the sequence of questions, and the discipline of answering them from evidence rather than from the technology.

Another domain should not have to rebuild the infrastructure to use it. The rails are separate pieces that were not designed to work together; the infrastructure layer is what joins them, so that a domain can bring its existing workflow onto the rails and gain more ownership of its records, more say in the decisions made about them, and more of the value they carry, without assembling the stack itself. That layer is being designed, not finished. The two passes below are how a domain works out whether it fits, and what it would need.

## Pass one: pick the gap

The fourteen gaps at the front of this document are the field's open problems. A domain starts from the one that costs it most, which is a function of the domain rather than of what is technically interesting.

G1 is what the anchor closes by construction. G2 and G6 are storage and format commitments somebody has to fund and keep. G7 is closed partly by finding a domain that already runs the reliability procedure, and partly by the capture-side research in 1.5.

Three are open research in the field at large, and a domain that needs one of them is signing up for a research program. G3, context without self-report, where the strongest attempt is one lab's carrier prototype. G4, verification that does not disclose, where the incumbent standard chose the other side deliberately. G5, provenance through a non-deterministic transform, where source-level lineage works and the pipeline manifest is open by the admission of the people furthest into it.

G8 is a governance question with a documented failure behind it, and belongs to movement 4.

G9 to G14 are for any domain whose records describe a physical place. Part 2 walks them for wildfire and minerals.

The failure mode is picking a gap because the technology is ready rather than because the domain needs it. A venture that closes G5 beautifully in a field where nobody needs derivatives has built something correct and unwanted.

## Pass two: the five questions

| | The question | What it took to answer it in insurance | Where the method is |
|---|---|---|---|
| 1 | What are you actually claiming? | Authenticity in the archival sense: trustworthiness as a record. Not reliability, not accuracy, not what the image depicts | 1.1, and the vocabulary is domain-independent |
| 2 | Who do you still have to trust, and did you say so first? | Five named reintroductions, one of them live on mainnet today and one of them self-reported context | 2.2, answered from your own stack |
| 3 | How long does it hold, and what decays underneath it? | A permanent anchor over a renewable storage contract, and a state in the client that says which of the two failed | 1.8 and 2.3, answered from your storage and settlement choices |
| 4 | What will a court, a regulator or a buyer do with it? | A statutory expense line carriers already file, an incumbent who published the limits of the alternative, a rule of evidence that already names the mechanism, and liability exposure that attaches to the gap between a buyer's disclosed and actual process | 3.1 to 3.8, and this one is entirely local |
| 5 | What kind of entity can hold it without breaking it? | Two legal regimes converging on non-discrimination, and a commons precedent that failed for four reasons that are still live decisions | Movement 4 |

Questions 1, 2, 3 and 5 can be answered from material in this document, and should prompt more varied questions about your own work and its dependencies. Question 4 is the one that is entirely yours, and it is the one that decides whether the venture exists. Answering it in insurance required counting the market from the regulator's own listing rather than asserting one, which gave 2,160 buying units by our count, finding the statutory line that already funds the work, and reading what the incumbent published about its own limits.

A venture that skips question 4 and reasons from the technology will build something correct and unsellable.

## What a good answer to question 4 looks like

Three tests, drawn from what worked here.

The budget already exists and somebody already files it. Not a projected market, an existing line item with a number attached and a regulator receiving it. If the purchase requires the buyer to create a new category, question 4 is not answered.

The incumbent has published the limit of the alternative. Conceding the incumbent early is what makes the remaining claim credible. The strongest sentence in the insurance argument is the incumbent's own, in print, that detection will always be in a reactive position.

The operative metric is theirs, not yours. The buyer's metric here is file acceptance rate over referral volume, not fraud caught. A venture that presents its own metric has not found the buyer's.

## And the question the instrument does not contain

What the domain's records are for, and who is harmed when they are not believed. That is not a question you answer from speculation, and it is the one that decides whether a venture on these rails is worth building rather than whether it is possible. The fourteen gaps each carry a who-pays column for that reason: the cost of an open gap is the argument for closing it, and a venture that cannot name who pays has not found its domain yet.

---

# Provenance and status

What this document is, where it came from, and the rule that governs taking anything out of it. None of it is needed to read the argument, which is why it is here rather than at the front.

The ratification gate, and it binds. This is an internal corpus document and nothing in it may appear in an external artifact until the entries that claim rests on are ratified. Ratification is done by the person working the material: they confirm the node is a complete record, that its link opens the source, that the source is openly accessible, and that every quotation and reference matches the source. Each entry's status is recorded in `CITATIONS.md`. `CITATIONS.md` binds external artifacts; it does not bind this document, which is why the narrative may be drafted with full citations while the deck, the poster and the website wait.

This document cites 56 nodes out of 268. The C.I.C. ratified them on 24 September 2026. Of those, 33 are ratified in `CITATIONS.md`, and two more are ratified through the sources they hold. The rest are held, and the tracker says why: 17 by bibliographic field gaps (D14), three because they are composite nodes nothing external may cite until they are split (D15), and one held back as the argument this document sets aside (D16). The citation tables below carry each node's current status.

What it replaces. Nine of the ten numbered syntheses written between July and September 2026, now frozen in [`Phase1CorpusSyntheses/`](Phase1CorpusSyntheses/README.md). The tenth, the escalation 20 brief, stays live until that escalation is ruled. Their research is not being redone and no finding is discarded. They were checked section by section against this document on 24 September 2026, and the fifteen findings it does not yet carry are listed in the Research register of [`SPRINT_STATUS.md`](../../../coordination/SPRINT_STATUS.md), item 7, section 1, for the C.I.C. to place. What changed is the class of document: those syntheses accumulated dated corrections and read as a log of what we learned and when we fixed it. This one reads as what we now understand. It is always-current, revised in place, and carries no correction blocks. The record of what we got wrong lives in `ledger/FABRICATIONS.md`, the week documents and the task files, which is where a reader who wants the history should go.

Status. All four movements written 20 September 2026 by S0 CoordinationHub at C.I.C. direction, restructured on the gap map 21 September, refined against a reader-respect pass 22 September, revised against the C.I.C.'s final review 23 September, and ratified by the C.I.C. 24 September. Every cited node was read during drafting.

## Citation keys used in movement 1

Cited by key, per the corpus citation schema. The APA strings are generated in [`CITATIONS.md`](../CITATIONS.md) and are copied from there rather than retyped, at the point this document is prepared for any external use.

| Key | Status | Note |
|---|---|---|
| `interpares-authenticity-reliability-duranti` | `ratified` | The three definitions, and the stored versus manifested record in 1.8 |
| `lemieux-archival-evaluation-framework-2017` | `ratified` | Peer-reviewed confirmation of the InterPARES definitions, and the archival bond in 2.6. Its three-component version of reliability is not used |
| `duranti-reliability-authenticity-1995` | `ratified` | The canonical primary. Reliability at exactly two factors, the 1995 ruling that sealing and time-stamping produce authenticity not reliability, and the authentic-but-unreliable challenge in 1.9 |
| `eastwood-what-is-archival-theory-1994` | `ratified` | Authenticity observable in the procedures rather than in the document, in 1.1a, and naturalness in 3.8 |
| `interpares2-glossary-2008` | `ratified` | The project's own controlled vocabulary. Settles reliability at two components and supplies the archival integrity definition |
| `rfc-3161-timestamp-protocol` | `ratified` | |
| `post-quantum-transition-anchor-durability` | `ratified` | |
| `lemieux-help-or-hype-2016` | `ratified` | |
| `brands-chaum-distance-bounding-1993` | `ratified` | |
| `ruhrmair-virtual-proofs-of-reality` | `ratified` | |
| `pappu-physical-one-way-functions-2002` | `ratified` | Cite the 2001 dissertation. The 2002 *Science* paper was not read |
| `fisch-freund-naor-physical-zk-2014` | `ratified` | |
| `aumann-lindell-covert-adversaries-2007` | `ratified` | |
| `c2pa-formal-security-analysis-2026` | `agent-verified` | The terminology collision in 1.1, and again in movement 2 |
| `moran-naor-tamper-evident-seals` | `ratified` | The authors' full 2010 journal version, read and extracted locally at 24,543 words. Its DOI pointed at the 2005 conference version and was removed on 24 September, repairing defect D1 |

Two claims in movement 1 carry no external citation, deliberately. The quantum exposure of the encryption layer in 1.3 and the sovereign-mode verification limit in 1.6 are derived from our own client code, `shared/services/seal.ts` and `mobile/src/hooks/useCapture.ts`, and are marked as ours in the text.

Read and deliberately not needed: nothing in movement 1.

Owed to movement 1 and not yet incorporated: none.

## Citation keys used in movement 2

| Key | Status | Note |
|---|---|---|
| `c2pa-content-credentials` | `agent-verified` | |
| `sigstore-transparency-log` | `agent-verified` | |
| `mysten-seal` | `agent-verified` | |
| `sui-move` | `agent-verified` | Only the consensus protocol's name, Mysticeti, has been re-verified against Sui's own documentation. The rest of the node is owed a re-grounding (tracker D17), and it is held from ratification by field gaps (D14) |
| `light-client-privacy-and-pir-2024` | `ratified` | |
| `croppable-signatures-bls-2025` | `ratified` | |
| `hasinoff-hdr-plus-burst-photography-2016` | `ratified` | |
| `shipping-phone-semantic-processing-2023-2026` | `agent-verified` | Section 2.5. One quotation in the node, Samsung on overlaying, remains unverified and is not used here |
| `rfc-3161-timestamp-protocol` | `ratified` | Carried forward from movement 1 |
| `lemieux-archival-evaluation-framework-2017` | `ratified` | Carried forward from movement 1, for the archival bond in 2.6 |
| `c2pa-technical-study-full-2026` | `ratified` | The mechanism behind the C2PA verdict, in 2.1 |
| `msr-media-integrity-authentication-2026` | `agent-verified` | Cited in 2.1 |
| `pasawg-umbc-working-group` | `ratified` | Cited in 2.1 |
| `c2pa-formal-security-analysis-2026` | `agent-verified` | Carried forward from movement 1 |
| `truepic-numbers` | `agent-verified`, composite | The centralized-PKI end of the capture-layer spectrum in 2.1 |
| `numbers-protocol-architecture` | `agent-verified` | The closest architectural sibling. The permissioned-chain and priced-governance findings are quoted from their own documentation |
| `starling-lab` | `agent-verified` | The third position, a research lab integrating per engagement |
| `mysten-walrus` | `agent-verified` | Section 2.2, the erasure-coding property behind what the storage layer prevents. Carries three `cite_*` field gaps including no third-party archival snapshot, and its own node records that decentralization and economic figures are vendor-sourced. The erasure-coding property is what is cited and nothing else rests on it |

One claim in movement 2 carries no external citation, deliberately. The two-observer finding in 2.2 is derived from reading `website/src/services/verifyCapture.ts`, which is our own source, and it is marked as ours in the text.

Read and deliberately not needed: nothing in movement 2.

Owed to movement 2 and not yet incorporated: two nodes, both registered in the Research register of [`SPRINT_STATUS.md`](../../../coordination/SPRINT_STATUS.md) as D12 and D11. A source for how Walrus authenticates the fragments a node serves, which is what would show whether a single storage node can alter what reconstructs rather than only withhold it. And a source for how concentrated Sui's validator set is in practice, including hosting.

## Citation keys used in movement 3

| Key | Status | Note |
|---|---|---|
| `naic-listing-of-companies-2026` | `ratified` | The 2,160 buying units derived from it are ours and carry no external citation |
| `naic-annual-pc-2025` | `ratified` | |
| `naic-issue-paper-55-lae` | `ratified` | The statutory definition the value proposition rests on |
| `caif-insurance-fraud-2022` | `agent-verified` | $308.6B is all lines. The P&C share is not the headline figure |
| `iii-background-insurance-fraud` | `agent-verified` | |
| `verisk-digital-media-forensics` | `ratified` | |
| `verisk-claimsearch-network` | `agent-verified` | |
| `verisk-fraud-discovery-2026` | `agent-verified` | |
| `verisk-published-strategy-no-provenance` | `agent-verified`, composite | |
| `verisk-deepfakes-white-paper-2026` | `ratified` | The detection concession |
| `verisk-customer-facing-collateral` | `agent-verified`, composite | The keep-media-in-its-original-state guidance |
| `verisk-escooter-fraud-network-case` | `ratified` | Cited for what we do not solve |
| `guidewire-synthetic-media-four-pillars-2026` | `agent-verified` | The strongest demand signal in the corpus |
| `durable-content-credentials` | `agent-verified` | Carried into 3.4 from the movement 2 reading |
| `c2pa-content-credentials` | `agent-verified` | Carried forward from movement 2 |
| `claims-handling-liability-and-deterministic-evidence` | `unverified` | Cited only as the argument that does not survive its sources, never as support. Defect D4. The node is secondary throughout: no statute, docket or decision was read. The two court opinions below carry the conclusion. Held back from ratification (tracker D16) |
| `lokken-v-unitedhealth-nh-predict-2025` | `ratified` | Captured from the primary 20 September, zero field gaps |
| `kisting-leung-v-cigna-pxdx-2025` | `ratified` | The convergent case. Captured 20 September, zero field gaps |
| `evidentiary-standing-hash-and-ledger` | references `ratified` | Section 3.6. Rule 902(14), the Vermont presumption, and PRNU's chosen error rate |
| `duranti-reliability-authenticity-1995` | `ratified` | Carried forward from movement 1, for the reliability division in 3.8 |
| `project-dokaz-icc` | `agent-verified` | Section 3.7. Submissions to the ICC prosecutor, not an admissibility ruling. The node carries that warning in its own text and the section repeats it |
| `starling-lab` | `agent-verified` | Carried forward from movement 2, for the deployments behind 3.7 |
| `eastwood-what-is-archival-theory-1994` | `ratified` | Carried forward from movement 1, for naturalness in 3.8 |

Read and deliberately not needed: `iihs-auto-insurance`; `swissre-sigma-world-insurance-2025`, because the international market is roughly four times the US by premium and cannot be counted the way the US can; `naic-annual-pc-2024`, superseded by the 2025 edition; `naic-issue-paper-116-claim-adjustment`, which does not contain the loss adjustment definitions and is not the source for them.

Owed to movement 3 and not yet incorporated: none.

## Citation keys used in movement 4

| Key | Status | Note |
|---|---|---|
| `eco-patent-commons-post-mortem-2018` | `ratified` | The four causes, each a live decision |
| `ledger-provenance-patent-landscape` | references `ratified` | The granted, active patent family in 4.1, the lead patent to 2041 |
| `certification-mark-law-requirements` | `ratified` | TMEP 1306.01(a) and the non-discrimination requirement |
| `itu-iso-iec-common-patent-policy-guidelines-2022` | `ratified` | Captured from the primary 20 September. Replaces `standards-ipr-policy-versus-patent-commons`, which is `unverified` and whose either/or framing this reading withdrew |
| `world-privacy-forum-c2pa-review-2025` | `ratified` | The success case as the risk case |
| `un-dpi-safeguards-framework` | `ratified` | |
| `manelli-steward-ownership-management-research-2026` | `ratified` | Peer-reviewed, read in full 20 September. Journal of Management Inquiry 35(3), 227 to 252 |

One claim in movement 4 carries no external citation, deliberately. The on-chain disclosure in 4.4 is derived from the deployed client's transaction builder, `shared/services/sui.ts`, and is marked as ours in the text.

Read and deliberately not needed: `steward-ownership-structures-and-openai`. It is a dated blog commentary, `unverified`, and the peer-reviewed treatment above supersedes its evidentiary weight without contradicting its argument.

Owed to movement 4 and not yet incorporated: none.

> Why each movement carries two lists. "Read and deliberately not needed" is bookkeeping and stays here. "Owed and not yet incorporated" is a task: it carries an owner and a reason, and it is mirrored into the Research register of [`SPRINT_STATUS.md`](../../../coordination/SPRINT_STATUS.md), so that it lives where a person would look for work rather than only at the foot of a reference table.
