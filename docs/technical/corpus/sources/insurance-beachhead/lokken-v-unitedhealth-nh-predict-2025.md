---
node: lokken-v-unitedhealth-nh-predict-2025
cluster: insurance-beachhead
themes: [insurance-economics, regulatory, anchor-vs-reach, indelible-positioning]
status: analyzed
title: "Estate of Gene B. Lokken v. UnitedHealth Group: the court's own opinion on the motion to dismiss, and what actually survives in an AI claim-denial case"
author: "United States District Court, District of Minnesota (Tunheim, J.)"
url: https://www.courthousenews.com/wp-content/uploads/2025/02/UHG-judge-dissmisses-counts-opinion.pdf
source_type: paper
date_published: 2025-02-13
date_captured: 2026-09-20
epistemic_status: "**PRIMARY, READ IN FULL.** **The court's memorandum opinion and order, Doc. No. 91 in Case 0:23-cv-03514-JRT-SGE, obtained as PDF and extracted locally with `pdftotext -layout` at 6,221 words.** ⚠ **What was NOT read: the amended complaint itself, the briefs, and every subsequent docket entry.** **Allegations quoted below are the COURT'S recitation of what plaintiffs allege, and are marked as such; they are not findings.** ⛔ **This node captures what the opinion says. It is not legal advice and S0 has no standing in insurance law.**"
relevance: "the primary behind the liability argument this organization treated as its strongest commercial finding. It falsifies the framing that argument rested on, and supplies a narrower one that is better evidenced."
parents: [claims-handling-liability-and-deterministic-evidence]
children: [kisting-leung-v-cigna-pxdx-2025]
cite_authors: United States District Court for the District of Minnesota
cite_year: 2025
cite_date: "2025, February 13"
cite_title: "Estate of Gene B. Lokken v. UnitedHealth Group, Inc.: Memorandum opinion and order granting in part and denying in part defendants' motion to dismiss"
cite_container: "United States District Court, District of Minnesota"
cite_identifier: "No. 0:23-cv-03514-JRT-SGE, Doc. No. 91"
cite_type: legal
cite_status: ratified
cite_provenance: external
---

# Estate of Lokken v. UnitedHealth Group, the motion-to-dismiss opinion

## Summary

**A putative class action alleging that UnitedHealth used an algorithmic tool, nH Predict, to deny post-acute care claims for Medicare Advantage beneficiaries.** **On 13 February 2025 the court granted the motion to dismiss in part and denied it in part.**

**Two counts survived. Five were dismissed with prejudice.** ⭐ **And the reason the two survived is the finding that matters: they survived as a plain contract question, because deciding them requires the court to do nothing more than compare what the insurer's own documents promised against what the insurer allegedly did.**

⛔ **The opinion does not reason from the tool being statistical, algorithmic, or error-prone.** **This node exists partly to record that, because this organization had been asserting the opposite.**

## Key claims (with quotes)

### 1. What survived, and what did not

**From the ORDER, verbatim:**

> 1. Count 1 (Breach of Contract) and Count 2 (Breach of the Implied Covenant of Good Faith and Fair Dealing) may proceed; and
>
> 2. Count 3 (Unjust Enrichment), Count 4 (Insurance Bad Faith), Count 5 (Negligence Per Se, Oregon), Count 6 (Unfair and Deceptive Insurance Practices, Minnesota), and Count 7 (Unfair Competition Law, California) **are dismissed with prejudice.**

⚠ **Note which theories died: insurance bad faith, unfair and deceptive practices, and unfair competition.** **Those are the causes of action a reader might assume an AI-denial case runs on.**

### 2. 🚨 Why the two survived, and it is a contract question rather than a technology question

**The court's own reasoning, verbatim:**

> Plaintiffs allege that UHC explicitly described claim decisions as being made by **"clinical services staff" and "physicians," without mention of any artificial intelligence.** (Am. Compl. ¶ 187.) These claims thus effectively arise out of UHC's evidence of coverage documents because **the question would be whether UHC complied with its statement that claim decisions would be made by "clinical services staff" and "physicians" when it allegedly used artificial intelligence.** Thus, in analyzing these claims the Court **would only be required to investigate whether UHC complied with its own written documents.** Because ruling on these two claims would require the Court **to only apply basic contract principles**, the breach of contract and breach of the implied covenant of good faith and fair dealing claims do not regulate the same subject matter as the Medicare Act, and thus are not preempted.

⭐ **The survival mechanism is preemption.** **Contract claims escaped Medicare Act preemption precisely because they are narrow and ordinary.** **The broader statutory and tort theories did not.**

### 3. The error rate appears once, as a plaintiff allegation, and the analysis does not rest on it

**From the background section, the court reciting the amended complaint:**

> Plaintiffs allege that UHC **knew of nH Predict's inaccuracies** because **over 90% of claim denials are reversed on appeal** and over 80% of preauthorization denials are reversed. (Id. ¶ 47.)

⚠ **This is the court restating an allegation, not making a finding.** **It appears in the facts recital and plays no part in the reasoning quoted above.**

**And the factual predicate is contested at the most basic level:**

> UHC **denies any use of nH Predict.** (Def.'s Reply at 10 n.1, July 15, 2024, Docket No. 65.)

### 4. How the tool is described

**Plaintiffs' characterisation as recited by the court:** nH Predict applies **"rigid criteria"** that UHC required employees to follow **"under the threat of termination"**, used to determine coverage **"regardless of the recommendation made by their treating physician."**

⭐ **Note what that describes: displacement of a human judgement the policy promised, not a mis-calibrated score.**

## Relevance to indelible

**All analysis in this section is S0's, written 20 September 2026.**

### 🚨 It falsifies the framing of proposed claim law (d) while leaving the rule standing

**This organization has been carrying the argument that the AI-denial litigation attacks "generic statistical prediction" and "a tool with a known high error rate", that a detection score is both and an equality test over bytes is neither, and that we therefore sit in a different liability class.**

⛔ **The opinion does not support that.** **The surviving theory asks whether the carrier did what its own documents said it does.** **It is agnostic to the nature of the tool.** **A carrier that promises human review and substitutes ANY automated step, including a deterministic hash comparison, is standing where UnitedHealth is standing.**

⭐⭐ **What replaces it is narrower, better evidenced and still useful.** **Exposure attaches to the gap between a carrier's DISCLOSED process and its ACTUAL process.** **That is the strongest available reason for the rule that absence of an anchor must never become a triage criterion: a carrier quietly routing on absence has manufactured exactly that gap.**

### ⭐ The commercial reading, stated carefully

**Liability remains a language carriers speak, and the sentence that is now defensible is different from the one we had.** **An input a carrier can describe accurately in its own policy documents is safer than one it cannot.** ⚠ **That is an argument about disclosability, not about determinism, and it should be put to L0 and L4 before it appears anywhere external.**

### ⛔ What this node does not establish

**Nothing about the merits.** **This is a motion-to-dismiss ruling: it decides what may be argued, not what is true.** **The case was in discovery as of 2026 and UHC denies using the tool at all.**

## Open questions

1. **Does the contract theory reach a vendor, or only the carrier?** **The node behind this one reported that commentary described implications for vendors explicitly. This opinion concerns the insurer and its subsidiary.** **For L0 and L4.**
2. **What do the carrier-side policy documents in property and casualty actually promise about who reviews a claim?** ⭐ **The entire theory turns on that sentence, and in P&C we have never read one.** **That is a concrete, answerable research task and it is more valuable than any further reading of this case.**
3. **What happened after discovery?** **Not read: every docket entry after Doc. 91.**

## Child links to follow

- [[kisting-leung-v-cigna-pxdx-2025]], the parallel case, read in full in the same pass and converging on the same theory by a different statutory route.
- **The amended complaint itself**, Doc. No. 36 or successor, not obtained.
- ⚠ **[[claims-handling-liability-and-deterministic-evidence]] is this node's parent and its characterisation of this litigation is superseded by this reading.** **Per the append-only rule that node is not edited; this one records the correction.**
