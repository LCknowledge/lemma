---
node: krawetz-save-the-date-backdating
cluster: adversarial-analysis
themes: [capture-provenance, anchor-vs-reach, threat-models, trust-in-function-not-org, indelible-positioning]
status: analyzed
title: "Save The Date (Neal Krawetz, Hacker Factor, February 2024)"
author: "Neal Krawetz (Hacker Factor)"
url: https://hackerfactor.com/blog/index.php?/archives/1019-Save-The-Date.html
source_type: article
date_published: 2024-02-05
date_captured: 2026-09-10
cite_authors: Krawetz, N.
cite_year: 2024
cite_date: 2024, February 5
cite_title: Save the date
cite_container: The Hacker Factor Blog
cite_type: webpage
cite_status: agent-verified
epistemic_status: "primary, **read via a rendering browser after the site returned 403 to a fetcher.** ⚠ **Partial: the page was captured to roughly 14,000 characters and the tail is truncated**, so the closing sections are unread and are listed as an open question. Everything quoted below is verbatim from the portion read. The `faketime` attack is described by the author as a demonstrated technique and is trivially checkable by anyone with a Linux box; it is not merely asserted."
relevance: "the mechanics of backdating a C2PA signature using an expired certificate, and the four-case validation ladder that follows. It is the clearest available statement of a failure mode our anchor tier is structurally immune to, and it is the strongest external grounding RF-6 has."
parents: [krawetz-c2pa-untrusted-certificates, nikon-c2pa-certificate-revocation-2025]
children: []
---

# Save The Date: expired certificates, faketime, and why a claimed signing time is not a time

## Summary

**C2PA signs with X.509 certificates, and X.509 certificates expire.** An expired certificate cannot legitimately create a new signature, but it can still **validate** one, and there is no way for a downstream reader to tell the difference.

**The attack is a one-line command with a package from the Debian archive.** `faketime` hijacks the system clock for a single process, so `c2patool` can be made to sign with an expired certificate as though the signing happened years ago.

**The consequence is a four-case ladder**, and the fourth case is the common one: a file arriving with an already-expired certificate **cannot be trusted at all**, because backdating is undetectable.

## Key claims (with quotes)

### The rule, and why it is exploitable

> "**An invalid certificate must never be used to create a new signature, but it can be used to validate an existing signature.**"

Quoting GlobalTrust: "**Expired certificates can no longer produce valid signatures -- however, signatures set before expiry remain valid later.** Software that issues an error here does not work in accordance with the standard."

> "If you have an expired certificate that can validate a signature, then the signature is valid."

### 🚨 The attack, in his own words

> "There's a nifty Linux command-line tool called **'faketime'**. (sudo apt install faketime) This program **hijacks any system calls to the time() or clock() functions and returns a fake time** to the calling application."

> `faketime -f -2y c2patool ... # force c2patool to sign using an expired certificate`

> "This way, **you can generate a signature that appears valid using an expired certificate.** After the expiration date, the backdated signature will appear valid because it can be verified by an expired certificate. (Doh!)"

> "**This means that a malicious user with an expired certificate can always backdate a signature.**"

And the practical note: "Using faketime is much easier than taking your computer offline, rolling back the system clock, and then signing the data."

### ⭐ The four-case ladder, which is a ready-made verdict ladder

> **"Case #1: Post-date:** This occurs when the current time is before the Not Before date... **The signature must be interpreted as invalid**, even if the certificate can be used to confirm the signature."

> **"Case #2: Active:** If the current date falls between the Not Before and Not After dates... **If the signature checks out, then the signature is valid.**"

> **"Case #3: Expired and Previously Verified:** If the cert is currently expired and **you, or someone you trust, previously verified the signature when it wasn't expired**, then the signature is still valid."

> **"Case #4: Expired and Not Previously Verified (by someone you trust):** What if you just received the document and the validating certificate is already expired? In this case, **you can't tell if someone backdated the signature** using something like 'faketime'."

> "Even if you trust the signing authority, or even if other certificate issuers in the chain are still valid, that doesn't mean that someone didn't backdate the expired certificate for signing. **In this case, you cannot trust the signature and it must be treated as invalid.**"

### The Adobe example, dated and concrete

> "Adobe's certificate that they used for signing C2PA metadata **expired on 2024-02-01 23:59:59 GMT.** At FotoForensics, **I have over a hundred examples of files with C2PA metadata that are now expired.**"

> "If you look at the timestamps, it claims that it was signed by Adobe on 16-Jan-2024; **16 days before the certificate expired. This means you had about two weeks to validate it before it expired. That's not very long.**"

> "**Adobe's Content Credentials doesn't mention that the certificate is expired.**"

Microsoft files were "about to expire (Not After 2024-03-31 18:15:27 GMT)."

### ⚠ The observation that should worry us most, because it is about readers rather than cryptography

The example file's C2PA signature validated. Its ordinary metadata showed a Nikon D810, Lightroom, Photoshop, **two years of edits**, and "adjustments to the texture, shadows, lighting, spot healing, etc."

> "**This picture is far from a 'camera original'.**"

> "**I know a few companies that have said that they want to just relying on the C2PA validation step to determine if a picture is altered. If the C2PA signature is valid, then they assume the picture is valid.**"

### His CA-failure history, which supports the no-CA argument

**2011** fraudulent certs issued by a real CA for Google, Microsoft, Yahoo and Skype. **2012** TURKTRUST issued unauthorized certs for Google and Microsoft, and "it was nearly a year later before TURKTRUST was revoked." **2013** more fraudulent certs. **2015** a Chinese CA caught issuing unauthorized Google certificates, prompting Schneier: "**Yet another example of why the CA model is so broken.**"

> "if the company (like Leica) isn't as big as Google or Microsoft, then they might not notice the forged certificate."

## Relevance to indelible

### 1. ⭐⭐ Our anchor tier is structurally immune to this entire failure, and the reason is precise

**Every case in his ladder exists because the signing time is asserted by the signer and verified by nobody.** X.509 puts a validity window on the key, `faketime` lets the signer lie about where in that window they were standing, and a reader downstream cannot tell.

**An anchor has no certificate, no expiry and no signer-asserted time.** The record's time comes from **the block that contains the anchoring transaction**, which the person anchoring does not control and cannot move.

**So the claim we can make is narrow and very strong: these bytes existed no later than this block.** `faketime` cannot touch it, because the adversary is not the one keeping the clock. **There is no Case #4 for us, because there is no certificate to expire.**

**Say it without overreaching.** This proves nothing about who captured the file or when the shutter fired. **It proves the bytes are not younger than the block**, which is exactly the half of the timing problem RF-6 calls cheap and buildable. **This node is the strongest external justification RF-6 has, and it argues the cheap half is worth more than it looked.**

### 2. It answers the question this walk opened an hour earlier about SEAL

**[[krawetz-seal-alternative-design]] left open whether SEAL establishes *when*.** This post shows Krawetz understands the timestamp problem in unusual depth: he is the person who found that C2PA's timestamping authorities are the signers' own roots, and here he shows the claimed signing time is forgeable.

**So the open question sharpens rather than closes: knowing all this, what did he do about time in SEAL?** DNS holds a key, not a clock. **If SEAL has no independent time source, then its author has documented the exact weakness his own design carries**, and that is worth knowing before we describe either system.

### 3. The four-case ladder should go straight to 1D

**ADR-008's verdict ladder is fail-closed. This is a worked, externally-authored example of a ladder that grades on the trustworthiness of a time claim**, and its Case #3 depends on a social fact rather than a cryptographic one: *did someone you trust check it while it was still checkable.*

**That is a dependency our design does not have, and naming it is how we explain the difference to a technical reader without asserting superiority.**

**If we ever consume third-party credentials, these four cases are the grading we would need.** Combined with Buchanan's "most C2PA verification tools do not check for revocation," the honest position is that **a third-party credential arriving cold is worth very little**, and our ladder should treat it that way.

### 4. ⚠ The reliance failure is ours to avoid too

> "companies... want to just rely on the C2PA validation step to determine if a picture is altered"

**That is the same failure named yesterday from the Magnet node, in a different direction.** There, absence of a credential was misread as suspicion. **Here, presence of a valid signature is misread as "the picture is fine," when the file had two years of Photoshop edits and the signature never claimed otherwise.**

**Both are reader-inference failures rather than cryptographic ones, and both land on us.** A carrier that reads a VERIFIED anchor as "this claim is genuine" has made Krawetz's mistake with our name on it. **The defence is linguistic, not architectural**, which is why the verdict ladder and the honesty floor are product features. **1D should have both directions in the threat model.**

### 5. Expiry is a competitive fact worth stating plainly

**Adobe's C2PA signing certificate expired, over a hundred files at one forensics site became unverifiable-by-default overnight, and Adobe's own viewer did not say so.** Add Nikon revoking every certificate it ever issued, and the UMBC study's **hard 30-year expiry ceiling** on any C2PA claim.

**Against a statutory insurance retention of 22 months to two years, and claims that can be litigated for far longer, a provenance record that expires is a provenance record that will be unavailable exactly when it is needed.** **Our anchor does not expire.** That is a plain, checkable, unglamorous advantage and it belongs in an insurance room.

## Open questions

- **⚠ The tail of this post is truncated and unread**, from roughly the "New Certs" section onward. **Same defect as tracker items 86 and 96, which are the truncated tails of two other Krawetz posts.** Worth one pass that captures all three.
- **Does C2PA 2.4 address backdating?** Tracker item 95 is the current specification and this is now a specific question to take to it.
- **Does SEAL establish signing time, and if so how?** Carried from [[krawetz-seal-alternative-design]] and sharpened by this post.
- **Are the FotoForensics counts still current?** "Over a hundred" expired files was February 2024. **Tracker item 91 is the 2026 census and this is another reason to run it.**
- **What does `record_capture` actually store for time, and is it reconciled against the transaction epoch?** RF-6 says it is not. **If our own client writes a device-asserted timestamp beside a chain-assigned one, we must be very careful which one any artifact quotes.** Question for EE and 1B.

## Sources referenced in this node

```refs
- key: globaltrust-signature-validity
  authors: GlobalTrust
  title: Guidance on the validity of digital signatures and certificate time ranges
  type: webpage
  status: unverified
- key: faketime-tool
  authors: Wolf, D.
  title: libfaketime
  type: webpage
  status: unverified
```

## Child links to follow

- The truncated tail of this post, from "New Certs" onward
- GlobalTrust's guidance on signature validity windows, cited but not linked here
- [[krawetz-seal-alternative-design]], where the timestamp question now sits
- [[nikon-c2pa-certificate-revocation-2025]] and [[c2pa-spec-revocation-validation-2.3]]
