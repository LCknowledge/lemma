---
node: threshold-signing-and-sponsorship-in-production
cluster: network-ecosystems
themes: [network-ecosystems, key-custody, sponsorship-proxy, indelible-imagery, adr-011]
status: analyzed
title: "Threshold signing and gas sponsorship, as deployed rather than designed: ICP splits keys across a subnet and tolerates one third faulty, NEAR runs 8 MPC nodes where none can sign alone, and NEAR's relayer documentation states the sponsorship trust assumptions we have to concede"
author: "DFINITY (Internet Computer); NEAR Protocol"
url: https://docs.internetcomputer.org/concepts/chain-key-cryptography/
source_type: org-site
date_published: "project documentation as read on 2026-09-16"
date_captured: 2026-09-16
epistemic_status: "**Read from each project's own developer documentation.** 🚨 **RETRIEVAL CAVEAT: web pages, read through a fetcher, not locally extractable. Quotations are attributed AS READ and are not verified the way a locally extracted PDF is.** ⚠ **Read at concept-documentation depth. The underlying protocols, their papers and their security proofs were NOT read, and 1G is not qualified to evaluate them.** ⛔ **NOT read: the ICP interface specification, the DFINITY threshold-ECDSA papers, NEAR's MPC implementation or audits, and any independent security analysis of either.** ⚠ **Written on 16 September after the C.I.C. correctly judged the first pass at this cluster to be surface-level.**"
relevance: "ADR-011 places sponsor key custody on Seal threshold custody with cloud KMS as sanctioned fallback, records it as designed and NOT built, and leaves feasibility open with 1B and EE. Two networks on Proposal F's own list run threshold signing in production. That is evidence about a parked decision, which is what the C.I.C. meant by design-impacting."
parents: [network-ecosystems-map-2026]
children: []
cite_authors: "DFINITY Foundation"
cite_year: 2026
cite_title: "Chain-key cryptography"
cite_publisher: "Internet Computer"
cite_type: webpage
cite_status: unverified
cite_provenance: external
---

# Threshold signing and sponsorship, in production

> ⛔ **BLOCKER 23 AND THE CLUSTER GUARD STILL APPLY. Nothing here is a shortlist or an architecture decision. 1G maps; EE and 1B decide.** ⭐ **BUCKET: `indelible.Imagery` operationally, since both the sponsor key and the proxy are in the shipping path; Lemma open research for the architecture.**

## 1. 🚨 ADR-011's mechanism is deployed, twice, with stated fault tolerance

**ICP, from its own documentation:**

> Instead of any single node holding a private key, **keys are split into shares distributed across the nodes of a subnet**

> nodes **collaboratively sign messages without ever reconstructing the full key**

**Signing requires *"any sufficiently large subset of nodes"*, security holds because *"no smaller group can forge one"*, and the protocol *"works over an asynchronous network and tolerates up to one-third of nodes being faulty."***

**NEAR, from its own chain-signatures documentation:** an MPC service of **8 independent nodes**, *"none of which can sign by itself, but instead create signature-shares that are aggregated through multiple rounds to jointly sign a transaction."*

⭐⭐⭐ **ADR-011 is recorded in this organization as designed, not built, with the feasibility question sitting with 1B and EE, and specifically flags that threshold TRANSACTION SIGNING is a different thing from the IBE content encryption Seal does today.** **That distinction is exactly right and it is exactly what both of these systems do.** **Threshold transaction signing is not a research question. It is running.**

🚨 **AND THE CONSTRAINT IS IN THE SAME SENTENCE, which is why this is worth more than encouragement.** **ICP states that threshold ECDSA signing *"requires a multi-round interactive protocol among the signing nodes."*** **NEAR says signature shares are *"aggregated through multiple rounds."*** ⛔ **Multi-round interactive signing has latency and liveness properties that a single-key signer does not, and our sponsor signs in the capture path.** **Whether that is acceptable per capture, per batch, or only at anchoring is an engineering question this node raises and does not answer.**

⚠ **Neither is offered as a component to adopt.** **The finding is about FEASIBILITY and SHAPE: the thing ADR-011 describes exists in production, its fault tolerance is stated in public documentation, and its cost is interactivity.**

---

## 2. ⭐⭐⭐ NEAR's relayer documentation is our sponsorship proxy, with the trust assumptions written out

**Claim law requires us to concede in the same breath that the sponsorship proxy is a service we run.** **NEAR has made the same pattern a protocol primitive and documented what it does and does not require.**

**Who pays, verbatim:** *"The relayer wraps it in a transaction, of which the relayer is the signer and therefore pays the gas costs."*

🚨 **What the relayer CANNOT do, and this is the part that bounds our concession:** **the relayer can execute the exact actions the user signed but cannot modify them.** **The user's signature over the delegated action is what constrains the sponsor.**

⭐⭐ **That converts an open-ended concession into a bounded one.** **"The sponsorship proxy is a service we run" is true and currently sounds like an admission that we could do anything.** **The accurate statement is narrower: a sponsor pays, and cannot alter what it relays.** ⚠ **PROPOSED, not adopted, and it must be checked against OUR implementation before it is ever said. What NEAR's protocol guarantees is not automatically what our proxy guarantees.**

**And the trust that IS required runs the other way.** NEAR's documentation: *"some level of trust between the relayer and its user is therefore required"*, because *"the payment to the relayer is still not guaranteed"* and a failed meta-transaction refunds the user rather than the relayer. ⭐ **The documented risk is the user exploiting the sponsor, not the sponsor exploiting the user.**

⛔ **THE RESIDUAL POWER IS NOT IN THE DOCUMENTATION AND MUST BE STATED ANYWAY: a sponsor that cannot alter can still REFUSE.** **Censorship, selective service and availability are the real exposure of a sponsorship proxy, and neither page read addresses them.** **That is the honest gap and it goes to 1D and EE.**

---

## 3. Akash, and what it does and does not change about running a proxy

**A reverse auction: tenants publish deployments describing requested resources, providers bid, tenants choose winning bids and create leases, and *"every new block, a payment from the tenant to the provider is due."* Bids require a deposit held in escrow. On-chain records cover requests, bids, leases and settlement.**

⚠ **Read at documentation-and-secondary depth; the deeper pages 404'd on two attempts and the marketplace mechanics above come partly from search summaries.**

⛔ **The question F3 asked is still unanswered and it is the only one that matters here: does Akash verify that a workload ran correctly, or that a provider behaved honestly?** **Nothing read says it does.** **"Audited attributes" let a tenant prefer certain providers, which is reputation, not verification.**

⭐ **So moving the sponsorship proxy onto decentralized compute would change WHO RUNS THE MACHINE and would not change the trust assumption.** **A proxy running on a leased provider is still a service somebody operates, and the claim-law concession stands unchanged.** ⚠ **It might change the censorship exposure in section 2, by making the operator replaceable. That is a real question and 1G is not answering it.**

---

## 4. What may be said

⛔ **Nothing. Not yet.** **No artifact may claim we use, are evaluating, or are aligned with any of these networks, and no artifact may describe our key custody as threshold-based, because ADR-011 is designed and not built.**
⭐ **What changes internally is the confidence with which ADR-011's feasibility question can be answered, and the precision available when we concede the sponsorship proxy.**

## Connections

- **ADR-011**, which this supplies production evidence for, along with its interactivity cost.
- **[[privacy-ledgers-monero-midnight]]**, the F1 group.
- **Claim law's dependency-language rule**, which requires conceding the proxy is a service we run, and which this lets us state more precisely.
- ⛔ **Unread and owed: ICP's interface specification and threshold-ECDSA papers; NEAR's MPC implementation and audits; independent security analysis of either; Akash's provider architecture.**
