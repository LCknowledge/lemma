---
node: brands-chaum-distance-bounding-1993
cluster: sensor-roots
themes: [threat-models, verification-rnd, capture-provenance, sensor-root-of-trust]
status: analyzed
title: "Distance-Bounding Protocols (Brands and Chaum, EUROCRYPT 1993): the primitive RF-6 names as its missing import, read to find out whether it imports, and it does not import cleanly"
author: "Stefan Brands and David Chaum (CWI Amsterdam and DigiCash)"
url: https://doi.org/10.1007/3-540-48285-7_30
source_type: paper
date_published: 1994-01-01
date_captured: 2026-09-11
epistemic_status: "**primary, peer-reviewed, read in full from the Springer open PDF** (link.springer.com/content/pdf/10.1007/3-540-48285-7_30.pdf, 737,282 bytes, extracted with pdftotext -layout at 5,998 words). ⚠ **It is an EXTENDED ABSTRACT and says so on its title page**, so it is the short form of the work rather than a full paper. **Read directly: the abstract, the introduction, the distance-bounding principle, the mafia-fraud treatment and its countermeasure reasoning, and the reference list.** ⚠ **The OCR of this scan is poor in places**, with mangled words and broken equations; **every quotation used here was checked as legible in context and no number was taken from a mangled passage.** ⚠ **NOT relied on: the detailed protocol constructions in Sections 3 and 4 and the wallets-with-observers material**, which the OCR renders unreliably."
relevance: "RF-6 names distance bounding as the missing import for its timing bound. This node establishes what the primitive actually provides and why it does not transfer to a non-interactive, after-the-fact capture-time claim without something else doing the work."
parents: [fisch-freund-naor-physical-zk-2014]
children: [desmedt-mafia-fraud-1988]
cite_authors: Brands, S., & Chaum, D.
cite_year: 1994
cite_title: Distance-bounding protocols
cite_container: Advances in Cryptology (EUROCRYPT '93), Lecture Notes in Computer Science 765
cite_publisher: Springer
cite_pages: 344-359
cite_doi: 10.1007/3-540-48285-7_30
cite_type: conference
cite_status: ratified
cite_provenance: external
---

# Distance-Bounding Protocols

## Summary

**A verifier learns an upper bound on how far away a prover physically is, by timing how fast it answers.** Single-bit challenge out, single-bit response back, repeated `k` times. **The speed of light does the rest.**

**The attack it defeats is the relay:** a fraudulent pair sitting between an honest prover and an honest verifier, passing messages through, so that the verifier authenticates someone who is not there.

## Key claims (with quotes)

### 1. The principle, and why it is practical

> *"The essential element of a distance-bounding protocol is quite simple. It consists of a single-bit challenge and rapid single-bit response... Each bit of the prover P is to be sent out immediately after receiving a bit from the verifier V. The delay time for responses enables V to compute an upper-bound on the distance."*

**The physical constant is the whole argument:** *"today's electronics can easily handle timings of a few nanoseconds, and light can only travel about 30cm during one nanosecond. For instance, even the timing between two consecutive periods of a 50 MHz clock allows light to travel only three meters and back."*

### 2. The mafia fraud, described exactly

> *"In effect, P and V act as a single transparent entity, sitting in the middle between P and V. This enables the fraudulent party to identify himself to V as being P, without any of P and V noticing the fraud."*

**The stated purpose in the abstract is an access-control scenario:** *"when a person conducts a cryptographic identification protocol at an entrance to a building, the access control computer in the building would like to be ensured that the person giving the responses is no more than a few meters away."*

### 3. It also binds a prover who holds the legitimate keys

The paper covers *"frauds in which a party having access to the secret keys convinces a verifying party that he is within a certain distance whereas he is not"*, and merges that protocol with the mafia-fraud one.

⭐ **That second case is the interesting one for us:** the adversary is not an impostor, it is the legitimate key holder lying about where it is. **Possession of the correct key is not the property being tested.**

## Relevance to indelible

**All analysis in this section is 1G's.**

### ⚠ RF-6 names this as its missing import. It does not import cleanly, and saying why is the value of reading it

**RF-6's hard half is proving a capture happened BEFORE a given instant.** The cheap half, proving it happened after, is solved by folding a public beacon or recent block hash into the content hash. **RF-6 records that narrowing the upper bound "needs distance bounding or a bounded response window."**

**Three properties of distance bounding have to hold for that import to work, and two of them fail.**

1. ⚠ **It is interactive and real-time.** A verifier must be present, issuing challenges and timing responses at nanosecond resolution, **while the event is happening.** **Nobody is present when a claimant photographs a roof**, and the verification happens days or months later.
2. ⚠ **It bounds a distance, not a time.** The quantity recovered is `distance ≤ c × delay / 2`. **Getting a time bound out of it requires the verifier's clock to be the reference**, which reintroduces a trusted clock, the same dependency [[valente-cardenas-visual-challenges]] carries when it assumes the verifier obtains time from a trusted source.
3. ⭐ **The third property does transfer, and it is the useful one.** The security comes from a physical constant the adversary cannot negotiate with. **An adversary can forge a signature, borrow a key or root a phone, and cannot make light faster.** **That is the right shape for RF-6, and it is why the frontier points here.**

⭐ **So the honest statement for RF-6 is narrower than "import distance bounding": distance bounding shows that a bounded-response-window argument CAN rest on physics rather than on trust, and it does so only in an interactive setting we do not have.** ⚠ **Anyone writing RF-6 should not imply the primitive is available off the shelf for our case.**

### ⭐ The key-holder fraud is the more relevant half and RF-6 does not currently mention it

**Brands and Chaum handle an adversary who holds the legitimate secret key and lies about position.** ⚠ **That is structurally our adversary: the claimant's device may hold entirely valid keys and still be lying about when and where.** **Escalation 20 is the same shape one level down: a rooted device asks a genuine key to sign a false thing.**

⭐ **The lesson generalizes cleanly and is worth carrying into the threat-model mapping: authenticating the key is not authenticating the claim.** **Distance bounding exists because the field learned that in 1993.**

### What it does not touch

**Nothing here bears on the anchor tier**, and nothing bears on scene authenticity. ⚠ **It is about a live interaction between two parties, and a capture is not one.**

## Open questions

1. **Is there a non-interactive analogue of distance bounding?** ⭐ **That is precisely RF-6's hard half restated in the vocabulary of this literature**, and it is a better way to ask the question than RF-6 currently does. ⛔ **This corpus does not know the answer.**
2. **What has thirty years of distance-bounding work produced?** This is the 1993 origin. ⚠ **The field has continued and none of it is in this corpus.** **Relay attacks and their countermeasures are a live area in contactless payments and keyless entry.**
3. **Desmedt 1988, the origin of the mafia fraud**, is cited here and not captured. **It names the failure mode that motivates the whole primitive.**

## Child links to follow

- **desmedt-mafia-fraud-1988**, Desmedt, *"Major security problems with the unforgeable (Feige)-Fiat-Shamir proofs of identity and how to overcome them,"* SecuriCom '88. Forward reference: spawned but unwritten.
- ⭐ **Modern distance-bounding literature, 1993 to present.** Open question 2. **Not yet a tracker row.**
