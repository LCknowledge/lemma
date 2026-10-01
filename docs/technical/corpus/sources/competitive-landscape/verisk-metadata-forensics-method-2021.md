---
node: verisk-metadata-forensics-method-2021
cluster: competitive-landscape
themes: [insurance-economics, threat-models, indelible-positioning, anchor-vs-reach]
status: analyzed
title: "Verisk's image forensics blog series: the metadata method and its 2021 origins"
author: "Jim Hulett, ARM, FCLS (Verisk)"
url: https://www.verisk.com/blog/image-forensics-how-photo-data-can-reveal-claims-fraud/
source_type: article
date_published: 2021-11-08
date_captured: 2026-09-08
epistemic_status: "primary, BOTH POSTS READ IN FULL via a rendering browser. URLs supplied by the C.I.C. Two of a three-part series: *Image forensics: How photo data can reveal claims fraud* (8 Nov 2021) and *Uncovering digital media fraud with advanced forensics* (13 Dec 2021). The first post in the series, on binary forensics, was referenced but not read. Vendor material; the 2021 fraud figures are pre-CAIF-2022 and our corpus has already retired them."
relevance: the earliest statement of the doctrine Verisk still sells, with far more operational detail on metadata forensics than any later document. It also dates the "no hard data" admission to 2021 and exposes a tense change in their noise-pattern claim.
parents: [verisk-customer-facing-collateral]
children: []
cite_authors: Hulett, J.
cite_year: 2021
cite_date: 2021, November 8
cite_title: "Image forensics: How photo data can reveal claims fraud"
cite_publisher: Verisk Analytics
cite_type: webpage
cite_status: agent-verified
cite_provenance: composite
---

# Verisk's image forensics method, from the 2021 source

## Summary

The 2021 blog series is where the three-tier forensics doctrine originates, and it is **more technically candid than anything Verisk has published since.** It also contains the "no hard data" admission two years earlier than the version already captured, and a puzzling reversal in how they describe their own noise-pattern capability.

## Key claims (with quotes)

### The context that makes all of this matter: straight-through processing

> "Straight-through processing is considered the holy grail of digital claims, where insurers can intake, process, and pay claims automatically... Many carriers are progressing toward this goal in hopes of **fully automating nearly half of all non-injury claims by 2025.**"

> "But there are risks to creating that degree of speed and digital enablement, mainly digital fraud."

### The "no hard data" admission, now dated to 2021

> "While there's **no hard data on the scope of digital image fraud in claims**, indicators show the issue is growing."

**The same sentence appears in the 2023 white paper.** So the admission has stood, unchanged, for at least two years across two documents.

**The 2021 post also uses figures our corpus has retired:** "One in 10 insurance claims contains some element of fraud. And annually, fraud costs property/casualty insurers approximately **$38 billion**." That $38B is precisely the number CAIF later showed the 10-percent-of-incurred-losses method produces, and which CAIF itself replaced. See [[caif-insurance-fraud-2022]]. **Do not use either figure.**

### The metadata method, in operational detail found nowhere else

**Thresholds are tuned per line of business and per loss type**, not by blanket rule:

> "for a loss like fence damage, the metadata must match the location of the loss. But that same principle doesn't apply to an auto loss because a collision can occur at one location, and the photo can be taken at a body shop at a different location. Therefore, **the distance threshold for an auto claim is much greater than a homeowner loss.**"

**And the temporal logic inverts by claim type:**

> "if someone submits a photo for a fence claim, the metadata should show the photo was taken **after** the loss. However, for a **theft claim, the image should have been taken before the item was stolen.** If the metadata shows the photo is after the date of loss, then the claim is likely a suspicious one."

Their stated reason for the granularity: "Otherwise, adjusters and investigators will be **inundated with false positives.**"

The worked example, reused in every later document: a fence claim for September 2018 in West Palm Beach whose photo metadata read July 2015 in Lake Placid, "three years and 100 miles apart."

### Document forensics is stronger than later material suggests

> "For altered documents, it detects where the manipulation occurred and **reverts to the original document.** So, if the price of a receipt was altered, it detects that the price changed and **can often show you the price on the original document.**"

### A tense change worth noticing

**December 2021:** "At Verisk, **we've developed** technology that identifies if an image has more than one noise pattern."

**April 2023 white paper:** "At Verisk, **we're developing** technology that identifies if an image has more than one noise pattern."

**Same sentence, same capability, and the tense moves backwards over sixteen months.** Marketing copy is not a changelog and this may be nothing. **But it is the only place in the Verisk corpus where a capability appears to retreat, and the noise-pattern technique is their most technically ambitious claim.** Recorded, not concluded.

## Relevance to indelible

### 1. Straight-through processing is the real market context and we have been underusing it

**"Fully automating nearly half of all non-injury claims by 2025."** That was the industry's stated ambition in 2021, and the 2026 study shows the consequences arriving: 66 percent believe fraud goes undetected often, and the fast lane is where both documented fraud networks operated.

**The tension is structural and it is our opening.** Straight-through processing means **no human looks at the photograph.** Every forensic technique in Verisk's catalogue is a computation performed *because* nobody looked. **An anchor check is the only test in the landscape whose cost does not rise with the ambition to automate**, because it is a lookup rather than an analysis.

**Frame it as enabling automation rather than as catching fraud.** Their own conclusion says the point of forensics is "for processing legitimate claims" faster. **We should say the same thing, because for us it is more true: a capture with a record can be paid without being examined.**

### 2. The per-loss-type tuning is a real moat and a real fragility

The fence-versus-auto distance thresholds and the theft-photo-before-loss inversion are genuinely clever, and they represent years of domain tuning we do not have and should not pretend to.

**But every one of those rules reasons over metadata**, which their own 2026 guidance says is destroyed by ordinary file handling, which OpenAI says is routinely stripped, and which 13 percent of consumers told Verisk they consider it acceptable to edit or remove. **A finely tuned rule set over a forgeable, fragile field is precision built on sand.** Both halves of that sentence are true and we should say both.

### 3. Document reversion is a capability we should not underrate

Detecting a receipt alteration **and recovering the original price** is materially more than flagging suspicion. **We do nothing comparable for documents**, and our claim territory is imagery. **Concede documents cleanly.**

## Open questions

- **The first post in the series, on binary forensics, was not read.** It would complete the doctrine.
- Did the noise-pattern capability ship? The tense reversal makes this worth asking rather than assuming.
- What are the actual distance and time thresholds by line of business? Not published, and it would be the most useful competitive detail available.
- "Fully automating nearly half of all non-injury claims by 2025" was an ambition stated in 2021. **Was it met?** That number, if it exists, sizes the automated lane our wedge targets.

## Child links to follow

- Part one of the series, on binary forensics
- [[verisk-customer-facing-collateral]], where this doctrine is restated in 2023 to 2026
- [[caif-insurance-fraud-2022]], which retires the $38B and the 10 percent
