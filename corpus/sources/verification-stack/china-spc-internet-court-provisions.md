---
node: china-spc-internet-court-provisions
cluster: verification-stack
themes: [regulatory, anchor-vs-reach, trust-in-function-not-org, insurance-economics]
status: analyzed
title: "China's Internet Court Provisions (2018) and Online Litigation Rules (2021): the presumption is explicitly bounded to after the record went on chain, and the authenticity review turns entirely on the qualification of a deposition platform we do not have"
author: "Supreme People's Court of the People's Republic of China"
url: http://www.court.gov.cn/fabu/xiangqing/309551.html
source_type: article
date_published: "2018-09-07; 2021-08-01"
date_captured: 2026-09-13
epistemic_status: "**Primary for both instruments, read in the original Chinese, which is what this item was blocked on since 9 September.** **The 2018 provisions (法释〔2018〕16号) were read from a complete PDF of the promulgated text carrying the promulgation block, the 审判委员会第1747次会议 reference and the 7 September 2018 effective date; the PDF was fetched and extracted locally with `pdftotext -enc UTF-8` rather than read through a summarizer.** ⚠ **That copy is hosted by JETRO, a Japanese government trade organization, NOT by the SPC. It is a faithful-looking full text and it is not the issuing body's own copy.** **The 2021 Online Litigation Rules were read from the SPC's own `court.gov.cn` full-text page.** 🚨 **A search summary of Article 11 was obtained FIRST and was materially wrong about the article's structure, presenting its second paragraph as the whole article and omitting the six-factor review that precedes it. The primary was read because of the standing rule, and the rule paid for itself again.** ⛔ **NOT read: the Beijing Internet Court's own 天平链 portal, unreachable on two attempts; the CAC filing rules that Article 17(一) points to; and any Chinese judgment applying either instrument.**"
relevance: "Closes the China half of PC-5, which asked how non-US law treats hash and ledger authentication. The answer matters in two directions at once: China bounds its presumption in time more precisely than any instrument this corpus holds, which is our honesty floor written into law a further time, and it conditions the whole authenticity review on an accredited deposition platform, which is the third jurisdiction to locate trust in an institution we deliberately do not have."
parents: [evidentiary-presumptions-hash-ledger]
children: [china-judicial-deposition-platforms]
cite_authors: Supreme People's Court of the People's Republic of China
cite_year: 2021
cite_title: "人民法院在线诉讼规则 [Online Litigation Rules of the People's Courts]"
cite_publisher: "Supreme People's Court of the People's Republic of China"
cite_type: legal
cite_status: agent-verified
cite_provenance: external
---

# China's Internet Court Provisions and Online Litigation Rules

## Summary

**China named hash verification and blockchain in a binding judicial interpretation on 7 September 2018, and then spent 2021 narrowing what that recognition actually buys.** ⭐ **The narrowing is the finding.** The 2021 rule presumes only that the data is **unchanged after it went on chain**, says so in the operative text, and leaves everything before that moment to ordinary proof.

🚨 **And the review it builds around that presumption is a review of a platform, not of a record.** All four factors a court weighs when the presumption is challenged ask about the **存证平台**, the evidence-deposition platform: whether it is compliant with state rules, whether the party is entangled with it, whether its systems meet national standards, whether its technique does. **Our architecture has no such platform by design.**

---

## 1. The 2018 provisions, Article 11, read in full

**法释〔2018〕16号, adopted by the SPC Judicial Committee at its 1747th meeting on 3 September 2018, effective 7 September 2018.**

**Article 11 has three paragraphs and the widely quoted sentence is the second of them.** ⚠ **A search summary presented that sentence AS the article. It is not.**

**Paragraph 1 sets a six-factor examination** that applies when a party disputes authenticity, covering the hardware and software environment, whether the generating subject and time are clear, the storage medium, whether extraction is reproducible, whether content was added to, deleted or modified, and **whether the electronic data can be verified through a particular form**.

**Paragraph 2, verbatim, with line-wrap spacing from the PDF extraction removed:**

> 当事人提交的电子数据，通过电子签名、可信时间戳、哈希值校验、区块链等证据收集、固定和防篡改的技术手段或者通过电子取证存证平台认证，能够证明其真实性的，互联网法院应当确认。

**Our rendering, not an official translation:** where electronic data submitted by a party can prove its authenticity through technical means of collection, fixing and tamper-resistance such as electronic signatures, trusted timestamps, **hash verification** and **blockchain**, or through certification by an electronic forensics and deposition platform, **the Internet Court shall confirm it**.

⭐ **Two things are worth holding.** The verb is **应当 (shall)**, not may. And **blockchain appears in a list beside hash verification and trusted timestamps as one technique among several**, which is a more careful drafting posture than most of the commentary written about it.

---

## 2. The 2021 rules bound the presumption in time, and that is the sentence that matters

**人民法院在线诉讼规则, adopted at the 1838th Judicial Committee meeting, promulgated 16 June 2021, effective 1 August 2021, 39 articles.**

**Article 16, verbatim:**

> 当事人作为证据提交的电子数据系通过区块链技术存储，并经技术核验一致的，人民法院可以认定该电子数据上链后未经篡改，但有相反证据足以推翻的除外。

**Our rendering:** where electronic data submitted as evidence is stored by blockchain technology and is technically verified as consistent, the People's Court **may find that the electronic data has not been tampered with after it went on chain**, unless there is contrary evidence sufficient to overturn that.

🚨 **`上链后`, "after going on chain", is doing all the work.** **The presumption is bounded at the moment of anchoring, in the operative sentence, in the instrument itself.**

⭐⭐ **This corpus already holds Vermont's 12 V.S.A. § 1913 stating the presumption "does not extend to the truthfulness, validity, or legal status of the contents", eIDAS Article 41, RFC 9943's "registering a Statement only proves it was produced by an Issuer", and a C2PA co-founder conceding the same thing in print. China's is the most precisely drawn of them**, because the others disclaim the contents and this one draws a line on the clock.

**It is also weaker than Article 11 in the verb.** **2018 said 应当确认, shall confirm. 2021 says 可以认定, may find, and adds an express rebuttal clause.** ⚠ **Whether the later instrument narrows the earlier one as a matter of Chinese law is NOT established here. That is an L0 question.**

---

## 3. Article 17, and this is the half that cuts against us

**Article 17, verbatim:**

> 当事人对区块链技术存储的电子数据上链后的真实性提出异议，并有合理理由的，人民法院应当结合下列因素作出判断：（一）存证平台是否符合国家有关部门关于提供区块链存证服务的相关规定；（二）当事人与存证平台是否存在利害关系，并利用技术手段不当干预取证、存证过程；（三）存证平台的信息系统是否符合清洁性、安全性、可靠性、可用性的国家标准或者行业标准；（四）存证技术和过程是否符合相关国家标准或者行业标准中关于系统环境、技术安全、加密方式、数据传输、信息验证等方面的要求。

**Our rendering of the four factors:** whether the deposition platform **complies with the relevant provisions of the competent state departments on providing blockchain deposition services**; whether the party **has an interest relationship with the platform** and improperly interfered with collection or deposition by technical means; whether the platform's information system meets **national or industry standards** for cleanliness, security, reliability and availability; and whether the deposition technique and process meet those standards on system environment, technical security, encryption method, data transmission and information verification.

🚨 **Every one of the four is a question about a platform.** **The framework assumes a qualified, filed, standards-compliant institution sits between the person and the record.**

⭐⭐ **That makes China the third jurisdiction in this corpus to locate the trust in an accredited institution rather than in the record.** eIDAS Article 41 grants its presumption to a **qualified trust service provider**. Vermont's runs through a **declaration by a qualified person**. China's runs through a **filed deposition platform**. **We deliberately have none of these.**

**The two readings, and the honest position is that we do not know which a Chinese court would take.**

*   ⭐ **Favorable:** there is no platform whose qualification can be attacked, because there is no platform. Factor (二), entanglement between the party and the platform, has no target. The check is an equality test against a public record anyone can re-derive.
*   ⚠ **Unfavorable, and it is the more natural reading of the text as written:** the framework has **no slot for an architecture with no platform in it**. An instrument whose four factors all describe an institution may simply not reach a record anchored without one, in which case the presumption is unavailable and the party is back to ordinary proof.

⛔ **This is an L0 and L1 question and 1G has no standing on it.** **It is recorded because the same shape has now appeared in three jurisdictions and is the strongest recurring objection to our design found anywhere in this corpus.**

---

## 4. Two corrections to our own record, both produced by reading the source

1. 🚨 **The review is FOUR factors, not three.** The tracker row and [[evidentiary-presumptions-hash-ledger]] both carried a secondary description of "a three-part review turning on the qualification of the third-party platform, the credibility of the technical means, and the integrity of the preserved evidence." **Article 17 has four numbered factors, and the second, entanglement between the party and the platform, is absent from that description entirely.** ⭐ **It is also the factor most specific to fraud, which is our vertical.**

2. ⚠ **The lean that China recognised hash and ledger evidence "earlier and more explicitly than the United States" is HALF WITHDRAWN.** Nothing in either instrument dates the US position, and this corpus's own record of **FRE 902(13) and 902(14)** is what must settle priority. **1G has not checked it and does not assert it either way here.** **What IS supported, and is the sharper claim anyway: China named blockchain and hash verification by name in a binding instrument, which the US rule does not do.** **Explicitness, not priority.**

---

## 5. What was not read, named rather than glossed

*   ⛔ **The Beijing Internet Court's own 天平链 portal** at `tpl.bjinternetcourt.gov.cn`. **Two attempts, both terminated at the socket.** **UNBLOCKER: a reachable route to that host, or a C.I.C.-supplied capture.**
*   ⛔ **The state rules Article 17(一) points to**, the filing regime for blockchain information services. **Named in the text, not read.** ⚠ **This matters concretely: it implies a Chinese-admissible deposition chain is a FILED chain, and Sui is not one.** **Stated as an implication of the text, NOT as a finding about Chinese practice.**
*   ⛔ **Any judgment applying Article 16 or 17 to capture-time anchoring**, as opposed to after-the-fact deposition of an existing file. ⭐ **That distinction is our entire architecture and neither instrument addresses it.**
*   **The other 22 articles of the 2018 provisions** were present in the extracted text and only Article 11 is analyzed here.

## Connections

- **[[evidentiary-presumptions-hash-ledger]]**, the parent. **Its "CHINA IS NOT COVERED BY THIS NODE" caveat is now answered and its three-part description is corrected.**
- **[[china-judicial-deposition-platforms]]**, the institutions this framework produced in practice.
- **The accredited-issuer pattern**, now at three jurisdictions.
