---
node: durable-content-credentials
cluster: competitive-landscape
themes: [capture-provenance, anchor-vs-reach, indelible-positioning, trust-in-function-not-org, unforgeability-vs-surveillance, applied-stack, verification-rnd, model-supply-chain]
status: analyzed
title: "Durable Content Credentials: C2PA's answer to metadata stripping, via watermarking, fingerprinting and a manifest database"
author: "Content Authenticity Initiative / Adobe (open-source documentation); John Collomosse et al."
url: https://opensource.contentauthenticity.org/docs/durable-cr/
source_type: org-site
date_published: 2026-09-09
date_captured: 2026-09-09
epistemic_status: "**primary implementation documentation, read in full** from the Content Authenticity Initiative's open-source docs. **⚠ The underlying academic paper was NOT read**: Collomosse et al., *'To Authenticity, and Beyond! Building Safe and Fair Generative AI Upon the Three Pillars of Provenance,'* IEEE Computer Graphics and Applications. *(Note the tracker described item 33 by a different working title; this is the actual one.)* The CAI 'three pillars' blog post and Adobe's TrustMark documentation were also not read. **So this node covers what the mechanism IS, from its implementers, and not its measured performance, which nobody here has seen.**"
relevance: this is the incumbent's answer to the single failure mode our reach argument rests on, so it deserved a direct read rather than an assumption. The finding is that the answer works by relocating the manifest into an online database and recovering it probabilistically, which validates our architectural instinct and inverts our trust model at the same time.
parents: [openai-content-provenance-2026]
children: []
cite_authors: Content Authenticity Initiative
cite_title: Durable content credentials
cite_publisher: Adobe
cite_type: webpage
cite_status: ratified
cite_archived: "https://web.archive.org/web/20260917012514/https://opensource.contentauthenticity.org/docs/durable-cr/"
cite_archived_date: 2026-09-17
cite_provenance: external
---

# Durable Content Credentials

## Summary

**Our central argument about the incumbent is that platforms strip C2PA manifests, so the provenance simply disappears.** That argument is sound and is confirmed by OpenAI, Verisk and Krawetz independently.

**C2PA has an answer, and this is it.** Durable Content Credentials add two recovery mechanisms alongside the manifest, so that a stripped file can be matched back to its provenance.

**The mechanism is worth understanding precisely, because it does something architecturally significant: it takes the proof off the file and puts it in a database.**

## Key claims (with quotes)

### What it is

> "Durable Content Credentials is a concept that helps content provenance to **persist across content platforms** by using C2PA manifest data in conjunction with" invisible watermarks and fingerprints.

**Two mechanisms sit alongside the manifest:**

- **Invisible watermarks**, "**actively inserted** into the content"
- **Content fingerprints**, "**passively computed** from the content"

### ⚠ How recovery actually works, and this is the load-bearing sentence

> "Platforms that host media assets might remove C2PA manifest data... **If a copy of the manifest data is stored in an online database, you can use a watermark or a fingerprint to find it again.**"

> "Combining both watermarks and fingerprints further improves the robustness."

**So the recovery path is: compute or extract an identifier from the file, query a remote database, retrieve the manifest that was stored there.**

### What the documentation does not say

**No limitations. No failure modes. No accuracy figures. No false-match rate.** The page refers only to the C2PA specification's requirement for "approved Watermarking and fingerprinting algorithms" without naming constraints or edge cases.

**For a mechanism whose entire job is probabilistic recovery, that absence is notable.**

## Relevance to indelible

### 1. They reached our architectural conclusion, and then chose the opposite trust model

**This is the most important thing in the node.**

**We separate the proof from the file.** The hash of the exact stored bytes is published to a public ledger; the file can lose everything and the proof still resolves. Our own OpenAI node states it in those words.

**Durable Content Credentials separate the proof from the file too.** The manifest is copied into an online database and recovered by lookup.

**Two organisations, working independently, concluded that provenance attached to a file does not survive contact with the internet.** That is strong convergent evidence that the diagnosis is right, and it is worth conceding generously: **C2PA is not ignoring the stripping problem, they have engineered against it.**

**Where it diverges is the whole argument.** Their recovered proof lives in **"an online database"** run by somebody, reachable by permission, with an operator who can lose it, gate it, change it or be compelled about it. **Ours lives in a public record anyone can read and anyone can mirror.**

**The line, and it needs no attack in it:** *we agree with them that the proof cannot ride on the file. We disagree about who should hold it.*

### 2. It is exactly the trust-relocation pattern, and it is the clearest instance yet

**Per the C.I.C.'s 9 September observation recorded on the tracker:** these systems replace institutional trust with cryptographic trust and then quietly reintroduce a single institution underneath it.

**Durable Content Credentials is that pattern in its purest form.** The stated purpose is to make provenance survive without depending on any one platform. **The mechanism is a database.**

### 3. Recovery is probabilistic, and by our own taxonomy that is reach tier

**A watermark match or a perceptual fingerprint match is a similarity judgement with an operating point, not byte identity.** By ADR-008, that is precisely the robust layer, which we cap at "likely" and never allow to produce VERIFIED.

**Whether C2PA grades a recovered credential differently from an intact one is unknown to us and is the sharpest open question here.** If a recovered manifest is presented to a user with the same confidence as an unstripped one, **that is the anchor-versus-reach collapse our verdict ladder exists to prevent**, appearing in the incumbent standard.

**Do not assert that it is.** We have not tested it and the documentation does not say.

### 4. ⚠ The watermarking pillar is the fragile one, and we have the citation

**[[editing-away-the-evidence-watermarking]] records the asymmetry, and it is the one durable idea in an otherwise unusable paper: a watermark's amplitude is bounded by imperceptibility, while an editor's perturbation is not.** Diffusion-based editing degrades watermarks incidentally, without any adversary trying.

**Adobe's TrustMark is named in that paper's own test list.** So the pillar C2PA leans on for stripped-file recovery is the pillar the literature says generative editing erodes.

**The honest framing, and it cuts at us too:** their watermark degrades gracefully into an unreliable match, while **our hash fails loudly and completely on any change at all.** **Neither is "better." Theirs answers a broader question approximately; ours answers a narrower one exactly.** That table already exists in the watermarking node and should be reused rather than re-argued.

### 5. Verification in this architecture is an observed act, and durable CC adds the strongest instance

**Definition, because this corpus has used the phrase loosely and it needs pinning down.** A **verification-time disclosure** is a mechanism by which, at the moment someone checks whether an asset is authentic, a third party learns the check happened. **It matters because checking is often adversarial**: a special investigations unit examining a suspicious claim does not want the submitter to learn of the examination.

**Four such disclosures now sit in this corpus, and they are not equivalent.** *(Corrected 9 September at C.I.C. direction; an earlier version of this node counted three and treated them as equal.)*

| Disclosure | Who learns | What they learn | Strength |
|---|---|---|---|
| **Remote sidecar manifest** | Whoever hosts the manifest | Date, time, IP, user agent, **and which specific file** | **Strong, per-file** |
| **Durable CC manifest lookup** | Whoever runs the database | That provenance is being recovered **for a specific asset** | **Strong, per-file** |
| **OCSP revocation check** | The OCSP responder | **Which certificate** is being checked. UMBC state the spec's choice of OCSP over CRLs "compromises privacy" | Moderate, per-certificate |
| **Trust-list download** | Adobe and CAI | That an application is validating **something**, and how often | **Weak, aggregate only** |

**Two disciplines, both required.**

**None of this is designed surveillance.** Sidecars exist to cut file size, trust lists to distribute certificate governance, databases to survive stripping, OCSP to check revocation. **The pattern is a side effect, and per the standing rule the structural point lands without an accusation of intent.**

**And we are not clean here.** Our verification is client-side re-derivation with no service of ours in the path, which is true. **But a client must read the chain from somewhere, and if it defaults to a public RPC provider, that provider sees which anchor is queried.** That is a per-file leak of the same shape.

**The defensible claim is narrower than "no telemetry":** no party *we operate* learns who is verifying, and **anyone can run their own node or mirror and remove the observer entirely.** **Our exposure is removable; the sidecar and database models' is architectural.** That remains a real difference and it is not the clean claim it is tempting to make.

### 5b. Design input, C.I.C., 9 September 2026: can Seal and Walrus close the RPC gap?

> **C.I.C.:** *"something to do with Seal and Walrus will help to be part of the solution on the RPC opening verification as a vulnerability by means of its observability in the architectural design of the system as of currently."*

**Recorded as a direction to evaluate, and 1G's honest read is that the instinct is right in shape and does not yet map cleanly onto those two components.** Stating both halves, because agreeing too quickly would be the more comfortable and less useful answer.

**Where it does not obviously map, on current understanding:**

- **Walrus is a read surface, not a shield.** Retrieving a blob discloses *which blob* to whoever serves it, the same shape of leak. **What it does change is that there is no single observer**: reads can be spread across storage nodes, so observation is distributed rather than concentrated. **That is mitigation, not elimination.**
- **Seal governs decryption, not query privacy.** It decides who may decrypt content. **It does not conceal which record a verifier looked up**, which is the actual leak.

**Where the instinct is exactly right, and this is the part worth keeping.** The C.I.C.'s underlying move is *use the decentralised primitives we already hold so that no single party sees everything*, and **that is the same principle as the attestation-roots ruling and the same principle Seal threshold custody already applies to keys under ADR-011.** The pattern generalises even if these two components are not the mechanism.

**The techniques that actually address this problem class**, offered so 1D and 1B have something concrete rather than a direction:

| Approach | What it gives | Cost |
|---|---|---|
| **Run your own full node** | **Complete removal of the observer.** Already true today | Operationally heavy for a carrier, trivial for us to document |
| **Private Information Retrieval** | Query a record without the server learning which | Real cryptography, historically expensive; worth a feasibility read |
| **Oblivious HTTP or a proxy layer** | Decouples verifier identity from the query | Reintroduces a party to trust unless it is threshold-operated |
| **Batched or decoy queries** | Hides the real lookup in a set | Cheap, weakens gracefully, easy to reason about |
| **Light client verification** | Less trust in the endpoint | Still discloses the query |

**The most promising combination, and it is a hypothesis rather than a recommendation:** a **threshold-operated** query layer, in the same shape as Seal's committee model, so that no single operator sees a complete picture of who verified what. **That is genuinely Seal-adjacent in design philosophy even though it is not Seal.**

**1G is not proposing to build any of this and has not assessed feasibility.** Delivered to 1D, since the threat model is where it belongs and the threat model is item 2 on the board.

## Open questions

- **⚠ Does a validator distinguish a recovered credential from an intact one, and does the user see that distinction?** The single most important question here, and it is testable.
- **Who runs the manifest database, and is there more than one?** The documentation says "an online database" without naming an operator, a federation model, or what happens if it is unavailable.
- **What are the false-match rates for the approved watermarking and fingerprinting algorithms?** None published on this page. **Compare with PRNU, where a three-million-test error characterisation exists and is citable.**
- **Collomosse et al., IEEE CG&A, is unread.** Secondary sources say it "describes how TrustMark may be combined with image fingerprinting in order to safeguard against credential spoofing," which implies a threat model the docs omit.
- **Does the manifest database retain content, or only manifests?** Privacy-relevant, and unstated.
- **What happens to a durable credential when the database operator ceases?** The same durability question the 30-year certificate ceiling raises, one layer up.

## Child links to follow

- Collomosse et al., *"To Authenticity, and Beyond!"*, IEEE Computer Graphics and Applications, unread
- Adobe TrustMark documentation and the CAI "three pillars" post, unread
- [[editing-away-the-evidence-watermarking]], for the watermark-fragility asymmetry
- [[openai-content-provenance-2026]], which states the stripping problem this answers
- [[krawetz-c2pa-original-review-2023]], for the sidecar telemetry precedent
