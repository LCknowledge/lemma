---
node: datatrails-cai-showcase-2023
cluster: competitive-landscape
themes: [capture-provenance, anchor-vs-reach, decentralized-substrate, trust-in-function-not-org, indelible-positioning, threat-models, applied-stack]
status: analyzed
title: "CAI Community Showcase: DataTrails, BNB Chain, Leica Camera AG (28 November 2023)"
author: "Colleen Boothby (host, CAI); John Gater (DataTrails); Tomas Vora (BNB Chain); Niko Kaiser (Leica Camera AG)"
url: https://contentauthenticity.org/blog/community-showcase-datatrails-bnbchain-leica
source_type: video
date_published: 2023-11-28
date_captured: 2026-09-10
cite_authors: Content Authenticity Initiative
cite_year: 2023
cite_date: 2023, November 28
cite_title: "CAI Community Showcase: DataTrails, BNB Chain, Leica Camera AG"
cite_container: Content Authenticity Initiative
cite_type: video
cite_status: agent-verified
epistemic_status: "primary, **the full ~60-minute session transcript, supplied by the C.I.C. after `support.datatrails.ai` refused both the browser and the fetcher.** ⚠ **It is an auto-generated captions transcript and the transcription is visibly imperfect**: it renders C2PA as 'ctpa', CAI as 'caii', Merkle as 'Merkel', provenance as 'providance' and BNB Chain as 'B&B train'. **Substance is reliable; exact wording is not.** Quotations below are given as transcribed with obvious speech-recognition errors corrected in square brackets, and **no quotation here should be reproduced externally without checking it against the recording.** Speaker names are as announced and their spellings are unverified."
relevance: "DataTrails is architecturally the closest thing to us inside the C2PA ecosystem: Merkle trees committed to immutable ledgers, positioned as a complement to content credentials rather than a replacement. Their public justification for why a ledger is needed alongside signed metadata is very close to ours, stated at C2PA's own event two years before we said it."
parents: [c2pa-content-credentials, krawetz-seal-alternative-design]
children: []
---

# The CAI showcase where a member demonstrated stripping and re-signing, and then explained why you need a ledger

## Summary

**At the Content Authenticity Initiative's own Community Showcase, a CAI member demonstrated live that content credentials can be stripped with a copy-paste and that a bad actor can then sign their own.** The result: two images, both validating, with competing claims.

**DataTrails' answer is a Merkle-tree-backed immutable ledger, positioned explicitly as complementary.** John Gater: *"this isn't replacing or changing or denigrating what's in the content credentials, this is a separate tool that's doing a separate job."*

**Three things make this the most useful single source on ledger-anchored provenance in the corpus.** Their architecture is ours. Their argument for why it is needed is ours. **And Krawetz's volume objection was asked from the audience, live, and answered.**

## Key claims (with quotes)

### The demonstration, roughly 16:35 to 17:35

Having added credentials to an image with `c2patool` and shown them validating at the CAI verify site, Gater strips them by taking a copy in macOS Preview:

> "the additional thing that worries people though is that it's relatively easy to avoid this metadata with a bad actor, and unfortunately **it's as easy as just taking a copy**."

> "a bad person comes along, they like that... **so I'm going to strip the credentials off. It's gone. It's as simple as that.** Worse than that, what they're now going to do is say, well I kind of like owning this picture, **so I'm going to make my own credentials, and it's as simple as that.**"

> "now what you have is **an honest image which has credentials which works, and you've also got a misappropriated image that has different credentials that also work.**"

**Then the correction the tracker item did not anticipate:**

> "it's very important to stress **this isn't replacing or changing or denigrating what's in the content credentials. This is a separate tool that's doing a separate job.**"

### ⭐⭐⭐ Their architecture, and it is ours

> "what we do is allow you to create event records that track all of these events, we then assemble them into a coherent life history, provenance if you like, for the asset... and then crucially **commit it to immutable tamper evident ledgers using fancy data structures like Merkle trees, the sort of things that underpin the proof systems of blockchains.**"

**And on presenting an inclusion proof without requiring the verifier to run anything:**

> "in the IETF work that we're doing we're also looking at ways of **standardizing ways of presenting these kinds of things into a receipt that you can take to prove things without having to actually know everything or subscribe to every single service.**"

Gater is introduced as **co-chair of the IETF Supply Chain Integrity, Transparency and Trust group** (SCITT).

### ⭐⭐⭐ Why a ledger, in his words, which is our argument

> "content credentials are signed and that's great **until something goes wrong with any of your trust assumptions there, which can be anything from expiring PKI certificates to mistakes that aren't journaled.**"

> "there's also a practical issue with any sort of embedded metadata type thing, that **you've only got the last version to look at.**"

> "content credentials do a great job of doing the ingredients **assuming that the tools and the people you're dealing with are completely honest.**"

> "this idea of **competing authentic versions**, you can't do that by comparing two completely different files that have completely different origin **that don't have some stake against them.**"

> "what it gives you is a way of **looking back in time**... to say, well I've got these two things in my hand and they look completely legitimate, **now how do I look back and say which of them has more legitimacy, which has more history, which has more transparency, which one was created first**, which isn't an answer on its own, before anybody jumps in."

### The complementarity, stated as three different proofs

> "they're proving different things. **One proves who you are, one proves what you did, and the other proves who witnessed to that.** That's the whole point of provenance."

### Their threat vocabulary

> "we can fight back against those sort of unified threats of **backdating, shredding, repudiation** and so on."

> "**time starts to erode trust**... things happen, **keys get lost**, mistakes are made, sometimes **businesses are sold** in a way that you don't like, and that really means that **your security assumptions hold up less and less over time.**"

### ⭐⭐ The volume objection, asked live from the audience

The host reads a question from a viewer named **"Neil"**:

> "**C2PA permits millions of simultaneous users. Blockchain tech cannot handle the volume. How does BNB Chain expect to handle extremely high volume?**"

**Answered by BNB Chain rather than DataTrails:**

> "blockchain can scale as well, but the key here is that **we are not asking for C2PA to run on top of blockchain.** We are looking at BNB Greenfield as an **extending technology**... **I don't know if every image that's protected by credentials needs to be stored on Greenfield.**"

### Leica's implementation numbers

> "we looked at it first at a **software-only solution** where signing images took at the beginning **10 seconds for a JPEG and 40 seconds for a DNG**."

They moved to a secure chipset, reaching "**below a second or half a second**." **Every camera gets its own certificate at the end of the production line**, and the private key lives in the secure chipset.

> "we actively decided that we will **not** have content credentials via firmware update, because we believe the hardware component will definitely make it significantly more secure."

**Content credentials are a menu item the user can turn on or off.**

### Ecosystem facts recorded in passing

**C2PA specification 1.4 released 27 November 2023**, the day before: more text and document formats, manifests in fonts, and **compressed manifests to reduce file size**. **CAI membership "over 2,000 members."** **Smart Frame has signed over 130,000 images**, with Manchester City and New Zealand Rugby, using "official certificates provided by the clubs."

## Relevance to indelible

### 1. ⭐⭐⭐ Their architecture is ours, and they are inside C2PA rather than outside it

**Merkle trees committed to an immutable ledger, with the ledger proving existence and ordering while the credentials carry the descriptive claims.** That is our anchor tier and our reach tier, split the same way, by a company that has been doing it since before we existed.

**Two things follow and they point in opposite directions.**

**Reassuring:** an independent team with deep credentials, working inside the standards body, **arrived at the same split.** Their justification is close enough to ours to be uncomfortable in a good way: expiring PKI, only-the-last-version, competing authentic versions, and **"which one was created first."**

**Sobering:** we are not first to the architecture, and this is the third independent instance now recorded, after Attestiv's 2018 patent family and the Birthmark Standard. **`SPRINT_STATUS` escalation 18 already forbids claiming novelty for the combination. This confirms it from a fourth direction, at C2PA's own event, on video, in 2023.**

### 2. ⭐⭐ "Which one was created first" is our claim, and he flags its limit in the same breath

> "which one was created first, **which isn't an answer on its own, before anybody jumps in**"

**That is the honesty floor, applied by a competitor to his own product, live.** Existence and ordering do not settle which of two files is legitimate; they only give you something a claim can be anchored against.

**We should be at least as careful.** It is a good model for how our own verdict language should sound.

### 3. ⭐⭐ Krawetz's volume objection is two years older than we thought, and it was answered

**The "Neil" who asked it is very probably Neal Krawetz**, whose SEAL comparison document carries the identical argument: *"there is no blockchain solution that could handle the volume."* He was engaging with the C2PA community in this period, and the phrasing matches.

**The answer given was the right shape and it was not DataTrails' to give.** BNB Chain replied that the ledger is an **extending technology**, not a substrate for every image.

**Our answer is stronger and more specific than either.** Merkle batching means one root over many captures, and our own enterprise model prices it: **year-3 gas of $1.7M per-capture versus $17K batched**, with a single capture still independently verifiable by publishing its proof path. **DataTrails is already doing exactly this, which is evidence the approach works at commercial scale rather than only in our spreadsheet.**

### 4. ⭐⭐ IETF SCITT receipts may be the interoperability path we have not considered

**Gater co-chairs the IETF Supply Chain Integrity, Transparency and Trust group**, and describes standardizing **"a receipt that you can take to prove things without having to actually know everything or subscribe to every single service."**

**That is a standardized inclusion proof**, and it is precisely the artifact a Merkle-batched anchor needs in order to be verified by a stranger who does not run our software.

**This is a genuinely new thread for us.** Our verification story is client-side re-derivation against the chain. **A standard receipt format would let a carrier's existing tooling consume our proof without integrating with us at all**, which is the single biggest adoption objection we face. **Routed to EE and 1B as a design input, and queued for reading. `veracity` may also care, since a standard is exactly what a certification mark attaches to.**

### 5. The Leica numbers are a useful hardware datum

**Software-only signing: 10 seconds per JPEG, 40 per DNG. Hardware chipset: under half a second.** That is a concrete, vendor-stated measure of what secure-element signing costs without dedicated silicon, and it bears on RF-3's user-experience half.

**And note what Leica refused: content credentials by firmware update, on security grounds.** A manufacturer declining to ship provenance in software because software is not secure enough is worth remembering, given what Buchanan later did to the hardware version.

### 6. What must not be taken from this

**This is a vendor showcase hosted by the standards body those vendors belong to.** Every claim is self-reported, nothing is audited, and the demonstration was designed to make DataTrails' product necessary.

**The stripping demonstration is nonetheless real and unremarkable**, it is the same metadata-stripping our corpus documents from four other directions. **The notable thing is not that it works, but that it was shown at CAI's own event by a CAI member.**

## Open questions

- **Confirm "Neil" is Neal Krawetz.** If it is, his volume objection is documented as raised to the C2PA community in November 2023 and answered, which changes how we describe the state of that argument. **Checkable in the recording and in his own writing.**
- **⭐ IETF SCITT: what is the receipt format, what is its status, and does it fit a Sui-anchored Merkle proof?** **The highest-value follow-on from this node.**
- **What ledger does DataTrails actually commit to?** The transcript says "immutable tamper evident ledgers" and "the sort of things that underpin the proof systems of blockchains," which is deliberately non-specific. **Public chain, permissioned, or their own?**
- **Is DataTrails still operating, and in what market?** This is from 2023. **They are the closest architectural peer we have found and we know nothing current about them.**
- **Does DataTrails address time binding**, given Gater names expiring PKI as the failure a ledger fixes?
- **The C2PA 1.4 compressed-manifest feature**, and whether it changed stripping or size behaviour.

## Sources referenced in this node

```refs
- key: ietf-scitt-wg
  authors: Internet Engineering Task Force
  title: Supply Chain Integrity, Transparency and Trust (SCITT) working group
  type: standard
  status: unverified
- key: c2pa-spec-1-4
  authors: Coalition for Content Provenance and Authenticity
  year: 2023
  date: 2023, November 27
  title: C2PA technical specification version 1.4
  type: standard
  status: unverified
```

## Child links to follow

- **IETF SCITT working group and its receipt format**, the most valuable branch here
- DataTrails' current product and market position, 2026
- Smart Frame, 130,000 signed images with club-issued certificates
- [[krawetz-seal-alternative-design]], whose volume objection appears here two years earlier
- [[krawetz-save-the-date-backdating]], whose expiring-certificate problem Gater names in 2023
