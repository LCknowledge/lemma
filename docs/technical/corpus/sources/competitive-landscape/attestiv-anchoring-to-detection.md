---
node: attestiv-anchoring-to-detection
cluster: competitive-landscape
themes: [capture-provenance, decentralized-substrate, insurance-economics, indelible-positioning, anchor-vs-reach, market-demand]
status: analyzed
title: "Attestiv: blockchain media fingerprinting for insurance, 2018, and what its 2026 positioning looks like"
author: "Attestiv (Nicos Vekiarides, CEO and Co-Founder); plus third-party coverage of the 2021-era partnerships"
url: https://attestiv.com/technology/
source_type: org-site
date_published: 2026-08-13
date_captured: 2026-09-08
epistemic_status: "primary vendor material, homepage and technology page read in full via a rendering browser; two older blog URLs failed to render their article bodies and were not read. **The central observation here is a comparison between 2021-era third-party coverage and Attestiv's current own pages. That is a real and checkable contrast, but the INTERPRETATION of it is inference and is labelled as such throughout.** Nothing below should be repeated as a statement about Attestiv's strategy without asking them."
relevance: "the closest architectural precedent to indelible.Imagery that exists: blockchain fingerprinting of media for later validation, aimed at insurance, since 2018. Its apparent movement toward detection-first positioning is the most important cautionary signal in the landscape and must not be spun."
parents: [deepfake-detection-vendors]
children: []
cite_authors: Attestiv
cite_year: 2026
cite_date: 2026, August 13
cite_title: Attestiv technology
cite_publisher: Attestiv
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# Attestiv, and a question we should be uncomfortable about

## Summary

**Attestiv built our architecture, in our beachhead, seven years before us.** Founded 2018, "patented tamper-proofing blockchain technology," fingerprinting media to a distributed ledger so it can be validated later, sold into insurance claims. **In 2026 its homepage is a detection and scoring product, and blockchain fingerprinting appears on the technology page as an optional feature.** That contrast is the finding. What caused it is not established, and we should find out before we assume.

## Key claims (with quotes)

### What the 2021-era coverage describes

Attestiv "provides authenticity and validation for digital photos, videos and documents using **patented tamper-proofing blockchain technology** and AI analysis," and it "is able to secure data by **fingerprinting each item to the blockchain**." The platform "optionally stores a fingerprint on a blockchain (distributed ledger) where **it cannot be changed, enabling validation at any point in the future**," assuring "the authenticity of digital media **captured by any person or device**."

Sector focus: "insurance, healthcare, public safety, government, and media." Partnerships in that era: **ACD (AutoClaims Direct)**, **Click-Ins**, **Intellagents**, and **Algorand**.

### What their technology page says in 2026

> "We score each item from 0 to 100 based on anomalies detected by multiple models. **We optionally store a unique fingerprint enabling validation or duplicate detection at any point in the future.**"

**Their nine named models are all detection:** Metadata, Shallow Fakes, Reuse, Deepfake, Internet, Contextual Analysis, Intent, Subjective, Features.

Process: "1. Intake via app or API · 2. Analysis and tamper detection · 3. Validation & Reporting · 4. Automation (optional)."

And on capture: "Attestiv analyzes data from any source, **whether from the point of capture or whether it originated externally** from an outside party."

> **Re-fetched independently on 9 September, and it confirms the 8 September capture with one addition worth having.** The homepage finding below is that blockchain, fingerprint, ledger and anchor are absent there. **The same is true of the technology page for three of the four: "blockchain," "ledger" and "hashing" appear nowhere on it either.** The single surviving trace of the patented architecture on Attestiv's technology page is the word **"fingerprint," qualified as "optionally."** **So the absence is not a homepage marketing choice. It reaches the page where a buyer goes to read how the product works.**

### What their homepage says in 2026

**Entirely detection.** "Attestiv's AI detection software," "Our program detects AI-generated content, including deepfakes," "a combination of rapid AI and rules-based models, validated against large data sets **to score files and determine a probability for fraud**."

**The words blockchain, fingerprint, ledger and anchor do not appear on the homepage.**

Their own honesty note is worth keeping: "**While no detection system is infallible**, organizations worldwide trust our software."

Current product line includes **DeepScan**. CEO and co-founder is **Nicos Vekiarides**. An August 2026 post is titled "7 Ways Submitted File Validation Can Help Reduce Claim Leakage," and an August 2026 customer note describes **MyGoPen**, a fact-checking organisation, using Attestiv on AI-generated media.

### The patent, and it is our architecture claimed in 2018

**WO2019246188A1, "Atomic capture using a distributed ledger, for proof of authenticity and/or real time visual validation."** Assignee **Attestiv Inc**. Inventors **John W. Bates, Thomas Mark Morley, Emmanuel Parasirakis, Nicos Vekiarides**. **Priority date 22 June 2018**, filed 19 June 2019, published 26 December 2019.

**Abstract, verbatim:**

> "Techniques for proving authenticity of data files, such as digital photos. An authentication/indexing server content from a client device such as a mobile device, and generates or receives other related data such as a reference to the content object, **a fingerprint for the content object**, and other metadata indicating for example a timestamp related to the content object. **The fingerprint is inserted into a distributed ledger, with the distributed ledger returning a ledger address.**"

**The properties it claims are, point for point, the ones we describe as ours:**

- Fingerprinting occurs **"at or near capture time"** within the mobile application workflow
- **"the distributed ledger in turn contains the original metadata (but NOT the content itself)"**
- **"This metadata, once written on the distributed ledger, is unmodifiable"**
- Verification is recomputation: "the original asset's fingerprint can be regenerated and compared against the fingerprint retrieved from the ledger"
- **Edit lineage:** a "manifest object containing the transaction object, the ledger address, and a list of the content object and, optionally, related edits," where "the original content is preserved with a map to its edited versions, so that if at any point the authenticity of the edited content is challenged, the original can be used as a reference"

**⚠ One unresolved technical detail that matters a great deal.** The patent text describes generating "a fingerprint" and reads as cryptographic. **Attestiv's own marketing describes "perceptual fingerprinting" on a blockchain.** Those are different things with different security properties, and **which one the product actually anchors is not established.** See the analysis below.

### DeepScan, July 2026, and the CEO's own framing

Launched **8 July 2026**. Described as "a major architectural shift... moving **from detecting fake or manipulated media in isolation to validating whether submitted photos, documents, audio, and video can be inherently trusted within the specific context of a business workflow.**"

**Nicos Vekiarides, CEO:**

> "**Deepfake detection has become a necessary part of validating customer-submitted files, but it is not sufficient on its own.**"

and the platform moves "from isolated forensic signals to configurable validation workflows."

**A named insurance customer, which is more than we have from most vendors.** Josiah Siegmund, FCLS, SIU Unit Manager at **NARS**: "Their clear reports, responsive analysts, submitted file validation support, and identification of highly realistic forgeries have enhanced our ability to prevent improper payments."

Target sectors: "insurance, financial services, fraud prevention, risk management, compliance, claims processing, and customer onboarding." Claims "industry-leading accuracy and drastically lower false positive rates."

**Blockchain, fingerprinting and anchoring are not mentioned anywhere in the release.**

## Relevance to indelible

### 1. We are not first, and the precedent is closer than Truepic or Numbers

`truepic-numbers` names Truepic as the centralized-PKI neighbour and Numbers Protocol as the closest architectural sibling. **Neither is as close as this.** Attestiv combined **media fingerprinting to a distributed ledger** with an **insurance claims go-to-market**, which is our exact pairing, in 2018.

**Any claim that this combination is novel is wrong, and the honesty check in `truepic-numbers` now has a sharper example behind it.**

### 2. The uncomfortable question, stated plainly

**A company with our thesis, in our beachhead, with patents and partnerships, appears to lead with detection in 2026 rather than with anchoring.**

**Three explanations are available and we do not know which is true:**

**One, anchoring did not sell.** Carriers may have found a probability score easier to buy than a new capture requirement, because scoring works on files they already receive and anchoring requires changing how evidence is collected. **If so, that is a go-to-market finding that applies directly to us and it is more valuable than any competitive intelligence in this cluster.**

**Two, marketing simplification.** Detection is legible to a claims buyer and "blockchain" is not, especially given that this industry's own risk research frames blockchain as crypto (see [[verisk-emerging-issues-no-evidence-program]]). The capability may be intact and simply not the headline.

**Three, sequencing.** Detection may be the wedge that gets into the workflow, with fingerprinting retained as the differentiator once inside. **That would be a strategy worth learning from rather than fearing.**

**The DeepScan launch narrows this, and not in a comfortable direction.** Vekiarides' own diagnosis is that **detection "is not sufficient on its own."** He is right, and it is the same diagnosis we make. **His answer is configurable workflow context and business-data validation. It is not the anchor his company patented in 2018.**

**That is a revealed preference from the closest precedent we have**, and it is the strongest available evidence for the first explanation. **It is still not proof.** A patent can be held and unmarketed; a launch release is not a product roadmap; and "optionally" on the technology page means the capability is at least nominally alive.

**We must not pick the flattering reading.** The observable facts are: a 2018 priority date on ledger-anchored capture, 2021 coverage leading with blockchain, a 2026 homepage that never says the word, and a 2026 launch whose answer to detection's insufficiency is workflow context. Everything else is inference.

### 3. What it changes about our positioning either way

**"Point of capture" is not our exclusive ground even in insurance.** Attestiv explicitly analyses media "whether from the point of capture or whether it originated externally."

**Where we still differ, on the public evidence:**

- **Their fingerprint is optional; our anchor is the product.** Their process diagram runs intake, analysis, reporting, automation. Anchoring is not a step in it.
- **Their output is a score from 0 to 100.** Ours is binary at the anchor tier and refuses to upgrade below byte-identity. **A probability and a recomputation are different kinds of evidence**, which is the same distinction we draw against Amped in [[amped-authenticate-forensics-tier]].
- **Sovereign mode and proof without disclosure** have no counterpart described in their material, though absence of description is not absence of capability.

**None of these are large enough to be complacent about.**

### 4. Their FAQ contains the false-positive problem stated from the vendor side

"In the rare event of a misidentification, the Attestiv program provides mechanisms for users to **report false positives.**" **A detection product needs a false-positive appeals process. An anchor check does not**, because it does not accuse anyone; it either finds a record or does not. That is a real and quiet advantage, and it connects to the 36 percent of consumers who fear wrongful denial in [[verisk-state-of-insurance-fraud-2026]].

## Open questions, and the first two are the priority

- **Is the anchored fingerprint cryptographic or perceptual? WORKED 8 September, UNRESOLVED on public sources, and the evidence now leans cryptographic.** Their own description of the behaviour is exact-match: **"If an altered version of that content is uploaded, it will no longer match."** A perceptual hash would still match a mildly altered version, since tolerance to alteration is the whole purpose of perceptual hashing. **So the described behaviour contradicts the word "perceptual," which may be loose marketing.** The patent language reads cryptographic. **Recorded as unresolved rather than decided; only their documentation or an engineer settles it.** **Worked again on 9 September and it remains unresolved, but every new piece of evidence leans the same way.** Their own explainer page says an "Attestiv fingerprint is a unique identifier that is **calculated using the bits from either a file or a data stream**," which is the vocabulary of a hash over bytes rather than over perceptual features. **And across three granted Attestiv patents now read, no perceptual hashing is described anywhere**, while US11709823B2's specification refers to an "encrypted fingerprint of metadata contents" and to fingerprints used as deterministic lookup keys. **Adobe's patent, by contrast, explicitly recites both cryptographic and perceptual hashing, which shows the drafting convention exists and Attestiv's filings do not use it.** **Four independent sources now lean cryptographic and none leans perceptual. It is still not settled, because "leans" is not "states," and the unblocker is now precisely named: Attestiv's API documentation, or an engineer.** **This is now the most important open question about them**, because it decides whether their anchor is our anchor. **Our own canon demotes perceptual hashing from proof to discovery-only (ADR-008, June 2026).** If Attestiv anchors a perceptual fingerprint, their ledger record is reach-tier by our doctrine: robust to re-encoding and fuzzy, therefore forgeable at the margin. **That would be a genuine architectural difference in our favour, and it might also explain the drift toward scoring: a probabilistic anchor invites a probabilistic product.**
- ~~Why did the positioning move?~~ **Partially answered by the DeepScan launch.** Their stated reason is that detection alone is insufficient and workflows need context. **What is still unanswered is why the anchor is not the answer to that**, given they hold the patent.
- **Do any customers actually use the ledger feature?** NARS is a named, quotable insurance customer. **What they buy is the question.**
- Which chain, and is the Algorand relationship current? Their Algorand blog post would not render.
- What do the patents actually claim? **Attestiv's patents are a primary source and an L1 matter**, given they cover fingerprinting media to a ledger for later validation. **Routed alongside the Birthmark prior-art item.**
- Are the ACD, Click-Ins and Intellagents partnerships still active? Those are insurance distribution relationships and their status indicates whether the insurance motion worked.
- Is MyGoPen a paying customer or a goodwill deployment? A fact-checking organisation is a media use case, not insurance, and it may indicate where traction actually came from.

## Child links to follow

- The SecureITWorld interview with Nicos Vekiarides, July 2026
- Attestiv's patent filings, for L1
- ACD, Click-Ins and Intellagents partnership status
- [[truepic-numbers]], whose "closest sibling" framing this node revises
- [[deepfake-detection-vendors]], the category node this sits under
