---
node: krawetz-c2pa-trust-model-critique
cluster: adversarial-analysis
themes: [capture-provenance, threat-models, trust-in-function-not-org, indelible-positioning, anchor-vs-reach, public-goods-governance, hardware-tee]
status: analyzed
title: "C2PA's Worst Case Scenario (The Hacker Factor Blog)"
author: "Dr. Neal Krawetz, Hacker Factor"
url: https://hackerfactor.com/blog/index.php?/archives/1013-C2PAs-Worst-Case-Scenario.html
source_type: article
date_published: 2023-12-18
date_captured: 2026-09-09
epistemic_status: "primary, **NOW READ IN FULL, including the seven-comment thread.** WebFetch returns HTTP 403 on this host; retrieved in a rendering browser. **This node replaces a version written on 8 September 2026 from a capture truncated at roughly 9,000 characters**, which stopped before Question 4, Question 5, the forensic challenge and the comments. **The unread portion contained the strongest material in the post**, including a mechanism that predicts the 2026 Buchanan attack by two and a half years. Corpus protocol rule 3 applied: replaced rather than patched, and the replacement is disclosed here. Krawetz is an independent forensics researcher with a long publication record and an evident adversarial stance, so read the tone as advocacy and the technical claims as checkable. **Three years old and predates C2PA 2.x**, though the 2026 formal analysis he co-authored finds the trust model unchanged."
relevance: the trust-model critique that Buchanan's implementation attack and the 2026 formal analysis both sit on top of. Its central argument, that cryptographic signatures over unverified assertions do not produce trustworthy data, is the distinction our anchor-versus-reach doctrine rests on. **Its comment thread states the exact structural flaw Buchanan later exploited, in February 2024.**
parents: [c2pa-formal-security-analysis-2026]
children: [krawetz-save-the-date-backdating, krawetz-c2pa-original-review-2023]
cite_authors: Krawetz, N.
cite_year: 2023
cite_date: 2023, December 18
cite_title: C2PA's worst case scenario
cite_container: The Hacker Factor Blog
cite_publisher: Hacker Factor
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# Krawetz, C2PA's Worst Case Scenario (December 2023)

## Summary

**The argument that started this line of criticism**, three years before the formal analysis. Krawetz's position is not that C2PA is implemented badly but that **its trust model is the honour system with cryptography painted on.** He also documents the governance and cost dynamics of the standard, which nobody else in this corpus does.

**The post is structured as five questions he was repeatedly asked** by developers, Fortune 500 companies "and even other CAI and C2PA members," after his November 2023 review.

## Key claims (with quotes)

### The core argument

> "My basic conclusion was that **C2PA introduces more problems than it tries to solve and it didn't solve any problems.**"

**On what the cryptography actually achieves:**

> "**Putting strong cryptography around unverified data does not make the data suddenly trustworthy. (It's lipstick on a pig!)**"

> "Other than the cryptographic signature, **all of C2PA's metadata can be altered without detection.** (Yes, C2PA also uses a hash, like sha256, as a secondary check, but **it's trivial to recompute the hashes after making any alterations.**)"

### The trust chain, enumerated

He lists what a C2PA verifier must simply trust: that the metadata reflects the content, **"which explicitly means trusting in the honesty of the person inserting the metadata"**; that each new signer verified the previous claims; that a signer did not alter previous claims; that the certificate came from an authoritative source; that the certificate represents an authoritative source, since it "doesn't validate who it was issued to or how it is used"; that the validation tools validate properly; and that bad actors will be noticed, **"even though it always takes years to revoke a malicious certificate authority."**

His conclusion:

> "**C2PA is literally based on the honor system. However, the honor system is the definition of having no security infrastructure.**"

And the framing that makes it land: network security moved from "trust" to "trust but verify" to "zero trust." **"C2PA is based heavily on the 'trust' and not 'trust but verify'."**

### The four tamper-detection cases

**Unsigned:** C2PA metadata present with no signature. "everything can be easily forged." The specification permits including unsigned files as components of another file.

**Invalid:** something changed, but "you don't know what was changed, when it happened, or who did it." **And innocent causes are common:** importing a JPEG into Windows Photo Gallery updates metadata and invalidates the signature; so does attaching a picture to an outgoing email.

**⚠ And one detail that matters enormously for our reach argument:** "As opposed to **importing a picture into the iPhone Photo Library, which simply strips out C2PA metadata.**"

**Valid:** either (A) unchanged since signing, or **(B) "The data was changed after being signed and any invalid signatures were replaced, making it valid again. In this case, the data and signatures are untrusted."**

**Missing:** the most common case, and it is ambiguous. Content Credentials answers it with a perceptual similar-image search, which "most of the time" finds nothing, and when it does find something, that result is subject to cases 1 through 3 anyway.

His summary across all four: **"The data is untrusted. Intentional tampering cannot be detected. The data must be validated through other, non-C2PA means."**

### Question 4: C2PA is not merely equal to ordinary metadata, it is worse

*(Section not present in the previous capture.)*

The same information already exists in EXIF, IPTC and XMP, "in an overly complicated manner, requiring 5 megs of libraries and four different complex formats to process."

Asked whether C2PA is at least as trustworthy as anything else, **"My reply is a simple 'No.' C2PA is much worse:"**

> "Regular metadata doesn't claim to be tamper-evident. Regular metadata doesn't use cryptographic signatures. Regular metadata doesn't have the backing of tech companies like Adobe, Microsoft, and Intel that give the false impression of legitimacy."

> "Unlike other types of metadata, **C2PA's cryptographic signatures act as a red herring. Regardless of whether the signature is valid, invalid, or missing, forensic investigators should ignore C2PA's signatures** since they tell nothing about the data's validity, authenticity, and provenance."

**The converse also holds and is easy to miss:** an invalid C2PA signature does not mean the visual content, GPS or timestamps are wrong, because ordinary software invalidates signatures innocently. **"Everything else could be legitimate even with an invalid C2PA signature."**

### Question 5: the worst case is that C2PA becomes the instrument of the fraud

*(Section not present in the previous capture. It is the heart of the post.)*

He constructs a worked forgery: a fictitious scenario in which a vindictive party attributes criminal images to Adobe's CEO using C2PA, and publishes an actual forged file (a teddy bear standing in for the illegal content) with its SHA1, inviting readers to disprove it.

**What the forgery achieves:**

> "The metadata says it's from a Leica camera and is explicitly associated with Narayen... The cert signer's information looks like a Leica certificate (complete with Leica's correct German address) because I copied the cert's subject information from a real Leica cert."

> "**The C2PA checksums and signatures are valid. Programs like c2patool do not report any problems.**... Every C2PA validation tool says the signatures look correct; nothing suspicious. (They were forged using c2patool, so they really are valid.)"

**The asymmetry he is driving at, and it is the argument that should survive from this post:**

> "**Without C2PA:** Analysis tools can often identify forgeries, including altered metadata. **With C2PA:** Identifying forgeries becomes much harder. You have to convince the audience that valid, verifiable, tamper-evident 'authentication and provenance' that uses a cryptographic signature, and was created with the backing of big tech companies like Adobe, Microsoft, Intel, etc., is wrong."

> "**Rather than eliminating or identifying fraud, C2PA enables a new type of fraud: forgeries that are authenticated by trust and associated with some of the biggest names on the tech landscape.**"

He extends it past the fictional case: **"the same application of fake C2PA metadata works with propaganda from wars (Ukraine, Gaza, etc.), insurance fraud, medical fraud, fake passport photos, defective merchandise claims..."** and reports that at FotoForensics he is **"already seeing known fraud groups developing test pictures with C2PA metadata."**

**On the evidentiary dynamics**, which is the part an insurance or legal reader will recognize: "digital signatures are legal signatures in a court of law; they are accepted as real until you can prove tampering," and the court "sees the words 'authentication' and 'provenance' and 'certified' and 'verified' and 'validated'."

### The comment thread contains the most important technical claim in the post

*(Not present in the previous capture.)*

A commenter argues C2PA is simply extending the web PKI, which "already works and is trusted globally." **Krawetz's reply enumerates four ways C2PA is structurally weaker than HTTPS**, and the fourth is the one that matters:

> "1. With HTTPS, certs get renewed. 2. With HTTPS, revoked certs are not used. 3. With HTTPS, the server cannot backdate the clock to get an expired or revoked cert to appear real."

> "With C2PA, certs expire without an ability to renew the public key. The C2PA specification explicitly permits revoked certificates. And **it's trivial to backdate an expired or revoked certificate for signing.**"

> "4. With HTTPS, the private cert is kept private. Period... **With devices that include C2PA, the private key MUST BE explicitly shared to the device. Users control the device, the date on the device, and the content that is going to be signed. In effect, the untrusted user has access to the private key.** (Either directly or via API.)"

**That is dated 19 February 2024.** It is the same structural observation David Buchanan demonstrated with working forgeries in August 2026.

### Governance, which nobody else in this corpus documents

> "Excluding myself and my colleague, **everyone on the call was an Adobe employee.**... Between all of the key people being at Adobe and all development going through Adobe, I'm now getting the distinct impression that **CAI and C2PA are both really just 'all Adobe all the time.'** It does not appear to be the wider community that C2PA and CAI describe."

Bugs filed publicly "seem to have been copied from the public github locations to **Adobe's private bug management system.**"

**And the trust list arrived by private Discord.** The day after this post, Adobe deployed a known-certificate list to the Verify app. Krawetz records that **"This announcement was not made publicly. It was only made on their private Discord channel,"** and quotes it in full. His reading: **"The inclusion of a list of 'known certificates' introduces even more issues related to trustworthiness and centralized control over who can and cannot validate content."**

### The cost barrier, and the Let's Encrypt analogy

> "**The only way around this requires paying money to a certificate authority for a 'signing certificate'. (At DigiCert, this costs $289 for one year.)** Switching to a fee-based requirement dramatically reduces the desirability for smaller companies and individual developers to adopt C2PA. And yet, **adding in a fee requirement does nothing to deter fraud.** (Fraud is a multi-billion dollar per year industry. The criminals can afford to pay a little for 'authentication'.)"

He notes HTTPS had the same pay-to-play limitation "until Let's Encrypt began offering free certificates," and that no equivalent exists for signing certificates.

### One more finding worth its own line

He points readers to a **CAI webinar of 28 November 2023 in which DataTrails, a C2PA member, demonstrates that C2PA is easy to forge "with a few simple clicks."** His note on their answer to it: **"DataTrail's solution? They authenticate using non-C2PA technology."**

## Relevance to indelible

### 1. His central distinction is our anchor-versus-reach doctrine, arrived at independently

**"Putting strong cryptography around unverified data does not make the data suddenly trustworthy."**

That is exactly what ADR-008 encodes: **"VERIFIED" only from the exact tier, the robust layer capped at "likely," routing is not verification.** Krawetz reached the same boundary from the outside, three years earlier, and the 2026 formal analysis confirms the model never changed.

**When we explain why our verdict ladder refuses to upgrade, this is the citation.**

### 2. The trust-chain enumeration is the cleanest available statement of what we removed

His list is seven trusts. **Our anchor tier requires none of them.** No signer honesty, no chain of countersignatures, no certificate authority, no trust in who a certificate was issued to, no reliance on a validator's policy, and no dependence on someone noticing a bad actor. **A hash recomputation against a public record consults nobody's judgement.**

**That is the sharpest way to state our difference, and it is stronger than "we use a blockchain."** The claim is not about the ledger; it is about **how many parties must be trusted for the check to mean anything.** Seven versus zero.

### 3. 🚨 He predicted the Buchanan attack in February 2024, and that changes how escalation 20 should be read

**"In effect, the untrusted user has access to the private key."**

Buchanan's August 2026 demonstration is the empirical proof of exactly this: root on a device can ask StrongBox to sign arbitrary bytes, so hardware key protection does not help. **Krawetz named the structure two and a half years earlier, from first principles, in a blog comment.**

**Two consequences, and they point in opposite directions.**

**For our claim law: it is further vindicated.** The prohibition on pairing a hardware word with a truth word was not caution about an unproven risk. **It was correct about a flaw that a domain expert had already identified structurally and that a researcher has now demonstrated practically.**

**For our roadmap: this is the harder half.** The flaw is not a bug in Android's implementation. **It is inherent to any design where the signing key lives on a device the adversary physically controls**, which includes TEEPIN, StrongBox, Titan M2 and the Secure Enclave. **Any per-capture attestation we ship inherits it.** That is a design constraint for EE, 1A and 1D rather than a reason to abandon the work, and **the honest framing is that device attestation raises cost and never proves.** It belongs in RF-3 alongside the same limit already written into RF-4.

### 4. Question 5 reframes the competitive argument, and it is uncomfortable for the whole category

**"C2PA enables a new type of fraud"** is a stronger claim than "C2PA is weak," and it generalizes to any provenance system whose signal is trusted more than it deserves.

**It applies to us conditionally, and the condition is the thing we control.** A verdict that says VERIFIED when it means "these bytes are unchanged since anchoring" is safe. A verdict that a carrier reads as "this claim is genuine" is the Krawetz failure mode with our name on it. **The defence is not architectural, it is linguistic**, and it is why the verdict ladder and the honesty floor are product features rather than modesty.

**Concretely for the deck:** the differentiation slide should not say we are more secure than C2PA. **It should say what a verdict from us licenses a reader to conclude, and what it does not.** That is a claim nobody else in the landscape is making, and per Question 4, the incumbent standard's own critics say the alternative is that investigators should ignore the signal entirely.

### 5. The iPhone stripping detail closes a gap in our reach argument

**"importing a picture into the iPhone Photo Library... simply strips out C2PA metadata."**

Our reach node argues the default iPhone capture carries no provenance. **This is worse and more useful: an iPhone strips provenance from images that had it.** So a Pixel 10 capture, signed in Titan M2, loses its credentials on arriving in an iPhone user's library. **Verify before repeating, because the claim is three years old and iOS has changed**, but if it holds it is a concrete, testable, everyday failure. **This is tracker item 77 and it remains open: this post is the source of the claim, not confirmation that it still holds.**

### 6. The governance and cost findings are relevant to `veracity`

**"All Adobe all the time,"** $289/year for a signing certificate, and a trust-list policy change announced on a private Discord channel, describe a standard whose participation is gated by a fee and whose development and governance are effectively single-vendor.

**That is precisely the structure `veracity` was designed not to be:** a certification mark held by its own cooperative, a standards council, certifying outside implementers **on identical terms.** Krawetz's critique is the negative case that makes the positive case legible.

**And the Let's Encrypt analogy is a genuinely useful strategic reference.** HTTPS became universal when the certificate stopped costing money. **A provenance layer whose entry price is $289 a year will not reach the claimant photographing a fence.**

### 7. The caution about using him

**He is an advocate, and he is adversarial in tone.** His 2026 co-authored paper is the rigorous, citable version of the same argument. **Cite the paper in any external artifact; cite the blog internally for the reasoning and the governance detail.** Quoting "lipstick on a pig" in an investor room would say more about us than about C2PA.

**One further caution specific to Question 5.** The worked example is built around a child-exploitation framing scenario. **The argument is legitimate and the example is deliberately chosen for maximum stakes, but it is not usable in any external artifact.** Take the structure, which is that an authenticated forgery is harder to refute than an unauthenticated one, and leave the scenario.

## Open questions

- ~~The later sections of this post were not read.~~ **CLOSED 9 September 2026.** Read in full; Questions 4 and 5 and the comment thread are captured above.
- **His original November 2023 detailed review is referenced and still unread.** It is the foundational piece and the one this post assumes.
- **The follow-up "Save The Date" post** (`archives/1019-Save-The-Date.html`) is where he documents backdating an expired or revoked certificate with command-line tools. **Directly relevant to RF-6 capture freshness**, because it is the attack our "after T" beacon would have to defeat.
- **Does the iPhone Photo Library still strip C2PA metadata?** Tracker item 77, open. Three years old, highly testable, load-bearing for the reach argument.
- Is the $289 signing-certificate barrier still current, and has any free-certificate path emerged?
- **The DataTrails webinar demonstration**, 28 November 2023, roughly 16:37 to 17:32. A C2PA member showing C2PA is trivially forgeable, and using non-C2PA technology in their own product, is a notable competitive datapoint if it can be confirmed.
- **Did anyone solve his forensic challenge?** The published comments show one attempt that failed to disprove the forgery.

## Child links to follow

- [[krawetz-save-the-date-backdating]], the backdating mechanism, relevant to RF-6
- [[krawetz-c2pa-original-review-2023]], the November 2023 foundational review
- [[c2pa-formal-security-analysis-2026]], the rigorous version co-authored by him
- [[c2pa-technical-study-full-2026]], the full technical study
- [[buchanan-c2pa-android-broken-2026]], the implementation attack that proves his February 2024 comment
