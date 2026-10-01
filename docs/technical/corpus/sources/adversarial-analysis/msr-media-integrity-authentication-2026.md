---
node: msr-media-integrity-authentication-2026
cluster: adversarial-analysis
themes: [capture-provenance, hardware-tee, threat-models, anchor-vs-reach, trust-in-function-not-org, indelible-positioning, regulatory]
status: analyzed
title: "Media Integrity and Authentication: Status, Directions, and Futures (Microsoft Research Technical Report)"
author: "Jessica Young, Sam Vaughan, Andrew Jenks, Henrique Malvar, Christian Paquin, Paul England, Thomas Roca, Juan LaVista Ferres, Forough Poursabzi, Neil Coles, Ken Archer, Eric Horvitz (Microsoft Research)"
url: https://arxiv.org/abs/2602.18681
source_type: paper
date_published: 2026-02-21
date_captured: 2026-09-09
cite_authors: Young, J., Vaughan, S., Jenks, A., Malvar, H., Paquin, C., England, P., Roca, T., LaVista Ferres, J., Poursabzi, F., Coles, N., Archer, K., & Horvitz, E.
cite_year: 2026
cite_date: 2026, February 21
cite_title: "Media integrity and authentication: Status, directions, and futures"
cite_identifier: arXiv:2602.18681
cite_publisher: Microsoft Research
cite_type: preprint
cite_status: ratified
epistemic_status: "primary. **The arXiv HTML and ar5iv renderings do not exist for this submission; the 56-page PDF was downloaded and its text extracted programmatically with pypdf, then read.** The executive summary and all four strategic directions were read in full, and Section VI, The Limitations of Local Provenance Implementations, was read in full and is the section quoted here. Sections II, III, V and VII were skimmed via the extracted text rather than read line by line, and **nothing is quoted from them.** Not peer-reviewed: a technical report commissioned by Microsoft's Office of the Chief Scientific Officer. **Its authors include the C2PA chair and Microsoft's Chief Scientific Officer, so this is the incumbent standard's own assessment of its own limits, which is what makes it valuable and also what to weigh it against.**"
relevance: "the co-founder of C2PA, in print, concedes the exact anchor-versus-reach distinction our claim law is built on, and states the key-misuse mechanism seven months before Buchanan demonstrated it. It also contains the one assumption Buchanan falsified, which makes the pair of sources far more useful than either alone."
parents: [buchanan-c2pa-android-broken-2026, krawetz-c2pa-trust-model-critique]
children: []
---

# Microsoft Research on media integrity: the incumbent grades its own homework, honestly

> **Filing note.** Tracker item 79, listed under academic sources in the competitive-landscape walk. Filed in `adversarial-analysis` because its substance is a limitations-and-attacks assessment and it is read here against [[buchanan-c2pa-android-broken-2026]].

## Summary

A 56-page study commissioned by Microsoft's Office of the Chief Scientific Officer, assessing provenance, watermarking and fingerprinting, published January 2026 and posted to arXiv on 21 February 2026. **Microsoft co-founded C2PA, and this report is its own account of where C2PA succeeds and where it does not.**

**It is unusually candid, and three things in it matter to us more than anything else found in this cluster.** It concedes our anchor-versus-reach distinction in its own words. It states the key-misuse mechanism seven months before Buchanan demonstrated it. **And it contains, in the same document, the one assumption Buchanan went on to falsify.**

## Key claims (with quotes)

### The seven findings, quoted where load-bearing

Finding 3, **sociotechnical "reversal" attacks**:

> "MIA methods can be susceptible to technical attacks as well as sociotechnical 'reversal' attacks that are capable of **inverting signals, making authentic content appear synthetic, and synthetic content appear authentic.**"

Finding 5, **hardware-level security**, and it is the report's own headline on edge capture:

> "**High-confidence results aren't feasible when provenance is added by a conventional offline device** (e.g., camera or recording device without connectivity). To make the provenance of captured images, audio, and video trustworthy, **it is essential to implement secure enclaves within the device hardware.**"

Their definition of the goal, from finding 4: high-confidence validation is "the capability of verifying, under defined conditions, that claims about the origin of and modifications made to an asset **can be validated with certainty.**"

### The cloud is the secure environment and the client is not

> "Applications and services in data centers enjoy very high levels of protection for the 'claim generators' that assemble C2PA manifests and for the cryptographic keys that sign them. There are many layers of security, but **the most important is that the service administrators... are motivated and can be trusted** to ensure that the service operates safely and properly."

> "In contrast, **local implementations** (whereby media is generated, provenance information is added, and validation occurs offline on the client) **are generally the least secure.** Most (non-mobile) edge devices are administered by the owner of the device, and most current operating systems grant unlimited power to the local administrator."

### ⭐ The key-misuse mechanism, stated in January 2026

> "although most platforms have hardware protection for cryptographic keys that prevent the key from being **exfiltrated**, **available protections to stop a key being used by an unauthorized application are very limited.** Such key use by an unauthorized application (under the control of an attacker) would enable the application to **sign on behalf of the real user**."

**That is Buchanan's mechanism, in Microsoft's own report, seven months before the working forgeries.**

### ⭐⭐ The concession that matters most to us

> "in cases where a C2PA manifest is present and the manifest is validated (i.e., the signature validates as the signer is on a trust list, and hard hash contained in manifest matched the hash computed on the content), **we can determine that the media is unchanged since the creation of the manifest. However, the assertions in the manifest are not necessarily accurate.**"

And the consequence they draw:

> "enabling C2PA manifest signing on the edge can be expected to result in **content with misleading or inaccurate provenance.** This will include AI content with no manifest and **non-AI content that is marked as synthetic.** This stands the risk of diluting and undermining the security reputation of cloud-hosted provenance work."

> "We find that **the reliability of manifest information is platform-dependent with large potential variance across the ecosystem.**"

### ⚠ And the assumption Buchanan falsified, in the same section

> "**The problem is relatively tractable on current mobile devices: both Android and iOS can distinguish rooted from non-rooted devices** and provide an execution environment that is well protected from other applications and the owner of the platform. These devices also provide **attestation-style services that can cryptographically report whether the expected Claim Generator is running without modification or interference.**"

Their footnote for this cites Google's own September 2025 security blog on Pixel and C2PA.

**Six months later Buchanan demonstrated that Android cannot distinguish a device rooted by exploit**, because the bootloader stays locked and the verified-boot keys are unmodified.

### What they say secure edge signing would require

Two building blocks: **secure certificate storage** via "the Trusted Platform Module (TPM) or other secure enclaves," and **secure claim generation and insertion** via "secure containers, trusted execution engine technologies, and the like." Then the caveat:

> "a general-purpose system for secure signing **must account for the inputs into the secure enclave.** This raises a host of issues, including **protection of the communication path with the secure component** and protection of the application itself."

For PCs specifically:

> "it is difficult to secure code and data in devices in which the end user has administrator access. Doing so would require **significant re-architecture of most applications, up to and including running portions of the application in secure enclaves.** It may also include **requiring secure input channels from various sensors.**"

### Validation on the edge is the easy half

> "Verification of signed data on edge devices is less problematic... Generalized application access to that functionality is not a security issue because owners and users would only **'be attacking themselves.'**"

### They name offline capture as a real and rising need

> "Access to the most secure, online provenance services will not be feasible nor desirable in all scenarios, including many high-risk situations. This creates **a rising need for secure provenance implementations for local capture (e.g., of authentic media) to be broadly accessible, including in areas with intermittent or interrupted internet access.**"

### On certificates telling the truth about themselves

> "**C2PA must ensure that signing certificates accurately represent the security a hardware device or software application truly offers.** Trusted signer lists that validation sites depend on must be updated regularly based on incident remediation."

C2PA v2.3 and later allow "signing certificates that reflect the security state of the environment," and the Conformance Program "now defines and enforces security levels for provenance signing certificates."

## Relevance to indelible

### 1. ⭐ The incumbent standard's own author states our anchor-versus-reach distinction

**"We can determine that the media is unchanged since the creation of the manifest. However, the assertions in the manifest are not necessarily accurate."**

**That is our claim law, written by C2PA's co-founder.** Integrity survives; the assertion about origin does not. Our anchor tier claims exactly the first thing and refuses exactly the second.

**This is the single most useful quote found in the entire landscape walk for the differentiation slide**, and it should be used carefully rather than triumphantly. **It is not an admission of weakness. It is a correct statement of what cryptographic provenance can do, from the people who built the standard**, and our position is that we say it out loud on the page while the ecosystem's marketing does not. **Pair it with the Verisk detection-is-reactive quote: in both cases the strongest statement of our argument comes from the incumbent.**

### 2. The mechanism was known to Microsoft before it was demonstrated, which strengthens claim law again

**"Available protections to stop a key being used by an unauthorized application are very limited."** January 2026, in a Microsoft Research report, seven months before Buchanan's forgeries.

**The flaw is now stated by three independent parties before or at the demonstration:** Krawetz from first principles in February 2024, Microsoft Research in January 2026, and Buchanan empirically in August 2026. **Our prohibition on pairing a hardware word with a truth word is not a cautious house style. It is the consensus position of everyone who has looked closely, including the standard's own authors.**

### 3. ⚠ The two sources together are worth more than either alone, and this is the sharpest finding

**The same document that states the mechanism also assumes mobile is safe from it:** "both Android and iOS can distinguish rooted from non-rooted devices."

**Buchanan's contribution is precisely the seam between those two statements.** Microsoft knew keys can be misused by an unauthorized application, and believed rooted-device detection contained the risk on mobile. **Android cannot detect root-by-exploit, so the containment does not hold, and the mechanism Microsoft had already named applies on the platform Microsoft had excluded.**

**For escalation 20 this matters directly.** It shows the failure was not an obscure edge case that only an offensive researcher would find. **It was a documented mechanism plus one wrong assumption, in the report of the organization that co-founded the standard.** Any per-capture attestation we build on Android inherits both.

### 4. Their remedy is the cloud, and ours architecturally cannot be. State this honestly.

**Microsoft's answer to edge insecurity is that the high-security environment is the data center**, where "service administrators... are motivated and can be trusted."

**Our architecture refuses that by design: client-side re-derivation, no backend, no server of ours.** So the incumbent's own remedy is the thing we will not adopt.

**This is a genuine tension and must not be spun.** The honest framing is that **we are solving a different problem with a different trust model.** Their high-confidence path relocates trust into administrators who "can be trusted"; **Krawetz's seven-trust enumeration and our anchor tier are about how many parties must be trusted for the check to mean anything.** Trusting a data center administrator is a smaller number of parties than trusting a certificate ecosystem, and it is not zero. **A hash recomputation against a public record consults nobody's judgment. That is the comparison to make, and it is fair to both sides.**

### 5. They name our niche without meaning to

**"A rising need for secure provenance implementations for local capture... including in areas with intermittent or interrupted internet access."**

**The report identifies offline and intermittent-connectivity capture as important, unserved, and structurally incompatible with its own high-confidence path.** Our sovereign mode and client-side verification sit exactly there. **Worth carrying into positioning, with the caveat that they are describing crisis and human-rights documentation rather than insurance.**

### 6. What it does to RF-3, and it cuts both ways

**Supporting:** the strongest available third-party statement that this direction is necessary is finding 5, "it is essential to implement secure enclaves within the device hardware."

**Bounding, and this is the part to carry:** their own account of what secure edge signing requires is **"protection of the communication path with the secure component"** and **"requiring secure input channels from various sensors."** **That is the same conclusion Vronicle reached and the same one Buchanan reached: the enclave must own the pipeline, not merely the key.** Three independent sources, three directions of approach, one answer. **RF-3's amendment is well supported.**

### 7. A near-term consumable for the verdict ladder

C2PA v2.3 signing certificates now "reflect the security state of the environment," and the Conformance Program "defines and enforces security levels." **If we ever consume third-party credentials, the security level is available and should grade into our own tier rather than being flattened into present-or-absent.** Consistent with the fail-closed device-root ruling in claim law.

## Open questions

- **Sections II, III, V and VII were skimmed, not read line by line.** The sociotechnical reversal-attack material in Section V is the most likely to repay a full read, because **"making authentic content appear synthetic"** is the liar's-dividend failure our mission statement names and we have no node on it.
- **Is there a public C2PA or industry response to this report?** It is unusually critical for a founding member.
- **Does the "assertions are not necessarily accurate" concession appear anywhere in C2PA's own public-facing material**, or only in a member's technical report? Item 6 found Verisk holds a C2PA seat and never mentions C2PA publicly; this is a related question about what the ecosystem says where.
- The report cites Google's September 2025 security blog as its basis for mobile tractability. **Worth reading that blog directly** to see how strongly Google stated it, given what followed.

## Child links to follow

- Section V of this report, sociotechnical reversal attacks, read in full
- Google Security Blog, September 2025, "How Pixel and Android are bringing a new level of trust to your images with C2PA Content Credentials"
- Eric Horvitz, "On the horizon: Interactive and compositional deepfakes" (2022), cited in this report
- [[buchanan-c2pa-android-broken-2026]], which falsifies this report's mobile assumption
- [[vronicle-tee-video-provenance]], which reaches the same enclave-must-own-the-pipeline conclusion from the design side
