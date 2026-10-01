---
node: aumann-lindell-covert-adversaries-2007
cluster: sensor-roots
themes: [formal-models, adversary-models, deterrence, insurance-economics, sensor-roots]
status: analyzed
title: "Aumann and Lindell, Security Against Covert Adversaries (2007): deterrence IS formalized, as a tunable factor epsilon, and the model explicitly does NOT assume the adversary is unwilling to be caught, which changes the premise of PC-39"
author: "Yonatan Aumann, Yehuda Lindell"
url: https://eprint.iacr.org/2007/060.pdf
source_type: academic
date_published: 2007-02-20
date_captured: 2026-09-13
epistemic_status: "**Read in full from the IACR ePrint, fetched and extracted locally with `pdftotext -enc UTF-8`, 1,812 lines.** **Every quotation below was verified present in the extracted text.** ⚠ **The protocol constructions and proofs in the body were not worked through; this node reads the definitional and motivational sections, which is what PTM-9 asked for.** ⚠ **VERSION: this is the ePrint. A journal version appeared in the Journal of Cryptology (2010) and was NOT read, so anything quoted is attributed to the 2007 ePrint.**"
relevance: "PTM-9 asked whether a formal treatment of DETERRENCE as a security property exists, because four independent literatures in this corpus end their security argument in a deterrent or a covert-adversary assumption and none of them analyzes it. It exists, it is foundational, and it is the source the others are drawing on. It also materially changes PC-39, which asked whether the covert model fits an insurance claimant."
parents: []
children: []
cite_authors: "Aumann, Y., & Lindell, Y."
cite_year: 2007
cite_title: "Security against covert adversaries: Efficient protocols for realistic adversaries"
cite_container: "Cryptology ePrint Archive, Report 2007/060"
cite_identifier: "eprint 2007/060"
cite_type: academic
cite_status: ratified
cite_provenance: external
---

# Security Against Covert Adversaries

## Summary

⭐⭐⭐ **PTM-9's answer is yes: deterrence is formalized, it is a tunable parameter, and it has been since 2007.** **The property is called ε-deterrent, and a protocol secure in the presence of covert adversaries with ε-deterrent guarantees that any attempt to cheat is detected with probability at least ε.**

🚨 **And the model is broader than this corpus had assumed.** **Aumann and Lindell state explicitly that they assume NOTHING about the adversary's willingness to be caught.** **That is the exact premise PC-39 was built on, and it needs revising rather than answering.**

---

## 1. The motivation is reputational cost, stated plainly

**Verbatim:**

> in many real-world settings, parties are willing to actively cheat (and as such are not semi-honest), but only if they are not caught (and as such they are not arbitrarily malicious). This, we believe, is the case in many business, financial, political and diplomatic settings, where honest behavior cannot be assumed, but where the companies, institutions and individuals involved cannot afford the embarrassment, loss of reputation, and negative press associated with being caught cheating.

⚠ **Note who that describes: institutions with reputations.** **An individual claimant filing one fraudulent claim has far less reputational exposure than a company, which is the intuition behind PC-39 and it is a reasonable intuition.** **It is also not what the definition actually requires.**

---

## 2. 🚨 The sentence that revises PC-39

**Verbatim, in the same paragraph:**

> Clearly, with such adversaries, it may be the case that the risk of being caught is weighed against the benefits of cheating, and **it cannot be assumed that players would avoid being caught at any price and under all circumstances.** Accordingly, our definition explicitly models the probability of catching adversarial behavior; a probability that can be tuned to the specific circumstances of the problem. **In particular, we do not assume that adversaries are only willing to risk being caught with negligible probability, but rather allow for much higher probabilities.**

**And again, distinguishing their model from the earlier honest-looking-adversary work:**

> First, our definition provides security guarantees **even for adversaries that are willing to be caught with high probability.** Thus, **we do not assume anything about the adversary's willingness or lack of willingness to be caught.**

⭐⭐⭐ **PC-39 asked whether the covert model fits an insurance claimant, on the reasoning that a claimant filing a fraudulent claim is already willing to be caught doing something.** **Against Aumann and Lindell's definition, that reasoning does not disqualify the model.** **The definition is a statement about what the protocol detects, not an assumption about what the adversary fears.**

⚠ **PC-39 is therefore REFRAMED rather than closed, and it splits in two.**

*   ⭐ **For the general covert-security line, the willingness objection is answered.** The model tolerates an adversary willing to be caught.
*   ⛔ **For Fisch, Freund and Naor (CRYPTO 2014) specifically, the objection STANDS as they wrote it.** **Their physical zero-knowledge threat model "only addresses adversaries that avoid being caught", which is their own narrowing and is stricter than the model they narrowed from.** **A restriction an author states binds that paper whatever the wider literature permits.**

⭐⭐ **That distinction is the useful output: the question is not "does the covert model fit our adversary" but "which paper's version of it are we relying on, and did that paper narrow it."** ⛔ **Still a judgement for the C.I.C., 1D and eventually L0. 1G has not resolved it and has narrowed what has to be resolved.**

---

## 3. What ε-deterrent does and does not give you

**The guarantee, verbatim:** *"Let 0 < ε ≤ 1 be a value (called the deterrence factor). Then, any attempt to cheat by a real adversary A is detected by the honest parties with probability at least ε."* And: *"when an adversary follows a strategy that can result in a successful cheat with some probability p, the honest parties are guaranteed to catch the adversary cheating with probability at least ε · p."*

🚨 **The limit, stated by the authors and it must travel with any use of this:**

> Note that the security guarantee does not preclude successful cheating. Indeed, if the adversary decides to cheat then it may gain access to the other parties' private information or bias the result of the computation. **The only guarantee is that if it attempts to cheat, then there is a fair chance that it will be caught doing so.** This is in contrast to standard definitions, where absolute privacy and security are guaranteed.

⭐⭐⭐ **For an insurance vertical this is a better fit than absolute security, not a worse one, and that is worth saying out loud.** **A carrier does not need to make fraud impossible. It needs a detection rate high enough to change behavior and an evidentiary record good enough to act on.** ⚠ **Which is a framing argument and not a claim about our system. No artifact may assert a detection rate for anything we build; ε is a protocol parameter in this paper, not a property of ours.**

**ε is concretely tunable.** Their construction achieves ε = (1 − 1/ℓ)(1 − 2^(−m+1)); ℓ = m = 3 gives **ε = 1/2**, and ℓ = m = 10 gives **ε ≈ 9/10**. **Deterrence is bought with communication and computation, and the price is explicit.**

---

## 4. ⭐⭐ The bank-robbery clause, which is the most directly applicable idea in the paper

**On their strongest formulation, verbatim:**

> Here we make a small modification to the ideal model of the previous definition so that the adversary only receives the honest parties' inputs in the case that the honest parties do not detect its cheating... This is stronger than the previous definition because when the adversary attempts to cheat, it must take the risk of being caught and gaining nothing. Thus the deterrence is higher. **(Metaphorically speaking, there is less deterrence to not rob a bank if when you are caught you are allowed to keep the stolen money.)**

🚨 **Applied to claims: deterrence depends on what detection COSTS the claimant, not on detection alone.** **If a detected fraudulent claim is simply denied, the claimant is in the position the metaphor describes: caught, and no worse off than not having tried.** ⭐ **That is a market and product observation with a formal source behind it, and it belongs to S3 and the C.I.C. rather than to engineering.** ⛔ **It is NOT an argument that we should build anything punitive, and nothing in the mission supports that reading.**

---

## 5. Detection has to be the protocol's job, not the verifier's

**Verbatim:**

> we place the onus of detecting any cheating by an adversary on the protocol. This is of importance because the fact that an adversary generates messages that are distributed differently to an honest party does not mean that the honest parties can or will detect this. (In order to see this, first note that the honest parties may not have the appropriate distinguisher. Second, the result of any single execution may not be enough to detect cheating.)

⭐⭐ **Read that against the finding already in this corpus that an examiner's real job is to "explain why a file does not contain a C2PA manifest".** **A verification scheme that leaves detection to the judgement of whoever receives the file has not delivered deterrence; it has delegated it.** ⚠ **A design constraint for anything we build in the verdict-ladder line, routed to 1D and EE rather than acted on.**

## Connections

- **PC-39**, whose premise this node revises. ⛔ **Still owed by the C.I.C., 1D and L0, now as a narrower question.**
- **Fisch, Freund and Naor (CRYPTO 2014)**, whose narrowing to adversaries that avoid being caught is theirs rather than the model's.
- **[[brzuska-pufs-universal-composition-2011]]**, **[[valente-cardenas-visual-challenges]]** and **[[philippe-warhead-zk-proof-2016]]**, the other three literatures that end in a deterrent assumption. ⭐ **They now have a common formal ancestor and it is citable.**
- **[[armknecht-formal-foundation-physical-functions-2011]]**, read in the same batch.
