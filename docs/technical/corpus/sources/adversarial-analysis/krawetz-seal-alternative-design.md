---
node: krawetz-seal-alternative-design
cluster: adversarial-analysis
themes: [capture-provenance, anchor-vs-reach, decentralized-substrate, trust-in-function-not-org, indelible-positioning, threat-models]
status: analyzed
title: "SEAL: Secure Evidence Attribution Label (Neal Krawetz / Hacker Factor)"
author: "Neal Krawetz (Hacker Factor)"
url: https://github.com/hackerfactor/SEAL
source_type: org-site
date_published: unknown
date_captured: 2026-09-10
cite_authors: Krawetz, N.
cite_year: n.d.
cite_title: "SEAL: Secure Evidence Attribution Label"
cite_container: GitHub
cite_type: webpage
cite_status: agent-verified
epistemic_status: "primary, **the project's own README and COMPARISON.md read via raw GitHub.** ⚠ **Partial: the README's file-embedding mechanics and its behaviour on DNS key rotation did not surface in what was returned, and the linked specification documents are unread.** No date appears on the repository landing page, so `cite_year` is `n.d.` pending a look at the release history. **The feature-comparison table is the author's own and is written to favour his design**, as any such table is; his factual claims about C2PA are consistent with the rest of this cluster, his claims about blockchain are argued below rather than accepted."
relevance: "our most load-bearing critic built his own alternative, and its COMPARISON document contains a direct, specific argument that no blockchain solution can carry media-provenance volume. That is an attack on our architecture, we independently discovered the same constraint in our own enterprise model, and we have an answer he does not appear to consider."
parents: [krawetz-c2pa-trust-model-critique, krawetz-c2pa-untrusted-certificates]
children: []
---

# SEAL: what the critic built instead, and his argument against us

> **⚠ NAMING COLLISION, and it is one we will trip over. This SEAL is Neal Krawetz's Secure Evidence Attribution Label. It is NOT Mysten Labs' Seal, the identity-based encryption product that is IN OUR OWN STACK** and that claim law describes as "on by default" for sovereign mode. **Two unrelated things, one word, and one of them is ours.** Anyone writing about either must disambiguate on first use: **"Krawetz's SEAL" and "Mysten Seal."**

> **Filing note.** Discovered on the Krawetz thread and filed in `adversarial-analysis` with the rest of it, though its substance is an alternative design rather than an attack. **The attack is inside it**, in the COMPARISON document, and it is aimed at ledger anchoring generally.

## Summary

**Neal Krawetz, whose C2PA critique this corpus leans on more heavily than any other single source, has built and published his own alternative.** SEAL signs the bytes of a file and **stores public keys in DNS**, explicitly modelled on DKIM for email. **No certificate authority. No blockchain.** Signatures under 500 bytes, free, WTFPL licensed.

**Two things make this the most important item on the current board.** It is an independent design by a serious critic that **lands on several of our own principles** without any contact with us. And **its comparison document argues directly that no blockchain can carry this volume**, which is a challenge to our architecture that must be answered rather than sidestepped.

## Key claims (with quotes)

### What SEAL is

> "An open solution for assigning attribution with authentication to media."

**Stated design goals:** attribution, validation, authentication, provenance support, notarization, nonrepudiation, **decentralization**, privacy, **revocation**, compact signatures "typically under 500 bytes," and no cost.

**The mechanism, by analogy:** "DKIM: DomainKeys Identified Mail [RFC6376] uses a public/private key pair to digitally sign the email message... **SEAL applies DKIM to any file format (media), rather than being restricted to only email.**"

**Keys live in DNS.** No certificate authority, no ledger. Privacy comes from request relaying and caching.

**Revocation:** "If a private key is compromised, it can be revoked by updating the DNS entry."

### ⭐ What SEAL refuses to claim, and it is our honesty floor in someone else's words

> "**Content Verification: The visual, audio, textual, and existing metadata content is not validated by SEAL.**"

> "**Historical Information: The pedigree of the file, such as the included components or versions, are not recorded by SEAL.**"

The system "does not validate visual, audio, or textual content, only preventing tampering after signing and ensuring signatures aren't falsely attributed."

### 🚨 His argument against blockchain, quoted in full because it is aimed at us

> "**On any given day, Facebook, Instagram, Google, and other large providers handle millions of photos, videos, documents, and other kinds of media. If every file was digitally signed, then there is no blockchain solution that could handle the volume.**"

Alongside it: **cost per transaction**, **impractical growth timelines for validation**, and **the risk of storing illegal content within the chain itself.**

### His criticisms of C2PA, which sharpen ones we already hold

> despite corporate backing, "C2PA _attempts_ to address many design goals, but currently _fails_ to resolve any of them."

> "**the signature does not cover the entire file's contents, permitting undetectable tampering**"

> "**the X.509 signing certificates are not tied to any domain, so a forgery can include an X.509 signing certificate with false attribution**"

**From his comparison table:** SEAL "validates all bytes in the file, preventing tampering" while C2PA signatures "often exclude the entire C2PA manifest." Cost: SEAL free, C2PA **"$250 (USD) per year."** Size: SEAL under 500 bytes, C2PA **"over 10,000 bytes."**

## Relevance to indelible

### 1. 🚨 The volume argument is aimed at us, it is correct on its face, and we already solved it

**This must not be waved away.** A domain expert states flatly that no blockchain can carry per-file media signing at platform volume.

**He is right about the naive design, and we know because we proved it against our own numbers.** The enterprise model found that year-3 enterprise capture is roughly **35x insurance per customer, 70 million captures**, and that **82 percent of per-capture gas is on-chain storage for the retained record**. Per-capture anchoring gives year-3 gas of **$1,705,561 and an 83.3 percent gross margin.** **One Merkle root over 100 captures gives $17,056 and 93.9 percent.**

**So the honest position is: the objection is real, we found it independently from the cost side rather than the architecture side, and batching answers it.** A single capture still verifies independently by publishing its proof path, so the claim is unchanged.

**What is genuinely open, and worth saying plainly:** batching answers volume and cost. **It does not answer his third objection**, that a public chain can be made to carry illegal content. **Our chain holds only hashes and Walrus holds the content**, so the objection does not land the way it lands on chains that store payloads, but "we store the content somewhere else" is a real answer only if the somewhere else has its own answer. **That is a question for 1C and the C.I.C., not something to assert past.**

**And one place he is simply not describing us:** SEAL is built for platform-scale signing of every file everywhere. **We are a deepfake prevention company for insurance carriers**, with 133 customers and roughly 2 million captures at month 36. **His volume is three orders of magnitude past our beachhead.** Scope is a legitimate answer, and it is the honest one, but it only holds while we stay in scope.

### 2. ⭐⭐ SEAL and our anchor tier prove different things, and neither is a substitute

**This is the clean distinction and it should go in the differentiation material.**

| | What it establishes | What it cannot |
|---|---|---|
| **SEAL** | **Who** signed this, tied to a domain the signer controls, and that the bytes are unchanged since | **When.** DNS holds a key, not a time. |
| **Our anchor** | **When** these bytes existed, and that they are unchanged since | **Who.** A hash on a ledger names nobody. |

**SEAL cannot establish when a signature was made.** A domain owner in possession of their own key can sign a file at any time and present it as signed earlier; nothing in DNS records the moment. **Our anchor cannot establish who captured anything**, which is exactly what claim law already says and what the identity vein (blocker 17) exists to address separately.

**They are complementary, and saying so is stronger than competing.** A record that is both attributed and timestamped is better than either alone, and **SEAL is WTFPL licensed**, which means nothing prevents interoperating with it.

### 3. His revocation feature is the Nikon failure with the serial numbers filed off

> "If a private key is compromised, it can be revoked by updating the DNS entry."

**Revocation in DNS is mutable state controlled by one party.** When Nikon revoked every certificate it had ever issued, every photograph bound to those certificates failed with them. **A domain that lapses, is sold, or has its DNS record removed takes every past SEAL signature with it.**

**That is the precise asymmetry claim law already articulates:** an assertion can be revoked by the party who made it, while a record can only be lost, and a record can be mirrored by anyone while standing-to-vouch cannot. **SEAL is standing-to-vouch, distributed over DNS instead of over a CA.** It is a genuine improvement on X.509 and it does not change the category.

**Say it carefully and without triumph.** Krawetz would likely answer that revocability is a feature and that permanence is a liability when a key is compromised. **He would be right about the key and wrong about the record**, and that is a real design disagreement worth stating as one.

### 4. Where he independently lands on our principles

**Signs all the bytes.** SEAL "validates all bytes in the file"; our content hash is "computed over the exact stored bytes." **His C2PA criticism, that the signature does not cover the whole file, is a criticism we are immune to by construction.**

**Refuses content truth.** His two stated limitations are our honesty floor almost word for word.

**No certificate authority, decentralized by design, free to validate.** Three of our four stated differentiators, reached by a different route.

**That convergence is worth more to us than a disagreement would be.** When a hostile expert designing from scratch arrives at byte-coverage, decentralization and a refusal to claim content truth, **it is evidence those choices are correct rather than merely ours.**

### 5. The cost and size figures are usable competitive facts

**C2PA at "$250 (USD) per year"** per signing certificate and **"over 10,000 bytes"** per manifest, against SEAL's free and sub-500 bytes. **These are his figures and need verification against C2PA's own materials before use**, but if they hold they bear directly on the adoption argument and on the participation-gated criticism already recorded in the Krawetz governance node.

## Open questions

- **⚠ How is the SEAL record embedded in the file, and does it survive re-encoding or metadata stripping?** **Not answered in what was returned, and it is the question that decides whether SEAL is anchor tier or reach tier by our own doctrine.** If the label lives in metadata, Magnet's "the chain is broken and cannot be repaired" applies to it exactly as it applies to C2PA.
- **What happens to existing signatures when a DNS key is rotated or the domain lapses?** The README addresses compromise but not expiry, and this is the durability question.
- **Does SEAL timestamp at all?** If it does, by what authority, and does that reintroduce a trusted third party?
- **Is SEAL deployed anywhere, by anyone other than its author?** A design with no adopters is a design, not a competitor.
- **Verify the $250/year and 10,000-byte C2PA figures** against C2PA's own materials. Tracker item 94, the C2PA Certificate Policy, is the place to check the fee.
- **Has Krawetz ever addressed Merkle batching** as an answer to his volume objection? If he has and rejects it, we need his reasoning. **If he has not, our answer stands unchallenged and we should not assume it is unknown to him.**

## Sources referenced in this node

```refs
- key: rfc6376-dkim
  authors: Crocker, D., Hansen, T., & Kucherawy, M.
  year: 2011
  title: DomainKeys Identified Mail (DKIM) Signatures
  identifier: RFC 6376
  publisher: Internet Engineering Task Force
  type: standard
  status: unverified
  url: https://datatracker.ietf.org/doc/html/rfc6376
```

## Child links to follow

- The SEAL specification documents linked from the README, unread
- SEAL's file-embedding mechanics, which decide the anchor-versus-reach question
- Any deployment of SEAL outside its author's own tooling
- [[krawetz-c2pa-trust-model-critique]] and [[krawetz-c2pa-untrusted-certificates]], the critique this design answers
- [[magnet-forensics-c2pa-position]], whose "chain is broken and cannot be repaired" may apply to SEAL too
