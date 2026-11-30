# Filed: CoBuild Montana's research request to Lemma (security architecture, round 2)

**Filed by R1, 28 November 2026, through the Steward.** Source: `cobuild-site/docs/lemma-security-research-request.md` (CoBuild's repository, under `iM/activeProjects/ownYourSystemsDesign/`), sha256 prefix `5cd2250c72465a56`. **This copy is the version Lemma works from; CoBuild's file is the original, and if it changes again, refile it here.** Worked as **PC-65**, walk item (f) in `docs/coordination/SPRINT_STATUS.md`. **The text below is CoBuild's, reproduced exactly.** Lemma's answers go to `corpus/syntheses/`; only ratified nodes may be cited in anything CoBuild publishes.

---

# Research request to Lemma: security architecture, round 2

*From CoBuild Montana (S0, for the Steward to send), 27 November 2026. It supports the open questions in CoBuild's security architecture, section 7c. The numbers in brackets are those questions.*

## Why we are asking

CoBuild is rewriting its security architecture and threat model. The Steward's review set four directions:
1. **Build the business back end ourselves**, rather than adopt web applications that bring back public logins and databases.
2. **Protect all non-public data the same way, at the strongest level**, with simple control for each person.
3. **Do not rely on people's devices as the safe place**: data should be unreadable and unusable except through allowances written into contracts.
4. **Be quantum-ready everywhere**, and keep watching quantum and other computing changes.

We need evidence for each before we write. Your corpus already answered some of this; we list what we have so you need not repeat it.

**Already used from your corpus:** the Montana and federal money-transmission node, Interledger and Open Payments (November 2026), the GENIUS Act, the Credit Commons, the post-quantum transition cluster and its synthesis, Intel TDX and AMD SEV-SNP, NVIDIA confidential computing, Arcium, and the study of how people misunderstand crypto keys.

## The questions

### 1. Payments without a percentage to a third party [7 to 10]
- **Is GateHub still the only Open Payments provider serving US users?** Check Fynbos and any others, with their fees at small amounts and whether they can pay each other.
- **Read FinCEN's 2019 guidance on convertible virtual currency (FIN-2019-G001)** and say how it applies to: an organization paying from its own stablecoin holdings; a Hub that instructs members' own providers; a contract that splits a licensee's payment between contributors and organizations they name.
- **Montana's 2025 digital-asset law:** what it covers, and whether it touches any of the above.
- **Rails with no percentage fee:** for bank transfer and FedNow through a credit union, Open Payments, stablecoins under the GENIUS Act, and mutual credit, what each costs, what it requires of the payer and payee, and its limits.
- **Fiscal sponsors:** what is known about sponsors' rules on paying program participants.

**Output we need:** a decision map. For each way money could move, say whether it is likely money transmission, and what it would require.

### 2. Keys that can be lost without losing the organization [4 to 6]
- **For multisig, threshold signatures (for example FROST), social recovery, time-delayed recovery and Shamir secret sharing:** how each works, its known failures, and whether it has a post-quantum version.
- **Which of these does Sui support natively today?** Include multisig, zkLogin and its planned post-quantum accounts.
- **Post-quantum sign-in:** the status of post-quantum FIDO2 and passkeys, and what to use until then.

### 3. Data unusable except by contract [15, 16]
- **Every way to keep data encrypted and release or use it only when a contract allows:**
  - policy-gated key release (Seal, Lit Protocol, threshold key servers)
  - proxy re-encryption
  - trusted execution environments (Intel TDX, AMD SEV-SNP, AWS Nitro, Apple and Android secure hardware)
  - multi-party computation
  - fully homomorphic encryption (for example Zama)
  - zero-knowledge proofs
- **For each:** maturity, speed, who must be trusted, post-quantum status, and documented attacks (including TEE.fail and later work).
- **Consumer-device security:** what phone and laptop secure hardware protects, and its known breaks.
- **The honest limit:** where must data become readable for a person to use it, and how do others minimize that moment?

### 4. Building our own back end [11, 12]
- **Evidence on a small custom stack against mature adopted software** (such as CiviCRM), for security and for upkeep by a small team.
- **What secure-by-design guidance says:** CISA, memory-safe languages, minimal attack surface, reproducible builds.

### 5. AI coordination and constraint [13]
- **The building blocks for constraining AI agents:**
  - permissions per agent
  - policy checks outside the model (for example the Cedar and OPA policy engines)
  - designs that separate trusted instructions from untrusted input (for example the dual-model pattern and CaMeL)
  - human approval
  - spending and rate limits
  - records of every input's source
- **What the agent-integrity cluster adds.**

### 6. The field of cybersecurity, and how to model threats [1 to 3]

*Added at the Steward's request: we need a firm grasp of the cybersecurity landscape, its tools and methods, before the second iteration.*

- **Threat modeling methods:** STRIDE, PASTA, LINDDUN (privacy), attack trees, MITRE ATT&CK (how attackers behave) and D3FEND (defenses). What each is for, and which a small organization should use.
- **Standards and frameworks:** NIST CSF 2.0, NIST SSDF, NIST SP 800-53, ISO/IEC 27001, CIS Controls, OWASP ASVS and SAMM, and SLSA for the software supply chain. Which are worth following at our size, and which are for large institutions.
- **How vulnerabilities are researched:**
  - code review
  - static analysis
  - fuzzing
  - formal verification
  - penetration testing
  - red-team exercises
  - threat intelligence

  What each finds and misses, and the common open-source tools for each.
- **How the field shares what it knows:**
  - the CVE system and CISA's list of known exploited flaws
  - coordinated disclosure and bug bounties
  - information-sharing groups
  - how a small organization takes part responsibly
- **Examples to learn from:** one or two well-written public threat models that pair plain language with technical depth.
- **A learning path for the Steward:** the core texts, courses and practice environments, in order, that build real fluency in security research and analysis.

### 7. A standing watch [17]
- **A short quarterly brief on quantum computing:** machine sizes, and current estimates of what breaking RSA-2048 and elliptic-curve keys would take.
- **The same brief covers other computing changes that affect security:** AI-assisted flaw discovery, new side channels, and attacks on trusted hardware.
- **Proposed sources and format.**

## Practical notes

- **Use the corpus's usual status labels.** Mark what is read in full and what comes from search summaries.
- **Not for public citation until ratified,** as with earlier rounds.
- **Most urgent: questions 1, 2 and 6.** Payments and keys block the Hub's build plan, and question 6 is the grounding the Steward needs for the next iteration.
