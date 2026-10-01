# Synthesis 04, the competitive landscape and where our claim actually survives

> **Consolidates:** the `competitive-landscape` cluster (**46 nodes**) and `adversarial-analysis` (**33 nodes**), plus the competitor nodes in `verification-stack` and `market-demand`.
> **Status:** research synthesis, not settled canon. **Originally written to be the input to the Startup World Cup differentiation slide.**
> **Author:** S4 Content & Communications, C.I.C. session, 7 September 2026. **Finalized by 1G, 10 September 2026, at C.I.C. direction, after the checkpoint closed.**
> **⭐ FINALIZED 10 September 2026.** Written on 7 September against **121 corpus nodes and 28 tracker items done**; the checkpoint closed at **165 nodes and 85 done**. **The finalization section immediately below supersedes any part of this document it names.** Four things changed materially and one of them changes how the differentiation argument must be phrased. **Nothing else was rewritten, so the 7 September reasoning stays legible as it was written.**

---

## ⭐⭐ SECOND UPDATE, 12 September 2026. Read this before the 10 September section below it.

**The corpus went 165 nodes to 223, the Active Queue was walked from 38 rows to 6, and the landscape moved under this document in ways no amount of re-reading our own nodes would have caught.** **Everything below stands unless named here. Five things changed, and two of them are new arrivals rather than new readings.**

### A. 🚨🚨 Apple shipped capture authenticity on 9 September, and its verification model is a human comparing two pictures

**Apple Reference Image, iPhone 18 Pro, from Apple's own newsroom text:** *"the new sensor in the Main camera that can sign every pixel it sees"*, developed by **Private Cloud Compute** into *"an unalterable reference image"*, which is then *"viewed in the Photos app alongside the main image, like a digital negative, to visually compare the two assets and determine if any edits were made."* **Third-party APIs enable viewing only.**

⛔ **No artifact may describe ARI as sensor-rooted in the PUF sense: Apple does not claim physical unforgeability, and what is inside the silicon is not stated.** ⭐⭐⭐ **What it does establish is that the largest camera vendor in the world now ships a "digital negative" concept, which is market education we did not pay for, and that its answer stops at a person's eyes.** ⚠ **And it is easier to understand and use than ours, on hundreds of millions of devices, with no integration required from anyone. That advantage is real and pretending otherwise would be the overclaim.** Node: [[apple-reference-image-2026]].

### B. 🚨 Sony concedes the analog hole in its own product copy, then sells the countermeasure

> *"A digital signature alone cannot determine whether the captured image is of an actual 3D subject, or of an image or video projected on a high-definition monitor."*

⭐⭐⭐ **That is our honesty floor, written by a camera manufacturer on the page selling its authenticity product.** **Their answer is image and depth captured** *"on the sensor along the single light axis"*, **which answers the decoupling attack by construction.** ⛔ **No independent evaluation of it exists, so we may neither cite it as evidence the problem is solved nor assert that it fails.** Node: [[sony-camera-authenticity-3d-depth]].

### C. ⭐⭐⭐ "Verification by admission" is the differentiator, and it is about ACCESS rather than cryptography

**Three vendors, three gates, all with defensible reasons.** **Anthropic gates watermark detection to** *"eligible organizations as required under EU law."* **Camera makers run their own gated verification services with no cross-vendor fallback.** **Apple's reference image is viewable and not independently checkable.**

🚨 **The aggregate is that in 2026, whether you can check a provenance claim generally depends on who you are.** **Anyone re-deriving our anchor needs no account and no permission.** ⭐ **This belongs in the differentiation slide and it is stronger than anything currently in it, because it is a property a carrier can test in the room rather than a cryptographic assertion they must take on faith.**

### D. 🚨 Our closest architectural peer does not use a ledger at all

**DataTrails' Forestrie is a Merkle Mountain Range append-only log published as massif files in their own cloud storage, with open-source offline tooling. No public blockchain appears in the documentation read.** **They are also one of only two deployed COSE receipt implementations for IETF SCITT.**

⭐⭐ **The contrast maps exactly onto claim law's dependency framing: they solved the AUTHORITY half and kept the AVAILABILITY half.** ⚠ **And they verify fully offline, so they have no verifier-privacy problem to solve. We do.** Node: [[datatrails-forestrie-scitt-2025]].

### E. ⚠ Two findings that run against us and belong in the deck thinking rather than out of it

*   🚨 **Our own verifier discloses to TWO observers, not one.** **A direct `getObject` naming the capture to a public RPC, then a blob fetch by ID to the public Walrus aggregator, correlatable within a single verification.** Node: [[our-verifier-network-exposure]].
*   🚨 **What we publish on chain is permanent, and it is the field set privacy researchers name as the tracking surface.** **GPS, sensor data, device key and a stable creator address, in the standard path.** ✅ **Sovereign mode, which is the default, publishes materially less; `creator` survives both.** Nodes: [[world-privacy-forum-c2pa-review-2025]], and our own Move source.

⭐ **Both belong in the same place as the reach gap already in this document: stated by us first, in the room, before anyone finds them.**

---

## ⭐ FINALIZED 10 September 2026. Read this section before the rest of the document.

**This synthesis was written on 7 September against a corpus of 121 nodes with 28 tracker items done. The checkpoint closed on 10 September at 165 nodes and 85 done.** Everything below this section stands unless named here. **Four things changed materially, and one of them changes how the differentiation argument must be phrased.**

### 1. 🚨 The ledger is not a differentiator, and the evidence is now overwhelming

**Escalation 18 recorded that we are not first. The walk closed with six independent instances of ledger-anchored media provenance**, and the last one is decisive:

| Who | What | When |
|---|---|---|
| **Attestiv** | Three granted, active US patents on fingerprinting at capture into a distributed ledger, sold into insurance | priority 2018 |
| **DataTrails** | Merkle trees committed to immutable ledgers, demonstrated at C2PA's own event | 2023 |
| **The Birthmark Standard** | Hardware roots plus consortium blockchain, with on-chain edit lineage | 2026 |
| **Perceptual hash registry** | Hashes anchored on blockchain | 2026 |
| **ProofMode** | Capture app, decentralized preservation, a media cooperative | since 2013 |
| **⭐⭐ Adobe Research and the CAI** | *"We use Polygon DLT to create an append-only store of key-value (K-V) pairs"*, at *"less than US$0.001 per pair"* | **IEEE, 2024** |

**The organization that effectively controls C2PA published ledger-anchored provenance in a peer-reviewed journal two years ago.** **No artifact may imply that anchoring to a ledger is novel, unusual, or something the incumbents have not tried.**

**What survives, and it has to be said at this precision: the difference is in what is anchored.** Adobe anchors a **pointer**, a watermark ID resolving to a manifest ID and a repository endpoint somebody operates. **We anchor the content hash itself**, so the check is an equality test against a public record with no repository in the path. **That is a real and defensible distinction. "We use a blockchain" is not.**

### 2. Two claimed differentiators are weaker than this document says

**"Verification runs in your browser with no backend" does not distinguish us.** Verifieddit, an MIT-licensed C2PA validator, states *"All media analysis happens client-side in your browser. Your files never touch our servers."* **The claim is true of us and true of them.** What may still distinguish us is what the verification runs *against*, a public ledger rather than a certificate chain and a trust list.

**And our verification claim carries a caveat this document does not record.** A client must read the chain from somewhere, and a default public RPC provider sees which anchor is queried. **C2PA reached the identical tension and resolved it by making revocation checking optional, with the privacy rationale stated in specification 2.4.** **No artifact may present us as clean on verifier privacy.** Both architectures pay, differently, and ours is not obviously better.

### 3. Differentiator 1 is strengthened, and now provable from the standard rather than from an incident

The Nikon example stands. **Three things now sit behind it that were not available on 7 September.**

* **Canon disclaims, in its own footnotes, both the capture time and the photographer:** *"not guaranteed to exactly match the actual date and time of capture"* and *"does not guarantee that the recorded time or photographer always matches the actual shooting time or person."*
* **C2PA revocation checking is optional by design**, and a certificate that cannot be checked **"shall"** be treated as not revoked. Measured: **three of four validators called a forgery signed with a revoked Nikon certificate valid, and none of the four detected the revocation.**
* **Canon's paid service exists to work around certificate expiry**, in Canon's own words: *"Once the certificate expires, the provenance cannot be validated as-is."*

> **The argument no longer needs the Nikon story at all. The issuer-dependence of the incumbent architecture is now readable in the standard, in a manufacturer's own disclaimers, and in measured validator behavior.**

### 4. The demand argument gained a third independent voice, and it is the best one

**Google DeepMind, in print, on its own field:** *"establishing provenance is materially different from detecting AI-generated content... Not only are such detectors generally less reliable, but even if we could reliably detect AI-generated content, they do not necessarily establish provenance."*

**That is Verisk, Microsoft Research and Google DeepMind saying the same thing, none of them selling what we sell.**

### ⚠ And one finding that runs against us, which belongs in the differentiation thinking rather than out of it

**Four serious vendors close to the evidentiary workflow independently chose detection over provenance.** Verisk's flagship Fraud Discovery launched with no authentication of any kind; Amped Authenticate returns zero results for C2PA across its entire blog; Medex fingerprints the container's writer; **Cellebrite entered the category in 2026 doing detection.** NIST reclassified Attestiv from blockchain-based authentication to detection between April and November 2024.

**Blocker 18 asks whether anchoring did not sell and detection did. This map now supplies five data points for that question and answers none of them.** **It is the C.I.C.'s and S3's, and no artifact should be built as though the question were settled in our favour.**

---

## The finding that reorders the deck

**We have been benchmarking against the wrong competitor.** The deck names seven competitors and leads with a Truepic concession. Truepic is the right concession for the *category* and the wrong one for the *room*. In an insurance room the incumbent is **Verisk**, and it is not close.

Verisk sells **Digital Media Forensics** built directly inside **ClaimSearch**, the claims database carriers already contribute to and query, holding "data from more than 1.9 billion claims" with "over 1 million" images added daily. The adjuster does not adopt a new tool. **The tool is already open on their screen.** Through the FRISS partnership the same engine covers Europe. **There is no geography where the incumbent is absent.**

Concede this early and generously. Trying to displace it loses. Sitting upstream of it wins.

---

## The landscape in five tiers

Flattening this into one competitor list is the mistake the current slide makes: it puts a detection vendor and a capture-provenance vendor in one column and invites the reader to conclude we are one of many similar things.

| Tier | The question it answers | Who is there |
|---|---|---|
| **1. Pattern / data** | Does this *claim* look like fraud? | Shift Technology, ClaimSearch scoring, FRISS core |
| **2. Media forensic** | Does this *received file* show signs of alteration? | **Verisk Digital Media Forensics** (US + EU via FRISS), Reality Defender, Sensity, Hive |
| **3. Forensic examiner** | What can an expert establish about this file in court? | Amped Authenticate, Medex, Cellebrite, Magnet |
| **4. Provenance at capture** | Is this file what it claims to be, established before submission? | Truepic, Numbers Protocol, Starling, device C2PA (Leica, Sony, Canon, Nikon, Pixel 10), **indelible.Imagery** |
| **5. Generator-side marking** | Was this made by a model, and did the model say so? | SynthID, C2PA metadata from OpenAI and Adobe |

**Tiers 1, 2, 3 and 5 all act on an artifact that already exists.** Tier 4 acts before the artifact enters the dispute. That boundary, not a vendor name, is the differentiation.

---

## Where we are honestly not unique, and must stop implying we are

**Capture-time signing is no longer ours or Truepic's, and the best implementation is better than we are.** Roughly **17 camera bodies** across Leica, Sony, Canon and Nikon sign at capture in 2026. And the Pixel 10, read from Google's own security blog, is not a checkbox:

- **C2PA Assurance Level 2**, the highest the Conformance Program defines, "currently only possible on the Android platform"
- Signing keys in **Android StrongBox inside the Titan M2**, which holds **Common Criteria PP.0084 AVA_VAN.5** certification
- **Tensor G5** provides DICE hardware trust and runs "an on-device, offline TSA" with a trusted clock "completely isolated" from user-controlled systems
- Every Pixel Camera JPEG, by default, free
- **A "one-and-done" certificate per image**, so "no two images ever share the same public key" and photographs cannot be linked to each other or to a user

**That is a hardware root of trust and a privacy design, and ours is neither yet.** Our device grade is **self-reported by the capture client**, and per-capture secure-element signing is written, unit-tested and **not deployed**. **We must never imply parity**, and this node is the reason the forward-built TEE and TEEPIN marker cannot be allowed to slip quietly.

**Truepic is no longer a software vendor and our corpus's picture of it is out of date.** On 24 September 2025 Qualcomm **pre-embedded Truepic's C2PA media library into the Snapdragon 8 Elite Gen 5**, under a five-year collaboration. Truepic's CEO: this "will reach unprecedented scale, bringing Content Credentials to billions of devices worldwide." Samsung's Galaxy S25 had already shipped C2PA in February 2025, the first Android phone to do so, using the Snapdragon 8 Elite's **secure processing unit for key storage and signing.**

**So capture provenance now lives in three silicon estates we do not control:** Qualcomm's TEE with Truepic's library, Google's Titan M2 and Tensor G5, and the camera makers' hosted certificate services. **A slide treating capture-time signing as our territory is describing 2023.**

**Decentralized capture provenance is not ours alone either.** `truepic-numbers` and `starling-lab` already established this and the conclusion has not changed: **Numbers Protocol is the closest architectural sibling.** The standing honesty check in that node stays binding.

**Provenance is not an idea we have to introduce.** In January 2026 **Guidewire**, the core claims platform much of the industry runs on, published a four-pillar defense whose first pillar names C2PA content credentials and whose fourth is "shared provenance and authenticity ecosystems." **The room may hear our thesis from their own vendor before they hear it from us.** That is good for the market and it removes "educate them about provenance" as our differentiation.

---

## The four things that do survive contact

### 1. Our proof does not depend on an issuer still existing, or still being trustworthy

**Nikon is the worked example and it is devastating.** Firmware shipped C2PA signing on the Z6 III on 27 August 2025. A photographer defeated it through ordinary Multiple Exposure mode by 4 September. On 21 September **Nikon revoked every certificate it had ever issued**, because

> "there was no way to distinguish legitimate signed photos from potentially fraudulent ones. The entire corpus of Nikon-signed C2PA photos was compromised."

Those photographs still fail validation. **Nothing about them changed. The issuer changed.**

**Canon proves this is the industry's architecture, not Nikon's mistake.** Canon's May 2026 system also issues certificates and timestamps from a manufacturer-hosted platform. Sony and Leica should be assumed the same until checked.

**But Google narrowed this claim and we must state it at the new precision.** The Pixel 10 runs an offline on-device timestamping authority specifically so an image stays "verifiable and trusted after its certificate expires." **That is a real answer to expiry.** It is not an answer to **revocation**, which is what killed Nikon's corpus: a compromised chain withdrawn, not certificates aging out. And validating a Pixel image still requires a verifier who trusts Google's root and consults a C2PA trust list.

So the surviving claim is narrower and still true: **our verification consults no trust list and trusts no root.** It recomputes a hash against a public record. **A hash has no issuer who can withdraw it**, because nobody asserted anything: a commitment was recorded. For a carrier that is not academic: evidence whose validity depends on a vendor's continuing good standing can be revoked out from under the party relying on it, years after the claim closed.

**Open and honest:** if Pixel's one-and-done design contains a revocation to a single image, that is a better answer than Nikon's and this differentiator narrows again. **We do not know, and we should.**

#### The objection that must be answered before this goes in a room

**C.I.C., 7 September 2026: "does the issuer not just become the distributed network instead? It is still a dependency."** **That is correct, and any phrasing of this differentiator as "no dependency" is false and must not ship.**

We depend on Sui's history remaining available and unrewritten. If it is not, the anchor cannot be checked. The claim is a **weaker dependency, not the absence of one**, and it rests on a distinction that is real but must be stated precisely:

| | Nikon and Canon | Us |
|---|---|---|
| What exists | **An assertion by a party**: this came from an enrolled camera | **A record**: this hash was committed at this time |
| How it dies | **Revocation.** The party withdraws its judgment. Data intact, evidence dead | **Unavailability or rewrite.** The record itself must be lost or altered |
| Can a holder protect themselves | **No.** You cannot mirror someone's standing to vouch | **Yes.** Anyone can mirror chain history and verify offline forever |

**The transferable sentence: authority cannot be replicated, data availability can.** Nikon revoked and every holder was helpless. A chain going dark does not invalidate a copy of it.

**Two things we must concede in the same breath, because a technical investor will find them.**

**One, validator infrastructure concentrates on a few cloud providers.** That is a real critique of every proof-of-stake network. The failure mode it produces is **liveness**, not forgery: an outage stops new anchors, it does not let anyone forge an old one.

**Two, and this is ours rather than the industry's: the sponsorship proxy is a service we run.** It is a central point today. **ADR-011 designs it toward Seal threshold custody and it is designed, not built.** Cloud KMS remains the sanctioned fallback. **No artifact may describe decentralized key custody as shipped**, and this differentiator must not be spoken in a way that implies it is.

**Say it as a property of certificate-anchored designs generally, with Nikon as the example.** Naming a standards participant as a villain costs us more than it gains, and careless phrasing here pairs a hardware word with a truth word.

### 2. The verifier can be the adversary

Tier 2 and tier 3 both put the carrier in the position of asserting a conclusion the claimant must accept. Amped's Face GAN filter returns a confidence between 0 and 1; an opposing expert with a different tool returns a different number. **That is evidence, and it is contestable by construction.**

**A hash either matches or it does not, and opposing counsel can run it themselves.** This is the standing correction in the S4 task file, now with a landscape behind it: in insurance the verifier is an adjuster, an SIU investigator, a reinsurer, **opposing counsel**, or a court. **Evidence only the carrier can validate is evidence opposing counsel attacks.**

Amped also sharpens what we should *not* claim. PRNU camera ballistics can tie an image to a specific physical device, which is more than we assert, **but it requires prior access to that device** to build the reference pattern. In a disputed claim the carrier rarely has the claimant's phone. **We need no access to the device after the fact.**

### 3. The manifest travels with the file, and the file loses it

**A C2PA Steering Committee member has published the limitation, and we should quote them rather than assert it ourselves.** OpenAI, July 2026:

> "But metadata is not foolproof. It can be stripped, lost through uploads and downloads, or broken by transformations like file format changes, resizing, or screenshots."

**And it is observed behavior, not a theoretical risk.** Instagram, X, LinkedIn, TikTok and Facebook are all reported to strip C2PA manifests on upload. The mechanism matters more than the list:

> "The platform parses the manifest at upload time, stores what it learned in its own database, shows a label or a credentials panel on the post, and serves you a re-encoded file without the metadata intact."

**That is provenance held by the intermediary rather than by the evidence**, and it is the exact shape of dependency a reinsurer or opposing counsel should refuse. **A carrier intake portal is the same pipeline.** Recompression, format conversion and thumbnail generation are, in the reporting's words, "structural consequences of how upload pipelines work."

**So the best hardware root of trust in the world does not help if the artifact arrives re-encoded.** Google can sign inside a Common Criteria certified chip and the manifest is still gone by the time the adjuster sees it. OpenAI's answer was a second layer, SynthID, because "SynthID helps preserve a signal when metadata does not survive." Durable watermarking and perceptual fingerprinting are **active research, not deployed product, in 2026.**

Our anchor is not attached to the file. It is a fingerprint of the exact stored bytes, published separately, so **the file can lose all of its metadata and the proof still resolves.**

**The honest limit, and it must be said before a technical reader finds it.** Our hash is over the exact bytes, so **a resize or re-encode breaks our check too.** The difference is what the break means. A stripped manifest leaves nothing to conclude. **A failed hash fails loudly, and the original still verifies for anyone holding it.** We prove a specific file, not a visual resemblance. That is a real workflow constraint and it belongs near the "Not yet, and we say so" band.

### 4. We prove the photograph without publishing the photograph

Canon's system verifies "at the time of publication." That is a media assumption, and it is the wrong shape for insurance. **A claim photograph shows a private residence, an injury, a business interior, and frequently must never be published at all.**

**Google narrowed this one too, and deserves credit for it.** The Pixel's one-and-done certificates mean "no two images ever share the same public key", so **linkability is genuinely solved**: photographs cannot be tied to each other or to a user through their credentials.

**It does not solve disclosure.** The manifest travels attached to the image, so verifying a Pixel photograph means handing someone the photograph. Our record carries **the fingerprint and never the image**, encrypted at capture with access set by whoever captured it.

**State it at the new precision: we do not require disclosure in order to verify.** Not "we are the private one." Google is also private, in a different and narrower sense.

---

## Where alignment beats competition, and it is the strongest strategic finding here

**The silicon layer's weakness and ours are opposite, which is the definition of a composition rather than a contest.**

**They have a hardware root of trust and no durable binding.** Qualcomm's TEE, Titan M2 at Common Criteria AVA_VAN.5, Samsung's SPU: all produce an excellent signature over a manifest that **the first upload pipeline strips.** The strongest key in the world signing something that does not survive to the adjuster is a solved problem bolted to an unsolved one.

**We have a durable, issuer-free binding and no hardware root of trust.** Our anchor cannot be stripped and needs no trust list. Our **device grade is self-reported by the capture client**, and per-capture secure-element signing is written, unit-tested and **not deployed.**

**The composition writes itself: a hardware-attested signature at capture, anchored to a public record that does not depend on the signer's continuing good standing.** The TEE answers *did this come off real silicon.* The anchor answers *is this still checkable in five years, when the issuer is gone and the metadata is stripped.* **Neither answers the other's question.**

**This is already our stated direction.** ADR-009 commits to expressing our proof **as C2PA, adding the decentralized anchor C2PA lacks.** The silicon layer makes that alignment more valuable, not less.

**One alignment vector is materially better than the rest, and we are already partly inside it.** **Solana Mobile's TEEPIN** is the Trusted Execution Environment Platform Infrastructure Network: hardware TEE attestation, on-chain verification, and a **Guardian Network of elected, SKR-staked guardians** governing device trust. **Every other attestation root in this landscape has a corporate issuer.** TEEPIN replaces the corporate CA with a set no single company controls, which is the same move our anchor makes, one layer down.

**We already bind to it, and much less than a reader would assume.** Per the engineering record: a Seeker MWA bind yields GOLD and SILVER device tiers, **the TEEPIN signature is session-bind rather than per-capture, it is stored as a String, it is not verified on-chain, and `verify_teepin_signature` is absent from the deployed contract.** B2 is proven-in-code and **not live.**

**And it checks our own claim, which is why it belongs here rather than only in a partnership deck.** Guardians still **assert**. An elected staked guardian set is a **decentralized issuer, not the absence of one.** Harder to capture, different blast radius, **same category.** Anyone drawing a bright line between "their centralized issuer" and "our decentralized one" is drawing it in the wrong place. The line that holds is the one already stated above: **an assertion can be revoked by whoever made it; a record can only be lost.**

**The C.I.C. resolved the shape of this on 7 September and it is now the strategy: integrate across every available attestation root, vendor or open source.** TEEPIN is Seeker-only, which is fine, because it becomes one graded root among several rather than the root.

**That is itself a differentiator and it is the cleanest one we have.** Every implementation in this landscape binds to exactly one root: Nikon's CA, Canon's hosted service, Google's Titan, Qualcomm's TEE. **When Nikon's root failed, every photograph bound to it failed with it.** A design that accepts many roots **degrades when one fails instead of collapsing.** We do not compete with the silicon vendors; we consume all of them, and redundancy is the answer to the exact failure this cluster documented.

**The discipline that keeps it honest:** ADR-008 is fail-closed, and that must extend explicitly to device roots. **Supporting many roots must never mean asserting on the strength of the weakest.** Each root gets a graded tier, as GOLD and SILVER already do, and **"VERIFIED" never rests on a root that cannot carry it.**

**And it should be said out loud, in the room.** Every implementer signing at capture enlarges the set of media that can be checked at all. **We want the silicon layer to succeed, and our contribution is the durability and independence layer beneath it.** An audience hears that as confidence rather than concession, and it has the advantage of being true.

---

## The reach gap, which sizes the device threat

**Apple appears in no 2026 native C2PA device list.** What exists for iOS is a `c2pa-ios` example app from the Content Authenticity Initiative's own GitHub and a third-party App Store utility: a developer library and an add-on, not a platform default. Samsung's Galaxy S25 signs **only AI-edited photos.** The Pixel 10 signs everything.

**⚠ The Apple point is an argument from silence and must be confirmed from Apple before it is said in a room.**

If it holds, it decides the sizing. **The majority of US claimants hold a phone that cannot produce a device-signed capture at all**, no matter what Leica, Sony, Canon and Google ship. And **a carrier cannot issue handsets to its policyholders. It can issue an application.**

**That is the honest form of the reach argument: installed base and control, not capability.** We are not claiming to do something the Pixel cannot. We are claiming to reach a claimant the Pixel does not.

---

## The demand argument, in the buyer's own words

**Verisk's own 2026 survey of 300 insurance claims professionals is the strongest evidence in the corpus and it argues against Verisk's own category:**

- **65%** already use third-party AI detection tools
- **58%** are very confident detecting edited photos
- **43%** are very confident assessing media authenticity **at scale**
- **32%** are very confident they could identify a **deepfake**
- **66%** believe fraud goes undetected often or very often

**They bought the category and it did not buy them confidence.** And the confidence falls precisely as the question gets harder. **Our cost and our confidence do not move with the difficulty of the question, because we are not answering that question.**

**The "why now" is generational and sourced.** 55% of Gen Z and 49% of Millennials would consider digitally altering a claim, against 12% of Boomers. **The exposure grows as the claimant population turns over.** That is the *why does it matter now* framing the C.I.C. settled on, and it no longer has to be asserted.

---

## What the differentiation slide should do

In under a minute, without saying "blockchain":

1. **One line conceding the incumbents**, by tier, generously. It buys everything after it.
2. **The boundary, drawn once:** every tool in the room asks whether a received file looks altered. We establish what the file is before anyone has a reason to lie about it.
3. **The arms race with dates on it, which is better than asserting it.** Amped Software shipped a **Face GAN** deepfake filter in November 2022. In **May 2024** it shipped a **separate Diffusion Model filter**, because a detector trained on GAN artifacts does not catch diffusion output. **A new generator family required a new detector, from a serious forensic vendor whose work is used in court.** Their own limit, verbatim: a Face GAN result alone "wouldn't be sufficient to confidently testify in court that the face is not real."
4. **The Nikon fact, told as a property and not as an attack.** A genuine photograph, correctly signed, that now fails validation because the issuer changed. This is the moment the audience understands why the trust root matters, and it does it without the word blockchain.
5. **The survivals**, one line each: a record rather than a revocable assertion, the adversary can verify, the proof is not on the file to strip, and no disclosure required.
6. **Close on their own numbers:** 65 percent bought detection, 32 percent trust it against a deepfake.

**What it must not do:** claim we are first or alone at capture, claim hardware proves reality, or treat C2PA as a rival. We are aligning to C2PA on the roadmap, and a room that hears us attack it trusts us less.

---

## Honest state of this map, and it is not finished

> **Every gap below is now tracked item by item in [`TRACKER_competitive-landscape.md`](../TRACKER_competitive-landscape.md)**, with priority, owner and status. This section says what is missing; the tracker says who is closing it and in what order.

**Confirmed from primary sources:** Verisk Digital Media Forensics, the Verisk buyer survey, the FRISS partnership, Canon's system, Amped Authenticate.

**Still only on secondary authority, and flagged in their nodes:**
- **Nikon's timeline and technical detail.** Corroborated across four outlets, but **Nikon's own notices and the original disclosure have not been read.** This claim is load-bearing and must be read from primary before it goes in a room.
- ~~Every device fact including the Pixel 10 claim comes from tracker sites.~~ **Closed 7 September. Google's security blog and Canon's announcement were both read from primary**, and both confirmed and sharpened the tracker version. The Leica and Sony architectures are still unconfirmed.
- **The C2PA Assurance Level 2 listing and the Titan M2 Common Criteria certificate are both publicly checkable registries and neither was checked.**
- **Shift Technology's lack of media analysis** comes from a competitor's comparison page.

**~~Not yet captured at all:~~ CAPTURED, 10 September 2026.** *(The list below was thirteen items on 7 September. The checkpoint closed with all but three of them read from primary sources.)*

- ~~Medex Forensics, Cellebrite, Magnet Forensics: the forensics tier is one node deep.~~ **All three captured.** Medex's patent read to claim 6, **co-assigned to the FBI, active to 2040, with a pending continuation**. Cellebrite shipped a detection feature in Spring 2026. **The tier is now four nodes and the pattern is consistent.**
- ~~Reality Defender, Sensity, Hive, Attestiv as individual vendors.~~ **Captured**, plus **GetReal Security**, which was on no list and is the clearest instance of the real-time identity vein.
- ~~Sony and Leica implementation architecture.~~ **Captured**, and **Canon's read in full including its footnotes**, which turned out to carry the strongest material in the tier.
- ~~Qualcomm's own documentation, to confirm the TEE performs the signing. Currently secondary.~~ **The product brief is now primary.** It names Truepic as the CA, a Trust Management Engine root of trust, the Qualcomm TEE, a Type-1 hypervisor and **StrongBox support**. ⚠ **It does not say which key store signs a claim**, so that specific question is still open and is labelled an inference in its node.
- ~~Truepic's NIST response, an unread policy primary.~~ **Captured.**
- ~~Apple's C2PA position, from Apple.~~ **Captured, and it is not C2PA.** Apple Reference Image is its own scheme, and **PCC, which creates ARI's signature, moved onto Google Cloud Platform on 8 June 2026.**
- ~~The Birthmark Standard and the perceptual-hash registry, unread.~~ **Both read in full.** Birthmark's robustness claim was **resolved against it**: it specifies SHA-256 over pixel data and claims survival of compression and cropping, which the mechanism cannot deliver, and the words *perceptual*, *fuzzy hash* and *robust hash* appear **zero times** in the paper.
- ~~Verisk's six gated white papers.~~ **Five of nine read in full** via direct asset URLs with no form submitted. **The remaining four need the C.I.C.**
- **Rezolve Ai (London, August 2026): still not captured.** It was never worked and is not on the checkpoint set.
- **Samsung's own statement** on whether the S25 signs all native captures or only AI edits: **still open, sources still contradict, and it is still material.**
- **Non-US and non-European players: closed as blocked, not as done.** English-language search returns aggregations rather than primaries. ⛔ **Unblocker named: local-language sources or a regional analyst.** **The C.I.C. has since ruled that non-English sources are in scope and set the translation convention, so this is now reopenable in a way it was not on 7 September.**

**Two figures are quarantined by this synthesis:**
- **"20 to 30 percent of insurance claims may now include altered images"** (Guidewire, January 2026). Unattributed and hedged. **Do not repeat.**
- **Verisk's base rates** (1 in 100 images with suspicious metadata, 5 in 1,000 duplicated, 1 in 5,000 stolen) are vendor claims with no method. Attribute to Verisk or do not use.

**And one trap:** **Verisk's 98 percent is not the quarantined 98 percent.** It is 98 percent of 300 claims professionals, with a denominator. **Never write 98 percent unqualified.**

---

## The one experiment worth more than more searching

**Push a Pixel 10 capture through a real carrier intake portal and record what survives.** Half a day. It converts the single most important claim in this synthesis from secondary reporting into **our own primary evidence**, and it is the kind of fact that wins a room because nobody else in it has run the test.

Run the same file through the named social platforms while you are there.

---

## The largest unanswered competitive risk

**Does Verisk have a capture-side roadmap?** If ClaimSearch ever ingests a signed capture at first notice of loss, the distinction this entire synthesis rests on narrows sharply, and it would be delivered by the company already inside the workflow with 1.9 billion claims behind it.

Nothing in the public material answers this. **It is the single question in the landscape whose answer would most change our strategy, and we do not have it.**
