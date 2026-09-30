---
node: own-substrate-design-inputs-2026
cluster: verification-stack
themes: [applied-stack, design-inputs, key-custody, sponsorship-proxy, claim-law, indelible-imagery]
status: analyzed
title: "Our own substrate, refreshed as design inputs: Walrus blobs EXPIRE and must be renewed while the Sui anchor is permanent, Seal's threshold is key derivation and NOT transaction signing, an upgradeable Move package can change who may decrypt, and Sui's own docs name the sponsor's censorship power"
author: "Mysten Labs (Walrus whitepaper v2.0, Sui documentation, Seal documentation)"
url: https://docs.wal.app/walrus.pdf
source_type: org-site
date_published: "Walrus whitepaper v2.0, 11 April 2025; Sui and Seal documentation as read 16 September 2026"
date_captured: 2026-09-16
epistemic_status: "**Mixed depth, stated per source because it varies.** **The Walrus whitepaper v2.0 was downloaded with `curl` and extracted locally with `pdftotext`, 1,674 lines, and every Walrus quotation below was verified present in the extracted text.** 🚨 **The Seal and Sui material is from WEB PAGES read through a fetcher and could NOT be locally extracted or searched; those quotations are attributed AS READ and are not verified to the same standard.** ⚠ **Written 16 September at C.I.C. direction, as the F2 half of Proposal F that the first pass did not do.** **It replaces nothing: [[mysten-walrus]], [[mysten-seal]] and [[sui-move]] remain as captured 22 July 2026 and this node is the refresh beside them.** ⛔ **NOT read: the Sui documentation on object model or gas in this pass, Walrus operations docs, Seal's implementation or audits, and any independent security analysis of any of the three.**"
relevance: "The C.I.C. asked what design inputs should be carried into the next development sprint, at code level and at the hardware and materials level, ahead of two hackathons. This is the substrate that sprint builds on, and four of its properties are decisions the sprint has to make deliberately rather than inherit."
parents: [mysten-walrus]
children: []
cite_authors: "Mysten Labs"
cite_year: 2025
cite_title: "Walrus: An efficient decentralized storage network (v2.0)"
cite_publisher: "Mysten Labs"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# Our own substrate, as design inputs

> ⭐ **BUCKET: `indelible.Imagery` throughout, because this is the shipping path. `indelible.Infrastructure` inherits all of it. Lemma open research for the architectural half.**

## 1. 🚨🚨 DESIGN INPUT ONE: the anchor is permanent and the blob is not

**Walrus whitepaper, verbatim:** *"Users with existing blobs can **extend the lifespan of those blobs from their current ending epoch to any later epoch**."* **Storage is a contract with an ending epoch, and epochs are two weeks on mainnet.** **Storage resources are tradeable, and *"storage resources can be disassociated from a deleted blob and reassociated with a new blob."***

⭐⭐⭐ **So the two halves of our record have different lifetimes. The Sui anchor is permanent. The Walrus blob has an expiry date and somebody has to keep paying.**

🚨 **Over a long horizon you can end up holding a proof that bytes existed, with no bytes left to check it against.** **The hash still verifies nothing, because there is nothing to hash.**

⛔ **THAT IS A FIRST-ORDER DESIGN QUESTION FOR THE SPRINT AND IT IS NOT AN IMPLEMENTATION DETAIL.** **Who renews? On what schedule? What happens to a claim record when a policyholder stops paying, or when we do? Does an expired blob leave an anchor that now overstates what can be shown?**

⭐⭐ **And it lands exactly where archival science said it would.** **[[interpares-authenticity-reliability-duranti]]: "we cannot maintain or preserve digital records, but only the ability to re-produce or re-create them."** **[[lemieux-help-or-hype-2016]] Key Message 3: solutions claiming to be "archival" "do not actually preserve or provide for long-term accessibility of records."** **Our own storage layer is a renewable contract, which is precisely the point that criticism was aimed at.** ⛔ **The proposed claim-law rule that we never describe what we do as archival or as preservation is now supported from inside our own stack.**

⚠ **In insurance this is sharper than in most verticals.** **Claims are litigated years later, and statutory retention in one case already on our record runs 22 months to two years.**

**The resilience numbers, which are good and should be said accurately:** *"Walrus uses erasure coding to maintain a very low overhead of 4.5x while ensuring **data survives up to 2/3 of any shards being lost**, and continues to operate by allowing writes even if up to 1/3 of shards are unresponsive."*

---

## 2. 🚨🚨 DESIGN INPUT TWO: Seal's threshold is key DERIVATION, not transaction SIGNING

**Seal supports *"t-out-of-n threshold encryption, which ensures: Privacy as long as fewer than `t` key servers are compromised. Liveness as long as at least `t` key servers are available."*** **Key servers are either *"independent, where a single operator holds the master secret key, or decentralized (committee mode)."***

⭐⭐⭐ **ADR-011 already says this and it is right: it distinguishes threshold TRANSACTION SIGNING from "the IBE content encryption Seal does today."** **This confirms it from Seal's own documentation. Seal gives threshold key derivation for decryption. The sponsor key needs threshold signing. They are different problems.**

⛔ **So ADR-011 cannot be satisfied by Seal alone, and the sprint should not assume it can.** ⭐ **[[threshold-signing-and-sponsorship-in-production]] shows the signing half exists in production elsewhere, at the cost of a multi-round interactive protocol.**

⚠ **And a deployment question the sprint must answer explicitly: independent or committee mode?** **In independent mode a single operator holds the master secret key.** **Sovereign mode is on by default and claim law states it encrypts on device before storage; if the key servers are ours and independent, that sentence needs a qualifier.**

---

## 3. 🚨🚨🚨 DESIGN INPUT THREE, and this is the one I would fix first

**Seal's documentation, verbatim:**

> if a package is upgradeable, the access control policy can be changed at any time by the package owner

**Access policies are Move code: *"A Move package at address `PkgId` controls the subdomain of IBE identities that starts with `[PkgId]`"*, and the key server *"evaluates `seal_approve` to determine whether the derived key can be returned."***

🚨 **If our Move package is upgradeable, whoever holds upgrade authority can change who is allowed to decrypt sovereign-mode captures.** **Not retroactively break the encryption, but redirect the policy that governs key release going forward.**

⛔ **For an evidentiary product whose privacy claim is "encrypted on device before storage, on by default", that is a material and currently undisclosed property.** **Two honest options and the sprint has to pick one: make the package immutable, or disclose that upgrade authority is decryption authority.**

⚠ **1G has NOT checked whether our deployed package is upgradeable.** **That check is a single query and it belongs to 1B and 1D, not to me.** **Routed, and it is the highest-priority item in this node.**

---

## 4. ⭐⭐⭐ DESIGN INPUT FOUR: Sui's own docs name the sponsor's censorship power, and imply the fix

**Verbatim from Sui's sponsored-transactions documentation:**

> If you submit a dual-signed transaction through the sponsor or gas station rather than directly to a full node, **the sponsor might delay or withhold the transaction from the network**

**And on the sponsor's bounded power:** *"Both parties must sign the entire `TransactionData`, including `GasData`"*, and the sponsor *"does not co-author the transaction intent."*

⭐⭐⭐ **This closes the gap I left open in [[threshold-signing-and-sponsorship-in-production]].** **NEAR's docs showed a relayer pays and cannot alter; they did not mention refusal. Sui's docs name refusal explicitly, and in naming it they name the mitigation: the client submits the dual-signed transaction DIRECTLY TO A FULL NODE rather than back through the sponsor.**

🚨 **That is a concrete architectural choice for the sprint with a concrete consequence.** **Sponsor-submits is simpler and gives the sponsor a withholding power. Client-submits removes it.** **Which one we do today is a question for EE and 1B and I have not checked.**

**Sui also names EQUIVOCATION:** *"If competing transactions split validator reservations, the object can be equivocated until the next epoch."* ⚠ **A liveness failure mode tied to concurrent object use, relevant to any batching design.**

⭐⭐ **And claim law benefits either way.** **The current concession is "the sponsorship proxy is a service we run", which sounds unbounded. The accurate version is: a sponsor pays gas, cannot alter what it signs, and can delay or withhold unless the client submits directly.** ⚠ **PROPOSED, and it must be checked against our implementation before anyone says it in a room.**

---

## 5. What this node does not do

⛔ **It is not a security review.** **Three of the four inputs above are questions for 1B, 1D and EE that 1G has raised and cannot answer from documentation.**
⚠ **The Seal and Sui halves are web pages read through a fetcher, on a day when this session has already logged two fabricated quotations and one fabricated URL.** **Anything load-bearing here gets re-verified against the live documentation before it reaches code or an artifact.**
⛔ **Solana and TEEPIN were not revisited in this pass.** **The deployed-state question in blocker 14 stands where it stood.**

## Connections

- **[[mysten-walrus]]**, **[[mysten-seal]]**, **[[sui-move]]**, the 22 July captures this refreshes rather than replaces.
- **[[threshold-signing-and-sponsorship-in-production]]**, whose open censorship question Sui's own docs answer.
- **[[interpares-authenticity-reliability-duranti]]** and **[[lemieux-help-or-hype-2016]]**, whose preservation critique our storage expiry confirms from inside.
- **ADR-011**, which this confirms cannot be satisfied by Seal alone.
