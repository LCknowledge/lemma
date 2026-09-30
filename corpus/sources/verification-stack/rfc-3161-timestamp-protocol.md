---
node: rfc-3161-timestamp-protocol
cluster: verification-stack
themes: [applied-stack, capture-provenance, trust-in-function-not-org, anchor-vs-reach, verification-rnd, unforgeability-vs-surveillance, decentralized-substrate, threat-models]
status: analyzed
title: "RFC 3161: Internet X.509 Public Key Infrastructure Time-Stamp Protocol (TSP)"
author: "C. Adams (Entrust), P. Cain (BBN), D. Pinkas (Integris), R. Zuccherato (Entrust); IETF"
url: https://www.rfc-editor.org/rfc/rfc3161.txt
source_type: paper
date_published: 2001-08-01
date_captured: 2026-09-09
epistemic_status: "**primary standards text, READ IN FULL from the RFC Editor's canonical copy.** IETF **Standards Track**, August 2001, still the governing specification for trusted timestamping. Sections 1 through 4 and Appendices A and B read, including the complete TSA requirements list, the TimeStampReq/TimeStampResp/TSTInfo structures with their normative MUST and SHOULD language, and the Security Considerations in full. **Read on 9 September 2026 at C.I.C. instruction**, after 1G had cited the protocol repeatedly across the adversarial walk without ever having opened it. **That was the defect this node closes: an assertion repeated confidently from general knowledge is exactly what the corpus exists to prevent.**"
relevance: the foundational protocol beneath C2PA's entire durability story and the hinge of its revocation model. Reading it establishes that C2PA implements RFC 3161's model faithfully while omitting three preconditions the RFC itself requires, which changes how we may criticise C2PA. It also shows the RFC reached RF-6's time-as-a-bound framing in 2001, and that its own remedy for TSA compromise is exactly the multi-root independence C2PA's registry lacks.
parents: []
children: []
cite_authors: Adams, C., Cain, P., Pinkas, D., & Zuccherato, R.
cite_year: 2001
cite_date: 2001, August
cite_title: Internet X.509 public key infrastructure time-stamp protocol (TSP)
cite_publisher: Internet Engineering Task Force
cite_identifier: RFC 3161
cite_type: standard
cite_status: ratified
cite_provenance: external
---

# RFC 3161, the Time-Stamp Protocol

> **Cluster note.** Filed in `verification-stack` rather than `adversarial-analysis` because it is a stack-layer protocol, requested by the C.I.C. as foundational understanding rather than surfaced as a competitive finding. **The adversarial walk is what revealed we were missing it; that is not the same as it being an adversarial artifact.**

## Summary

**RFC 3161 is the standard for getting a trusted third party to attest that data existed at a given time.** IETF Standards Track, August 2001, and still governing.

**The mechanism is small.** You hash your data. You send **only the hash** to a Time Stamping Authority. The TSA attaches its own time, signs the pair with a key reserved exclusively for timestamping, and returns a token. **The TSA never sees your data.**

**The purpose is narrow and specific: signatures rot.** When a signing certificate expires or is revoked, every signature made with it becomes unverifiable, including honest ones. A timestamp proving the signature predates the expiry is what lets it survive.

**Reading it changes three things we already believed**, and each is recorded under Relevance below.

## Key claims (with quotes)

### What the RFC is for, in its own words

> "Time-stamping services provide proof that data existed before a particular moment."

TSAs function as **Trusted Third Parties**. The protocol is a "building block" for non-repudiation, "including verification that digital signatures were generated during certificate validity periods."

### The eleven TSA requirements, and four of them matter to us

The TSA is obliged, among other things:

> "to use a **trustworthy source of time**."

> "to **only time-stamp a hash representation of the datum**, i.e., a data imprint associated with a one-way collision resistant hash-function uniquely identified by an OID."

> "**not to examine the imprint being time-stamped in any way** (other than to check its length)."

> "**not to include any identification of the requesting entity** in the time-stamp tokens."

> "to **sign each time-stamp token using a key generated exclusively for this purpose** and have this property of the key indicated on the corresponding certificate."

**The certificate constraint is strict and normative:** certificates "MUST contain only one instance of the extended key usage field extension" with `id-kp-timeStamping`, and **"This extension MUST be critical."**

### ⚠ Time is modelled as a bound, not a point

**`TSTInfo` carries an optional `accuracy` field** of seconds, milliseconds and microseconds:

> "By **adding the accuracy value to the GeneralizedTime, an upper limit** of the time at which the time-stamp token has been created by the TSA can be obtained."

**And ordering between tokens is explicitly not guaranteed by the clock alone:**

> "the ordering of time-stamp tokens issued by the same TSA or different TSAs is only possible when **the difference between the genTime of the first time-stamp token and the genTime of the second time-stamp token is greater than the sum of the accuracies**"

unless the `ordering` field is set true, in which case tokens from that same TSA can always be ordered.

### Security Considerations: what happens when the TSA is compromised

> "If the private key is compromised, the corresponding certificate SHALL be revoked" with reasonCode `keyCompromise`. **"Any token signed by the TSA using that private key cannot be trusted anymore."**

**And the RFC names backdating explicitly as the resulting threat, with two remedies:**

> "An **audit trail of generated tokens** may help discriminate authentic from **false backdated tokens**"

> "**dual timestamps from different TSAs** provide additional assurance"

### ⚠ The RFC admits a timestamp does not last forever, and prescribes recursion

> "the TSA signing key MUST be of a sufficient length to allow for a sufficiently long lifetime."

But since no key lasts indefinitely, tokens:

> "**SHOULD be time-stamped again**" (with archived CRLs) "or **notarized** at later dates to renew trust in the signature"

or be deposited with an **"Evidence Recording Authority to maintain this trust."**

**So the standard's own answer to durability is to periodically re-timestamp the timestamp, or hand it to an archival institution.**

### Appendix B: the verification model C2PA implements

A signature "shall be declared as valid" when the TimeStampToken verifies, **the TSA's date and time falls within the signer's certificate validity period**, and revocation information shows **no revocation before the TSA timestamp**.

### Other threats the RFC raises

**Man-in-the-middle delay:** "any TimeStampResp that takes more than an acceptable period of time SHOULD be considered suspect."

**Replay:** "Using a nonce always allows to detect replays, and hence its use is RECOMMENDED."

**Linkage leak:** identical data hashed with the same algorithm yields identical imprints, so "an observer with access to those time-stamp tokens could **infer that the time-stamps may refer to the same underlying data**."

## Relevance to indelible

### 1. It makes our C2PA criticism fairer and therefore stronger

**C2PA did not invent evaluating revocation against the attested signing time. That is RFC 3161 Appendix B, faithfully implemented.** Our adversarial nodes should stop implying the model is a C2PA invention, because a hostile reader will find the RFC and we will look like we did not read it.

**The real criticism survives intact and becomes sharper: C2PA implements the model while omitting three preconditions the RFC itself requires.**

| RFC 3161 requires or recommends | C2PA, per our own primary reading |
|---|---|
| The TSA is a **Trusted Third Party** | **The TSA anchor is often the signer's own root.** `Google C2PA Pixel Time-Stamping ICA G3` chains to `Google C2PA Root CA G3` |
| An **audit trail** to "discriminate authentic from false backdated tokens" | **No such requirement.** Backdating is the attack our chain depends on |
| **Dual timestamps from different TSAs** for assurance | **A manifest "shall contain only one time-stamp"** |
| Tokens **"SHOULD be time-stamped again"** to survive key ageing | **No re-certification mechanism.** UMBC: claims become unverifiable "after at most 30 years" |
| Verifiers **SHOULD check TSA certificate status** (e.g. CRL) | **TSA revocation "not... captured at signing time nor validated at validation time"** |

**That is a much better argument than "C2PA is broken."** It is: *the standard C2PA builds on names its own trust preconditions, and C2PA does not enforce them.*

### 2. RF-6 was anticipated in 2001, and that is good news rather than deflating

**RF-6, provable capture freshness, records that anything we ship "must say 'anchored no earlier than T and no later than the anchoring transaction,' never 'captured at T'."**

**RFC 3161's `accuracy` field is the same insight, standardised twenty-five years ago:** a timestamp is an interval, and two timestamps are only orderable when their separation exceeds the sum of their accuracies.

**Two consequences for the frontier.** The framing is **not novel to us and should not be presented as such**. And there is **prior vocabulary to borrow**: `genTime`, `accuracy`, `ordering` are the right names for concepts RF-6 currently describes in prose. **A bound-not-a-point time model is standard practice, not a hedge**, which is a useful thing to be able to say to a technical reviewer.

### 3. The privacy properties are a genuine convergence worth noting

**The TSA is forbidden to examine the imprint and forbidden to identify the requester.** Those are strong privacy obligations, and they are the same properties our design gets structurally: we anchor a hash, the chain holds no content, and there is no service of ours in the verification path.

**But note the asymmetry honestly.** RFC 3161 achieves this **by obligation**: the TSA is trusted to behave. **We achieve it by construction**: there is no party in a position to misbehave. **That distinction is the whole argument, and RFC 3161 is the cleanest available foil for stating it**, because it is a well-designed standard whose privacy rests entirely on a trusted party keeping its word.

**And the RFC's own linkage warning applies to us too:** identical content yields identical imprints, so an observer holding two of our anchors can infer they refer to the same bytes. **That is true of any hash-based system including ours, and it belongs in the threat model rather than being treated as a C2PA problem.**

### 4. "Dual timestamps from different TSAs" is the RFC endorsing our own attestation-roots ruling

**Claim law's 7 September ruling says we design for many hardware attestation roots because "maximum versatility and redundancy is the solve for vendor dependency."**

**RFC 3161 reaches the same conclusion for time: the remedy for a compromised authority is multiple independent authorities.** That is an IETF Standards Track document supporting the architectural principle, and it is worth citing when the multi-root design is questioned as complexity for its own sake.

### 5. What this does NOT license us to say

**RFC 3161 is not a competitor and not a criticism of us.** It is infrastructure that predates all of this and works.

**We do not "replace" it.** A TSA answers "who do you trust to tell you when." **Our anchor removes the question rather than answering it**, because the time is a property of a public record no participant writes. **That is a different trust model, not a better implementation of the same one**, and saying it the first way is accurate while saying it the second way is not.

**The honest limit stays attached:** we depend on Sui's history remaining available and unrewritten, and its validators concentrate on a few cloud providers. **Claim law forbids "no dependency," and reading this RFC does not change that.**

## Open questions

- **Is there a successor or update to RFC 3161?** RFC 5816 updates the ESS certificate identifier usage, and is unread. **A 2001 Standards Track document governing 2026 deployments deserves a check for errata and updates.**
- **What does an "Evidence Recording Authority" mean in practice**, and did that concept ever get standardised? It is the RFC's own archival answer to key ageing and is architecturally adjacent to what a ledger does.
- **Does any C2PA implementation populate the `accuracy` field**, and does any validator display it? If not, C2PA is discarding the RFC's own uncertainty model.
- **Does any C2PA implementation use a nonce?** The RFC RECOMMENDS it for replay detection.
- **Do the Pixel's on-device TSA tokens set `ordering` true?** With an on-device clock syncing at most every 24 hours, the accuracy bound should be large, and a large accuracy makes ordering claims weak.
- **How do RFC 3161's obligations map onto ADR-011's Seal threshold custody design?** If we ever run anything TSA-shaped, the eleven requirements are a ready-made specification.

## Child links to follow

- RFC 5816, the update to RFC 3161's ESS certificate identifiers, unread
- [[c2pa-spec-revocation-validation-2.3]], which implements Appendix B's model
- [[c2pa-conformance-registry-2026]], where the TSA independence precondition fails in practice
- [[c2pa-technical-study-full-2026]], for the unbound-timestamp finding and the 30-year ceiling
- `canon/RESEARCH_FRONTIERS.md` RF-6, which should borrow `genTime`, `accuracy` and `ordering` as vocabulary
