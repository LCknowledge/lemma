---
node: krawetz-c2pa-untrusted-certificates
cluster: adversarial-analysis
themes: [capture-provenance, threat-models, trust-in-function-not-org, indelible-positioning, anchor-vs-reach, public-goods-governance, unforgeability-vs-surveillance, regulatory]
status: analyzed
title: "C2PA and Untrusted Certificates (The Hacker Factor Blog)"
author: "Dr. Neal Krawetz, Hacker Factor"
url: https://www.hackerfactor.com/blog/index.php?archives/1037-C2PA-and-Untrusted-Certificates.html
source_type: article
date_published: 2024-07-08
date_captured: 2026-09-09
epistemic_status: "primary, **read in a rendering browser, capture truncated at 32,000 characters.** WebFetch returns HTTP 403 on this host. **Sections read in full:** the forged Tiananmen example, Layers of Problems, How Certs Work, The Trust Store, Verifying Certificates, C2PA and Certificates, Not a One-Off Problem, Et tu DigiCert, C2PA's Bad Workaround, All Except One, and the start of Clowning Around including its openssl commands. **⚠ That gap is now partly closed. Revisited 10 September 2026 as tracker item 96, via targeted extraction rather than a linear read:** **Intentional Misrepresentation is now read in full**, as is the comment thread, which answered tracker item 99 and surfaced VIDA. **STILL NOT read:** the remainder of Clowning Around and See One Do One Teach One, which are the step-by-step forgery instructions and are the least useful part for our purposes. **This post was not previously known to the corpus and was found while researching tracker item 52.** Krawetz is adversarial in tone; the certificate-chain claims are mechanically checkable and he publishes his method."
relevance: answers tracker item 52 on Truepic's revocation model, and inverts the question. Establishes with a real denominator that essentially no C2PA image in the wild uses a certificate chain that validates against the industry trust store, and supplies the specification's own sentence stating that revocation does not invalidate manifests.
parents: [krawetz-c2pa-trust-model-critique]
children: [trufo-c2pa-certificate-authority]
cite_authors: Krawetz, N.
cite_year: 2024
cite_date: 2024, July 8
cite_title: C2PA and untrusted certificates
cite_container: The Hacker Factor Blog
cite_publisher: Hacker Factor
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# Krawetz, C2PA and Untrusted Certificates (July 2024)

## Summary

**The certificate-layer investigation, and the one that answers our revocation question.** Krawetz spent months on a narrower puzzle than his earlier posts: different tools validate C2PA certificates differently and reach different verdicts. What he found underneath is that **C2PA does not use the industry-standard trust store at all.**

His own summary:

> "C2PA uses certificates that are not trusted by industry standards and do not follow best practices. Their implementation relies on their own untrusted self-signed root certificates. **You should not trust anything signed using C2PA.**"

**He opens with a forgery he did not make.** An AI-generated image presented as a Tiananmen Square photograph, carrying a valid signature from an expired Microsoft certificate and a fake Adobe Stock attribution to 鄧小平. Every validator passes it: c2patool reports no problems, Content Credentials shows no warnings and no indication the image is AI-generated. **He wrote the accompanying story; someone else built the file, and he declines to name them.**

## Key claims (with quotes)

### 🚨 The empirical finding, and it has a real denominator

> "FotoForensics has received **over 2,500 pictures with C2PA signatures. Of those, all use untrusted certificate chains that do not link to the industry-accepted trust store.**"

**One exception, and it fails for a different reason.** A single Nikon image chained to `GlobalSign GCC R3 PersonalSign 2 CA 2020`, which is genuinely in the trust store. That image's cryptographic signature does not match, because the file was edited after signing. It comes from CAI's own test suite as an example of a failed signature.

> "**They have no examples of a valid signature using a trusted certificate chain.**"

### Truepic specifically, which is item 52's answer

Tracing the certificate chain on a DALL-E image (OpenAI signs via Truepic Lens CLI, and signs twice, once for DALL-E and once for ChatGPT):

> "The signature is from a certificate issued to OpenAI 'Truepic Lens CLI in DALL-E'. However, the certificate is unknown. It is issued by **Truepic WebClaimSigningCA**, which is in the chain that I'm trying to validate. Truepic WebClaimSigningCA is unknown, but is issued by **Truepic RootCA**. Truepic RootCA is listed as the next link in the chain, but it's not present. **It is unknown and not in the system-wide trust store. Therefore, the entire chain is untrusted.**"

**Also relevant: `c2patool --certs` extracts only the outermost certificate set.** The inner chain is not displayed by the command-line tool, and Content Credentials shows it but does not validate it.

### The same holds for every other issuer

| Issuer | Root the chain ends at | In CCADB trust store |
|---|---|---|
| Truepic (incl. OpenAI DALL-E, ChatGPT) | Truepic RootCA | **No** |
| Adobe | Adobe Root CA G2 | **No** |
| Leica | Leica Camera AG | **No** |
| Microsoft | Microsoft Supply Chain RSA Root CA 2022 | **No** |
| DigiCert (timestamps) | DigiCert Trusted G4 RSA4096 SHA256 TimeStamping CA | **No** |

**The Microsoft case is the strangest.** Microsoft has two legitimate root certificates in the CCADB and 33 more installed in Windows, and the C2PA chain uses none of them.

> "Everything makes this look like an impersonated certificate chain and not a verifiable and trusted chain. (If this is a legitimate cert, then Microsoft's developers should know better and link to one of their trusted roots!)"

**And he notes the irony: Microsoft helps manage the CCADB and does not use it for C2PA.**

### The DigiCert finding, reported and unfixed

DigiCert's own page states it "discloses all of its public root and intermediate certificates on Common CA Database." Krawetz found the G4 timestamping CA is on their web page but **not in the CCADB and not in any operating system or browser trust store.** He reported three problems (Case Number 03923230), was first told they could not help him without an account, and then told how to convert DER to PEM, which was not the problem.

> "these errors on their web site tells me that DigiCert doesn't double-check their content. If a hostile actor were to compromise and alter their web page to provide alternate certificates, **I doubt they would notice.**"

### 🚨 The specification sentence that settles the revocation question

Quoting C2PA's own specifications, section 1.4 in versions 1.1 through the initial 2.0 and section 1.3.1 in the revised 2.0:

> "**C2PA Manifests can be validated indefinitely regardless of whether the cryptographic credentials used to sign its contents are later expired or revoked.**"

And his consequence, which is the attack chain stated in one line:

> "Even if C2PA introduces a CRL, **certificates used before the revocation date are still valid. A forgery can always backdate the signature to predate the revocation.**"

### The trust list is a proprietary substitute, and he lists four problems with it

CAI's "known certificate list" was deployed 19 December 2023 and not announced publicly until 28 May 2024, on a Discord channel.

**It includes root CAs** for Microsoft, Leica, Adobe and Truepic, plus non-root certificates for nine other companies. **"Anyone with a root CA certificate in the C2PA/CAI trust list can generate forgeries for anyone."**

**Gatekeeping.** Admission is by emailing `verify-tl@c2pa.org`. **"Since they are not an industry standard, who are the reviewers and what is the vetting criteria?"** He reports seeing requests on the Discord channel and none yet added.

**Tracking.** Developers are told to download the list often because it changes. **"this also places Adobe/CAI in a position to identify each download request... they know each time an application retrieves C2PA/CAI's proprietary trust list."**

**No working revocation.** If a hostile certificate were admitted, de-listing does not help, because manifests validate indefinitely regardless.

**And the price of the alternative has moved:** a CCADB-linked certificate runs "around $230USD per year," against the $289 he quoted in December 2023.

> "This is like getting an email from a spammer that says, 'Questions about this email? Click here to validate it!'"

### The truncated tail, recovered 10 September as tracker item 96

**"Intentional Misrepresentation" is the closing section, and its argument is that the certificate problem is deliberate rather than accidental.**

**He first concedes the legitimate case for private roots:** they are "useful when the certificates should only be used by a restrictive group of people, such as your employees or specific customers," and he names **US Government divisions, the City of York (UK) and IBM** as ordinary examples.

> "The problem with C2PA/CAI's use of private certificates for public signatures is that **we, the people trying to verify these signatures, are not the employees or customers of C2PA, CAI, or their affiliates.**"

> "forcing C2PA users to install the private certs managed by Adobe/CAI **makes C2PA a vendor-specific solution; all validation capabilities are effectively controlled by a small group within Adobe/C2PA/CAI.**"

**His argument for intent, and it is the part worth taking seriously:**

> "**You do not 'accidentally' generate a root CA certificate, issue your own signing certs, and build an infrastructure for using and distributing them.** Moreover, C2PA members, including **Microsoft, Google, and Amazon, are very aware of the CCADB (because they have their own roots published in it) yet don't use it for C2PA signatures.**"

He explicitly separates this from the other defects, which he attributes to ordinary causes: the unverified timestamp problem to "a lack of testing," the trust-based design to "a lack of technical review," the BBC forgery to "a lack of training," and clock desynchronization to simple sloppiness.

**⚠ And then he closes with rhetoric rather than analysis**, which should be recorded as such:

> "C2PA isn't helping solve the problem; C2PA is enabling the problem. **C2PA is the problem.**"

**That last line is advocacy and we should not quote it as a finding.** The preceding paragraph, alleging that C2PA promoters "appear to want to help people alter election outcomes," attributes motive on no evidence. **It is the weakest passage in an otherwise rigorous series and citing it would import his weakest reasoning into our strongest argument.**

### ⭐ Item 99 answered, from the comment thread rather than the post

**Tracker item 99 asked whether DigiCert's G4 timestamping CA was ever added to CCADB.** A commenter checked and Krawetz accepted the correction:

> "I'm using CCADB for C2PA validation, using this csv file... **'DigiCert Trusted G4 RSA4096 SHA256 TimeStamping CA' is listed in the file, but with 'Not Included' as Chrome Status and Microsoft Status and 'Provided by CA' as Mozilla Status.**"

Krawetz: "**Oh! I saw the CCADB's AllCertificateRecordsCSVFormatv2.csv file! But since it didn't have the actual certs, I didn't use it.**"

**Both parties were right about different questions, and the distinction matters.** **Disclosure to CCADB is not inclusion in a trust store.** DigiCert's claim of full CCADB disclosure was true. Krawetz's finding that the certificate does not validate against any shipping trust store was also true. **The gap between "disclosed" and "included" is where the confusion lived**, and it is a distinction worth carrying into any conversation about trust lists.

### A discovery: VIDA, an earlier Krawetz design that SEAL appears to supersede

In the comments a reader proposes creator certs, **DNS to tie images to a website**, and **a time service**, arguing "that way you can **guarantee a created-before date.** And you can't tamper with it without changing that date."

Krawetz replies: "**I already have it defined! It's called VIDA**," pointing at `archives/1028-VIDA-The-Simple-Life.html` and `github.com/hackerfactor/VIDA`, with a shell implementation using openssl and exiftool.

**⚠ And the reader then asks the exact question this corpus has open about SEAL:** "**With leaked and revoked keys, how do you know an image is truly from before the leak and not crafted?**" **Krawetz moves the discussion to GitHub rather than answering it inline.** So the time question in the VIDA and SEAL family is **unresolved in public**, which is precisely what [[krawetz-seal-alternative-design]] flagged.

## Relevance to indelible

### 1. Item 52 is answered, and the answer is the opposite of what the question assumed

**The question was whether Truepic can revoke one certificate without invalidating a corpus.** Truepic is the issuer of record for the Snapdragon fleet and for OpenAI's image output.

**They can, trivially, and that is the problem rather than the reassurance.** The specification says manifests validate indefinitely regardless of revocation. So revoking a compromised Truepic certificate **would not invalidate anything already signed with it**, including forgeries made after a key compromise and backdated.

**Stated cleanly: in C2PA, revocation protects future signings and does nothing about past ones, and an attacker chooses which of those they are in.**

This confirms from the vendor-facing side what [[c2pa-spec-revocation-validation-2.3]] establishes from the normative text. **Two independent readings, same conclusion, and now we have the specification's own sentence rather than an inference from §15.9.1.**

### 2. The 2,500-image finding is the strongest single number in this whole thread

**Not one C2PA image in over 2,500 observed had a certificate chain that validates against the trust store every browser and operating system already ships.**

**This is better evidence than any of our own arguments about C2PA's weaknesses**, because it is a census rather than a demonstration. He is not showing that a forgery is possible; he is showing that the entire deployed population fails the check that the rest of the internet applies by default.

**Two cautions before this is used anywhere.** It is **July 2024**, and C2PA conformance has moved since, including the conformance program and Pixel 10's Assurance Level 2. And it is **one service's traffic**, weighted toward images people already suspect. **Tracker item 87 should ask him for a 2026 recount**, which would make this current and would make it ours to cite.

### 3. It sharpens what our verification does not require, and the framing is available now

**C2PA's trust question is "do I accept this issuer?"** and answering it requires a trust store C2PA does not use, a proprietary list one vendor curates, and a revocation mechanism the specification neutralises.

**Our anchor-tier question is "does this hash appear in the ledger?"** There is no issuer, so there is no issuer to accept, no list to be admitted to, and no gatekeeper who can decline. **A hash comparison has no trust store.**

**This is the same seven-versus-zero argument as the trust-chain enumeration, arriving from the PKI side**, and it is now supported by a population census rather than by reasoning.

### 4. The tracking finding compounds the sidecar finding, and both point the same way

The sidecar tells a manifest host who is verifying which file. **The trust list tells Adobe and CAI which applications are validating and how often.**

**⚠ These two are not equivalent, and lumping them together overstates the second.** *(Corrected 9 September at C.I.C. direction.)* **The sidecar is a per-file disclosure**: it names the specific asset under examination. **A trust-list fetch is aggregate only**: it reveals validation activity, not which document is under scrutiny. **The full four-way comparison, including OCSP revocation checking, is tabulated in [[durable-content-credentials]] §5 and should be cited from there rather than restated.**

**Our verification is client-side re-derivation against a public chain with no service of ours in the path.**

**The qualification, and it is stronger than "a network observer can see it":** a client must read the chain from somewhere, and **if it defaults to a public RPC provider, that provider sees which anchor is queried**, which is a per-file leak of the same shape as the sidecar. **The defensible claim is that no party we operate learns it, and that anyone can run their own node and remove the observer entirely. Our exposure is removable; theirs is architectural.**

### 5. What we must not do with this

**He is describing a 2024 state of a standard that has since shipped a conformance program.** Presenting "no C2PA certificate is trusted" as current, in 2026, without checking, would be exactly the citation failure our own sourcing rule exists to prevent. **The finding is real, dated, and needs a recount before it goes in a room.**

**And the Tiananmen example is not usable externally**, for the same reason the Narayen example is not. Take the mechanism, leave the scenario.

## Open questions

- **Has any of this changed by 2026?** The conformance program, the CA trust list and the TSA trust list all postdate this post. **The 2026 formal analysis found the conformance program certifies without technical review, which suggests the shape persists, but the certificate-chain census specifically has not been redone.**
- **Does the C2PA conformance CA trust list now chain to CCADB?** Directly checkable against `spec.c2pa.org/conformance-explorer/`, which is tracker item 26.
- **Trufo** operates a C2PA certificate authority and publishes a CP/CPS at `trufo.ai`. **It is not in this corpus at all** and it is the kind of party that would have to solve this problem to exist.
- **The C2PA Certificate Policy document** (`trufo.ai/tca/repository/c2pa-certificate-policy.pdf`) is the normative CA requirements document and is unread.
- Was the DigiCert G4 timestamping certificate ever added to the CCADB?
- **The truncated tail of this post:** the rest of Clowning Around, See One Do One Teach One, and **Intentional Misrepresentation**, which by its title argues the certificate problems are by design rather than oversight.

## Child links to follow

- [[trufo-c2pa-certificate-authority]], a CA operating in this space, new to the corpus
- [[krawetz-c2pa-trust-model-critique]] and [[krawetz-c2pa-original-review-2023]], the earlier posts
- [[c2pa-spec-revocation-validation-2.3]], the normative text this confirms
- [[silicon-layer-capture-provenance]], the Truepic and Qualcomm integration whose root this examines
- [[openai-content-provenance-2026]], whose signing path runs through Truepic Lens CLI
- The C2PA Certificate Policy, and the conformance explorer trust lists
