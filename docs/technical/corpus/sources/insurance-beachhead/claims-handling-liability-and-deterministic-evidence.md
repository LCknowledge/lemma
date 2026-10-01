---
node: claims-handling-liability-and-deterministic-evidence
cluster: insurance-beachhead
themes: [insurance-economics, regulatory, anchor-vs-reach, indelible-imagery, liability]
status: analyzed
title: "Unfair claims settlement practices, bad faith, and the 2026 AI-denial litigation: the legal theory attacking claim-denial vendors is about STATISTICAL PREDICTION replacing individualized review and TOOLS WITH KNOWN ERROR RATES. An equality test over bytes is neither. The inference from an ABSENT anchor is both"
author: "NAIC Unfair Claims Settlement Practices Act as adopted by states; reporting on UnitedHealth nH Predict and Cigna PxDx litigation"
url: https://law.lis.virginia.gov/vacode/title38.2/chapter5/section38.2-510/
source_type: article
date_published: "NAIC model act, state adoptions ongoing; litigation reporting 2025 to 2026"
date_captured: 2026-09-16
epistemic_status: "🚨 **SECONDARY THROUGHOUT AND IT MATTERS HERE MORE THAN ANYWHERE.** **This is a survey of search results across state statutes, a claims-industry magazine and legal-commentary sites. NO statute was read in full, NO complaint or docket was opened, and NO court decision was read.** ⛔ **The nH Predict and PxDx matters are described from commentary, not from pleadings, and their outcomes are NOT known to 1G.** ⛔ **1G HAS NO STANDING IN INSURANCE LAW OR LIABILITY AND IS NOT ADVISING. This is a routing document for L0, L4, L6 and S3.** ⚠ **State law varies substantially and nothing below is jurisdiction-specific.** **FP-13, opened because `indelible.Imagery` operates inside a regulated adjudication and our exposure had never been examined.**"
relevance: "The C.I.C. asked what else was worth researching before synthesis. This was the last item on 1G's own list and it produced the sharpest favourable finding in the insurance cluster, together with the precise line where that favour stops."
parents: []
children: []
cite_authors: "National Association of Insurance Commissioners"
cite_year: 2026
cite_title: "Unfair Claims Settlement Practices Act (model act, as adopted by states)"
cite_publisher: "National Association of Insurance Commissioners"
cite_type: legal
cite_status: unverified
cite_provenance: external
---

# Claims-handling liability and why a deterministic test is a different animal

> ⭐ **BUCKET: `indelible.Imagery` exclusively. This is the regulated context the venture ships into.**

## 1. The regulated context, in outline

**The NAIC promulgated the Unfair Claims Settlement Practices Act as a model for states, governing how insurers deal with policyholders.** **Reported: a UCSPA violation is not per se bad faith in most states, but such violations are often admissible as evidence that the insurer acted in bad faith.**

⚠ **State-by-state, and unread at source.** ⭐ **The shape that matters: claims handling is regulated conduct, and a tool that participates in it participates in regulated conduct.**

---

## 2. 🚨🚨🚨 The 2026 litigation, and the theory it runs on

**Reported live matters against UnitedHealth's nH Predict and Cigna's PxDx, described as putting AI claim-denial algorithms under legal challenge with implications for insurers, third-party administrators and, explicitly, the VENDORS.**

**The theory, as reported:** policyholders argue the insurer promised decisions based on individualized review and instead applied *"a generic statistical prediction that didn't account for the specific patient's condition"*, breaching both policy terms and the implied duty of good faith. **And: using *"a tool with a known high error rate, without meaningful individualized review"* is argued as unreasonable claims handling.**

⭐⭐⭐ **READ THE TWO LIMBS OF THAT THEORY CAREFULLY, BECAUSE THEY ARE EXACTLY THE TWO PROPERTIES OUR ANCHOR DOES NOT HAVE.**

| the limb | a statistical classifier | our anchor check |
|---|---|---|
| **"generic statistical prediction"** | **yes.** A score over a population | ⭐ **No. A hash either matches these bytes or it does not** |
| **"known high error rate"** | **yes, and the rate is the product** | ⭐ **No error rate exists to have** |

🚨 **A deepfake DETECTOR is a statistical classifier with an error rate. A carrier denying on a detection score sits squarely in the risk class now being litigated.** ⭐⭐⭐ **A carrier checking whether a file matches a public anchor is doing something categorically different: a deterministic equality test, reproducible by the policyholder, with no model and no threshold.**

⭐⭐ **This corpus has argued the anchor-versus-detection distinction on epistemic grounds since the beginning. This is the first evidence that the distinction may also be a LIABILITY distinction, and liability is a language carriers already speak fluently.**

⚠ **Stated as a hypothesis worth testing with counsel, NOT as a legal conclusion. 1G cannot give one.**

---

## 3. ⛔ AND HERE IS EXACTLY WHERE THE FAVOUR STOPS, WHICH IS THE MORE IMPORTANT HALF

**This corpus already holds the rule: an examiner's real job is to *"explain why a file does not contain a C2PA manifest"*, most claim images will carry no anchor record at all, and absence must never read as evidence of inauthenticity, because that is the harm the mission names.**

🚨🚨 **Now read that against the litigation theory.** **An anchor CHECK is deterministic. An inference from an ABSENT anchor is a statistical judgement about a population, with an error rate, applied to an individual claim.** ⛔ **That inference is precisely the thing being sued over.**

⭐⭐⭐ **So the line is sharp and it is drawable in one sentence: the presence of a matching anchor is a fact; the absence of one is not evidence of anything.** **Everything our architecture supports sits on the first side. Every way a carrier could misuse us sits on the second.**

⛔ **PROPOSED FOR CLAIM LAW, not made: no artifact may describe our output as a basis for denying a claim, and no material may present absence of an anchor as a risk signal, a score input or a triage criterion.** ⚠ **This is stronger than the existing rule, which governs what we SAY. This governs what we let a carrier DO with the output, and it may need to reach into product design and contract rather than only into copy.**

---

## 4. ⚠ And a third-party exposure that is ours rather than the carrier's

**The reporting notes implications for VENDORS, not only insurers.**

⛔ **Whether a verification vendor carries exposure when a carrier misuses its output is a real question, and 1G does not know the answer.** **It bears on contract terms, on what the product is permitted to display, and on whether we can decline to supply a customer who uses it as a denial trigger.** **For L0, L4 and S3, before any carrier pilot.**

⭐ **It also connects to [[prnu-non-unique-artifacts-2025]] in a way worth flagging: PRNU is a tool whose error rates are now documented as far worse than the figure presented in court, and whose failure modes are plural.** **"A tool with a known high error rate" is the exact phrase in the litigation theory.** ⛔ **If a carrier reached for PRNU on our recommendation, that would be our problem too.**

## Connections

- **The examiner finding**, that absence of a manifest is the real question, which this converts from an epistemic caution into a liability one.
- **[[prnu-non-unique-artifacts-2025]]**, a tool now documented to have the property the litigation theory targets.
- **Verisk's published fraud cases**, including the identity-theft victim whose claim no imagery property would have resolved.
- ⛔ **Owed: at least one state UCSPA statute read in full; the NAIC model act; and the actual pleadings in the AI-denial matters. All L0's and L4's rather than 1G's.**
