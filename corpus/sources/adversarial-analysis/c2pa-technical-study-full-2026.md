---
node: c2pa-technical-study-full-2026
cluster: adversarial-analysis
themes: [capture-provenance, threat-models, verification-rnd, indelible-positioning, anchor-vs-reach, regulatory, trust-in-function-not-org, hardware-tee, unforgeability-vs-surveillance]
status: analyzed
title: "Verifying Provenance of Digital Media: Security Analysis of C2PA and its Implementation"
author: "Enis Golaszewski, Neal Krawetz, Alan T. Sherman, Edward Zieglar, Sai K. Matukumalli, Roberto Yus, Carson L. Kegley, Michael Barthel, William Bowman, Bharg Barot, Kaur Kullman (UMBC Cyber Defense Lab, Hacker Factor, National Security Agency)"
url: https://eprint.iacr.org/2026/804
source_type: paper
date_published: 2026-04-23
date_captured: 2026-09-08
epistemic_status: "primary, READ IN FULL. 33 pages, text extracted locally with `pdftotext -layout` after WebFetch returned binary. IACR Cryptology ePrint Archive, received 23 April 2026 and **revised 2 June 2026**, so it is newer than the arXiv whitepaper it stands behind. Not peer reviewed as a preprint, but it is a formal-methods analysis with published CPSA source, an artifact repository, and a coordinated-disclosure trail with dated vendor responses. **This is the full technical study that [[c2pa-formal-security-analysis-2026]] summarizes, and it was the open question at the top of that node.**"
relevance: supersedes the whitepaper as the authoritative account of C2PA's security failures. Adds a hard 30-year expiry ceiling on the entire C2PA ecosystem, a seventh finding, the disclosure timeline with vendor responses, and an explicit acknowledgment that distributed-ledger notarization is a peer category. It also names two limits that bind us exactly as hard as they bind C2PA.
parents: [c2pa-formal-security-analysis-2026]
children: [hackerfactor-seal-notary, rand-overpromising-provenance]
cite_authors: Golaszewski, E., Krawetz, N., Sherman, A. T., Zieglar, E., & Matukumalli, S. K.
cite_year: 2026
cite_date: 2026, April 23
cite_title: "Verifying provenance of digital media: Security analysis of C2PA and its implementation"
cite_container: Cryptology ePrint Archive
cite_identifier: Report 2026/804
cite_type: preprint
cite_status: ratified
cite_provenance: external
---

# Security Analysis of C2PA and its Implementation (Golaszewski et al., full technical study)

## Summary

**The 33-page technical study behind the 7-page arXiv whitepaper.** Same eleven authors, from UMBC's Cyber Defense Lab, Hacker Factor and the NSA. Where the whitepaper states conclusions, this states the method, the formal model, the disclosure timeline and the numbers.

**Scope: C2PA specifications Version 2.2, selected conforming validator implementations, and conformance program Version 0.1.** They note the analysis is hard because the object is enormous: **"Version 2.2 has 248 pages, with over 20 associated documents totaling over 2,500 pages,"** before counting JUMBF, CBOR, JPEG, PNG, XMP and EXIF.

**Seven serious problems**, where the whitepaper described six.

## Key claims (with quotes)

### What the formal analysis actually proved, which is more precise than the summary

The whitepaper reads as though everything failed. It is sharper than that:

> "Assuming valid public-key certificates, our formal-methods symbolic analysis proves strong agreement on a claim signature, but not on the signature's trusted timestamp."

**So the claim-signature protocol is sound in the symbolic model.** The failure is that this soundness is conditional on valid certificates, and:

> "In practice, however, neither this tamper-evident property of claims--nor any of the security goals--holds because conforming validators accept revoked, malicious certificates."

The tool is **CPSA, the Cryptographic Protocol Shapes Analyzer**, and Appendix J publishes the macro definitions and models. They cite Kocher (1998) for the underlying principle: **when a PKI system accepts revoked signing certificates, it risks permitting an adversary to defeat all security goals.**

### The finding that is new here and is the most consequential thing in the paper

**C2PA has a hard expiry ceiling, and it is 30 years.**

> "Per the conformance program's TSA trust list, the maximum validity period of any TSA root certificate is 30 years, though most expire sooner."

> "To our knowledge, C2PA currently does not specify any means by which to 're-certify' expired claims. Therefore, any claim will become impossible to verify after at most 30 years."

**Certificate lifetimes underneath that are short.** At Assurance Level 1 claim-signing leaf certificates are valid 366 days; **at Level 2, the highest, they are valid 90 days.** TSA leaf certificates run to 4,110 days and intermediates to 5,479 days.

### The seven findings, with the disclosure trail

The study dates every report and records what the vendor did, which the whitepaper omits entirely.

| # | Finding | Violates | Reported | Outcome |
|---|---|---|---|---|
| 1 | **Timestamps.** A claim signature does not bind to its trusted timestamp; an adversary can remove or substitute it undetected. Validators may accept malformed timestamps with only an informational warning | SG3 | C2PA, 27 Oct 2025, plus meetings | **Persists in 2.3** |
| 2 | **Version number.** Manifests carry no version field, so validators process outdated manifests inconsistently, "sometimes dangerously" | SG4 | C2PA, 30 Sep 2025 | 2.3 added a field but does not require generators to use it |
| 3 | **Certificate revocation.** CAI's open-source validator does not check revocation by default; 2.3 supports only OCSP and not revocation lists | SG4, and indirectly all of SG1-SG5 | C2PA, 30 Sep 2025 | **Unfixed** |
| 4 | **Metadata.** Only a creation assertion and a hard binding are required, so time, location, EXIF, XMP and IPTC often go unprotected | provenance assessment | Google and C2PA, 28 Oct 2025 | **Google shipped a fix.** December 2025 Pixel 10 update put large portions of EXIF into the hard bindings |
| 5 | **File integrity.** The exclusion range and assertion redaction leave data unprotected by hashing | SG2, SG5 | C2PA, 24 Mar 2026 | Open |
| 6 | **Manifest labels.** Nested manifests with non-unique labels, and the recommendation to omit the manifest from the signature, create a blind spot. **They crashed validators with it**: manipulated labels produced images that crashed c2patool | SG4, SG5 | 28 Oct 2025, bug filed 7 Nov 2025 | CAI fixed the segfault; **C2PA did not change validator guidance** |
| 7 | **Privacy.** Redaction for privacy does not break the signature, but "data that can be redacted can also be altered to mislead the user" | privacy vs integrity | Discussed with C2PA, 11 Aug 2025 | Open |

**On the Nikon case, with dates.** Nikon revoked 24 September 2025. **"public validators (including conforming validators) continued to deem Nikon-signed claims valid through January 14, 2026 and beyond,"** and conforming Adobe Inspect still reported a Nikon forgery with a revoked certificate as valid **six months later, in March 2026.**

### The conformance program certifies an app, not a phone

> "While the Pixel 10 family currently stands as the only smartphone capable of acting as a C2PA Level 2 generator, the hardware itself does not appear on the C2PA conforming products list. Instead, the certification is held by the 'Pixel Camera' application (certified 2025-06-27), which postdates the Pixel 9 series."

The list also carries no updated-date field, and **"The specifications do not require validators to check the conforming products list, and we found no evidence that validators perform such a check."**

### Two limits they state that bind us exactly as hard

**On the analog hole**, stated by NSA and UMBC researchers rather than by us:

> "All provenance systems are fundamentally limited by their inability to control capture device inputs. Adversaries may take a photo of a photo, photograph staged events, or frame misleadingly incomplete scenes. C2PA understandably ignores this challenge."

**On what cryptography can do at all:**

> "while cryptography detects tampering, it cannot prove payload truthfulness."

**And a third that is a genuine problem for every phone-based capture system including ours:**

> "Google Pixel 10 family and Apple iPhone cameras default to applying AI-powered software that processes information captured through the camera lens. This practice leaves trace signatures identifying AI alterations on source photos, making it difficult to separate reality from fiction in the outputs of capture devices."

### They name our architectural category explicitly

Listing approaches to media provenance, they include:

> "(3) cryptographic notary approaches that assess whether the file existed and has not been altered, such as SEAL and various distributed ledger approaches"

The cited distributed-ledger examples are **Numbers Protocol** and **Starling Lab**, both of which already have full nodes in this corpus. **SEAL here is Neal Krawetz's Secure Evidence Attribution Label, not Mysten's Seal**, and we have no node on it.

Their future work invites the comparison directly: **"Explore other cryptographic strategies to combat digital misinformation (e.g., digital notary services such as SEAL) and compare these to C2PA."**

### Appendix I: C2PA quietly retreated from its own promises

A documented arc of retrenchment.

**Version 1, 2021:** presented as a solution for journalistic integrity, election protection, creator rights, attribution and evidentiary chain of custody.

**From 2024:** "the specifications moved away from these earlier ambitions. C2PA Version 2 removed much of the detailed and unverifiable metadata previously embedded in manifests." User-level attribution was **"deliberately eliminated from the core specifications"** and moved to the Creator Assertions Working Group.

**By 2025:** documentation "focus almost entirely on identifying the origin of digital assets."

> "Thus, C2PA documentation has evolved from providing provenance, attribution, and rights protection toward providing more focused aspects of provenance (avoiding claims of authenticity) and identifying AI-generated media."

### The juxtaposition the authors chose to end on

The paper's final substantive paragraph, immediately after their conclusion that C2PA is not ready:

> "On March 5, 2026, during a panel presentation about C2PA to congressional staff, lobbyists, and policymakers, Adobe's Global Head of Content Authenticity Andy Parsons overstated, '. . . Now this is ready. This technology works. It's been battle tested. It's on some phones. It's in cameras. Um, make sure anybody you meet . . . in your travels through Congress is aware that this technology is ready. It works. It's proven. And now we need to put it to work.'"

And their verdict on that posture: **"Marketing and commercial aspirations should not taint scientific judgment."**

## Relevance to indelible

### 1. The 30-year ceiling is a stronger argument than the Arizona example, and it should replace it as the headline

The Arizona finding is one deployment failing within a year. **This is a structural statement about the whole ecosystem: no C2PA claim is verifiable beyond 30 years, because there is no re-certification mechanism and every trust anchor expires.**

**Our position is a genuine structural difference, not a better implementation.** A hash anchored in a public ledger has no certificate to expire. Verification is recomputation, and recomputation does not have a validity period. **The honest framing is that we removed the expiring component rather than that we made it last longer.**

**The claim-law-safe sentence:** *the dominant standard's own security analysis states its claims become unverifiable after at most 30 years; our anchor has no certificate and therefore no expiry, though it does depend on Sui's history remaining available.* **The concession must travel with it**, per the binding dependency-language rule.

### 2. It sharpens what "C2PA fails all its goals" actually means, and we were overstating it

Our existing node says C2PA "fails every one of its own claimed and essential security goals." **That is the paper's headline and it is true as stated, but the mechanism is narrower than the phrasing suggests**, and a hostile reader will find the gap.

**Precisely:** the formal model *proves* strong agreement on the claim signature. **The failure is conditional and it is the certificate layer**, plus the timestamp binding. Saying "the cryptography fails" would be wrong, and the authors say the opposite: the cryptography is battle tested and the integration is not.

**Anyone quoting this in a room should be able to say which layer fails.** If we cannot, we are doing to them what Adobe did to the standard.

### 3. The AI-camera finding is a problem for us and it is not currently on any list

**Every modern phone applies computational photography before an image reaches storage.** The authors treat this as a limit on provenance systems generally: the output of a Pixel or iPhone camera already carries AI processing traces, which "makes it difficult to separate reality from fiction in the outputs of capture devices."

**Our claim is unaffected in the strict sense.** We anchor the exact stored bytes and assert origin and integrity, not that the bytes are an unprocessed sensor readout. **But we should be able to answer the question directly, because it will be asked**, and the honest answer is that we prove what the device stored, not what the sensor saw before the ISP touched it. **That distinction is not currently written anywhere in claim law and it probably should be.** Routed as an open question rather than asserted.

### 4. The disclosure trail is a model, and one vendor response is evidence for our position

**Google fixed finding 4 in about eight weeks.** C2PA fixed essentially nothing across 2.3 and 2.4. **An implementer moved; the standards body did not.** That is worth understanding rather than celebrating, and it bears on how much weight to put on standards-body alignment as a strategy.

### 5. The privacy tension is real and it cuts toward our design

Revocation checking under OCSP leaks which documents a verifier is checking, to the CA. The authors call the privacy justification insufficient: **"concern for privacy is no excuse for several of the engineering mistakes."** They recommend CRLs as the better privacy-security tradeoff.

**We have no certificate and therefore no revocation lookup, so this class of leak does not exist for us.** Client-side re-derivation with no backend is the same property from the other direction. **This is a genuine architectural advantage and it has not been stated in these terms anywhere in our material.**

### 6. Do not weaponise it, and the reason is now stronger

The caution on the parent node stands and this study reinforces it. **Their recommendations are for strengthening C2PA**, they say plainly they hope it succeeds, and they wrote the paper because the standard matters. **Using it as an attack would misrepresent the authors and would damage a standard whose success is good for our market.**

## Open questions

- **Krawetz's SEAL is named as a peer approach and we have no node on it.** Its author co-authored the demolition of C2PA, which makes his constructive alternative unusually worth reading. **Naming collision to manage: this is not Mysten's Seal.**
- **The RAND commentary "Overpromising on digital provenance and security" (2025)** is cited as the source establishing that C2PA's early ambitions were overstated. Not in the corpus.
- **Their artifact repository is on GitHub, anonymized in the preprint.** Is a deanonymized version published? It contains the CPSA models and the example assets.
- Has C2PA or Adobe responded publicly to the full study, as distinct from the whitepaper?
- **Does the June 2026 revision differ materially from the April version?** We read only the revised text.
- **Are Verifieddit and ProofMode Verify worth examining as validators?** They are the two non-Adobe tools the authors tested, and their disagreement is the evidence for SG4 failure.
- The formal model treats the claim signature abstractly. **Would the same CPSA approach applied to our anchor path find anything?** That is a real question for 1D's threat model rather than a rhetorical one.

## Child links to follow

- [[hackerfactor-seal-notary]], Krawetz's Secure Evidence Attribution Label, the named peer approach
- [[rand-overpromising-provenance]], the RAND commentary on overstated provenance claims
- [[krawetz-c2pa-trust-model-critique]], "C2PA's Worst Case Scenario," cited as reference 83. **Already in the corpus, and its later sections are unread**
- [[c2pa-formal-security-analysis-2026]], the whitepaper this study stands behind
- [[buchanan-c2pa-android-broken-2026]], the implementation-layer break
- [[numbers-protocol-architecture]] and [[starling-lab]], the distributed-ledger peers the paper names
