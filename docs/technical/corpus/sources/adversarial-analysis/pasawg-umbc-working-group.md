---
node: pasawg-umbc-working-group
cluster: adversarial-analysis
themes: [capture-provenance, threat-models, trust-in-function-not-org, epistemic-infrastructure, indelible-positioning]
status: analyzed
title: "Provenance and Authenticity Standards Assessment Working Group (PASAWG), UMBC Cyber Defense Lab"
author: "Cyber Defense Lab, University of Maryland Baltimore County"
url: https://cisa.umbc.edu/pasawg/
source_type: org-site
date_published: unknown
date_captured: 2026-09-09
cite_authors: Cyber Defense Lab, University of Maryland Baltimore County
cite_year: n.d.
cite_title: Provenance and Authenticity Standards Assessment Working Group
cite_container: University of Maryland Baltimore County
cite_type: webpage
cite_status: ratified
cite_archived: "https://web.archive.org/web/20260827220151/https://cisa.umbc.edu/pasawg/"
cite_archived_date: 2026-08-27
epistemic_status: "primary, **the working group's own project page read in full via a rendering browser.** It is a project description rather than a technical result: no findings, no publication list, no named participants, and no date anywhere on the page. **Its technical output is the formal security analysis already held in this cluster**, so this node exists for institutional context and calibration, not for new technical content. The seven prior works it cites as evidence of existing C2PA vulnerabilities are referenced only as bracketed numbers and **the reference list did not render**, which is a gap."
relevance: "the institutional home of the formal C2PA security analysis this corpus leans on most heavily. Its stated posture is pro-C2PA and remediation-oriented, which makes its negative findings harder to dismiss rather than easier, and that is a calibration we needed."
parents: [c2pa-formal-security-analysis-2026, buchanan-c2pa-android-broken-2026]
children: []
---

# PASAWG: who produced the formal C2PA analysis, and why their intent matters

## Summary

**A project of UMBC's Cyber Defense Lab applying formal methods to the C2PA specification**, to verify whether it can deliver the provenance guarantees it claims and to propose remediations for what it finds. **It is the institutional source of the formal security analysis already in this cluster.**

**Two things here are worth having and neither is technical.** The team's formal-verification pedigree, which sets how much weight their findings carry. **And their stated posture, which is that they want C2PA to succeed.**

## Key claims (with quotes)

### The objective

> "To employ formal-method analysis to verify that the C2PA specification can indeed provide the provenance guarantees it is intended to provide; and **to provide solutions to remediate any vulnerabilities** that we would find during our analysis."

### Why formal methods, and why nobody had done it

> "Although prior works [1,2,3,4,5,6,7] have informed us about potential issues with C2PA, **none of those attempts have applied formal methods for modeling the C2PA specification for verification.** The advantage of employing formal methods is to identify structural weaknesses of a protocol **prior to its implementation and deployment.**"

### ⭐ The pedigree, which is the reason to weight their findings heavily

> "We have formally modeled and verified several security specifications, including the **Secure Remote Password 3 (SRP-3)** standard, the **FIDO Universal Authentication Framework (UAF)**, and **Transport Layer Security (TLS)**. The methods we intend to employ for modeling the C2PA specification are **well known, trusted and established** for verifying security protocols."

### ⭐⭐ The posture, and it is not adversarial

> "our project will **help CAI to mitigate weaknesses** in the C2PA specification and its downstream implementations."

> "Our public reporting... **could strengthen public trust in C2PA and encourage the entities who currently lack confidence in the C2PA specification, to reconsider employing C2PA implementations** for verifying the provenance of digital media: provided that the issues identify during our project are indeed addressed and fixed by CAI and C2PA."

### And the contingency, which is the sharpest sentence on the page

> "**In case the vulnerabilities of the C2PA specification that we find would be ignored or downplayed by C2PA, then the general public, law enforcement, judicial system and others would at least have the knowledge to not trust the authenticity and provenance of such media that, although bearing C2PA signature, could have been falsified.**"

### Who they say is exposed

C2PA adoption by "major media organizations like the **BBC**, image repositories such as **Getty Images**, and AI companies like **OpenAI**."

**Contact:** `pasa-workgroup@umbc.edu`. **No participants are named on the page.**

## Relevance to indelible

### 1. It calibrates our most load-bearing adversarial source, and in the direction that strengthens it

**This corpus leans hard on the formal analysis that came out of this group.** The obvious objection to leaning on it is selection: that we are quoting critics because criticism suits us.

**This page removes that objection.** PASAWG's stated goal is to **help CAI fix C2PA** and to bring skeptics back to adopting it. **They are not opponents of the standard. They are people trying to make it work, who applied the strongest available method and reported what they found.**

**A negative finding from a party that wanted a positive one is worth more than a negative finding from an opponent**, and that is exactly what we have. **When we cite the formal analysis, that framing should travel with it**, both because it is true and because it is the difference between an argument and a quote-mine.

### 2. The pedigree is citable and it matters

**TLS, FIDO UAF and SRP-3 are not small.** A group that has formally modeled TLS is not doing a first-year exercise on C2PA. **When an artifact of ours refers to "the first independent formal analysis of C2PA," this is the sentence that justifies the weight**, and it is a fact about the authors rather than a claim about the result.

### 3. The contingency sentence is the honest floor applied to somebody else's standard

**"Would at least have the knowledge to not trust... media that, although bearing C2PA signature, could have been falsified."**

**That is a security researcher writing our honesty floor about a competitor's product.** It also states, in advance and in public, the exact outcome Buchanan later demonstrated: a signature present, validating, and meaning less than a reader assumes.

**Use it carefully.** It is a conditional written before their results, not a verdict on C2PA. **Presenting it as a conclusion would be the kind of overclaim our own claim law forbids.**

### 4. The gap it exposes in our own position, and it is uncomfortable

**C2PA has an independent formal analysis by a group that has formally verified TLS. We have none.**

**Our anchor tier's argument is that it requires fewer trusted parties, and that argument has never been formally modeled by anyone.** We believe it because the reasoning is simple, and simple reasoning is exactly what formal methods routinely embarrass.

**This is a research direction rather than a defect**, and it is cheap to state honestly: our claim is narrow enough that its proof obligation is small, and nobody has discharged it formally. **Worth raising with 1D for the threat model and worth considering as a frontier item**, because "we invited the same scrutiny the incumbent received" would be a genuinely strong position and we cannot currently say it.

## Open questions

- **The seven prior works cited as [1] to [7] did not render.** They are a ready-made reading list of known C2PA vulnerability literature and would show whether our adversarial cluster has gaps. **Worth one more pass on the page source.**
- **Who is in the group?** No participants are named, and the funding source is not stated. **The project reads like an NSF-style grant description; whether it is funded, and by whom, bears on how it will be received.**
- **Is the formal analysis complete or ongoing?** The page speaks in the future tense throughout ("we will develop," "we intend to employ") while the analysis we hold is published. **The page may simply be stale, which is worth knowing before citing it as current.**
- **Did CAI or C2PA respond to the findings?** The page's own contingency turns on exactly that, and it is directly askable at the listed address.

## Child links to follow

- The seven references on this page, unrendered
- Any PASAWG publication list or follow-on work
- [[c2pa-formal-security-analysis-2026]] and [[c2pa-technical-study-full-2026]], the outputs this group produced
- [[krawetz-c2pa-trust-model-critique]], credited by Buchanan alongside PASAWG as prior critique
