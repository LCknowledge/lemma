---
node: evidentiary-presumptions-hash-ledger
cluster: verification-stack
themes: [regulatory, anchor-vs-reach, trust-in-function-not-org, insurance-economics]
status: analyzed
title: "Where hash and ledger records get an evidentiary presumption (eIDAS Article 41, Vermont, Arizona): the EU already presumes exactly what we prove, and it grants that presumption to an accredited issuer rather than to a record"
author: "European Parliament and Council (Regulation (EU) No 910/2014); State of Arizona (HB 2417, 2017); compared against Vermont 12 V.S.A. § 1913"
url: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32014R0910
source_type: article
date_published: 2014-07-23
date_captured: 2026-09-12
epistemic_status: "**primary for two of three jurisdictions, and the third was already held.** **eIDAS Article 41 read VERBATIM from the consolidated text on EUR-Lex**, fetched directly and extracted locally. **Arizona HB 2417 read VERBATIM from the Arizona Legislature's own bill PDF**, extracted with `pdftotext`. **Vermont 12 V.S.A. § 1913 was NOT re-read here**: its operative language is already recorded in this corpus from the checkpoint walk, and both its official site and the Justia mirror were unreachable today, the former on an unverifiable certificate which was NOT bypassed. ⚠ **Only Articles 41 was read from eIDAS; Article 42's requirements for a qualified time stamp were NOT read.** ✅ **CHINA IS NOW COVERED, in the child node [[china-spc-internet-court-provisions]], read in the original Chinese on 13 September 2026.** ⚠ **The three-part review test this node described from secondary sources was WRONG: Article 17 of the 2021 Online Litigation Rules has FOUR factors, and the missing one is entanglement between the party and the deposition platform.** **Written for PC-5 and PC-6.**"
relevance: "PC-5 asked how non-US law treats hash and ledger authentication and PC-6 asked whether any US state creates a presumption rather than mere legal effect. The answers together show that where the law does grant a presumption, it grants it to an accredited issuer, which is the architecture we deliberately do not have."
parents: [krawetz-arizona-c2pa-pilot, ietf-scitt-rfc9943]
children: [eidas-article-42-qualified-timestamp, china-spc-internet-court-provisions, illinois-blockchain-technology-act]
cite_authors: European Parliament and Council of the European Union
cite_year: 2014
cite_title: "Regulation (EU) No 910/2014 on electronic identification and trust services for electronic transactions in the internal market (eIDAS)"
cite_container: "Official Journal of the European Union"
cite_identifier: "CELEX:32014R0910"
cite_type: legal
cite_status: agent-verified
cite_provenance: external
---

# Evidentiary presumptions for hash and ledger records

## Summary

**Three regimes, and only two of them give anything a presumption.** ⭐ **The EU's is the strongest and the most uncomfortable for us, because it presumes precisely the property our anchor establishes and attaches that presumption to an accredited trust service provider.**

## Key claims (with quotes)

### 1. 🚨 eIDAS Article 41 presumes integrity bound to a time, and our architecture cannot claim it

**Verbatim, Regulation (EU) No 910/2014, Article 41, *Legal effect of electronic time stamps*:**

> *"1. An electronic time stamp shall not be denied legal effect and admissibility as evidence in legal proceedings solely on the grounds that it is in an electronic form or that it does not meet the requirements of the qualified electronic time stamp."*
>
> *"2. A qualified electronic time stamp shall enjoy the presumption of the accuracy of the date and the time it indicates and the integrity of the data to which the date and time are bound."*
>
> *"3. A qualified electronic time stamp issued in one Member State shall be recognised as a qualified electronic time stamp in all Member States."*

⭐⭐⭐ **Read paragraph 2 against our own claim.** **We establish that a content hash was anchored publicly at a time and that the bytes are unchanged.** **The EU already has a statutory presumption for "the accuracy of the date and the time" and "the integrity of the data to which the date and time are bound."** **That is our claim, in law, since 2014.**

🚨 **And the presumption attaches to *qualified* time stamps, meaning ones issued by an accredited qualified trust service provider.** ⚠ **An anchor with no issuer is covered by paragraph 1, which only says it cannot be refused *solely* for being electronic or non-qualified. It gets admissibility, not a presumption.**

⭐⭐ **This is the single sharpest instance in the corpus of the pattern the synthesis seed already names.** **Where European law grants the strongest evidentiary status to the property we prove, it grants it on the strength of an accredited institution, not on the strength of a checkable record.** **Our design removes the issuer; the law rewards having one.** ⚠ **This is a real strategic tension and it should not be softened. It is also a roadmap item rather than a defect: nothing prevents an anchor from ALSO carrying a qualified timestamp.**

### 2. ✅ PC-6 answered: Vermont is the outlier, and Arizona only changes the form

**Arizona HB 2417 (2017), verbatim from the enrolled bill, adding A.R.S. § 44-7061:**

> *"A. A SIGNATURE THAT IS SECURED THROUGH BLOCKCHAIN TECHNOLOGY IS CONSIDERED TO BE IN AN ELECTRONIC FORM AND TO BE AN ELECTRONIC SIGNATURE."*
>
> *"B. A RECORD OR CONTRACT THAT IS SECURED THROUGH BLOCKCHAIN TECHNOLOGY IS CONSIDERED TO BE IN AN ELECTRONIC FORM AND TO BE AN ELECTRONIC RECORD."*
>
> *"C. SMART CONTRACTS MAY EXIST IN COMMERCE. A CONTRACT RELATING TO A TRANSACTION MAY NOT BE DENIED LEGAL EFFECT, VALIDITY OR ENFORCEABILITY SOLELY BECAUSE THAT CONTRACT CONTAINS A SMART CONTRACT TERM."*

⭐ **Read that carefully: Arizona creates NO presumption of authenticity.** **It classifies a blockchain record as an *electronic record*, folding it into the existing Electronic Transactions Act, and protects smart-contract terms from being denied legal effect.** **That is a statement about form and enforceability, not about evidence.**

**Against which Vermont, already held in this corpus, treats a blockchain-registered record as a record of regularly conducted business activity and presumes authenticity, while stating that the presumption *"does not extend to the truthfulness, validity, or legal status of the contents."***

🚨 **So the answer to PC-6 is: of the state statutes examined, Vermont creates an evidentiary presumption and Arizona does not.** ⚠ **Illinois was named in secondary sources as the most complete of these statutes and was NOT read; on the secondary description it is also a legal-effect statute rather than a presumption statute, and that is not asserted here.**

### 3. ⭐ Vermont's limitation is still the best sentence in this area

**The corpus already records it and it is worth restating beside eIDAS:** Vermont presumes the record authentic while excluding *"the truthfulness, validity, or legal status of the contents."* **eIDAS paragraph 2 does the same thing in different words: it presumes the accuracy of the time and the integrity of the data, and says nothing about what the data means.**

⭐⭐⭐ **Two independent legislatures, eight years and an ocean apart, drew the same boundary we draw.** **Integrity and time are presumable. Truth of contents is not.** **That is our honesty floor written twice into law, and it is a stronger citation than any of our own phrasing.**

## Relevance to indelible

⭐⭐ **The usable finding for an insurance room is that the boundary we insist on is the boundary the law already draws.** **When we say an anchor proves a record existed and is unchanged, and refuses to say what it depicts, we are not being modest; we are describing the same line Vermont and the EU legislated.**

🚨 **The uncomfortable finding, which belongs to L0 and the C.I.C. rather than to research.** **In the EU, the privileged evidentiary status goes to a qualified trust service provider.** **A carrier litigating in an EU member state has a statutory shortcut available to a QTSP timestamp and not to a bare ledger anchor.** ⭐ **The obvious response is not to abandon the anchor but to ask whether an anchor can be accompanied by a qualified timestamp, which would be additive rather than a redesign.** ⚠ **1G is not proposing it, per the standing method ruling. It is recorded because the question is now unavoidable.**

⚠ **And a constraint on what we may say:** ⛔ **no artifact may claim our anchor enjoys any statutory presumption anywhere.** **In Vermont the presumption attaches to blockchain-registered records under a specific statute whose applicability to us is unexamined; in the EU it attaches to qualified timestamps we do not issue; and PC-1 established that even PRNU's courtroom use is a matter of testimony rather than a settled ruling.** **The admissibility rubric already in this corpus scores us zero on every institutional criterion, and nothing here changes that.**

## Open questions

1. ✅ **PC-5 IS CLOSED. The China half was read in the original on 13 September 2026: [[china-spc-internet-court-provisions]].** ⭐ **What it added: China bounds its presumption in time, to `上链后`, after the record went on chain, which is the most precisely drawn statement of our honesty floor in any instrument this corpus holds.** 🚨 **And its authenticity review is FOUR factors, every one of them about the deposition platform, which makes China the third jurisdiction to locate the trust in an accredited institution rather than in the record.** ⚠ **One claim from this node's own earlier text is HALF WITHDRAWN there: that China recognised hash and ledger evidence "earlier" than the United States is not established by anything read, and must be settled against this corpus's record of FRE 902(13) and 902(14). Explicitness is supported; priority is not.**
2. ⭐⭐ **Could an anchor carry a qualified electronic timestamp?** **Article 42's requirements were not read.** **UNBLOCKER: eIDAS Article 42 plus the qualified-trust-service-provider accreditation rules.** **An L0 and 1B question jointly.**
3. **Does Vermont's statute apply to a public permissionless ledger, or was it drafted with something narrower in mind?** **Its applicability to our anchor has never been examined by anyone qualified.**
4. **How many other US states have enacted anything, and does any of them create a presumption?** ⚠ **A fifty-state review exists and was not read.**

## Child links to follow

- **eidas-article-42-qualified-timestamp.** The requirements a timestamp must meet to earn the Article 41(2) presumption. **Forward reference: spawned but unwritten.**
- **[[china-spc-internet-court-provisions]].** ✅ **WRITTEN 13 September 2026, both instruments read verbatim in Chinese.** **Its own child, [[china-judicial-deposition-platforms]], covers what the framework built in practice.**
- **illinois-blockchain-technology-act.** Named in secondary sources as the most complete state statute. **Not read.**
