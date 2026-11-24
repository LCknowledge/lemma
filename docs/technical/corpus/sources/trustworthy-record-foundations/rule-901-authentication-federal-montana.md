---
node: rule-901-authentication-federal-montana
cluster: trustworthy-record-foundations
themes: [evidentiary, regulatory]
status: analyzed
title: "Authentication in evidence law: Federal Rule of Evidence 901 with the Advisory Committee's notes, and Montana Rules of Evidence 901 and 902 (MCA Title 26, Chapter 10)"
author: "United States Supreme Court and Congress (Federal Rules of Evidence); Montana Supreme Court (Montana Rules of Evidence)"
url: https://www.law.cornell.edu/rules/fre/rule_901
source_type: legal
date_published: "1975, restyled 2011 (FRE 901); 1977 (Montana Rule 901)"
date_captured: 2026-11-23
epistemic_status: "**Primary rule texts, fetched 23 November 2026 and read in full.** (1) FRE 901 with the Advisory Committee's 1972 notes and the 2011 restyling note, from Cornell's Legal Information Institute (sha256 prefix e951a0944684eb21). (2) Montana Rules 901 (fc389c1426c2cc7c) and 902 (7f0af18a5b73ff9c) from the Montana Code Annotated 2025 on leg.mt.gov. **No case law was read**; how courts apply 901(b)(9) to digital records is unread. **FRE 902(13) and (14) are held in `evidentiary-standing-hash-and-ledger`** and are not repeated here. Quotations machine-checked against the extracted texts."
relevance: "The walk's strand (d), the law of evidence: what a court requires before a record counts as what it claims to be, and the one route that asks whether a process produces an accurate result."
parents: [evidentiary-standing-hash-and-ledger]
children: []
cite_authors: "Federal Rules of Evidence"
cite_year: 2011
cite_title: "Rule 901. Authenticating or identifying evidence"
cite_container: "Legal Information Institute, Cornell Law School"
cite_url: "https://www.law.cornell.edu/rules/fre/rule_901"
cite_type: legal
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Rule 901: authentication, federal and Montana

## Summary

**Authentication in US evidence law asks one thing: is there evidence sufficient to support a finding that the item is what its proponent claims?** That is a threshold for the judge to let the item in, not a finding that it is true. Rule 901 lists ten illustrative ways to meet it. **One, 901(b)(9), is about accuracy: evidence describing a process or system and showing that it produces an accurate result.** Montana's Rule 901, adopted in 1977, says the same in the older wording. **FRE 902(13) and (14), held elsewhere in the corpus, let that showing be made by a qualified person's certification.**

## Key claims (with quotes)

**1. The standard (federal).** *"To satisfy the requirement of authenticating or identifying an item of evidence, the proponent must produce evidence sufficient to support a finding that the item is what the proponent claims it is."* (FRE 901(a).)

**2. The standard (Montana).** *"The requirement of authentication or identification as a condition precedent to admissibility is satisfied by evidence sufficient to support a finding that the matter in question is what its proponent claims."* (Mont. R. Evid. 901(a).)

**3. The examples are not a closed list.** *"The following are examples only — not a complete list — of evidence that satisfies the requirement"* (FRE 901(b)). Montana: *"By way of illustration only, and not by way of limitation"*.

**4. Process or system (federal).** *"Evidence describing a process or system and showing that it produces an accurate result."* (FRE 901(b)(9).)

**5. Process or system (Montana).** *"Evidence describing a process or system used to produce a result and showing that the process or system produces an accurate result."* (Mont. R. Evid. 901(b)(9).)

**6. Why 901(b)(9) exists.** *"Example (9) is designed for situations in which the accuracy of a result is dependent upon a process or system which produces it. X-rays afford a familiar instance. Among more recent developments is the computer"*. It *"does not, of course, foreclose taking judicial notice of the accuracy of the process or system."* (Advisory Committee's note.)

**7. Distinctive characteristics.** *"The appearance, contents, substance, internal patterns, or other distinctive characteristics of the item, taken together with all the circumstances."* (FRE 901(b)(4).)

**8. Authentication is relevancy.** *"Authentication and identification represent a special aspect of relevancy."* Its procedure is that of *"Rule 104(b)"*, relevance conditioned on a fact. (Advisory Committee's note.)

**9. Montana's self-authentication has no electronic-record category.** Montana Rule 902 lists ten categories, from public documents under seal to commercial paper, last amended in 1990; **none concerns electronic records or certification by a qualified person.** The tenth admits *"Any signature, document, or other matter declared by any law of the United States or of this state to be presumptively or prima facie genuine or authentic."* R1's reading of the full text.

## Relevance to indelible

- **The law separates the walk's three facets the same way archival science does.** 901(a) asks whether an item is **what it is claimed to be**: authenticity. **901(b)(9) is the one route that asks whether a process produces an accurate result**: accuracy, as a property of the process rather than of each record. R1's reading.
- **"Sufficient to support a finding" is a low bar, and it is not a verdict.** Once an item is authenticated, the trier of fact still weighs it (claim 8; Rule 104(b)). **A sealed record helps it get in; it does not make it believed.** That is the claim-law limit, stated by the rules.
- **901(b)(9) is where metrology meets evidence.** Showing that a process produces an accurate result is, in measurement terms, showing its calibration and uncertainty ([[jcgm-vim-gum-measurement-uncertainty]]). **The capture standards read carry neither** ([[sensor-and-capture-standards-uncertainty-2026]]). **So a sensor-sealed record would get the authenticity route easily, and still need a witness or a certification for accuracy.** FRE 902(13) lets a qualified person certify that showing in writing ([[evidentiary-standing-hash-and-ledger]]). R1's reading.
- **For Montana work** (CoBuild, `indelible.Infrastructure`'s field pilots), **Montana's rule is the same in substance**, **and Montana has no counterpart to FRE 902(13) and (14)** (claim 9): in Montana's courts a sensor record's accuracy needs a witness under 901(b)(9). **Montana's 902(10) is the opening**: a state law declaring such records presumptively authentic, as Vermont and Arizona have done ([[evidentiary-presumptions-hash-ledger]]), would make them self-authenticating. That is a policy question for the Steward and counsel, not a recommendation.
- **Distinctive characteristics (claim 7) is how PRNU-style sensor fingerprints would be offered**: an internal pattern taken with all the circumstances. Their error rates are in the corpus already ([[evidentiary-standing-hash-and-ledger]]).

## Open questions

- Case law applying 901(b)(9) to sensor data, drone imagery or machine-generated records; FRE 707 (machine-generated evidence), if adopted; not read.
- FRE 803(6) (business records) and Article X (originals and duplicates) for digital records.

```refs
- key: montana-rule-evidence-901
  authors: Montana Supreme Court
  title: Montana Rules of Evidence, Rule 901, Requirement of authentication or identification (MCA Title 26, Chapter 10)
  year: 2025
  publisher: Montana Legislature
  url: https://leg.mt.gov/bills/mca/title_0260/chapter_0100/part_0090/section_0010/0260-0100-0090-0010.html
  type: legislation
  status: agent-verified
- key: montana-rule-evidence-902
  authors: Montana Supreme Court
  title: Montana Rules of Evidence, Rule 902, Self-authentication (MCA Title 26, Chapter 10)
  year: 2025
  publisher: Montana Legislature
  url: https://leg.mt.gov/bills/mca/title_0260/chapter_0100/part_0090/section_0020/0260-0100-0090-0020.html
  type: legislation
  status: agent-verified
```
