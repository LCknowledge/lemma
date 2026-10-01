---
node: our-verifier-network-exposure
cluster: verification-stack
themes: [unforgeability-vs-surveillance, anchor-vs-reach, threat-models, applied-stack]
status: analyzed
title: "What our own verification client discloses, read from the code (website/src/services/verifyCapture.ts): two observers by default, not one, and they are trivially correlatable"
author: "1G Research and Dev Lead, reading indelible's own source"
url: website/src/services/verifyCapture.ts
source_type: article
date_published: 2026-09-12
date_captured: 2026-09-12
epistemic_status: "**ours. This is analysis of our own source code, not an external source.** **Read directly: `website/src/services/verifyCapture.ts` in full for its network behaviour, its default endpoints, its status enum and its file header; plus `SuiWalletProvider.tsx` and `SealService.ts` for how endpoints are configured elsewhere.** ⚠ **NOT examined: the mobile client's verification path, any server-side component, and whether a deployed build overrides the defaults through environment variables.** **The defaults below are what the code falls back to when `VITE_SUI_RPC_URL` and `VITE_WALRUS_AGGREGATOR_URL` are unset; what a given deployment actually uses is a configuration question this node does not answer.** **Written to answer PC-11's first question, which the row states is factual: what does our client do today.**"
relevance: "blocker 24 records that a client must read the chain from somewhere and a default public RPC sees which anchor is queried. Reading the code shows the exposure is larger than that entry describes, and the precise shape of it decides which mitigations are even applicable."
parents: [c2pa-soft-binding-recovery-guidance, krawetz-vida-dns-attestation]
children: [private-information-retrieval-survey, oblivious-http-rfc9458]
cite_year: 2026
cite_title: "What our own verification client discloses"
cite_type: report
cite_status: agent-verified
cite_provenance: ours
---

# What our verification client actually discloses

## Summary

**PC-11 asks whether the RPC-observability gap can be closed, and states that the first question is factual: what does our client do today.** **The code answers it.**

🚨 **There are two observers in the default configuration, not one, and blocker 24 names only the first.**

## Key claims, from our own source

### 1. The Sui RPC endpoint defaults to a public provider

```
const SUI_RPC_URL: string = env.VITE_SUI_RPC_URL || getFullnodeUrl('testnet');
const suiClient = new SuiClient({ url: SUI_RPC_URL });
```

**With `VITE_SUI_RPC_URL` unset, `getFullnodeUrl('testnet')` resolves to the network's public full node.** ⚠ **That is the exposure blocker 24 records, confirmed in code rather than assumed.**

### 2. 🚨 The lookup is a direct object query, which is the worst case for privacy

```
const obj = await suiClient.getObject({ ... });
```

**This is not a range scan, a subscription or a batch.** **It is a request for one specific object.** ⭐ **An observer does not have to infer which capture is being checked; the query names it.** **There is no ambiguity set to hide in, which is what makes several of the candidate mitigations in PC-11's own list relevant and rules others out.**

### 3. 🚨🚨 There is a SECOND observer, and blocker 24 does not mention it

```
const WALRUS_AGGREGATOR_URL: string =
    env.VITE_WALRUS_AGGREGATOR_URL || 'https://aggregator.walrus-testnet.walrus.space';
...
resp = await fetch(`${WALRUS_AGGREGATOR_URL}/v1/blobs/${record.blobId}`);
```

**Verification fetches the blob itself from a Walrus aggregator, by blob ID, over HTTP.** ⚠ **So a default verification discloses *which capture record* to the RPC provider and *which blob* to the aggregator operator.**

⭐⭐⭐ **And the two are correlatable by anyone who sees both, or by either party observing timing.** **The object query returns a blob ID; the blob fetch follows within the same verification, from the same client.** **If one operator ran both endpoints, or if the two colluded, they would see the complete picture: who verified what, and when.**

🚨 **Blocker 24 should be corrected to say two observers.** **It currently reads as a single-endpoint problem, which understates it and makes the mitigation list look easier than it is.**

### 4. ⭐ What the file gets right, recorded because it is the kind of thing that should survive

**The header states the honesty floor in the code itself:**

> *"HONESTY FLOOR: we prove ORIGIN + INTEGRITY only ('this exact blob was captured and notarized, unaltered'). We never claim to detect a fake, a fake simply has no record and returns `not_found`."*

**And the status enum enforces the distinction the corpus keeps insisting on**, separating `verified`, `tampered`, `blob_unavailable`, `not_found` and `error`. ⭐⭐ **`not_found` and `tampered` are different states and the code does not conflate them, which is exactly the anchor-versus-reach discipline [[c2pa-soft-binding-recovery-guidance]] shows the incumbent standard leaving optional.** **Our ladder is enforced here, in code, which answers a question raised against ourselves earlier today.**

## Relevance to indelible

⭐⭐ **The mitigations in PC-11's list can now be triaged against what the code actually does.**

*   **Run our own full node.** **Works today and needs no protocol change: it is a URL.** ⚠ **It relocates the observer to us rather than removing one, which is worse for a self-custody argument, not better.** **And it does nothing about the aggregator.**
*   **Oblivious HTTP.** **Fits the blob fetch well, because that leg is a plain HTTP GET.** ⭐ **It is the cheapest real improvement visible from this reading** and the corpus does not hold RFC 9458.
*   **Private information retrieval.** **Theoretically the right primitive for the object query and expensive in practice.** **Needs its own reading before anyone estimates cost.**
*   **Decoy batching.** ⚠ **Weak here for the reason in claim 2: a single direct object query has no natural cover traffic, so decoys must be manufactured, which multiplies both legs.**
*   **A threshold-operated query layer.** **Consistent with the architecture's own no-single-party principle, and it is the option that most needs a design before it can be judged.**

⚠ **On the C.I.C.'s direction that Seal and Walrus should be part of the answer, 1G's earlier read holds and this reading sharpens it.** **The principle holds: no single party should see everything.** **But Walrus is the second observer here rather than a mitigation, and Seal governs decryption rather than query privacy.** ⭐ **The honest statement is that the architecture's principle is right and these two components do not implement it for the verifier.** **Sovereign mode encrypts content before storage, which protects the bytes from the aggregator; it does not hide which blob was requested.**

⛔ **Claim-law consequence, unchanged and now evidenced from our own code:** **no artifact may present our verification as private.** **"Verification runs in your browser with no backend" is true about where the computation happens and says nothing about what the network sees**, and the corpus already records that browser-side verification is table stakes anyway.

## Ours, and when

- **The observation that our verifier discloses to two independent observers whose views are correlatable within a single verification, rather than to one.**
  - **Originated:** recorded by 1G on 12 September 2026 while reading `verifyCapture.ts` to answer PC-11. ⚠ **Per the conception convention, a conception record names a natural person and never an agent, so this is recorded as a finding rather than as conception.** **If it matters for any filing, the C.I.C. should attach the correct person.**

## Open questions

1. **What do deployed builds actually set?** **The defaults are testnet public endpoints; production configuration is not visible in this file.** **A question for 1C and 1E, and it changes the severity rather than the shape.**
2. ⭐⭐ **Does the mobile client verify, and through what?** **Not examined.** **If it shares these defaults the exposure is the same; if it uses a different path it should be read before any statement is made about "our client."**
3. ⭐ **What does the Walrus aggregator log, and for how long?** **The exposure's severity depends entirely on this and it is a question for 1C, answerable from Walrus documentation or operator policy rather than by us.**
4. **Would running our own aggregator plus our own full node be better or worse?** ⚠ **It collapses two observers into one, and that one is us.** **For a project whose argument is that nobody should have to trust us, that is not obviously an improvement and is a genuine design question for 1D and the C.I.C.**

## Child links to follow

- **private-information-retrieval-survey.** The primitive PC-11 names and the corpus does not hold. **Forward reference: spawned but unwritten.**
- **oblivious-http-rfc9458.** ⭐ **The most immediately applicable mitigation for the blob-fetch leg, and not held.** **Forward reference: spawned but unwritten.**
