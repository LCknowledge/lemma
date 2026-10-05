---
node: krawetz-vida-dns-attestation
cluster: adversarial-analysis
themes: [anchor-vs-reach, capture-provenance, unforgeability-vs-surveillance, applied-stack, trust-in-function-not-org]
status: analyzed
title: "VIDA: The Simple Life (Krawetz, Hacker Factor, April 2024): the DNS-based alternative to C2PA, which settles that the Krawetz family proves WHO and never WHEN, and which beats us on verifier privacy while losing to us on durability"
author: "Neal Krawetz (Hacker Factor)"
url: https://hackerfactor.com/blog/index.php?/archives/1028-VIDA-The-Simple-Life.html
source_type: article
date_published: 2024-04-15
date_captured: 2026-09-11
epistemic_status: "**primary, read in full, obtained via a rendering browser after the site returned HTTP 403 to a direct fetcher.** ⚠ **No user agent was spoofed and no bot challenge was completed**, per the standing rule; the rendering browser is the sanctioned route. **Read directly and in full: the account of the December 2023 call with C2PA and CAI, the three proposed alternatives, the VIDA mechanism, the full point-by-point VIDA versus C2PA comparison, the standards-process section, and the reader comments.** ⚠ **The linked VIDA specification and GitHub sample code were NOT opened**, so nothing here describes the specification beyond what this post states. ⚠ **This is a self-description by the designer of VIDA, who is also C2PA's most prominent critic.** It is a primary source for what VIDA claims and is not an independent evaluation of whether it delivers."
relevance: "settles the open question of whether the Krawetz design family establishes signing time, which it does not. It also supplies a design that is cleaner than ours on verifier privacy and weaker than ours on durability, which is the sharpest pair of comparisons in the corpus."
parents: [krawetz-seal-alternative-design]
children: [vida-specification-github, iptc-digital-source-type]
cite_authors: Krawetz, N.
cite_year: 2024
cite_title: "VIDA: The simple life"
cite_container: The Hacker Factor Blog
cite_publisher: Hacker Factor
cite_type: web
cite_status: agent-verified
cite_provenance: external
---

# VIDA: The Simple Life

## Summary

**C2PA repeatedly asked Krawetz "do you have a better solution?" This is his answer.** VIDA, Verifiable Identity using Distributed Authentication, **is DKIM applied to media.** The signer puts a small metadata field in the file naming a domain; the public key lives in that domain's DNS; anyone can fetch the key and check the signature.

**He proposes three alternatives to C2PA in order: do nothing, use IPTC, or use VIDA.** ⭐ **The first is offered seriously and is the most interesting of the three.**

## Key claims (with quotes)

### 1. ⭐⭐⭐ VIDA proves WHO. It does not prove WHEN, and the post contains no timestamp mechanism at all

> *"unlike C2PA, VIDA doesn't claim to authenticate the contents or metadata. Instead, **VIDA authenticates the identity of the signer.** With VIDA, there is no misrepresenting what the cryptographic signature means."*

**Nothing in the mechanism, the comparison table or the next-steps section describes establishing a signing time.** ⭐ **The tracker's open question, whether the Krawetz family establishes time, is answered negatively from his own specification summary.**

### 2. ⭐⭐ An honesty-floor statement from our most-cited critic

**The sentence above is a deliberate narrowing of a claim to exactly what the mechanism supports**, and he makes it the headline distinction from C2PA. **He is doing to his own design what claim law requires us to do to ours.**

### 3. 🚨 Verifier privacy, where VIDA is cleaner than we are

> *"VIDA relies on DNS for hosting the public keys. It's completely decentralized. Moreover, **DNS uses a request-relay architecture, so the authoritative DNS provider never knows who is doing a lookup.** (Privacy!)"*

### 4. ⭐ And the durability problem, raised by a reader and not answered in the post

A commenter, Ben: *"DKIM works because the overwhelming majority of mail traffic only needs to be validated very early in its life... **Photos and documents, however, might need to be validated much later on in their life.** As a result, I could see issues arising where VIDA keys stored in DNS disappear as DNS records change and expire over time."*

He suggests multiple key locations and a signer-contact field as mitigations, *"to make VIDA more robust as a long (years to decades) term validation mechanism."*

### 5. The C2PA criticisms, restated compactly

**Revocation:** *"The C2PA specification explicitly ignores revocation. This is in direct violation of the X.509 standard that C2PA uses for certificates."*

**Tamper detection:** *"C2PA's specification permits excluding large chunks in the file from tamper detection and not all signatures are validated. For C2PA, this is by design, and not an exception."*

**Attribution:** a C2PA certificate *"is not linked to any particular author"*, so **"C2PA permits false attribution from indirect referencing."**

**Cost:** a signing certificate *"requires a fee-based certificate authority and costs around $230(USD) per year... cost-prohibitive for most small companies, hobbyists, and individuals. (And yet, forgeries are a $billion per year business. The fraudsters can afford to pay for 'authentication'.)"*

### 6. ⭐ The "do nothing" argument, which is the one worth taking seriously

> *"With C2PA, none of that changes; an investigator must still prove that the content or metadata is altered or misrepresented. However, now the investigator also needs to prove that C2PA's signature is untrustworthy... and the hundreds of big tech companies that claim C2PA works are 'wrong'. That is an uphill battle. **Not only does C2PA not provide a verifiable solution, it makes it harder for someone to convince non-technical people that a forgery is a forgery.**"*

### 7. Two structural observations about standards bodies

**ISO/JPEG was closed to him:** proposals require a member, and US membership comes via ANSI at *"at least $1,200 per year. Basically, I couldn't afford to propose my solution to their standards group."*

**And the IETF was not much better:** *"I honestly can't make heads or tails of the current RFC submission process."*

### 8. The December 2023 call, corroborating the all-Adobe finding

> *"100% of the C2PA and CAI representatives came from Adobe."* A follow-up was agreed and *"never scheduled."*

## Relevance to indelible

**All analysis in this section is 1G's.**

### ⭐⭐⭐ The cleanest comparison pair in the corpus, and one half of it is uncomfortable

**Blocker 24 records that we are not clean on verifier privacy: a client must read the chain from somewhere, and a default public RPC provider sees which anchor is queried.** ⚠ **VIDA is cleaner than us on exactly that axis, by architecture rather than by effort.** **DNS resolution is relayed through recursive resolvers, so the authoritative server does not learn who asked.** **We should stop implying that decentralized verification implies private verification, because here is a decentralized design that actually has the property and ours does not.**

⭐ **And the other half runs the other way, which is why the pair is worth having.** **VIDA's key lives in DNS, which is mutable and expires.** A commenter raised it and the post does not answer it. **Our anchor is a public append-only record; it does not lapse when someone forgets to renew a domain.** **The corpus already holds a hard 30-year expiry ceiling on every C2PA claim, and DNS key rot is the same class of problem in a different mechanism.**

⭐⭐ **So the honest formulation, which we can defend in either direction: VIDA is private and impermanent; our anchor is permanent and observable.** **Those are real tradeoffs between serious designs, and stating both is far stronger than claiming we win on both.**

### ⭐⭐ WHO versus WHEN is now confirmed from the designer's own account

**The corpus already records the clean distinction: SEAL proves WHO and cannot prove WHEN; our anchor proves WHEN and cannot prove WHO.** ⭐ **This node confirms it holds for VIDA too, which is SEAL's predecessor, from the designer's own comparison table rather than from our inference.** **The distinction is now sourced rather than asserted and S4 may use it.**

### ⚠ The "do nothing" argument is aimed at us as much as at C2PA

**His strongest point is that a flawed authentication layer makes a forgery harder to expose**, because an investigator must now also defeat the signature and the institutional weight behind it. ⚠ **That risk is not specific to C2PA. Any system that returns a favorable verdict on a record that is in fact misleading has it**, and ours returns a verdict.

⭐ **Our structural defense is real and should be stated in his terms:** our verdict is over a content hash and an anchoring time, and it makes no assertion about the scene, the author or the meaning. **A narrower claim is harder to lean on falsely.** ⚠ **It is not immunity.** **An adjuster who reads "verified" as "true" is the failure he is describing, and the corpus already records that absence and presence are both misread in practice.**

### The cost point is a market observation we should keep

**$230 per year per signer is a real barrier**, and he is right that fraudsters can afford it while hobbyists cannot. ⚠ **Our sponsorship-proxy model removes that barrier for the capturing user, which is a genuine advantage over certificate-based schemes.** **It also relocates a cost onto us, which the model already books as a gated line.**

## Open questions

1. **Does the VIDA specification define anything about time that this post omits?** ⛔ **The specification and GitHub sample were not opened.** **The negative finding here rests on a designer's own summary, which is strong but not the specification.**
2. ⭐ **Has VIDA been adopted by anyone?** Written April 2024, requesting volunteers. ⛔ **Adoption status unknown, and it bears directly on how seriously to treat it as an alternative.**
3. **What is the actual DNS-lapse rate for provenance-relevant domains over a decade?** ⚠ **This is a measurable question and nobody in the corpus has measured it.** **It is the quantitative form of our durability advantage.**
4. **Does our sponsorship proxy see which captures are anchored?** ⚠ **The privacy comparison above is only fair if we ask the same question of ourselves.** **Routed to 1D with the existing verifier-privacy input.**

## Child links to follow

- **vida-specification-github.** The specification and sample code. Open question 1. Forward reference: spawned but unwritten.
- **iptc-digital-source-type.** The IPTC metadata approach he prefers to C2PA, including the `trainedAlgorithmicMedia` and `digitalCapture` values, and his note that **Google has adopted IPTC rather than implementing C2PA.** ⭐ **That adoption claim is worth checking independently.** Forward reference: spawned but unwritten.
