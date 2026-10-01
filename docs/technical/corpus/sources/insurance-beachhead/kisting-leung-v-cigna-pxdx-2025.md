---
node: kisting-leung-v-cigna-pxdx-2025
cluster: insurance-beachhead
themes: [insurance-economics, regulatory, anchor-vs-reach, indelible-positioning]
status: analyzed
title: "Kisting-Leung v. Cigna: the PxDx algorithm order, and a statutory requirement that a human professional makes the denial"
author: "United States District Court, Eastern District of California (Drozd, J.)"
url: https://www.courthousenews.com/wp-content/uploads/2025/03/cigna-pxdx-algorithm-order.pdf
source_type: paper
date_published: 2025-03-31
date_captured: 2026-09-20
epistemic_status: "**PRIMARY, READ IN FULL.** **The court's order on the motion to dismiss, Doc. No. 55 in Case 2:23-cv-01477-DAD-CSK, obtained as PDF and extracted locally with `pdftotext -layout` at 11,039 words.** ⚠ **What was NOT read: the third amended complaint, the briefs, the Kessel declaration, and every subsequent docket entry.** **Allegations below are the COURT'S recitation of the TAC and are marked as such.** ⛔ **Not legal advice; S0 has no standing in insurance or ERISA law.**"
relevance: "the second primary behind the liability argument. It converges with Lokken on a who-decides theory, and it supplies something Lokken does not: a named statute requiring that a human professional issue the denial."
parents: [claims-handling-liability-and-deterministic-evidence, lokken-v-unitedhealth-nh-predict-2025]
children: []
cite_authors: United States District Court for the Eastern District of California
cite_year: 2025
cite_date: "2025, March 31"
cite_title: "Kisting-Leung v. Cigna Corporation: Order granting in part and denying in part defendants' motion to dismiss"
cite_container: "United States District Court, Eastern District of California"
cite_identifier: "No. 2:23-cv-01477-DAD-CSK, Doc. No. 55"
cite_type: legal
cite_status: ratified
cite_provenance: external
---

# Kisting-Leung v. Cigna, the PxDx order

## Summary

**A putative class action alleging that Cigna used an automated tool, PxDx, to deny health claims without meaningful physician review.** **On 31 March 2025 the court granted the motion to dismiss in part and denied it in part, with leave to amend.**

⭐ **It converges with [[lokken-v-unitedhealth-nh-predict-2025]] on the same underlying theory, reached by a different route: the question is whether a human professional actually made the decision the plan and the statute say a human professional makes.**

🚨 **And it adds something Lokken does not have: a California statute that requires exactly that**, which is why a state unfair-competition claim survived here while the equivalent claim was dismissed with prejudice in Minnesota.

## Key claims (with quotes)

### 1. The disposition, verbatim from the order

> 1. Defendants' motion to dismiss (Doc. No. 46) is GRANTED in part and DENIED in part as follows:
>
> a. Defendants' motion to dismiss plaintiffs' 29 U.S.C. § 1132(a)(1)(B) claim **is granted with leave to amend**;
>
> b. Defendants' motion to dismiss plaintiffs' 29 U.S.C. § 1132(a)(3) claim is granted with leave to amend **as to plaintiffs Kisting-Leung, Thornhill, and Bredlow and denied as to all other plaintiffs**;
>
> c. Defendants' motion to dismiss plaintiffs' UCL claim is granted with leave to amend as to plaintiffs Kisting-Leung, Thornhill, Bredlow, and Rentsch **and denied with respect to all other plaintiffs**

⭐ **So the ERISA fiduciary-breach claim and the state unfair-competition claim survive for some plaintiffs and not others.** ⚠ **The split is by plaintiff, not by theory**, which is a standing question rather than a merits one.

### 2. 🚨 The statutory hook, and it is the most transferable thing in this order

**The court's own finding, verbatim:**

> The physician or health care professional allegedly **cannot even provide oversight for the algorithm where defendants' doctors spend an average of 1.2 seconds on each request.** (Id.) The court therefore finds plaintiffs' TAC **alleges a violation of California Health & Safety Code § 1367.01(e).** Defendants do not contest that a violation of California Health & Safety Code § 1367.01(e) constitutes a violation of the UCL under the unlawful prong.

⭐⭐⭐ **§ 1367.01(e) requires that a physician or other qualified health care professional denies a request for authorization of health care services.** **The violation alleged is not that the tool was inaccurate. It is that no human professional meaningfully made the decision the statute assigns to one.**

### 3. The plan-terms theory, which is Lokken's theory in ERISA clothing

**The court reciting the TAC:**

> defendants' use of the PxDx algorithm **contradicts plan terms promising medical necessity review by a medical director**, which constitutes a breach of fiduciary duty in violation of 29 U.S.C. § 1132(a)(3).

### 4. The scale allegations, and they are allegations

**As recited by the court from the TAC:** over a two-month period in 2022, Cigna doctors allegedly denied **over 300,000 requests** for payment using this method, **"spending an average of just 1.2 seconds 'reviewing' each request."** **Cigna allegedly "routinely fails to disclose that the PXDX algorithm was the reason for many" denials.**

⚠ **Recited, not found. The court treats them as sufficiently pleaded, which is a different and much lower bar than proved.**

### 5. ⭐ The standing problem, which is a practical warning

**Three named plaintiffs were dismissed on the ERISA fiduciary claim after the defendants put in evidence that their claims never went through the tool at all.** ⛔ **Proving that a specific automated system touched a specific claim is itself contested, and the insurer holds the records that would show it.**

## Relevance to indelible

**All analysis in this section is S0's, written 20 September 2026.**

### ⭐⭐ Two courts, two statutes, one theory: who was supposed to decide

**Minnesota reached it through contract and the implied covenant. California reached it through ERISA fiduciary duty and a health-and-safety statute.** **Neither reached it through the tool's error rate, and neither distinguished statistical tools from deterministic ones.** ⛔ **The convergence is strong enough that "deterministic, therefore a different liability class" should be treated as falsified rather than merely unsupported.**

### 🚨 The sharper consequence for any provenance product in a claims workflow

**§ 1367.01(e) is a health-insurance statute and does not reach property and casualty.** ⭐ **But the SHAPE generalises and is what to look for in P&C: a rule, statutory or contractual, that assigns a decision to a human, plus an automated step that displaces it in practice.** **Any product that sits in a claims workflow should be designed and described so that it is an input to a decision a human is documented as making, not a substitute for one.**

⚠ **That is a design and disclosure constraint on us, not only a liability observation about detection vendors.**

### ⛔ And a caution about volume claims

**The 1.2 seconds figure is the most quotable number in this litigation and it is a pleaded allegation in a case still at the pleading stage.** **No artifact may present it as an established fact.**

## Open questions

1. **What is the property and casualty analogue of § 1367.01(e), if any?** ⭐ **This is the single most valuable follow-on question in this cluster and nobody here has looked.** **For L0, L4 and L6.**
2. **Does a carrier's P&C policy or its state's unfair-claims-practices rules promise human review of evidence?** **Unknown, and the whole theory turns on it.**
3. **What happened on the fourth amended complaint?** **Not read: the docket after Doc. No. 55.**

## Child links to follow

- **California Health & Safety Code § 1367.01(e)**, the statute itself, **not obtained.** ⭐ **It is short, public and directly load-bearing; it should be read before this argument is used.**
- **The NAIC Unfair Claims Settlement Practices Act model**, named in [[claims-handling-liability-and-deterministic-evidence]] and still unread at source.
