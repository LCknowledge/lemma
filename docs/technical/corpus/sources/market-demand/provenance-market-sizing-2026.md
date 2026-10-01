---
node: provenance-market-sizing-2026
cluster: market-demand
themes: [market-demand, indelible-positioning, capture-provenance, anchor-vs-reach]
status: analyzed
title: "Provenance market sizing (2026), the sizing test, and a TAM/SAM/SOM method for indelible"
author: multiple commercial market-research firms (Grand View, Data Bridge, Dimension, Fortune, MarketsandMarkets, Mordor, Research & Markets) + indelible analysis
url: https://www.grandviewresearch.com/industry-analysis/digital-provenance-market-report
source_type: forecast
date_published: 2026
date_captured: 2026-07-30
epistemic_status: commercial market-research forecasts. Methodology is opaque and every firm sells the report, so none of this is measurement. Figures are as reported by publicly visible summaries, not read from purchased reports. The METHOD section below is indelible's own analysis, not sourced, and should be read as reasoning rather than evidence.
relevance: resolves the open sizing question left by [[gartner-digital-provenance-2030]] and supplies the market-structure spine for indelible's financial models across product spinouts.
parents: [gartner-digital-provenance-2030]
children: [digital-evidence-management-market]
cite_title: Provenance market sizing, 2026
cite_type: report
cite_status: unverified
cite_provenance: composite
---

# Provenance market sizing (2026), and the TAM/SAM/SOM method

## Summary

Run against the corpus sizing test (does independent sizing exist, and do independent firms agree), **digital provenance passes decisively and deepfake detection fails**. This node records the figures, disqualifies digital evidence management as a TAM despite it being the largest number available, and sets out the market structure indelible's financial models should use. Written to be read by whoever builds the models, not only by the research walk.

**Glossary for downstream readers.** *TAM* total addressable market, everyone who could ever buy. *SAM* serviceable addressable market, the slice you could serve with your product and channel. *SOM* serviceable obtainable market, what you can realistically win in a defined period. *ACV* annual contract value, revenue from one customer in one year. *CAGR* compound annual growth rate.

## Key claims (with figures and sources)

### The sizing test

| Category | Independent sizing | Base year | CAGR | Verdict |
|---|---|---|---|---|
| Digital provenance | 3 firms | $3.17B–$4.2B (2025/26) | 21.5%–21.9% | **Passes, best in class** |
| C2PA content provenance solutions | 1 firm, named sub-segment | $2.06B (2026) → $5.12B (2030) | 25.6% | **Passes, closest to indelible's slice** |
| Content authenticity | 2 firms | $2.96B–$4.8B | 18.9%–22.3% | Passes, ~1.6x base-year spread |
| Disinformation security | 2 sources, irreconcilable | $7.8B (DMR 2026) vs Gartner $30B by 2028 | 14.5% (DMR) | Mixed |
| Deepfake detection | many | $168.7M–$15.7B | n/a | **Fails, ~100x spread** |
| TrustOps | none | no sizing exists | adoption curve only | **Fails, not a sized market** |

**Digital provenance detail.** Grand View: $3.7B (2025) → $4.2B (2026) → $16.9B (2033), 21.9%. Data Bridge: $3.17B (2025) → $15.05B (2033), 21.5%. Dimension: $3.7B (2026), 21.8% through 2035 → $21.6B. Three firms inside a 0.4-point CAGR band is the strongest convergence anywhere in this corpus, and stands in deliberate contrast to deepfake detection's two orders of magnitude.

### Adjacent markets

**Digital evidence management.** MarketsandMarkets $9.8B (2025) → $17.26B (2030), 12%. Fortune $10.46B (2026) → $22.04B (2034), 9.77%. Strategic Market Research $13.7B (2030). Precedence $21.98B (2035). Composition: **law enforcement 41% of end users**, software 43% of components, 73% of investigations rely on digital media.

**Insurance fraud detection.** Mordor $8.52B (2026); range across firms $7.90B–$11.32B. **Claims fraud sub-segment $2.54B.** Demand evidence: *"98% of insurers say AI editing tools are fuelling digital fraud"* and *"only 32% of insurers feel very confident detecting deepfakes."* Deepfake fraud attempts up 2,100% over three years, now ~6.5% of all fraud attacks.

**Identity and financial fraud.** Identity fraud losses exceeded $50B in 2025. Deloitte: generative AI could enable $40B of US fraud losses by 2027, up from $12.3B in 2023. UK financial services compliance spend £38.3B/year, up 12%.

## Relevance to indelible

### 1. Digital provenance is the defensible primary market

It passes the durability test [[disinformation-security-category]] applied to vocabulary, it is a Gartner top-ten trend through 2030 ([[gartner-digital-provenance-2030]]), and it names indelible's *function* rather than the threat it answers. This settles the open question that node left: **digital provenance beats content authenticity as the coarse category**, on convergence and on analyst standing.

### 2. Digital evidence management is disqualified as a TAM, despite being the biggest number

DEM is overwhelmingly **storage, case management and chain-of-custody workflow** bought by agencies (Axon / Evidence.com territory). indelible does not compete there; it produces the artifact those systems ingest. The buyer is an agency managing a caseload, not a record-maker proving a capture.

**Claiming a share of DEM would be a straightforward honesty-floor violation.** Use it as a demand indicator for the evidentiary use case, where the real precedent is [[project-dokaz-icc]], and never as a market to take percentage of. Logged explicitly because it is the largest and therefore most tempting number in the set.

### 3. TAMs cannot be summed, and this is the failure mode to design against

Every category above is defined by **technology**, and technologies overlap: digital provenance overlaps content authenticity overlaps deepfake detection; DEM contains content-authenticity spend; insurance fraud detection contains deepfake detection. Adding them double and triple counts the same dollars.

**The fix: analyst categories supply the TAM, but SAM must be redefined by buyer and job.** One carrier's claims budget cannot simultaneously be a newsroom's budget. Categories overlap; organisations do not. This is the single most important structural point in the node.

### 4. The recommended structure

**TAM (narrative only, never multiplied):** digital provenance, $4.2B (2026), 21.9%, Grand View. Answers "is this real and growing," then stops.

**SAM (two live slices, one reference case):**

| Slice | Buyer | Job | Anchor |
|---|---|---|---|
| Claims-photo verification | P&C carrier claims org | Establish a claim photo is an unaltered record | Claims fraud segment $2.54B |
| Source verification | Publishers, newsrooms | Verify a source image before publication | C2PA content provenance $2.06B → $5.12B, 25.6% |
| *Evidentiary capture (reference case, not revenue)* | Agencies, courts, investigators | Admissible record | DEM as demand signal only |

Holding evidentiary capture as a reference case rather than a revenue slice matches the settled position that legal value is downstream-dependent and only materialises once capture provenance is adopted upstream.

**SOM:** bottom-up per slice, time-boxed. Buyer count × ACV × penetration × ramp. **Sum only here.** This is the only line where addition is legitimate.

### 5. The insurance demand question is closed; the pricing question is not

The corpus and coordination layer previously recorded **zero claims adjusters interviewed**, leaving the insurance thesis resting on inference. **C.I.C. decision, 30 Jul 2026: that gap is closed.** The published evidence base is substantial and rests on reporting by people who have done the practitioner interviews, so first-party interviews are not a precondition for the demand claim. The 98% / 32% survey pair is the buyer stating both the problem and their inability to solve it by detection.

Two distinct questions live here and only one is now settled. **Demand** (do insurers have this problem, and do they know it) is answered. **Pricing** (what a carrier will pay, and on what unit) is not, and no volume of fraud-prevalence reporting answers it, because prevalence establishes the problem's size rather than a budget line. The ACV assumption in any model therefore remains the least-evidenced input, and should be carried as a band with a stated basis. See open questions.

### 6. Discipline notes for the financial models

- **One firm per chain.** A base year from Grand View with a CAGR from Data Bridge is incoherent; definitions and methodology are internally consistent within a report and not across reports.
- **Portfolio, not blend.** Multiple spinouts means parallel TAM→SAM→SOM chains sharing one cost base, not one averaged market.
- **Assumption-confidence column.** Mark every input as evidenced or inferred. ACV is the most load-bearing and least evidenced number in the model, so it belongs as a band with a stated basis, not a point estimate. Prevention is a **new budget line** rather than a substitution for existing detection spend, which makes ACV harder to anchor, not easier.
- **Keep SOM small.** Year-five SOM at 0.5%–2% of SAM is normal for a pre-entity, pre-revenue organisation. Inflating it loses sophisticated readers; understating it has never cost anyone a round.
- **Refuse one number.** "Deepfake detection $15.7B by 2026 at 42% annual" is the top of the ~100x spread flagged in [[deepfake-detection-vendors]]. It is the most-quoted and least defensible figure in the space.

### 7. The sentence that outperforms any TAM

From [[gartner-digital-provenance-2030]]: by 2029, organisations that have not adequately invested in digital provenance face sanction risks potentially in the billions. That converts the category from discretionary spend into liability exposure, which is what actually moves a budget line.

## Honest limits

1. **None of this is measurement.** Every figure comes from a firm selling the report; methodology is undisclosed and the market definitions are constructs.
2. **Figures are from public summaries, not purchased reports.** Base years, currencies and segment boundaries may differ from the full documents.
3. **Convergence is not independence.** Three firms agreeing at ~21.8% may reflect shared underlying assumptions or each other, not three separate measurements.
4. **The method section is our reasoning, not a source.** It should be argued for, not cited.
5. **No sizing exists for the environmental / scientific record-integrity application** (indelible.Earth). That slice is bottom-up only.

## ⛔ Attempt to read Grand View at source, 12 September 2026, and it failed

**PC-14 required this report read *at source* rather than as restated by a vendor, and reconciled against this node rather than added to it.** **It could not be done.**

**`grandviewresearch.com` returns HTTP 403 to a fetcher, and the rendering browser was denied the domain.** **No further route was attempted, because every other route is a restatement, which is the exact thing the item excluded.** **UNBLOCKER: the C.I.C. opens the page, or has report access.**

⭐⭐ **And the honest assessment, recorded so the item is not simply carried forever.** **The marginal value of reading it at source is low and this node already says why:** these are commercial forecasts whose methodology is opaque and whose publishers sell the report, so none of it is measurement. **Claim law separately forbids any artifact claiming a share of a stated TAM, whatever the number is.** ⚠ **So the best outcome from a successful read would be a slightly better-sourced figure that no deliverable may build on.**

**1G's recommendation, for the C.I.C. rather than for 1G to act on: kill PC-14 rather than carry it.** **The tracker requires a killed item to record why, and the why here is that the item cannot be completed as specified and its completion would not change anything we are permitted to say.**

## Open questions

- Does the C2PA content-provenance segment's $2.06B include capture-side tooling, or only downstream verification and display? The answer decides whether it is indelible's SAM or its adjacent market.
- What regulation does Gartner's 2029 "sanction risk" figure actually aggregate? [[eu-ai-act-art50]] is the obvious candidate given the August 2026 application date and 3%-turnover penalties, but it may include DSA or sectoral rules.
- What is a plausible ACV band for claims-photo verification at a mid-size P&C carrier, and on what unit is it priced (per seat, per claim, per capture, per policy in force)? Comparable published pricing from fraud-detection or identity-verification vendors is the most likely route to an answer now that first-party interviews are out of scope.
- Is there a sized market for scientific or environmental record integrity under any name, or is it genuinely uncategorised?

## Child links to follow

- Digital evidence management as an ingest market rather than a competitive one → [[digital-evidence-management-market]] ● (walked 30 Jul)
- ~~Insurance claims provenance, primary practitioner interviews~~, **retired 30 Jul 2026 by C.I.C. decision.** Demand is treated as established on published secondary reporting; pricing is tracked as an open question above rather than as a research branch.
- The regulation behind the sanction-risk figure → [[eu-ai-act-art50]]
