---
node: guidewire-synthetic-media-four-pillars-2026
cluster: insurance-beachhead
themes: [insurance-economics, market-demand, capture-provenance, indelible-positioning, applied-stack, anchor-vs-reach, regulatory, threat-models]
status: analyzed
title: "Guidewire, 'Combating AI-Generated Media Fraud in Insurance Claims': the core-systems vendor tells carriers to require credentialed submissions"
author: "Michael T. Anderson, Global Industry Advisory Lead, Claims, Guidewire"
url: https://www.guidewire.com/resources/blog/industry-trends/combating-ai-generated-media-fraud-in-insurance-claims
source_type: article
date_published: 2026-01-16
date_captured: 2026-09-09
epistemic_status: "**primary, read in full in a rendering browser**, including both footnote citations. Vendor thought-leadership rather than a product announcement, so it states a recommended architecture and not a shipped capability. **Neither footnoted source was opened**: Shift Technology (5 Sep 2025) and Deloitte (24 Apr 2025). **Item 36's second half was completed 9 September**: Guidewire's cloud release notes (Jasper Mar 2024 through Qusar Aug 2026) were read, and the C2PA membership roster was checked. **No product announcement followed this post.** The Photocert partnership details come from Guidewire's own press release and marketplace listing plus Photocert's site; **Photocert's own product page returned a connection error and was NOT read directly**, so its technical methods are recorded from Guidewire's description and secondary coverage."
relevance: the most important distribution signal in the insurance beachhead, and the gap underneath it is sharper than the signal. Guidewire tells carriers to require credentialed submissions at intake, ships detection rather than provenance, and is not a C2PA member. Meanwhile Verisk is, and is the only insurance-sector member, which materially updates tracker item 6's read on Verisk's capture-side intentions.
parents: [friss-verisk-media-check-2025]
children: []
cite_authors: Anderson, M. T.
cite_year: 2026
cite_date: 2026, January 16
cite_title: Combating AI-generated media fraud in insurance claims
cite_publisher: Guidewire
cite_type: webpage
cite_status: ratified
cite_archived: "https://web.archive.org/web/20260609122732/https://www.guidewire.com/resources/blog/industry-trends/combating-ai-generated-media-fraud-in-insurance-claims"
cite_archived_date: 2026-06-09
cite_provenance: external
---

# Guidewire's four pillars, and the sentence that matters

## Summary

**Guidewire is the core claims system a large share of the P&C market runs on. In January 2026 it published a recommended architecture for synthetic-media fraud, and it recommends provenance at intake.**

**That is a demand signal from the platform layer, not from a point vendor**, and it is the strongest one in the corpus. It is also a gap: **what Guidewire recommends carriers require is a standard that our own primary reading shows is stripped in transit, has revocation that does not propagate, and has six conforming products at its highest assurance level.**

## Key claims (with quotes)

### ⭐ The sentence that matters most

Under **Pillar 1, Precision Detection and Digital Forensics**:

> "**Content Provenance and C2PA Verification.** C2PA content credentials help adjusters validate where and how a photo, document, audio or video was captured. **By encouraging or requiring credentialed submissions through portals and partner ecosystems, insurers create a tamper-resistant chain of custody.**"

**"Encouraging or requiring credentialed submissions through portals" is the core-systems vendor describing capture provenance as an intake requirement.**

And again under **Pillar 4, Cross-Industry and Cross-Carrier Collaboration**:

> "**Shared Provenance and Authenticity Ecosystems.** As more industries adopt C2PA content credentials, insurers gain clear insight into where digital content comes from and how it moves across systems."

### The problem statement, and their taxonomy

> "The insurance industry is seeing a sharp rise in AI-generated and manipulated media used to defraud claims systems."

**Three forms they say claims teams encounter:**

- **Deepfakes:** "AI-generated video or audio impersonations, such as bogus witness statements or fabricated event footage"
- **Shallow Fakes:** "Simple yet effective alterations like **cropping, splicing, or reusing images from prior claims**"
- **Synthetic Media:** "Fully fabricated images, videos, voices, individuals, and even businesses... **often indistinguishable from authentic content**"

> "Traditional review methods and legacy fraud models weren't designed to detect these manipulations. **As claim automation and straight-through processing increase, insurers should embed AI-driven authenticity verification at the core of their claims operation.**"

### The other three pillars, compressed

**Pillar 2, Human-Centered Protection for Vulnerable Claimants**, includes **"Real-time Liveness Verification"**: "Live video walkthroughs, dynamic gestures, and **geolocation-stamped recordings** create verification steps that deepfake systems have trouble replicating." Also voice biometrics, sentiment and confusion detection, behavioural biometrics, and delayed review for at-risk populations.

**Pillar 3, Integrated and Scalable Claims Operations**, includes an operational metric worth noting: **"File Acceptance Rate Over Referral Volume... fewer false positives, higher SIU conversion, and faster cycle times for legitimate claimants."**

**Pillar 4** adds industry data sharing and "Banking-Style Fraud Intelligence Networks."

### ✅ It independently confirms our quarantine reasoning

**The 20-to-30 percent figure appears in the opening paragraph**, attributed in footnote 1 to:

> "Shift Technologies: *2025-The year US P&C insurers must modernize fraud detection, here's why*, **September 5, 2025**"

**That is exactly the origin and date our corpus traced on 7 September**, when tracker item 10 established the figure came from Shift Technology on 5 September 2025 with no stated methodology, and drifted from 25-30 to 20-30 in transmission.

**Guidewire's own footnote confirms the provenance and the drift.** It says 20-30; the origin says 25-30. **The figure stays quarantined, and we now have the citing document's own reference confirming why.**

### One new figure, sourced, and unopened by us

> "a 2025 Deloitte survey found that **35% of insurance executives now rank fraud detection among their top priorities for generative AI investment**"

Footnote 2: Deloitte, 24 April 2025. **Not opened. Do not use until it is.**

## ⚠ What Guidewire actually ships, checked 9 September (completing item 36)

**No product announcement followed the January 2026 post.** Cloud releases read from **Jasper (Mar 2024) through Qusar (Aug 2026)**: Jasper, Kufri, Las Leñas, Mammoth, Niseko, Olos, Palisades, Qusar. **C2PA, content credentials and provenance appear in none of them.**

**The one related capability is a third-party marketplace accelerator, and its timing inverts the reading:**

> "**Photocert Accelerator for Photo and PDF Tampering Analysis for ClaimCenter** to prevent the possibility of photo and document fraud with AI-powered visual inspection."

**Shipped in the Las Leñas release, December 2024. Photocert became a Guidewire Solution Alliance Partner in February 2023.** So the capability predates the blog post by **fourteen months**, and the partnership by nearly three years.

**And it is detection, not provenance.** Per Guidewire's own description, Photocert "performs an extensive suite of tests to **detect tampering, metadata inconsistencies, and AI-generated images**."

**So the position is: Guidewire recommends provenance and ships detection.** The gap between the recommendation and their own platform is the same shape as the gap between the recommendation and C2PA's deployed reality.

*(Photocert is a UK company at `photocert.co.uk`; its own site returned a connection error and has not been read. Guidewire's marketplace reports **175+ solution partners and 185+ integrations**. A Photocert case study claims **30% reduction in claims processing time and 20% increase in customer satisfaction**, vendor-stated with no method: **treat as quarantined.**)*

## ⭐ C2PA membership, and this changes what we thought about Verisk

**Checked against the C2PA membership roster, 9 September 2026:**

| Company | C2PA member? |
|---|---|
| **Verisk Analytics** | **YES, General Member** |
| **Guidewire** | **No** |
| FRISS | No |
| Shift Technology | No |

**Verisk is the only insurance-sector member of C2PA.**

**⚠ This materially updates tracker item 6.** That item asked whether Verisk has a capture-side roadmap and concluded *"no sign of one"* across four of their publications, with the caveat that "absence in marketing is not absence in engineering; probability lowered, question not closed."

**Membership is evidence in the other direction, and it was not in view when that conclusion was reached.** A General Member has a seat in the body that defines capture-time provenance. **It does not establish intent, and it does establish position.** Item 6 should not be treated as settled.

**And note the asymmetry that follows:** the incumbent *detection* vendor is inside the standards body; the core *platform* recommending the standard is not; and no other insurance or insurtech company is at the table at all.

## 📝 Lexicon candidates, staged not promoted

**Per C.I.C. direction, 9 September: this material is a stem for positioning language that should refine before it qualifies for the Translation Lexicon.** Staged here so it is not lost and not prematurely canonised. **Owner for refinement and promotion: S4.**

**None of these has been tested in a room.** They are drafts derived from primary sources in this node.

**1. On agreeing with the buyer's platform vendor.** *(Strongest candidate. It concedes rather than attacks, which is the register that works.)*

> The core system your claims run on already says provenance belongs at intake. **We agree with them about that completely.** The only thing we would add is that a credential which travels attached to the file is the part that does not survive the journey.

**2. On the recommend-versus-ship gap.** *(Needs care: it must not read as an attack on Guidewire, who are right about the direction.)*

> The recommendation is to require credentials. The tooling that shipped is tampering analysis. **That is not a criticism, it is a description of how new the capture side is**, and it is why the question of what a portal should actually accept is still open.

**3. On the chain-of-custody register.** *(Borrowed vocabulary, deliberately. "Tamper-resistant" is their word and is more careful than "tamper-proof.")*

> Tamper-resistant chain of custody, established before the file exists rather than inferred after it arrives.

**4. On the equity tension, which nobody in the industry has named.** *(Highest-risk and possibly highest-value. Test carefully.)*

> Requiring a credential a claimant's phone cannot produce excludes that claimant. **The same document that says protect vulnerable claimants also says require credentials, and nobody has reconciled those two.** A provenance layer that only works on flagship hardware behind a paid upgrade is not a fraud solution, it is a filter on who gets believed.

**5. On false positives as a buyer constraint.** *(Operational, and it maps to our verdict ladder.)*

> Carriers are being told to optimise for file acceptance rate over referral volume. **An exact match produces nothing to triage. Everything uncertain we label as uncertain rather than raising it as an alert.**

## Relevance to indelible

### 1. This is the distribution signal, and it is better than a competitor finding

**Point vendors selling detection tell us the market exists. The core platform telling carriers to require provenance at intake tells us the market is being built into the workflow itself.**

**Guidewire sits where claims actually happen.** A recommendation from that position propagates into procurement questions, RFP language and portal design in a way no vendor blog does.

**And note the mechanism they name: "through portals."** The carrier intake portal is exactly the boundary where a capture-provenance system either works or does not. **That is our integration point, described by the platform vendor, unprompted.**

### 2. ⚠ But there is a gap between what they recommend and what C2PA delivers, and it is our opening

**Guidewire recommends requiring credentialed submissions to create a "tamper-resistant chain of custody."** Our own primary reading says:

| What the recommendation assumes | What our primary sources establish |
|---|---|
| Credentials arrive intact at the portal | **Platforms strip them.** OpenAI, a C2PA steering member, states metadata "can be stripped, lost through uploads and downloads, or broken by transformations" |
| A credential means the capture is attested | **Only 6 products reach Assurance Level 2**, and no camera manufacturer appears in the registry at all |
| A compromised credential can be withdrawn | **Revocation is evaluated at the claimed signing time**, TSA certificates are never revocation-checked, and **nothing has ever been revoked** |
| Requiring credentials is achievable for claimants | The tier is **paywalled**: Sony needs "a separate upgrade license," and signing certificates run to a few hundred dollars a year |

**Say this carefully and without triumph.** The recommendation is sound in direction and the gap is real. **The honest framing: Guidewire has correctly identified that provenance belongs at intake. The question is what a portal should require, and a credential that travels attached to the file is the part that does not survive the journey.**

**That is a strictly better argument than attacking C2PA**, because it agrees with the buyer's own platform vendor about the goal and disagrees only about the mechanism.

### 3. Their "chain of custody" phrasing is the register to adopt

**"Tamper-resistant chain of custody" is how the platform vendor frames it to carriers.** That is legal-evidentiary vocabulary, not cryptographic vocabulary, and it pairs directly with the FRE 902(14) and Vermont § 1913 material in [[evidentiary-standing-hash-and-ledger]].

**Note the word they chose: tamper-***resistant***, not tamper-proof.** That is a careful word and we should match it rather than exceed it.

### 4. Pillar 2 is the mission language, arriving from the industry

**An entire pillar is about protecting vulnerable claimants** from AI-driven manipulation, naming older adults, recent immigrants, digitally inexperienced consumers, and "anyone dealing with emotional distress after a loss."

> "Trust has always been central to the insurance relationship, but the synthetic era demands a more deliberate approach."

**Our own framing is that the people with the least power are the easiest to disbelieve, exactly when being believed matters most.** **Here is the incumbent platform vendor making the same argument to its own market.** That is worth knowing before anyone assumes the values framing is ours alone or would read as soft in an insurance room.

### 5. Two threads that connect to open roadmap veins

**"Real-time Liveness Verification... live video walkthroughs, dynamic gestures, and geolocation-stamped recordings."** That is RF-4 territory being recommended to carriers today, alongside Sony's shipped depth check. **The frontier is more crowded than RF-4 records.**

**Voice biometrics, behavioural biometrics and sentiment detection** are all Pillar 2. **That is `SPRINT_STATUS.md` item 19's real-time identity vein, in a carrier-facing recommendation.** It supports the C.I.C.'s 8 September ruling that the detection tier is not to be discarded as "not our market."

### 6. The false-positive metric is a constraint we should design to

> "**File Acceptance Rate Over Referral Volume**... fewer false positives, higher SIU conversion."

**Carriers are being told to optimise for precision, not alert volume.** A system that flags too much is a cost, not a feature. **Our verdict ladder is well suited to this and should be presented in those terms**: an exact-match VERIFIED produces no false positives to triage, and everything uncertain is explicitly labelled as such rather than raised as an alert.

## Open questions

- ~~Did any Guidewire product announcement follow this post?~~ **CLOSED 9 September. None did.** Cloud releases Jasper (Mar 2024) through Qusar (Aug 2026) contain no C2PA, content credentials or provenance. **The only adjacent capability is Photocert, a marketplace accelerator shipped Dec 2024, fourteen months earlier, and it is detection.**
- ~~Is Guidewire a C2PA member?~~ **CLOSED 9 September. No. Verisk is, as a General Member, and is the only insurance-sector member.**
- **⚠ Reopened by that finding: does Verisk have a capture-side roadmap?** Tracker item 6 concluded "no sign of one" from their publications. **Membership in the standards body that defines capture provenance is evidence the other way, and it was not in view when that conclusion was reached.** Item 6 should not be treated as settled.
- **What does Verisk actually do inside C2PA?** Membership tier is public; participation, working-group seats and any contributions are not, and would be far more informative than the tier.
- **Photocert's own site was not read**, having returned a connection error. **Its actual technical methods are known only from Guidewire's description.** Whether it does anything provenance-adjacent, or is purely forensic analysis, is unconfirmed.
- **Deloitte, 24 April 2025**, the 35 percent figure, unopened.
- **Shift Technology, 5 September 2025**, the quarantined figure's origin, still unread in full by us.
- **What do Guidewire's portal products actually accept today?** The recommendation says "through portals"; whether their own intake supports credential checking is unstated.
- **Does "requiring credentialed submissions" have an equity problem?** Requiring a credential a claimant's phone cannot produce excludes them. **Pillar 2 is about protecting vulnerable claimants and Pillar 1 may work against it.** Nobody appears to have noticed the tension.

## Child links to follow

- Guidewire cloud release notes and any subsequent product announcement
- Deloitte (2025) on AI and insurance fraud, footnote 2
- Shift Technology (5 Sep 2025), the quarantined figure's origin
- [[friss-verisk-media-check-2025]], where the Guidewire figure was first quarantined
- [[c2pa-conformance-registry-2026]] and [[camera-manufacturer-tier-2026]], for the gap between recommendation and availability
- [[evidentiary-standing-hash-and-ledger]], for the chain-of-custody vocabulary
