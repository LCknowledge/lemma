---
node: krawetz-c2pa-original-review-2023
cluster: adversarial-analysis
themes: [capture-provenance, threat-models, trust-in-function-not-org, indelible-positioning, anchor-vs-reach, hardware-tee, sensor-root-of-trust, unforgeability-vs-surveillance, regulatory, public-goods-governance]
status: analyzed
title: "C2PA's Butterfly Effect (The Hacker Factor Blog)"
author: "Dr. Neal Krawetz, Hacker Factor"
url: https://hackerfactor.com/blog/index.php?/archives/1010-C2PAs-Butterfly-Effect.html
source_type: article
date_published: 2023-11-16
date_captured: 2026-09-09
epistemic_status: "primary, **read in a rendering browser; capture truncated at 45,000 characters** partway through the Patent Issues section. ⚠ **That gap is now CLOSED. Revisited 10 September 2026 as tracker item 86 by targeted extraction: Missed Goals, Keeping People Honest and the closing update are read in full and folded in, as is the start of the comment thread.** WebFetch returns HTTP 403 on this host. **Sections read in full:** problem space, in-the-wild observations, design goals, all four forgery methods, tools, in-camera options, network tracking and privacy, consistency and complexity, complexity and vulnerabilities, cryptography and certificates, and the start of Patent Issues including its patent list. **STILL NOT read:** only the remainder of the Patent Issues section, between its patent list and Missed Goals. *(This clause read 'Missed Goals, and Keeping People Honest' until 10 September; both are now read and the line was corrected rather than left standing.)* Krawetz calls it 'more of a whitepaper than a blog' and it is the foundational piece the December post assumes. He is an advocate with an adversarial stance; the technical claims are checkable and several have since been independently confirmed."
relevance: the origin of the entire adversarial line on C2PA. Contains a 2021 sensor-injection argument that is the strongest external justification for the sensor-roots research program, a patent list that bears directly on L1's open prior-art thread including Adobe distributed-ledger patents, and a sidecar privacy attack that our no-backend verification design structurally avoids.
parents: [krawetz-c2pa-trust-model-critique]
children: [krawetz-save-the-date-backdating]
cite_authors: Krawetz, N.
cite_year: 2023
cite_date: 2023, November 16
cite_title: C2PA's butterfly effect
cite_container: The Hacker Factor Blog
cite_publisher: Hacker Factor
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

> **Forward references.** Slugs in `children` that have no node yet are **spawned-but-unwritten**, tracked on the landscape tracker. That is what the field is for; it is not a broken link.

# Krawetz, C2PA's Butterfly Effect (November 2023)

## Summary

**The foundational critique, published a month before [[krawetz-c2pa-trust-model-critique]] and assumed by it.** Krawetz describes it as "more of a whitepaper than a blog." He demonstrates four independent ways to defeat C2PA, builds a working forgery that competes with Adobe's own showcase image, and documents governance, privacy, complexity and patent problems that nobody else in this corpus covers.

**His framing device is honest and worth preserving:** he opens by stating plainly that his butterfly picture is a forgery, because the whole point is that you would not otherwise be able to tell.

## Key claims (with quotes)

### 🚨 The sensor-injection argument, from 2021, and it is the case for sensor-level roots

This is the most important passage in the post for our research program. On Truepic and Qualcomm putting C2PA into Snapdragon:

> "Every digital camera out there has test taps for checking the electronics. Qualcomm offers hardware development kits, such as those available for the Snapdragon 855 and 865. Alternately, you can buy a replacement sensor for testing. **Either option can be used to hijack the camera. The software and firmware inside the mobile device will never know that the picture is coming from an alternate source; you can feed it a fake photo for signing by the trusted notary.**"

**And the same argument applied to a camera body, with firmware analysis to back it.** On the Leica M11:

> "I did download the firmware. As I reviewed the binary, I can see where it accesses the private certificate for signing and extracts the public certificate for inclusion in the C2PA metadata. (The certs appear to be stored in a chip in the camera.) **If only I knew how to create my own firmware for Leica... then I could call the same crypto-chip and sign any picture I'd like.**"

He concedes the difficulty and then prices it: **"banking fraud and insurance fraud are multi-billion dollar industries ($88 billion and $308 billion in 2022, respectively). There is plenty of financial incentive to address the technical difficulties and manufacture fake photos that are digitally signed as 'provable originals'."**

### The four ways to defeat it

**1. Stripped.** Platforms remove metadata as a matter of course, because "metadata isn't used for displaying the content" and "with C2PA, the amount of metadata can easily double the file size." **Observed rates from his own service traffic:** FotoForensics sees C2PA metadata about a dozen times per week, and **"about half have partially-removed metadata. I suspect that probably twice that number has fully removed C2PA metadata."**

**2. Untracked alterations.** C2PA records which applications touched a file, not what they did. His worked example: a French labour-rally photograph with visible ELA alterations, valid C2PA signature, signing date September 2023, where TinEye finds the unedited original from **May 2018, five years earlier**, credited to AFP/Getty via The Guardian. **"the embedded signing date could cause confusion since it does not represent the photo's creation date."**

**3. Obscured by appended edits.** Content Credentials' own showcase image contains three nested manifests, **and only the most recent two are verified by certificates.** The third is assumed legitimate because a verified manifest signed it. **"Neither c2patool nor Content Credentials points out that one of the manifests is unverifiable."** The specification says a new claim *should* validate the previous claim, but **"this validation is not a requirement."**

**4. Intentional forgery.** He takes C2PA's own butterfly showcase image, produces a bit-identical-pixel forgery with different metadata, and makes it look *more* authentic than the original by every heuristic an investigator would use: his has an earlier timestamp, more metadata, camera make and model, GPS, lens settings, and a self-signed certificate whose issuer name he can set to anything.

> "This means that we have two images, both validated and authenticated by C2PA, that have conflicting provenance claims."

> "**I don't have to create a perfect forgery; I just have to cast doubt on your own picture's credibility.**"

**Tooling: exiftool and Adobe's own c2patool.** Nothing exotic.

### Fraud is already using it, and the list is an insurance list

> "In the last two months, FotoForensics has received images of **altered credit cards, drivers licenses, diplomas, visa passport photos, drug prescriptions, and 'defective merchandise'** with this 'authoritative provenance' information that is neither authoritative nor recording the provenance. **People conducting fraud are already using it.**"

He also reports altered pregnancy tests used for financial coercion, and notes the C2PA record confirmed only which Adobe tools touched the file, not what changed.

### The sidecar is a surveillance channel, and this one is ours to contrast against

C2PA permits storing the manifest remotely and referencing it by URL, which cuts file size by roughly 60 percent in his example. The consequence:

> "As the person who controls the server, **I know every time someone tries to evaluate the picture's provenance. I know the date, time, IP address, web client, and the specific picture you are interested in.**"

He enumerates who benefits: advertisers tracking interest, newsrooms detecting scrutiny, propagandists measuring reach, and:

> "**Criminals can use this as a honey token, letting them know that someone is investigating them.**"

**And the sidecar need not be static:** "Nothing says I have to return a static C2PA metadata file... **it is trivial to generate a custom C2PA metadata reply with each request.**" Combined with `touch -d` to backdate the file on the server, the server's own timestamps corroborate the forgery.

### Complexity as attack surface

C2PA metadata requires parsing **JUMBF, JSON, CBOR and XML**, four different ways to encode nested field/value pairs, found in two different places (JUMBF and XMP). **"There is no logical reason why C2PA needs four equivalent ways to encode the data."**

**c2patool requires over 300 dependent libraries and about 15 MB**, which "limits the ability for simple IoT devices to implement C2PA," and at the time linked **OpenSSL 1.1.1w, a branch that reached end-of-life on 11 September 2023.** Because it is statically compiled, patching the host OS does not help.

**And a claim he attributes to legal colleagues rather than asserting himself:** the complexity "makes it easier to patent each step of the C2PA encoding process. This way, you can't implement it without violating someone's patent."

### ⚠ Patent Issues, and this belongs to L1

**C2PA is patent-encumbered and has no royalty-free commitment.** The patent policy says participants agree to "make available" essential claims, which "does not mean 'free to use'"; it references W3C royalty-free licensing as a *recommendation* participants are "encouraged" to follow; and participants **"may exclude Essential Claims from its licensing commitments."**

> "As far as I can tell, **none of the C2PA participants have agreed to waive, exclude, or provide a royalty-free license for any of their patents** that cover this technology. (It's not documented anywhere that I can find.)"

**He found dozens of patents that appear to cover parts of the specification.** Those he names:

| Assignee | Patent | Title |
|---|---|---|
| **Adobe** | **US-11632238-B2** and **US-11146381-B2** | **"Traceability of edits to digital documents via distributed ledgers"** |
| Adobe | US-20230102162-A1 | "Accelerated fact checking with distributed ledgers" |
| Adobe | US-7660981-B1 | "Verifiable chain of transfer for digital documents" |
| Microsoft | US-11720754-B2 | "Systems and methods for extracting evidence to facilitate claim verification" |
| **Truepic** | US-11403746-B2, US-20230351054-A1, US-20230269105-A1, US-20200349293-A1, **and "dozens of pending"** | Authenticating and requesting photographic image data |

*(The capture truncated partway through this section. Japanese filings are mentioned and not captured.)*

### Governance, from inside the membership

He tried to join C2PA in 2021 and could not accept a clause "that prevented public disclosure without approval." His own company has been a CAI member for about two years:

> "**I have never been asked to provide any feedback.** CAI doesn't send out surveys or questionnaires, and they don't actively solicit input or requirements."

> "In my viewpoint, **C2PA is a closed group of powerful companies who are trying to create a standard without feedback from the general user base. They seem to use CAI as a façade** for claiming to have widespread support."

### On certificates, the summary sentence

> "the reliance on x509 without a way to directly validate the content owner's authenticity means that **the certificate is nothing more than a notary. It identifies that the notary signed the data, but not that the data is authoritative or validated.**"

### The truncated tail, recovered 10 September as tracker item 86

**Missed Goals grades C2PA against its own six published design goals and fails it on all six.** The two that matter to us:

> **"Harms and Misuse:** The C2PA specification fails to prevent forgeries and cannot distinguish between competing claims. **Having a trusted system that makes fraud appear authentic will directly impact virtually every industry: large companies, small companies, finance, credit cards, insurance, real estate, online merchants, news outlets, and even the legal system and court proceedings. Any industry where photos are used as evidence will be impacted.**"

> **"Can't be secretly tampered with:** My butterfly forgery appears more authentic than Adobe's known-untampered source... **A forger can easily and secretly alter composition components as long as a subsequent signature is valid.** (I wonder if the signing companies, like Adobe and Microsoft, can be held liable for authenticating a forgery?)"

### ⭐⭐⭐ "Keeping honest people honest," which is the sharpest framing in this entire thread

> "C2PA provides a framework for recording provenance with a cryptographic signature. However, **the detail, accuracy, and trustworthiness is dependent on the person who adds in the metadata.** In effect, **it's a solution designed for keeping honest people honest. The problem is: I'm not worried about the honest people.**"

> "The honest people will identify sources, authorship, and alterations. They can use a textual description or store it inside the metadata using XMP, EXIF, IPTC, or other existing standards... **There is no need for a new (and overly complicated) standard for keeping honest people honest.**"

> "In contrast, **C2PA does nothing to prevent or deter dishonest people. In fact, it's the opposite: it enables them.** Given that financial fraud is a multi-billion dollar per year industry, having an easy way to create a signed and authenticated fake image is certain to result in more forgeries."

**And the sentence that is about our buyer specifically:**

> "**the investigators who review these claims are more likely to approve forgeries that have verifiable digital signatures and appear authentic.**"

> "In the worst case, there can be **competing provenance claims with no method to distinguish real from fake (or fake from more fake; there doesn't have to be a real one).**"

### The cascade of fallacies he blames for continued adoption

**Appeal to authority** (backing by large companies, "the design is reviewed by experts"), **false dichotomy** ("this is the only solution being promoted"), **bandwagon**, **circular argument** ("if the person is honest, then it works"), and **sunk cost** ("we've already invested years and reputations").

On the steering committee: "These companies employ very knowledgeable computer security experts who should have easily identified these vulnerabilities. **I assume that these experts were never consulted because the alternative is that they either missed obvious problems or their findings were ignored.**"

### ⭐ The $250 figure, confirmed and dated

> "**Update: On 2023-12-19**, the day after my next blog entry on C2PA, **C2PA implemented a 'trust list' at Content Credentials.** Now self-signed certificates are flagged as being 'issued by an unknown source.' **The workaround is to pay $250 to a CA provider for a certificate that is not self-signed.**"

**This independently confirms the "$250 (USD) per year" figure in SEAL's comparison table**, and dates the trust-list introduction precisely.

### His disclosure timeline, which bears on how to characterize him

> "**Beginning in June 2021, I started disclosing these issues during video chats and in writing with a group that included C2PA leadership.** Some of these topics were also reported as issues in their github repository. **I often repeated these unaddressed risks for a year and a half (the last being in January 2023).** The only new component is the forgery demonstration."

**Eighteen months of private disclosure before publication.** That is responsible-disclosure behaviour and it should travel with any citation of him, for the same reason PASAWG's pro-C2PA posture travels with theirs.

## Relevance to indelible

### 1. 🚨 This is the strongest external case for the sensor-roots program, and it predates our own

**Krawetz stated the injection attack in 2021**: feed a fake photo into the signing path and the trusted notary signs it, because the notary sits downstream of an input it cannot authenticate. **That is precisely the B3 anti-injection gap, and it is precisely what the `cmos-image-sensor-puf` line exists to close.**

**Why this matters more than another citation.** Our sensor-roots research has been justified internally on first principles. **Here is an independent forensics researcher naming the same gap five years earlier, with firmware analysis of a shipping Leica to support it, and pricing the adversary's incentive against real fraud volumes.** When the sensor work is presented to counsel or to a technical reviewer, this is the source that establishes the problem is real and known, not invented to justify the research.

**It should be linked from the sensor-roots cluster** even though it lives here by discovery-walk provenance.

**And it constrains us in the same breath.** The attack is against *any* system whose signer trusts its input. **Our current design self-reports device grade and does not attest the sensor, so we are inside the class he describes, not outside it.** Claim law already forbids the claims that would be wrong here. This is the reasoning behind the rule.

### 2. The patent section is a live L1 item and it is bigger than it looks

**Adobe holds "Traceability of edits to digital documents via distributed ledgers," granted, in two patents.** That is ledger-anchored provenance for digital documents, held by the company that effectively controls C2PA.

**This sits directly alongside the two prior-art items already routed to L1**: Attestiv's WO2019246188A1 (ledger-anchored capture for insurance, priority 2018) and the Birthmark Standard's consortium-blockchain design. **Three independent ledger-provenance patent positions are now on the board.**

**S4 correctly recorded that it has no standing to assess patentability, and neither does 1G.** What 1G can say is that **the prior-art landscape for "anchor a media hash to a distributed ledger" is materially more crowded than any of our artifacts assume**, and that the crowding includes Adobe and Truepic, who are the two most active commercial parties in this space.

**Also for L1, and separately: C2PA itself is patent-encumbered with no royalty-free commitment.** If any part of our roadmap contemplates C2PA interoperability, that is a licensing question rather than a technical one. **Routed, not assessed.**

### 3. The sidecar privacy attack is an argument we have not been making

**A remote manifest tells its host who verified what, and when.** Krawetz names the honey-token case explicitly: a fraudster learns that an investigator is checking their evidence.

**Our verification is client-side re-derivation against a public ledger with no backend of ours in the path.** We therefore cannot learn who is verifying, which means we cannot leak it and cannot be compelled to produce it.

**In an insurance context this is concrete rather than abstract.** A carrier's special investigations unit checking a suspicious claim does not want the submitter to learn that the check happened. **A provenance system with a phone-home verification step tells them.** This belongs in the differentiation material, and it is a property we already have rather than one we have to build.

**⚠ The qualification, and it is sharper than first recorded here.** *(Strengthened 9 September at C.I.C. direction.)* It is not merely that a network observer can see traffic. **A client must read the chain from somewhere, and if our client defaults to a public RPC provider, that provider sees which anchor is being queried.** That is a per-file disclosure of **exactly the same shape as the sidecar**, and we should say so before a reviewer finds it.

**What survives, and it is still a real difference:** no party *we operate* learns who is verifying, and **anyone can run their own node or mirror and remove the observer completely.** **Our exposure is removable; the sidecar's is architectural.** **The RPC default is a design decision belonging in 1D's threat model**, not a property we can currently claim we have solved. Full four-way comparison in [[durable-content-credentials]] §5.

### 4. His observed stripping rates are the best field data in the corpus on reach

Roughly half of C2PA-bearing files arriving at a real forensics service have **partially** stripped metadata, and he estimates twice that number arrive fully stripped. **These are 2023 numbers from one service and should be cited as such**, but they are direct observation rather than vendor claim or inference, which makes them better evidence than anything in [[c2pa-reach-and-survival-gaps]].

### 5. The complexity finding is a genuine architectural contrast

Four encodings, two locations, 300 dependencies, 15 MB, an end-of-life TLS library, and a static build that host patching cannot fix.

**Our verification is: recompute SHA-256 over the bytes, compare to a public record.** The parser attack surface of a hash comparison is nil. **This is not a rhetorical advantage, it is a supply-chain one**, and it is the kind of thing 1D's threat model should state plainly: the smaller the verification path, the less of it can be attacked.

### 5b. ⭐⭐ "Keeping honest people honest" is the test our own architecture has to pass, and it does

**Added 10 September 2026 from the recovered tail. This is the most important analytical point in the node and it is uncomfortable before it is reassuring.**

**His critique is not really about C2PA's cryptography. It is about assertion.** A C2PA manifest carries statements *about* a file, written by whoever signed it, and a signature over a statement proves only that the statement was made. **So the system's honesty is bounded by the signer's honesty, and a dishonest signer gets a trustworthy-looking wrapper for a lie.**

**Apply the same test to us, plainly.** Can a dishonest claimant use our anchor to make a fraudulent claim look better?

**Partly yes, and we should say so first.** A fraudster can anchor a staged scene, a photograph of a screen, or a genuine photo of damage they caused deliberately. **The anchor will be perfectly valid.** That is the analog hole and claim law already calls it permanent.

**But the critique does not transfer, and the reason is precise: our anchor makes no assertion.** A C2PA manifest says *this came from a Nikon D810 and was edited only for contrast.* Those are claims a person authored and can falsify. **Our record says these exact bytes existed at this time and have not changed since.** There is nothing in it for a dishonest party to lie about, because there is no statement, only a hash and a block.

> **C2PA can be dishonest. Our anchor can be irrelevant. Those are different failure modes, and only one of them makes a forgery look authenticated.**

**Which is why the specific frauds it defeats are worth naming rather than generalizing.** Anchoring defeats **fabricating evidence after the loss**, **altering evidence after submission**, and **backdating**, the three that turn on a record's age and integrity. Verisk's own scooter case, where a network reused nineteen internet-sourced images across six carriers, is defeated at intake by a check that finds no capture record. **It does not defeat a first-time claimant who stages a scene, and no artifact of ours may imply otherwise.**

**And his sentence about investigators is the one to pin above the deck:**

> "the investigators who review these claims are **more likely to approve forgeries that have verifiable digital signatures and appear authentic**"

**That is the harm a badly-worded verdict of ours would cause**, and it is the third independent statement of the reader-inference problem now in this corpus, after Magnet's absence problem and the implied truth effect. **The defence is that a verdict must say what it licenses and nothing more.** It is why the ladder and the honesty floor are product features rather than modesty.

### 6. What we must not take from this

**The $88B banking and $308B insurance fraud figures are his, cited without method.** The $308B is plausibly the CAIF total-fraud figure our corpus already holds, and **our own claim law prefers reported loss adjustment expense over fraud estimates precisely because those estimates do not reconcile.** Do not repeat either figure from this source.

**And the tone is not usable externally.** This is a valuable internal source and a hostile external one.

## Open questions

- **The capture truncated inside Patent Issues.** The rest of that section, plus **Missed Goals** and **Keeping People Honest**, are unread. **Missed Goals in particular is likely to be the summary section.**
- **Do the Adobe distributed-ledger patents actually read on our architecture?** L1's question, not ours. **We can say the titles are close; we cannot say more.**
- Are the Truepic "dozens of pending" applications now granted? Three years have passed.
- **Has C2PA adopted any royalty-free patent commitment since 2023?** This is checkable and material.
- **Do the stripping rates hold in 2026?** He now has three more years of traffic, and this is the field data our reach argument most needs.
- **Is the nested-manifest unverified-third-manifest finding still true**, and does it survive into 2.x? The 2026 formal analysis found related manifest-label problems, which suggests the family persists.
- His 2021 posts on Truepic/Qualcomm and on the New York Times CAI validation example are referenced and unread.

## Child links to follow

- [[krawetz-c2pa-trust-model-critique]], the December follow-up
- [[krawetz-save-the-date-backdating]], the backdating mechanics
- [[c2pa-technical-study-full-2026]], the rigorous version he co-authored
- [[cmos-image-sensor-puf]], the research line his 2021 injection argument justifies
- [[silicon-layer-capture-provenance]], the Truepic and Qualcomm integration he is attacking
- Adobe US-11632238-B2 and US-11146381-B2, for L1
- His 2021 posts on Truepic/Qualcomm and on the NYT CAI validation example
