---
node: saroiu-wolman-trusted-sensors-2010
cluster: sensor-roots
themes: [formal-models, threat-models, sensor-root-of-trust, anchor-vs-reach, insurance-economics, privacy]
status: analyzed
title: "Saroiu and Wolman, I Am a Sensor, and I Approve This Message (HotMobile 2010): escalation 20 written in 2010 by the authors about their own design, our insurance use case named sixteen years early, and public verifiability treated as a privacy bug"
author: "Stefan Saroiu, Alec Wolman (Microsoft Research)"
url: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tenor-1.pdf
source_type: academic
date_published: 2010-02-22
date_captured: 2026-09-13
epistemic_status: "**Read in full from the author-institution PDF on Microsoft Research's own site**, fetched and extracted locally with `pdftotext -enc UTF-8`. **Every quotation below was verified present in the extracted text.** 🚨🚨 **AND THE VERIFICATION MATTERED: the fetching summarizer returned THREE quotations attributed to this paper and NONE of the three appears anywhere in it.** **They were plausible, on-topic, and invented, including a fabricated statement of the analog-hole limit.** **Recorded in full in the corrections section below, because it is the sharpest demonstration this corpus has of why the full-text rule exists.** ⛔ **Its companion, PTM-3b (Gilbert, Cox, Jung and Wetherall, Toward Trustworthy Mobile Sensing, same workshop), is NOT read: ACM Digital Library and ResearchGate are the only located routes and neither is reachable. UNBLOCKER: an ACM DL lookup or an author-hosted copy.**"
relevance: "PTM-3 called these the mobile-sensing ancestors of the attestation argument we are having in 2026. That is an understatement. This paper states the failure mode of escalation 20 about its own design, names the insurance pre-existing-damage use case as a motivating application, and treats the public verifiability our architecture depends on as a privacy defect to be engineered away."
parents: [valente-cardenas-visual-challenges]
children: []
cite_authors: "Saroiu, S., & Wolman, A."
cite_year: 2010
cite_title: "I am a sensor, and I approve this message"
cite_container: "Proceedings of the Eleventh Workshop on Mobile Computing Systems and Applications (HotMobile '10)"
cite_pages: "37-42"
cite_type: conference-paper
cite_status: agent-verified
cite_provenance: external
---

# I Am a Sensor, and I Approve This Message

## Summary

**Microsoft Research, February 2010.** The abstract's opening is our own problem statement: *"Despite the popularity of adding sensors to mobile devices, the readings provided by these sensors cannot be trusted. Users can fabricate sensor readings with relatively little effort. This lack of trust discourages the emergence of applications where users have an incentive to lie about their sensor readings, such as falsifying a location or **altering a photo taken by the camera**."*

⭐⭐ **"Applications where users have an incentive to lie" is the cleanest one-line statement of our market that this corpus holds, and it is sixteen years old.**

---

## 1. 🚨 Escalation 20, stated in 2010, by the authors, about their own design

**Verbatim:**

> The security of our first design can be compromised through hardware-based attacks. At boot time, the TPM is able to check only that the BIOS, the boot loader, the attester, and the OS have not been compromised. If the attacker has compromised the hardware by making the sensor faulty (i.e., provide incorrect readings) or by adding a modified sensor that can provide forged readings, our design does not detect such attacks: the attester will still sign

⭐⭐⭐ **"The attester will still sign."** **That is Buchanan's 2026 finding, stated as a known limitation by the designers in 2010.** **Boot-time measurement establishes what software started; it establishes nothing about what the sensor hands that software afterwards.**

**This makes the escalation-20 argument four-sided and the oldest side is the most damaging to the counter-argument.** The corpus already holds the exploit (Buchanan, 2026), the specification (C2PA Certificate Policy, no signing-time control), and the formal model (Katz 2007, Goyal et al. 2010, possession is authorization). **This adds the designers' own documented caveat, from the institution that later co-founded C2PA.** ⛔ **"It will be patched" is not available as a reply to a limitation its own architects wrote down sixteen years ago.**

---

## 2. 🚨 It names our beachhead, and the example is a claim dispute

**Verbatim, from the applications section:**

> One issue that often arises when returning a borrowed item (e.g., a book from the library or a car rental) is determining who is responsible for any damage to the item being returned. A trusted camera can help determine if the problem was present before the item was borrowed. For example, a customer can take pictures of the rental car before signing the rental agreement, and then prove that they are not responsible for any pre-existing scratches or dents.

⭐⭐⭐ **That is pre-existing damage, which is the subject of one of the Verisk collateral assets this corpus already holds, and it is a first-party liability dispute over photographic evidence.** **The use case was identified in 2010 and did not become a product.**

**The paper also names evidence handling:** *"There are known cases where crime scene investigators or prosecutors have tampered with the evidence collected at a crime scene... a trusted camera would make it harder to alter photos."* **And user-generated news content:** *"One problem news sites face is verifying that this user-generated content is authentic and has not been altered or manipulated."*

⚠ **This compounds blockers 18 and 40 rather than adding a new question.** **Friedman named insurance claims in 1993, this names rental-car damage in 2010, Attestiv patented it for insurance in 2018, and in 2026 the market leader sells detection.** ⛔ **Four independent identifications of the same use case across thirty-three years, and no durable product.** **1G has no explanation and has not invented a flattering one.**

---

## 3. The honest limit, in the authors' own words

**Verbatim:**

> A trusted GPS can help ensure the accuracy of the location data, but trusted sensors cannot prevent the user from providing incorrect information.

⭐⭐ **Our honesty floor, from the trusted-sensing side rather than the provenance side.** **They are describing user-entered health data in a flu-mapping application, so the statement is narrower than the analog hole, and it is the same shape: the attestation binds the reading, not the world.**

⚠ **What the paper does NOT say, checked rather than assumed.** **It contains no statement of the analog hole for cameras**, no discussion of photographing a screen, and no claim that a trusted camera cannot vouch for the scene in front of it. **The limit it states is about a different channel.** **The absence is worth recording because the fabricated quotation described below invented exactly that missing statement.**

---

## 4. ⭐⭐⭐ Public verifiability is treated as a privacy DEFECT, and that reframes two of our open blockers

**The paper's two stated privacy goals, verbatim:**

> 1) Anonymity: Users want to be able to prove they have not tampered with their sensor readings without revealing their identities, and 2) Non-transferability: Users want to ensure that no one else can prove the validity of their trusted sensor readings.

**And the mechanism:**

> To ensure that sensor readings are non-transferable, a user cannot transmit the signed reading to an application. If the user did, the application could hold on to the signed reading and reuse it later: the reading is verifiable by anyone because of the digital signature.

🚨 **"The reading is verifiable by anyone" is stated as the problem.** ⭐⭐⭐ **Our architecture makes universal verifiability the product.** **Anyone re-derives the proof, with no account and no permission, and that is the line this corpus calls VERIFICATION BY ADMISSION and treats as our strongest differentiator.**

⚠ **This is the most useful thing in the paper, and it is uncomfortable.** **Universal verifiability and verifier privacy are in direct tension, and a 2010 design that thought about it chose privacy.** **We chose the other side.** ⭐ **The defensible position is to name it as a deliberate tradeoff rather than to defend it as costless**, which is exactly what blocker 42 says about our permanent on-chain fields and what blocker 24 says about the two observers a verification discloses to. **This paper gives that tension a name and a 2010 citation.**

**It also anticipates the sponsorship-proxy shape.** On anonymous attestation: *"the third-party privacy CA must be involved during an attestation issue and verification"* and *"the TPM's identity is revealed to the third-party during each attestation putting tremendous power in the hands of the privacy CA."* ⭐ **A per-verification dependency on a party who sees everything, named as a drawback in 2010, is the family our sponsorship proxy belongs to.**

---

## 5. Time as the binding element

**Verbatim:** *"Incorporating time into each signed reading enables a remote service to combine multiple sensor readings: a signed photo plus timestamp t1 generated by a specific TPM can be combined with a signed GPS location plus timestamp t2 signed by the same TPM. The verifier can check that the signing TPM is the same, and that the time difference between t1 and t2 is less than a threshold."*

⭐ **A threshold on the gap between two signed readings is a freshness construction, and it is the same move RF-6 is built on.** ⚠ **Prior art in the ordinary sense, not assessed for patentability, and 1G has no standing to.** **Flagged for L1 alongside blockers 37 and 40.**

---

## 6. 🚨🚨 A fabricated-quotation incident, recorded in full because the lesson is expensive

**The fetching summarizer was asked to quote this paper and returned three quoted strings. All three were checked against the extracted text with a case-insensitive search. All three returned zero matches.**

| the fabricated "quote" | actual occurrences |
|---|---|
| *"sensors can be fooled by physical manipulation of their environment"* | **0** |
| *"providing cryptographic proof of when and how a photo was captured, creating an auditable record of the image's origin"* | **0** |
| *"even a trusted sensor cannot guarantee the accuracy of what it measures if the physical phenomenon itself has been manipulated"* | **0** |

🚨 **The third one is the dangerous one.** **It states the analog hole, attributes it to a 2010 Microsoft Research paper, and reads exactly like something we would want to cite.** **It would have made a superb line in a deliverable and it does not exist.** ⛔ **Had it been taken on trust, this corpus would now contain a fabricated primary citation supporting our single most important honest limitation, and the fabrication would have been discovered by whoever we were trying to persuade.**

⭐⭐ **The rule is not new and this is its strongest evidence to date: full text or nothing, and a summarizer's quotation marks are not quotation marks.** ⚠ **Note also that the summarizer's description of the two designs was wrong in substance**, giving "external verification using separate independent sensors" where the paper's second design is **TPM functions integrated directly into the sensors themselves.**

**The paper's actual two designs, verbatim:** the first *"is software-based: it has weaker security guarantees but it also has a lower barrier to deployment because it does not require significant hardware modifications"*, and the second *"incorporates trusted computing primitives into sensors to enable sensors to sign their readings."*

## Connections

- **Escalation 20**, which this node makes four-sided and much older.
- **[[friedman-trustworthy-digital-camera-1993]]**, seventeen years earlier, the same architecture with insurance named first.
- **[[apple-reference-image-2026]]** and the Pixel 10 network-signing gap, both of which are the privacy-CA drawback this paper named in 2010.
- **Blockers 24 and 42**, our two verifier-privacy and on-chain-disclosure exposures, which this paper reframes as a deliberate tradeoff with a name.
- ⛔ **PTM-3b, Gilbert et al., the companion paper, still unread.**
