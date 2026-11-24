# Consent, Contribution and Shared Value: Lemma's Response to CoBuild Montana

**To:** CoBuild Montana, the Hub design team.
**From:** the Lemma research team (R1 Research Lead, with the Steward).
**Answers:** *Research request to Lemma: consent, contribution, and shared value*, Draft 2 of 21 November 2026, with its addendum on existing CRMs and a CRM you talk to. Lemma's filed copy is `docs/technical/ledger/2026-11-21_cobuild-research-request_consent-contribution-value.md`.
**State of this response (23 November 2026):** **all nine deliverables written**; none of their sources is yet ratified.

---

## How to read this document

**Every claim rests on a source node.** A node is one record in Lemma's research corpus. It holds a source somebody opened and read, the source's own words, what part was read, and its limits. Node names appear in `code type` (for example `edpb-guidelines-consent-gdpr-2020`). The References at the end give each one's full citation.

**No node cited here is yet cleared for use outside Lemma.** Every one stands at `agent-verified` in the corpus's generated citation list. One, `sigstore-transparency-log`, is marked `ratified` in its own record, and its citation gaps hold it back.
- *Agent-verified* means a Lemma agent opened the source, read it, and machine-checked every quotation against the source's text.
- *Ratified* means a person has approved the node for use outside Lemma.

**As CoBuild's request itself says, only ratified entries may be cited in anything CoBuild publishes.** This document is for designing the Hub. Its sources are not yet ready to quote in public.

**Lines marked *R1's reading* are Lemma's inferences from the sources, not something a source says.** Where Lemma computed a figure itself, it is marked *ours*.

**This is not legal, tax or financial advice.** Where a deliverable reads a statute, IRS guidance or a regulator's page, the reading is offered for counsel to check. **Questions for counsel close deliverables 1, 4 and 5.**

**Each deliverable ends with its gaps**: what was not read, what was blocked, and what was not searched. Blocked sources are listed with their addresses in Lemma's sprint file, so they can be supplied.

---

## Our response in brief

**CoBuild's request rests on one principle: data belongs to the people and organizations who create it.** The chain runs from consent to contribution, decision, value and return. The sources support building it, and they say where it is hard.

1. **Consent is a history, not a checkbox.** A consent record is a timestamped series of scoped decisions: yes, no, or yes with conditions. It is built on the international specification for consent records (ISO/IEC TS 27560) and the W3C's privacy vocabulary. **Withdrawal works forward only**, so every use must be logged against the consent in force at the time (deliverable 1).
2. **Collective consent is the largest gap.** Indigenous data sovereignty puts a community's consent first and still requires each person's. **No standard read records both.** Deliverable 1 proposes a shape for CoBuild to work out with the collectives concerned.
3. **Protecting individuals does not protect groups.** Neither removing names, nor statistical privacy, nor Montana's law protects a tribe or a town. **Only the group's consent to each release does** (deliverables 1 and 3).
4. **Every standard declares; none secures.** Consent vocabularies, provenance graphs and access lists all state terms. **None enforces them or proves they were not rewritten.** The Hub's records should be append-only, hash-linked and signed, with each contributor holding copies (deliverable 2). That makes the chain evidence, not the organization's account of itself.
5. **Value is measured in layers.** Outcomes are named by the community. Each Deep Dive has a standard indicator with a Montana baseline. A common frame keeps years comparable (deliverable 3).
6. **The public numbers are weakest where CoBuild may most want to work.** Montana's majority-Native counties lead the state on unhealthy days and food insecurity. Their county figures come mostly from statistical models. **Consented, locally gathered records could confirm or correct them** (deliverable 3).
7. **"In proportion to each contribution" needs a cooperative.** A charity, and a program under a charity's fiscal sponsorship, gives to individuals on need, not by contribution, and patronage dividends are closed to tax-exempt bodies. **Under the common comprehensive sponsorship model, the program's assets, possibly including the Hub and its data, belong to the sponsor** (deliverable 4).
8. **Consent is never the price of a return.** Membership, services, event access and earned returns must never depend on consenting to a data use. Returns must not scale with how sensitive the data is (deliverable 4).
9. **No open payment rail carries CoBuild's money end to end today.** Open Payments is the right standard to build toward, and cross-provider payment is not yet available to Montana members. **Build the Hub as an Open Payments client now.** Keep CoBuild's money as its own, and pay out from its own funds (deliverable 5).
10. **Non-money value has a working form.** An hours ledger of neighbors' help holds no one's money, and can sit within the IRS's exclusion for informal exchange. A community benefits agreement returns value to a community, in benefits it names, under a contract it can enforce (deliverables 4 and 5).
11. **Adopt the standards, build the ownership layer.** Almost every link has an open standard to adopt, and no CRM read implements consent tied to every use, collective consent or returns worked out from the record. **CiviCRM is the first base to evaluate.** Email is the one service almost everyone rents, and **no cooperative bulk sender for nonprofits was found**, a gap CoBuild could help fill with partners (deliverable 6).
12. **Trust in function, not in the organization, answers most risks.** The largest risks are not technical: consent that is not free, groups harmed by what is learned about them, records quietly rewritten, and power over the Hub sitting with whoever holds its legal title. **Twenty-nine risks are registered with their guardrails, and eight claims the Hub must not make** (deliverable 7).
13. **CiviCRM documents nearly every CRM building block CoBuild listed; HubSpot confirms every lock-in pattern CoBuild named.** HubSpot charges more as an organization reaches more people, truncates history, exports only current values, and by default feeds website visitors' data into its own commercial dataset. **The user-owned version of each block:** every record points to its consent, contributors hold their own records, history is append-only and exported whole, and no third party watches (deliverable 8).
14. **The assistant proposes, the person confirms, and the Hub holds the truth.** No small open model is ready to act unsupervised: the best permissive one completes about half of an independent benchmark's tasks, weakest at multi-step work and memory. **Permissive small models (Qwen3, Granite 3.3, Phi-4-mini) run on an ordinary office computer.** The Model Context Protocol keeps them swappable, every guarantee sits outside the model, and CoBuild tests twice: a task suite on every model and small rounds with each group of members. **A Bittensor subnet could run it**, but on Chutes the miner sees requests; keep members' personal data on a model CoBuild runs itself (deliverable 9).

---

## Contents

| Deliverable | Answers | State |
|---|---|---|
| **1. A consent model and consent record** | A, G | Written |
| **2. A data model for the five-link chain** | B, C, with links 1, 4, 5 | Written |
| **3. A measurement framework**, with a starter indicator for each Deep Dive and Montana baselines | D, F, and the addendum's learning-tracker measures | Written |
| **4. Value-sharing options**, with trade-offs and legal limits | E, with C | Written |
| **5. A money-flows map** | H | Written |
| **6. A build-or-adopt map** | I, J | Written |
| **7. Risks and guardrails** | All, with K | Written |
| **8. A CRM map** (addendum) | J | Written |
| **9. A conversational CRM brief** (addendum) | K | Written |
| **References** | | Generated from the corpus |

**Design scope, which Lemma carries through every deliverable.** The walk this research belongs to designs toward systems that build authenticity, reliability and accuracy into how they function. A consent record, a decision record or a payment record is only as trustworthy as its integrity. **That is why tamper evidence appears throughout, not as an add-on.**

---

## Deliverable 1: A Consent Model and Consent Record

**Answers areas A (consent) and G (protection).**

⚠ **What this is not.** It is a design reading of standards, principles and law. **It is not legal advice**: whether the GDPR or Montana's act binds CoBuild, and who the controller is under a fiscal sponsor, are counsel's questions, collected at the end. **Lines marked *R1's reading* are inferences from the sources, not something a source says.**

**Design scope (Steward, 17 November 2026).** The walk designs toward a whole system that builds authenticity, reliability and accuracy into how it functions. A consent record is a record like any other in that system: it is only as trustworthy as its integrity, so this deliverable treats tamper evidence as part of consent, not an add-on.

---

### The answer in brief

1. **FPIC was written for lands and projects, and its extension to data was made by Indigenous data sovereignty, not by UNDRIP.** The Declaration never mentions data (`undrip-free-prior-informed-consent-2007`). CARE's A1 (`care-principles-indigenous-data-governance-2019`) and Te Mana Raraunga 5.2 (`te-mana-raraunga-maori-data-sovereignty-principles-2018`) make that move. **CoBuild should cite UNDRIP for where the standard comes from and CARE for applying it to data.**
2. **A consent record is a history of scoped decisions, not a yes/no flag.** FAO's manual allows yes, no, or yes with conditions, given in phases and withdrawable at any stage (`fao-free-prior-informed-consent-manual-2016`). ISO/IEC TS 27560 and the W3C Data Privacy Vocabulary supply a ready structure for that history (`pandit-iso-27560-consent-records-dpv-2024`).
3. **Withdrawal works forward only.** Past lawful use stands, use stops, data held on consent alone is deleted, and the organization may not silently switch to another legal basis (`edpb-guidelines-consent-gdpr-2020`). **Every use must therefore be timestamped against the consent state at the time**, so withdrawal can be honored without rewriting the past.
4. **Collectives need their own consent, recorded beside each member's, and no standard read models both.** OCAP® and FAO put the collective's consent first, given through its own governing process. Individual consent is still required (`fnigc-ocap-path-to-first-nations-information-governance-2014`). **This is the largest gap CoBuild would be building into.**
5. **Protecting individuals leaves groups exposed.** First Nations health data were stripped of personal identifiers and then sold with community identifiers intact (OCAP®). Differential privacy is built to let conclusions about groups through (`nist-sp-800-226-differential-privacy-2025`), and neither the GDPR nor Montana's act protects groups (`montana-consumer-data-privacy-act-2025`). **Protection for a collective has to come from the collective's consent to each release.**
6. **"Free" means consent is never a condition of membership, services or return.** That rule comes from FAO, from the GDPR's Recitals 42 and 43, and from Montana's no-penalty rule. It also comes from Largent and Lynch on payment (`largent-lynch-paying-research-participants-2017`).
7. **A consent record the organization can quietly edit is a claim by an interested party.** The standards leave tamper evidence to implementers (Pandit et al., claim 6). **An append-only, signed event log, with a copy held by each contributor, is the trustworthy-record discipline applied to consent.** *R1's reading.*

---

### 1. The principles the model rests on

| Principle | What it requires of the Hub | Source |
|---|---|---|
| **Prior** | Ask before any collection or use. A new use is a new ask | FAO; EDPB claims 9 and 10 |
| **Free** | No pressure or reward that compromises the choice; separate consent for separate uses; refusing costs nothing | FAO; EDPB claim 8 (Recitals 42, 43); Montana (no penalty for exercising rights); Largent and Lynch |
| **Informed** | Who is asking (every organization that will rely on the consent, named), each purpose, what data, the right to withdraw, any automated decisions | EDPB claim 7 |
| **Specific, then narrowing** | Broad consent only where later stages are truly unknown, narrowed stage by stage, with regular reports to make up for what could not be specified | EDPB claim 10; FAO ("in phases") |
| **Broad consent means stronger governance** | Where consent cannot be specific (a general membership consent), governance must be stronger to compensate | Te Mana Raraunga 5.2 |
| **Withdrawable, as easily as given** | At any stage; effective from the next use | FAO; EDPB claim 3; Montana (revocation as easy as consent) |
| **Collective as well as individual** | A collective consents through its own process and chosen representatives; an outside authority's sign-off does not substitute | FAO; OCAP® claims 9 and 12; CARE A1; Te Mana Raraunga 3.1 |
| **Consent travels with the data** | Conditions attach to each record into every later use | CARE E3; Kaye et al. ("sticky policies"); Local Contexts |
| **Accountability back to contributors** | Show how the data were used and what benefit accrued | CARE (Responsibility); Kaye et al. (participants see how their data were used) |

**A scope caution from CARE's own authors.** The principles can inform data about other collectives (CARE, claim 11), so CoBuild may adopt them. **Adopting them for non-Indigenous contributors must not be presented as Indigenous data governance.** Where CoBuild works with a tribe, the tribe's own protocols govern. **OCAP® is a certification mark**: the Hub should not be called OCAP®-compliant without FNIGC's process (`fnigc-ocap-path-to-first-nations-information-governance-2014`).

---

### 2. The consent record

**Built on ISO/IEC TS 27560's four sections and DPV's states, extended where CoBuild's request goes further.** 27560 is a technical specification, issued for feedback, not yet a full standard (Pandit et al., claim 5). It was read through Pandit et al. (2024); the paywalled text, including its Annex E on security, is unread.

#### 2a. What each record holds

| Section | Field | Why | Source |
|---|---|---|---|
| **Header** | Record ID; version; who holds this copy | Either side may keep a record or issue a receipt | 27560 via Pandit, claims 1 and 4 |
| **Parties** | The contributor (a person, household, organization, business, tribe or other collective) | CoBuild's own definition of contributor | Request, "Words used here" |
| | **Who indicated the consent, and in what capacity** (self; a guardian; a collective's representative acting under its process) | DPV's `isIndicatedBy`; extended to collectives (2c) | Pandit, claim 10; OCAP® claim 9 |
| | Every organization that will rely on this consent, named | Consent is informed only if all are named | EDPB claim 7 |
| **Processing** | Each purpose, stated separately | Bundled purposes presume consent not free | EDPB claim 8 |
| | What data, from which link of the chain | Minimization; link 2 provenance | Montana; GDPR minimization |
| | Scope and phase: which stage, which program, for how long | Consent in phases, narrowing | FAO; EDPB claim 10 |
| | **Conditions** ("yes with conditions") | A conditioned yes is a valid answer | FAO; Local Contexts Permission Labels |
| | Whether any release about a **group** is covered, and which group's consent it needs | Groups are not protected by de-identification | OCAP® claims 7 and 11; NIST |
| **Notice** | **A copy of exactly what was shown or said**, in the language and form used | "It would not be sufficient to merely refer to a correct configuration of the respective website" | EDPB claim 6 |
| | How consent was obtained (online, paper, in person, by a representative) | Proof of how, when and what | EDPB claim 6; Kaye et al. claim 10 |
| **Events** | Each event: type, time, duration, who expressed it, how | The history the withdrawal rule needs | 27560 via Pandit, claim 1 |
| | State after the event (DPV): given, renewed, requested, refused, expired, **withdrawn** (by the contributor), **revoked** (by someone else) | Only *given* and *renewed* permit use | Pandit, claim 8 |
| | Issues the contributor raised; how to complain | Part of a valid FPIC process | FAO |
| **Integrity** *(added)* | Hash of the previous event; signatures of both parties | Tamper evidence the standards leave open | Pandit, claim 6; *R1's reading* |

**Keep the record itself minimal.** The proof of consent is personal data too, and 27560 and the EDPB both say to collect no more than needed and to mask or pseudonymize what must be kept (Pandit, claim 7; EDPB claim 6).

#### 2b. Who holds it

**27560 puts the record with the organization; Kantara, which it builds on, put the receipt in the contributor's hands** (Pandit, claim 4). **For a Hub whose first principle is that data belongs to its creators, each contributor should hold a signed copy of every consent record about them.** Either side can then check the other's copy. *R1's reading.* OCAP®'s point on possession supports it: ownership without possession is at risk where trust is lacking (OCAP® claim 4). Solid shows one way contributors can hold their own data (`solid-protocol-2024`); deliverable 2 takes this up.

#### 2c. Consent for collectives: the gap, and a shape for filling it

**What the sources establish:**
- The collective consents through its own governing body and customary process, not through a staff member or an outside authority (FAO; OCAP® claim 9).
- **Individual consent is still required, and community consent must not become pressure on individuals** (OCAP® claim 12).
- Individual and collective rights can conflict, and in some contexts the collective prevails (Te Mana Raraunga 3.1).
- Only the community states its terms. An institution may flag that others' interests exist but may not write the community's conditions (Local Contexts, Labels against Notices).

**What no standard read provides:** a way to record a collective's consent beside each member's. DPV handles delegation only for a guardian consenting for a child (Pandit, claim 10). Dynamic consent is individual (`kaye-dynamic-consent-2015`). W3C PROV's *delegation* relation can record a collective acting through a representative (`w3c-prov-data-model-2013`), but PROV describes provenance and does not secure it.

**A shape, *R1's reading*, for CoBuild to co-design with the collectives concerned:**
1. **Two records, linked, never merged.** The collective's record states its terms, through whom it acted, and under which of its own processes. Each member's record states that member's own choice.
2. **Use requires both.** Data a member contributes as part of a collective is usable only where the member's record **and** the collective's record permit it.
3. **The rule for conflict is set by the collective, in writing, before collection.** CoBuild does not set it (Te Mana Raraunga 3.1).
4. **Collective terms can travel as Local Contexts Labels** where a tribe already uses them; the Hub carries them rather than replacing them.
5. **Releases about the group need the group's consent**, even when no individual is identifiable (OCAP® claim 11).

The DPV community group invites contributions (Pandit et al.). **A collective-consent extension, tested with CoBuild's partners, could be proposed back to it** as part of the open protocol CoBuild intends to publish.

---

### 3. Withdrawal, and decisions already made

CoBuild asked what happens to decisions a withdrawn contributor's data already informed. **The GDPR, as the EDPB reads it, gives the most developed answer found** (EDPB claims 3 and 4):

| | What happens |
|---|---|
| **Past use** | Stays lawful. A decision already made is not undone, and the record of it is not falsified |
| **Future use** | Stops, from the withdrawal onward |
| **Data held on consent alone** | Deleted |
| **Another legal basis** | May not be swapped in silently |

**What this asks of the Hub's records.** *R1's reading:*
- **Each use is logged against the consent event in force at the time** (event ID and time), so the Hub can show that it was lawful then and that it has stopped since.
- **A withdrawing contributor is told which past decisions their data informed.** This is Kaye et al.'s "see how your data were used", applied at withdrawal. It depends on the decision record of deliverable 2 (GRADE Evidence to Decision, `alonso-coello-grade-evidence-to-decision-2016`).
- **Aggregates already published stay published.** Withdrawal cannot recall what was released; it stops the next release. The same holds for any decryption already made under Seal (below).
- **Withdrawal takes effect at the next use**, not on a deadline. Montana's 45 days is a ceiling, not a target (`montana-consumer-data-privacy-act-2025`).

**Consent also lapses.** The GDPR sets no fixed term, but consent is no longer valid when the use changes considerably, and the EDPB recommends refreshing it at intervals (EDPB claim 9). *R1's reading:* each consent should carry a renewal date, with *expired* (DPV) blocking use until renewed.

---

### 4. Enforcement: a record declares, a check enforces

**Every standard read declares terms; none enforces them at the point of use.** DPV *"does not explicitly provide constraints"* on validity (Pandit, claim 9). A Local Contexts Label is a statement. Kaye et al.'s sticky policies travel with the data, but whether anything checks them is not shown. **A consent record is protective only if every use consults it, every time.**

| Mechanism | What it gives | What it does not give | Source |
|---|---|---|---|
| **A consent check in the Hub** before every read, send, change or release | The cheapest enforcement; works for every link | Trusts the Hub's operator | *R1's reading* |
| **Seal on Sui** | Decryption keys released only when a policy written as code approves; no single key server can decrypt alone. **Consent enforced by function rather than by trust in the organization** | **No recall** of a copy already decrypted; session keys widen the window; whoever holds upgrade rights can change the policy; not post-quantum | `seal-sui-access-policy-encryption-2026` |
| **Consent states read fresh by the assistant** (area K) | An assistant that can only see what consent releases cannot overstep by mistake | Prompt injection has no known complete defense; the guarantee must sit outside the model | `owasp-llm-excessive-agency-prompt-injection-2025`; `model-context-protocol-spec-2026` |

**If Seal is used, the policy package must be immutable, or upgradeable only by a body the contributors govern**; otherwise the consent rules are the organization's to change (Seal node, claim 4). The corpus's earlier reading of Seal (`mysten-seal`) warns that "trustless access" is premature, and the two nodes should be read together.

---

### 5. Protection as the floor (area G)

| Question | Answer from the sources |
|---|---|
| **Can the traceable chain be treated as de-identified?** | **No.** A link back to each contributor is "additional information"; the chain's records stay personal data under the GDPR and Montana's act. **Keep the linking key separate, held by the contributor or released only under their consent** (Montana node, claim 8) |
| **How do traceability and statistical privacy combine?** | **They protect different things.** The internal chain is protected by consent, access control and minimization. **Published outputs** are where differential privacy applies (NIST, claim 3) |
| **Is differential privacy right for CoBuild's small numbers?** | **Often not.** Its noise hurts small groups most, and protection weakens as group size grows (NIST; Dwork and Roth). For counts in the tens, **publishing only coarse aggregates, with the group's consent, may be more honest than claiming differential privacy that cannot be tuned well.** A trade-off for CoBuild, not a recommendation from the sources |
| **What is the unit of privacy?** | **The contributor, not the event**: a person who comes to twenty events must not be protected twenty times weakly (NIST, claim 6) |
| **What else is the floor?** | Minimization; retention limits; no consent in terms of use or by dark patterns; protection by design and by default (Montana; GDPR) |
| **What protects a group?** | **Not de-identification, not differential privacy and not statute.** Only the group's consent to each release, and agreements with it (OCAP® claim 11; NIST; Montana) |

---

### 6. Presenting the choices so people truly understand them

CoBuild asked how to present consent choices to non-technical people. **The evidence found is thin, and this section says so.**
- **More choices are not more respect.** Participants should not be left to decide complex questions alone; defaults and governance carry weight (Kaye et al., claim 11; Budin-Ljøsne et al.). Te Mana Raraunga 5.2 says the same from another direction: where consent is broad, govern more strongly.
- **Online-only consent under-represents people new to technology.** Keep in-person and paper routes, recorded the same way (Kaye et al., claim 10; FAO).
- **Test the consent screens with the people who will use them.** Small rounds are enough, fixing between rounds, with at least three testers from each distinct group, such as contributors, tribal members and Spanish speakers (`nielsen-test-with-five-users-2000`). Deliverable 9 sets out the test plan.
- **Gap:** no study was read that measures whether people understand a consent interface, or compares layouts. **Owed if CoBuild wants evidence rather than practice.**

---

### 7. What to carry into the other deliverables

- **Deliverable 2 (data model):** consent events as the first link; every use pointing to the consent event in force; the collective record beside the individual one; contributors holding their own copies.
- **Deliverable 4 (value sharing):** return is never conditional on consent to data use (EDPB claim 8; Largent and Lynch; Montana).
- **Deliverable 7 (risks):** consent records edited by the organization; policies the organization can upgrade; group harms; online-only consent excluding people.
- **Deliverable 9 (assistant):** the consent check sits outside the model and runs before every action.

---

### For counsel

1. Does the GDPR or Montana's Consumer Data Privacy Act bind CoBuild? Montana's 2025 text exempts only one kind of nonprofit, those established to fight insurance fraud, and its 25,000-consumer threshold probably is not met. Three of its sections apply regardless of size (`montana-consumer-data-privacy-act-2025`).
2. Under a fiscal sponsor, who is the controller: the sponsor or the sponsored program?
3. Where the Hub works with a tribe, what does the tribe's own law require of the consent record and of data held about its members?

### Gaps and blocked sources

- **Blocked** (sprint file, Research register item 9): the ISO/IEC TS 27560 text itself, including Annex E on security; Kantara's Consent Receipt v1.1.0; FNIGC's OCAP® training pages; the Seal whitepaper v2.
- **Unread leads:** the EDPB's Guidelines 1/2026 on scientific research, which may revise the research reading in section 1; independent evaluations of dynamic-consent platforms (the CHRIS six-year report); evaluations of CARE in practice; how Māori organizations implement 5.2's stronger governance; whether Local Contexts exposes an API a system could honor; comprehension studies of consent interfaces.
- **UNDRIP does not state withdrawal** in the articles read; FAO's manual does, citing the UNPFII's 2005 elements, which are unread.

---

## Deliverable 2: A Data Model for the Five-Link Chain

**Answers areas B (contribution) and C (decision), joined to links 1, 4 and 5.**

⚠ **What this is.** A conceptual model, one record type per link, saying what each record holds, how the records point to each other, and which open standard each draws on. **It is not a database schema**, which belongs to the Hub's design once deliverable 6 settles what is built and what is adopted. **Lines marked *R1's reading* are inferences from the sources, not something a source says.**

---

### The answer in brief

1. **W3C PROV is the chain's backbone vocabulary.** Contributions are entities attributed to agents, decisions are activities that used entities, and outcomes are entities derived from decisions. "Which data informed which decision, and who decided" is a PROV graph (`w3c-prov-data-model-2013`).
2. **Every record points to the consent event that made it lawful.** Withdrawal is forward-only, so the chain must show which consent state was in force at each use (deliverable 1, section 3).
3. **GRADE's Evidence to Decision framework is the shape of the decision record** (`alonso-coello-grade-evidence-to-decision-2016`). It holds the question, who decided, each criterion with its judgment and evidence, dissent, the decision, and **what will be monitored**. That last field closes the loop from link 4 back to link 1.
4. **The value record describes what changed, partially and honestly, never as a precise causal share.** Outcome Harvesting's outcome description (`wilson-grau-britt-outcome-harvesting-2013`) and the five dimensions of impact (`impact-frontiers-five-dimensions-of-impact`) supply its shape. Contribution analysis supplies the test for any claim that CoBuild helped (`mayne-contribution-analysis-2008`).
5. **The return record shows how each share was worked out and proves it arrived.** A cooperative's written notice of allocation is the pattern (`ica-cooperative-identity-and-patronage-dividends`). Open Payments grants carry the same scoped, revocable form as consent (`interledger-open-payments-rafiki-2026`).
6. **PROV describes provenance; it does not secure it.** Neither does any other standard read here. **Every record is appended, never edited, and each is hash-linked and signed**, so the chain is evidence rather than the organization's own account of itself. *R1's reading*, from Pandit et al.'s claim 6 and PROV's bundles.
7. **Credit is by role, agreed in advance; shares are a separate question.** CRediT names kinds of contribution and deliberately does not apportion (`credit-contributor-role-taxonomy-2022`).

---

### 1. The model at a glance

| Link | Record | PROV type | Draws on | Points to |
|---|---|---|---|---|
| **1. Consent** | Consent record and its events | Entity (bundle) | ISO/IEC TS 27560, DPV (deliverable 1) | The contributor; any collective's record |
| **2. Contribution** | Contribution record | Entity, attributed to an agent | PROV; CRediT-style roles; Solid for storage | The consent event in force |
| **3. Decision** | Decision record | Activity that *used* contributions | GRADE EtD; PROV | The contributions used, each with its consent event |
| **4. Value** | Outcome record | Entity *derived from* decisions | Outcome Harvesting; five dimensions; RBA; contribution analysis | The decisions it traces back to |
| **5. Return** | Allocation record and payment record | Activity and entity | ICA principle 3; § 1388 written notice; Open Payments grants | Contributions credited; the outcome or surplus shared |
| **Loop** | Monitoring field on each decision | | GRADE EtD (what will be monitored) | Back to link 1: what is asked next |

**The agents** in every record are PROV agents: a person, a household, an organization, a business, or a tribe or other collective (CoBuild's own list). **Delegation** records an agent acting for another, *"while the agent it acts on behalf of retains some responsibility for the outcome of the delegated work"* (PROV, claim 3). That relation lets a collective act through a representative without the representative becoming the contributor. It is the link that pairs the collective and individual consent records of deliverable 1.

---

### 2. The records, link by link

#### Link 1. Consent

**Deliverable 1, section 2, in full.** For this model, four things matter:
- Each consent event has an ID, a time and a state (DPV: given, renewed, withdrawn, revoked, expired, refused, requested). **Only *given* and *renewed* permit use** (`pandit-iso-27560-consent-records-dpv-2024`, claim 8).
- Each scoped purpose is its own line, so a use can point to the exact purpose it relied on.
- A collective's record and each member's record are linked by delegation, never merged.
- The contributor holds a signed copy.

#### Link 2. Contribution

| Field | Why | Source |
|---|---|---|
| ID; type (form, RSVP, check-in, map listing, field reading, story) | CoBuild's examples, all one record type | Request, link 2 |
| **Attributed to**: the agent(s), with **role** for each | Several people can share a role and one person can hold several | PROV attribution; CRediT, claims on shared roles |
| **Acting for** (delegation), where a member contributes for a collective | Keeps the collective's interest visible | PROV, claim 3 |
| **Consent event in force**, and the purpose line it relies on | Lawful then, checkable later | Deliverable 1; EDPB claim 3 |
| Where it came from: provenance, purpose, context, parties | Te Mana Raraunga's whakapapa minimum | `te-mana-raraunga-maori-data-sovereignty-principles-2018`, 2.1 |
| **Conditions carried** (a Local Contexts Label, a "yes with conditions") | Terms travel with the data | CARE E3; `local-contexts-labels-notices-2026` |
| **Where the data is held**: the Hub, or the contributor's own store, with a pointer | Ownership with possession | `solid-protocol-2024`; OCAP® claim 4 |
| Derived from (if it is a cleaned or combined version of other contributions) | Derivation keeps the line back to each source | PROV derivation |

**Roles are CoBuild's own, set with the community before collection.** CRediT's fourteen are for research papers; an RSVP, a household's energy readings or a field crew's work need their own list (CRediT node, claim 4). *R1's reading:* start from CRediT's pattern (named roles with machine-readable identifiers, shared freely) and agree CoBuild's list with members.

**Group contributions** are a PROV *collection* (an entity whose members are entities) attributed to several agents, each with a role. **PROV and CRediT say who contributed and in what role; neither says how much each was worth.** That is link 5's question.

**Where data lives.** Solid shows the strongest form of data belonging to its creators: the contributor's pod holds the data and the Hub is granted access (`solid-protocol-2024`). **Its limits are stated in the node:** an access list is not a consent record; a read leaves a copy; collective pods are not worked out; and the specification is a draft at version 0.11. *R1's reading:* the model should allow either location, with the contribution record holding a pointer and the consent record governing reads. The choice belongs to deliverable 6.

#### Link 3. Decision

**GRADE's Evidence to Decision record, lightened for a community organization** (`alonso-coello-grade-evidence-to-decision-2016`):

| Field | Why |
|---|---|
| The question, and its scale (an event, a working group, a Deep Dive, a program, money) | Records are not all equal; a light form for small decisions, the full form for programs and money |
| **Who decided, how, and any conflicts of interest** | CoBuild asks "who decided"; EtD records the panel and its conflicts |
| **Criteria, including the community's own values and equity** | EtD puts values and equity in the record as criteria |
| For each criterion: the judgment, and **pointers to the evidence**, including contributions | The link "which data informed which decision" |
| On each pointer: the **consent event in force** at the time of use | Withdrawal answered honestly later |
| Dissent, and how it was weighed | Members see their voice, including where it did not prevail |
| The decision and its justification | |
| **What will be monitored, by whom, and when it will be reviewed** | Closes the loop to link 4 and back to link 1 |
| **Forks in the road**: options considered and why one was taken | Developmental evaluation's record (`gamble-developmental-evaluation-primer-2008`) is the same record |

In PROV terms the decision is an **activity** that *used* the contributions and was *associated with* the deciders. **One record answers both CoBuild's questions at link 3**: which data informed which decision, and who decided.

#### Link 4. Value

**What changed, described so the community can check it.** Outcome Harvesting's outcome description is the unit (`wilson-grau-britt-outcome-harvesting-2013`): who changed what, when and where, and how CoBuild and its contributors contributed, with sources.

| Field | Why | Source |
|---|---|---|
| **Who** changed what, when, where | The outcome description | Outcome Harvesting |
| **What**, and **how important it is to the people experiencing it**, in their words | The community sets What and its importance | Five dimensions, claim 2; `davies-dart-most-significant-change-2005` |
| **Who named it** as an outcome | In RBA the group running the process names the end; for CoBuild that must be the community, on the record | `results-based-accountability-guide-2010` |
| Indicator readings, if any (deliverable 3) | Comparable year to year | Five dimensions; RBA |
| **Contribution**: partial or whole, direct or indirect, **with substantiation** | Never a false-precision percentage | Outcome Harvesting, claims 3 and 4; Mayne |
| **Others who contributed** (partners, public programs) | At the population level no single program can claim the result | RBA, claims 2 and 6 |
| Positive, negative or unintended | A record that shows only success is not credible | Outcome Harvesting, claim 6 |
| **Derived from**: the decision records it traces to | The chain backward from link 4 to link 3 | PROV derivation |
| Consent of the people described, and a redacted version where naming them could harm them | Outcome Harvesting builds consent to be on record into the method | Outcome Harvesting, claim 5 |

**Contribution analysis is the test applied to the "contribution" field** (`mayne-contribution-analysis-2008`). It asks whether it is reasonable to say the contribution made a difference, from a theory of change, the evidence for each link, and the other factors weighed. **Its circles of influence map onto the chain.** Mayne's brief supplies the circles. The mapping to links is *R1's reading*:
- **Direct control:** a contribution happened and was used. Records at links 1 to 2 prove it.
- **Direct influence:** the contribution shaped a decision. The decision record at link 3 proves it.
- **Indirect influence:** the decision improved well-being. **Only a substantiated contribution story is honest at this step, not a number.**

#### Link 5. Return

Deliverable 4 sets the rules for sharing. **The record has to show how each share was worked out and prove that it arrived.**

| Field | Why | Source |
|---|---|---|
| **The rule in force**, agreed by members before the earnings it applies to | Cooperative principle 3 shares surplus by members' transactions; § 1388 requires the obligation set before the earnings | `ica-cooperative-identity-and-patronage-dividends` |
| **The basis**: which recorded contributions (links 2 to 4) count, and how they were weighed | The share is worked out from the record, not from an estimate of causal share | Mayne; *R1's reading* |
| Amount or in-kind return, per contributor | | |
| **A written notice to each recipient** of what was allocated to them and on what basis | § 1388's written notice of allocation, a good rule even where the statute does not apply | ICA node, claim 5 |
| **Proof it reached the contributor**: the payment or delivery record | CoBuild asks for proof of arrival | Request, link 5 |
| Payment permission used: the **Open Payments grant**, scoped, time-limited and revocable | Payment permissions take the same form as consent records; one interface for both | `interledger-open-payments-rafiki-2026`, claim 3 |
| Stated separately from consent | **Return never depends on consent to data use** | Deliverable 1; EDPB claim 8; `largent-lynch-paying-research-participants-2017` |

**Data Shapley as an aside, not a basis.** Where the Hub scores something measurable, such as a forecast of event attendance, Shapley values can show which contributed data helped. **They cannot honestly apportion a community outcome**, because they need a value for every subset of contributors, and no one observed the program run without some members (`ghorbani-zou-data-shapley-2019`; that inference is R1's).

#### The loop: from what was learned back to how CoBuild engages

**Each decision record carries its monitoring plan.** When the outcome records arrive, the review asks what the monitoring showed. Its findings become the question of a new decision record, and when that decision changes what CoBuild asks of people, it opens new consent requests. **The loop is therefore made of the records themselves, with no separate system.** *R1's reading*, from GRADE's monitoring field and developmental evaluation's forks in the road.

---

### 3. Making the chain trustworthy, not only traceable

**Every standard in this model describes; none secures.**
- **PROV:** a description, not a proof. Signatures over bundles, or anchoring them, are left open.
- **ISO/IEC TS 27560 and DPV:** integrity is left to implementers (Pandit et al., claim 6).
- **Local Contexts Labels and Solid access lists:** statements, not enforcement.

**A chain the organization can quietly rewrite is an interested party's account of itself.** *R1's reading*, the walk's trustworthy-record discipline applied to CoBuild's chain:

| Requirement | Why |
|---|---|
| **Append-only**: corrections are new records that point to what they correct | The past stays as it was, which forward-only withdrawal needs |
| **Each record hash-linked to the records it points to** | A changed pointer or a backdated use shows |
| **Signed by the party responsible** (contributor for consent, deciders for a decision, the payer for a return) | Who said what is checkable without trusting the Hub |
| **Contributors hold copies of their own records** | Either side can check the other |
| **Periodic anchoring** of the log's latest hash somewhere CoBuild cannot edit | Proves the log was not rewritten as a whole |

**The last row is where this request meets the walk's capture strand.** The same mechanisms that make a sensor record trustworthy make a consent or decision record trustworthy. **Which anchor to use** (a public ledger, a partner's log, a transparency log) **is a deliverable 6 question**, weighed against cost, durability and Proposal G's post-quantum concern.

---

### 4. Personal data inside the chain

- **The chain is personal data throughout.** The link back to each contributor is "additional information", so pseudonymized records stay personal data (`montana-consumer-data-privacy-act-2025`, claim 8). **Keep the linking key apart from the records**, held by the contributor or released under their consent.
- **Pointers, not copies.** Decision and outcome records point to contributions; they do not copy their content. Withdrawal then stops future reads without rewriting the decision record. *R1's reading.*
- **Public views are aggregates**, released with the group's consent where a group is identifiable (deliverable 1, section 5).
- **Every scale uses the same five record types.** A single RSVP has a consent event, a contribution and perhaps no decision. A food program has many of each. *R1's reading:* scale changes how many records there are and how heavy the decision form is, never which records exist.

---

### 5. What a contributor can ask, and how the model answers

| Question | Records that answer it |
|---|---|
| What did I agree to, and when? | My consent record and its events (my own copy) |
| What have I given? | Contributions attributed to me |
| What did my data help decide? | Decision records pointing to my contributions |
| What changed because of it? | Outcome records derived from those decisions |
| What came back to me, and how was it worked out? | My allocation notices and payment records |
| If I withdraw, what stops and what stands? | Every use logged against my consent events: uses before withdrawal stand, later ones stop |

**This table is the test of the model.** If the Hub cannot answer each row from its records for any contributor, the chain is not traceable. *R1's reading.*

---

### Gaps

- **No source read applies PROV to consent or contribution accounting in a community data system.** The fit is R1's reading of the vocabulary.
- **Collective governance of a Solid pod** is not in the sections read.
- **GRADE EtD adapted for community or participatory decisions** was not searched; the software implementations (GRADEpro, iEtD) are unread.
- **Outcome Harvesting with community members as harvesters** and worked examples of contribution analysis in small organizations were not searched.
- **PROV-Constraints and PROV-AQ** are unread.

---

## Deliverable 3: A Measurement Framework

**Answers areas D (value) and F (engagement over time), with the learning-tracker measures from the addendum.**

⚠ **What this is.** A starter set, to be revised with the communities concerned, not a finished indicator system. **Montana, county and tribal-area baselines were added on 23 November 2026** (`montana-wellbeing-baselines-2026`). County figures are modeled, and figures we computed ourselves are marked as ours. **Lines marked *R1's reading* are inferences from the sources, not something a source says.**

---

### The answer in brief

1. **Three layers, recorded together.** CoBuild asked for value the community defines that still stays comparable year over year. The sources answer with layers, not with a single framework:
   - **community-defined outcomes**, found by the community itself (Most Significant Change, sustainable livelihoods);
   - **standard indicators** with public baselines, one short measure per Deep Dive;
   - **a comparable recording frame** around both (the five dimensions of impact; Results-Based Accountability's three questions).
2. **Four Deep Dives have a short, standard measure with a public baseline:**
   - **Food Systems:** USDA's six-item food security score;
   - **Affordable Housing:** housing cost over 30% and 50% of income;
   - **The New Energy Map:** energy burden of 6% or more of income, with data down to tribal level;
   - **Rural Health:** CDC's unhealthy days in the past 30.

   **Biochar & Carbon has no single household measure.** Its starter set comes from the corpus's biochar evidence, each figure with its condition attached.
3. **Value has a floor and a ceiling.** The Doughnut reads a program on people's social foundation and on the ecological ceiling at once (`raworth-doughnut-anthropocene-2017`). **A Biochar or Food Systems program should report both.**
4. **Store the score, not the answers.** Every well-being indicator here is sensitive, and each needs only a few answers per household. *R1's reading:*
   - store the score or the band, never the raw answers;
   - publish aggregates only, with the group's consent where the group is identifiable.
5. **Engagement is two different settings.** Membership is contractual (people renew or leave). Event attendance is not (people stop coming without leaving). **Each needs its own model, and both run on counts alone** (`fader-hardie-projecting-retention-2006`; `fader-hardie-shang-bgbb-2010`).
6. **Rising retention can be an illusion.** It may only mean the least engaged left first. **Report survival by cohort of first contact, not only rates** (Fader and Hardie, 2006).
7. **Digital counts are How Much, not What.** An RSVP count says how much happened. It does not say whether anyone is better off. RBA and the five dimensions both make that distinction (`results-based-accountability-guide-2010`; `impact-frontiers-five-dimensions-of-impact`).

---

### 1. The frame every indicator sits in

#### 1a. Who defines value

- **Outsiders listen for the outcomes people pursue rather than assuming them.** DFID's framework uses "outcome" rather than "objective" because "objective" raises the question of whose (`dfid-sustainable-livelihoods-guidance-1999`).
- **Most Significant Change** has people name the change and say why it mattered, with no predefined indicators. The reasons for each selection are recorded and fed back (`davies-dart-most-significant-change-2005`). **As designed, staff and funders select.** A version true to CoBuild's request puts selection with contributors and the communities concerned, and records that it did.
- **MSC samples the exceptional**, so it cannot apportion value across all contributors (MSC, claim 8). It tells CoBuild what matters; the standard indicators and the decision record measure how much.
- **The Community Capitals Framework** reads a community through seven capitals: natural, cultural, human, social, political, financial and built. It also tracks how investing in one builds the others (`emery-fey-flora-community-capitals-2006`). **It adds cultural and political capital to DFID's five**, which is where voice and consent sit. **Its monitoring method is the one this deliverable uses:** per capital, the fewest indicators that still mean something, with who collects each named in advance.
- **BRIC's authors say national proxies are out of date and inadequate locally**, and rural counties score lower on them (`cutter-disaster-resilience-indicators-2010`). **That is the opening for consented, locally gathered records**: an anchor in local evidence in place of a reach from national proxies. *R1's reading*, and the walk's thesis applied to community measurement.

#### 1b. The recording frame

**Every outcome and indicator reading is recorded on the same frame,** so community-defined value stays comparable year over year:

| Frame | Question | Source |
|---|---|---|
| **RBA, program level** | How much did we do? How well did we do it? **Is anyone better off?** | `results-based-accountability-guide-2010` |
| **RBA, population level** | How is the whole community doing? **No single program can claim this**, so CoBuild's part is recorded as shared, with partners named | RBA, claims 2 and 6 |
| **Five dimensions** | What changed, and **how important it is to the people experiencing it**; Who; How Much; **Contribution** (against what would have happened anyway); Risk | `impact-frontiers-five-dimensions-of-impact` |
| **Doughnut** | Did the program raise people toward the social floor without pushing past the ecological ceiling? | `raworth-doughnut-anthropocene-2017` |
| **Livelihoods** | Which of the five assets (human, natural, financial, social, physical) did it strengthen, against which shocks and seasons? | `dfid-sustainable-livelihoods-guidance-1999` |

**Cautions on the frame.**
- The five dimensions were written by and for investors, and they describe communities by characteristics. **Use them to record; let the community set What and its importance** (five dimensions node).
- In RBA the group running the process names the end. **For CoBuild that group is the community concerned, and the record says who named it** (RBA node).
- The Doughnut is global. **Local use needs local indicators**, and the downscaling tools for cities and communities are unread (Raworth node).

---

### 2. Starter indicators for each Deep Dive

**Each row gives:**
- the indicator;
- what it shows;
- the data it needs from each household;
- what the Hub keeps;
- where the public baseline lives;
- its stated limit.

**Ask each one under explicit consent, before and after a program.** *R1's reading:* keep only the score or band, and publish aggregates.

#### Food Systems

| | |
|---|---|
| **Indicator** | Share of participating households at **low or very low food security**, from USDA's six-item short form |
| **Shows** | Physical well-being directly: whether a household had enough food over the past 12 months |
| **Data** | Six answers per household, once or twice a year |
| **Keep** | The score (0 to 6) or its category; the raw answers are not needed after scoring |
| **Baseline** | **Montana, 2022 to 2024: 11.7% of households food insecure** (±1.7 points), **4.2% very low food security**, significantly below the U.S. 5.2% (USDA ERS). County: 8.4% (McCone) to **21.0% (Glacier)** of people, a modeled figure (CHR, Map the Meal Gap 2023). `montana-wellbeing-baselines-2026` |
| **Limits** | **It does not ask about children and misses the most severe range**; where children are involved, the 18-item or youth module is needed. Validation in rural and Indigenous communities **not searched** |
| **Node** | `usda-household-food-security-six-item-2024` |

#### Affordable Housing

| | |
|---|---|
| **Indicator** | Share of participating households spending **over 30% of income on housing** (cost burdened) and **over 50%** (severely burdened) |
| **Shows** | Whether a home is affordable; in 2024, 49.4% of renter households nationally were cost burdened |
| **Data** | Housing cost and income per household |
| **Keep** | The ratio band (under 30%, 30 to 50%, over 50%), not the amounts |
| **Baseline** | **Montana renters, 2024 (NLIHC):** 85% of extremely low-income renters cost burdened, 61% severely; 46 affordable and available homes per 100 such households; two-bedroom housing wage $29.97 against a $10.85 minimum wage. **Severe burden, all households (CHR, ACS 2020 to 2024):** Montana 12.3%; counties 4.6% (Valley) to 20.9% (Prairie). The 30% threshold by county needs ACS table B25070, which now requires a Census API key. `montana-wellbeing-baselines-2026` |
| **Limits** | **In rural Montana, lower rent can hide higher transport and energy costs.** Pair with energy burden, and consider the residual-income view CRS describes |
| **Node** | `crs-housing-cost-burdens-2024` |

#### The New Energy Map

| | |
|---|---|
| **Indicator** | Share of participating households with **energy burden of 6% or more** of gross income |
| **Shows** | Physical resilience in heat, power and cost. Low-income households average 6%, three times the 2% of others, and some areas exceed 30% |
| **Data** | Annual home energy cost, **including wood and propane**, and income per household |
| **Keep** | The ratio band |
| **Baseline** | **Ours, computed from DOE's LEAD 2022 Montana files** (`montana-wellbeing-baselines-2026`): all Montana households 2.8%; **households below 200% of the poverty line 10.2%**, and 21.4% below the poverty line; **every one of Montana's 56 counties has a low-income burden of 6% or more** (from 7.4% in Gallatin and Missoula to 27.4% in Daniels). Low-income households heating with **bottled gas pay about 23% of income, with wood about 17%, with fuel oil about 26%**, against about 8% on utility gas. Section 2b gives tribal areas |
| **Limits** | **Excludes transport**, a large rural cost (DOE's SLOPE layer combines them; unread). Renters cannot insulate or install solar themselves |
| **Collective data** | **Tribal-level comparisons are a tribe's collective data**; share them with the tribe and let it govern them (`care-principles-indigenous-data-governance-2019`) |
| **Node** | `doe-lead-energy-burden-2026` |

**Housing and energy together.** Reading both shows where a household is squeezed twice (CRS and DOE nodes). *R1's reading:* report the share above either threshold and the share above both.

#### 2b. Where the public numbers are weakest, and why local records matter

**Majority-Native counties lead Montana on unhealthy days and food insecurity**, on CHR's March 2026 figures: Glacier (6.3 days; 21.0%), Roosevelt (6.0; 19.1%), Big Horn (5.5; 17.0%), Blaine (5.7; 17.2%). **These are small counties, and CHR says plainly that the smaller the county, the more its figure comes from the model and the less from survey answers** (`montana-wellbeing-baselines-2026`, claim 2). CHR itself calls confirming them with local data *particularly valuable*.

**Energy burden on Montana's reservations, households below 200% of the poverty line** (ours: LEAD 2022 tract data weighted by DOE's published tract overlaps, an approximation of DOE's own tribal tabulation):

| Tribal area | All households | Below 200% of poverty |
|---|---|---|
| Rocky Boy's Reservation | 10.9% | 23.3% |
| Northern Cheyenne Indian Reservation | 8.5% | 21.7% |
| Fort Belknap Reservation | 6.1% | 17.0% |
| Crow Reservation | 4.8% | 16.4% |
| Fort Peck Indian Reservation | 4.8% | 14.7% |
| Blackfeet Indian Reservation | 5.5% | 13.8% |
| Flathead Reservation | 3.4% | 11.1% |

**These figures belong to the Nations concerned.** Any use of them, and any comparison CoBuild makes with its own records, should be shared with and governed by that Nation (CARE; OCAP®). *R1's reading.*

**What this means for the Hub.** The public baseline is weakest exactly where CoBuild's records could be strongest: small, rural and tribal communities, where consented, locally gathered measures can confirm or correct a modeled figure. That is the BRIC authors' point and the walk's thesis, an anchor in local evidence in place of a reach from a model.

#### Rural Health

| | |
|---|---|
| **Indicator** | Mean **unhealthy days in the past 30** (physical and mental combined, 0 to 30), or share reporting fair or poor health, from CDC's Healthy Days measures |
| **Shows** | Self-rated health and days lost to poor health |
| **Data** | Four answers per person, in English or Spanish |
| **Keep** | The index only. **Health data is the most sensitive in the chain** |
| **Baseline** | **Montana 4.5 physically and 5.8 mentally unhealthy days** (U.S. 4.5 and 5.7); 17.9% fair or poor health (BRFSS 2023, via CHR). Counties: **3.8 days (Gallatin) to 6.3 (Glacier)**; fair or poor health 13.5% to 30.8%. County figures are modeled. `montana-wellbeing-baselines-2026` |
| **Limits** | The CDC page read is archived and may be dated; the current page returned 403 |
| **Node** | `cdc-healthy-days-hrqol-measures` |

#### Biochar & Carbon

**No single household measure exists.** A biochar program's value is read on the soil, the water and the carbon, and **each benefit holds only under its stated condition.** Every figure below is from the corpus's `environmental-mrv` nodes and is unratified:

| Indicator | Condition the evidence attaches | Node |
|---|---|---|
| **Plant-available water** in treated fields | Gains concentrate in **coarse-textured soils**; **the field figure is 27%**, not the pooled 45%, which leans on pot studies | `razzaghi-biochar-soil-water-retention-meta-analysis-2020` |
| **Runoff and erosion** from treated ground | In temperate field observations runoff fell 28%, **with wide confidence intervals; erosion fell less (9%)** | `gholamahmadi-biochar-runoff-erosion-meta-analysis-2023` |
| **Fertilizer and lime savings** | **Not yield.** Temperate latitudes, Montana's among them, showed **no average yield gain**; the authors advise temperate users to focus on non-yield benefits | `jeffery-biochar-tropical-temperate-yields-erl-2017` |
| **Tonnes of carbon removed, verified** | Buyers' trust rests on MRV; supply is concentrated in a few large suppliers, and the market report does not cover small producers | `cdr-fyi-biochar-carbon-removal-market-snapshot-2025` |
| **What each batch actually was** (feedstock, temperature, characterization) | Adverse results may come from biochars too poorly characterized to certify | `schmidt-biochar-agriculture-26-meta-analyses-2021` (**not** for soil water: SRC-010) |

**The ceiling side of the Doughnut lives here.** Carbon removed and water kept on the land are ceiling measures; the people's floor is read through the other Deep Dives' indicators for the households involved. *R1's reading.*

**A record warning from the offset literature.** Every over-credited California forest project followed the rules. **The failure was in a reference interested parties could select against** (`badgley-california-forest-offsets-overcrediting-gcb-2022`). Any carbon figure CoBuild reports needs a reference fitted to the specific site, checkable later by someone with no stake in it.

---

### 3. Engagement over time, including the learning tracker

#### 3a. The six measures CoBuild's learning tracker must show

| Measure (CoBuild's words) | Indicator | Data per person | Model and caution |
|---|---|---|---|
| **Who signs up for what** | Sign-ups by offering, **by cohort of first contact** (month) | Offering chosen; month of first contact | Report counts by cohort; never lists of names |
| **Which engagement model people choose** | Share choosing each model; movement between models over time | Current model; date of each change | A change of model is itself a consent event if what is collected changes (deliverable 1) |
| **Which services bench applicants offer** | Count by service category | Category offered | Services are a contribution (deliverable 2, link 2), credited by role |
| **Member sign-ups after events** | Share of first-time attendees who become members within a set window (CoBuild sets the window) | Event attended; membership date | Needs linking a person across records: **do it inside consent terms, publish only rates** (`pheedloop-event-data-lab-attendance-2026`, claim 6) |
| **Event and open-house attendance** | RSVP-to-attendance (no-show rate); **first-timer return rate**; still-engaged estimate per cohort | Per person: **count of events attended and the date of the last one** | **BG/BB model**, which needs only those two numbers (`fader-hardie-shang-bgbb-2010`) |
| **Workshop requests** | Requests by topic; share answered; time to answer | Topic; date requested; date answered | A request is a contribution that informs a decision (deliverable 2, link 3) |

#### 3b. Benchmarks, with their limits

From one vendor's data, mostly professional events (`pheedloop-event-data-lab-attendance-2026`):
- **About 37% of places at small free events go unused.** Plan for about a third not showing.
- **23% of first-timers came back, against 51% of second-timers.** Treat a quarter of first-timers returning as ordinary, and put effort into the second visit.
- **Payment changes attendance by only 2 to 4 points within the same event**, as the vendor's own correction shows. **CoBuild need not charge to make events reliable.**

**No peer-reviewed study of community-event attendance was found.** CoBuild's own numbers, measured the same way, become the real benchmark.

#### 3c. Retention models

| Setting | Model | What it needs | Source |
|---|---|---|---|
| **Membership** (renew or leave, yearly) | Shifted-beta-geometric, in a spreadsheet | Counts still active, per cohort | `fader-hardie-projecting-retention-2006` |
| **Attendance** (stop coming without leaving) | BG/BB, in a spreadsheet | Per person: number of events, last event | `fader-hardie-shang-bgbb-2010` |

- **Do not read rising retention as rising commitment.** It may only mean the least engaged left first (Fader and Hardie, 2006, claim 3).
- **An occasional participant who has missed a while is more likely still engaged than a regular who suddenly stopped** (BG/BB, claim 5). Outreach should treat members as people with rhythms.
- **The models say who is likely engaged, not why.** Developmental evaluation and Outcome Harvesting answer why (`gamble-developmental-evaluation-primer-2008`; `wilson-grau-britt-outcome-harvesting-2013`).
- **Storing two numbers instead of a full attendance log is a minimization result** (BG/BB node, R1's inference there).

#### 3d. Evaluating work that is still changing

**Developmental evaluation fits the Hub while its goals are still forming** (`gamble-developmental-evaluation-primer-2008`). It keeps two streams of data:
- evidence that tests decisions and assumptions;
- **a record of the "forks in the road"**: what was decided and why.

The second stream is the decision record of deliverable 2. **The learning tracker and the decision record are one system**, not two. *R1's reading.*

---

### 4. The data, and how it is protected

| Principle | What it means here | Source |
|---|---|---|
| **Consent for each indicator** | A household's food, housing, energy or health answers are asked for that purpose alone | Deliverable 1 |
| **Keep the score, not the answers** | A score, band or index is enough for every well-being indicator here | USDA, CRS, DOE and CDC nodes (R1's inference in each) |
| **Counts, not profiles, for engagement** | Cohort counts for membership; two numbers per person for attendance | Fader and Hardie; BG/BB |
| **Publish aggregates only** | Differential privacy distorts small groups most, so at CoBuild's numbers **coarse aggregates released with the group's consent may be more honest** than noise that cannot be tuned well | `nist-sp-800-226-differential-privacy-2025`; deliverable 1, section 5 |
| **Groups are data subjects** | A tribe's or town's figures are collective data, governed with that collective | OCAP®; CARE |
| **Stories are personal data** | MSC stories and outcome descriptions name people and places; consent before they are collected, selected or shared, with redacted versions where naming harms | MSC, claim 5; Outcome Harvesting, claim 5 |

---

### Gaps

- **County-level 30% housing cost burden** needs ACS table B25070, and the Census API now requires a registered key (the Steward's call). Montana DPHHS's own BRFSS report, with any tribal breakouts, is unread.
- **The Community Capitals Framework's "spiraling-up" case** (Emery and Flora, 2006, *Community Development*) is still blocked. The framework and its monitoring method are now read from its originators (`emery-fey-flora-community-capitals-2006`).
- **The livelihoods capital sheets (2.3.1 to 2.3.5)** that would supply candidate indicators per capital are unread.
- **Peer-reviewed evidence on community-event attendance and volunteer retention** was not found; the Urban Institute's volunteer-retention brief is blocked.
- **Validation of the six-item food security form in rural and Indigenous communities** was not searched.
- **Doughnut downscaling tools** for communities (Doughnut Economics Action Lab) are unread.
- **Collective impact shared measurement, community-based participatory research and participatory evaluation**, named by CoBuild in area D, were not walked as their own nodes. The framework stands on MSC, DFID, RBA and the five dimensions without them.
- **Biochar's wildfire-fuel and forest-health side** is not in this starter set; `montana-forest-action-plan-2020` is in the corpus and was not reread for it.

---

## Deliverable 4: Value-Sharing Options

**Answers areas E (return), with area C's methods for working out shares.**

⚠ **Not legal or tax advice.** Every legal limit below is R1's reading of statutes, IRS guidance or a law clinic's guide. **Each goes to counsel or a tax professional before CoBuild relies on it**; the questions are collected at the end. **Lines marked *R1's reading* are inferences from the sources, not something a source says.**

---

### The answer in brief

1. **CoBuild's current legal form decides most of this.** CoBuild receives donations through a fiscal sponsor. A 501(c)(3) gives to individuals on charitable terms: a charitable class, an objective assessment of need, and records of each payment (`fiscal-sponsorship-and-charitable-class-2026`). **That is a different basis from "in proportion to what each contribution added".** Patronage dividends, the cooperative form of that rule, are closed to tax-exempt organizations (`ica-cooperative-identity-and-patronage-dividends`). *R1's reading, for counsel.*
2. **Under a comprehensive (Model A) sponsorship, the program's assets belong to the sponsor and its board decides.** That would include the Hub and its data unless the agreement says otherwise. It collides with CoBuild's first principle, so **the sponsorship agreement is the first place the ownership layer has to be written.**
3. **Eight options exist, and they combine.** No single one does everything CoBuild asks. A layered default fits the sources best, *R1's reading*:
   - **pay fairly for work and goods**;
   - **return value collectively and in kind** (services, governance, reinvestment in the community);
   - **give needs-based help** where a charity may;
   - **run a time ledger for value that is not money**;
   - **move to true proportional returns when there is a cooperative entity to pay them**, which could be the CRC or a CoBuild cooperative.
4. **Consent is never the price of a return.** Membership, services, event access and earned returns must never depend on consenting to a data use. Returns must not scale with how sensitive the data is. That rule draws on Largent and Lynch on payment, the EDPB on conditionality, FAO on "free", and Montana's no-penalty rule.
5. **Shares are worked out from recorded contribution, not estimated causal share.** The basis is contributions that were consented, used, and recorded in a decision (deliverable 2). Contribution analysis and Outcome Harvesting describe the rest honestly. **Data Shapley informs only where a measurable score exists.**
6. **The rule is a social contract, set by members.** SourceCred and Sensorica show that any formula carries choices, and that funders who can buy influence over scores corrupt them (`sourcecred-sensorica-contribution-scoring`).

---

### 1. The options

| # | Option | What returns, and to whom | On what basis | Precedent | Fits CoBuild's request | Main trade-off | Legal limit today (for counsel) |
|---|---|---|---|---|---|---|---|
| **1** | **Pay for work and goods** | Money, to the person who did the work or supplied the goods | Time, task or deliverable, at a fair rate | Largent and Lynch; data as labor | Partly: returns to contributors, not "in proportion to value added" | Prices labor, not outcomes; underpaying is its own wrong | **Compensation**: payroll or contractor rules through the sponsor; payments to people on means-tested benefits need care |
| **2** | **Collective and in-kind return** | Services, training, tools, governance rights; reinvestment in the community's own priorities | Members decide uses | MIDATA; ICA principle 3 (reserve, community purposes); **community benefits agreements**, where an outside party creates value for the community | Yes for "value in kind" and sustenance; not individual shares | Does not reward individual effort; must be governed by members to be a return and not a gift | Fits a charity's purposes well |
| **3** | **Needs-based assistance** | Money or goods to people in need within a charitable class | Objective assessment of need | IRS Publication 3833 | Partly: a return to the community, not by contribution | **The opposite basis**: need, not contribution | The charity's own rule; records required |
| **4** | **Patronage-style return by participation** | Surplus, to members, in proportion to their transactions with the organization | Recorded participation, by a rule set before earnings | ICA principle 3; 26 U.S.C. §§ 1381, 1388 | **Yes**: closest to "in proportion to each contribution" | Needs surplus and a cooperative entity; whether data contributions count as patronage is untested | **Closed to tax-exempt organizations** (Subchapter T); open to a cooperative such as the CRC |
| **5** | **Time ledger (mutual credit)** | Hours or local credits, member to member | Help given and received; balances sum to zero | Credit Commons; Community Exchange Systems | Yes for "value that is not money" | Circulates only where trust holds; does not pay bills | **Informal, noncommercial exchange of similar services is excluded from "barter exchange"**; goods, business use or conversion to money is not |
| **6** | **Contribution scoring with tokens or credits** | Tokens or credits weighted by a scored contribution graph | Algorithmic score of recorded activity | SourceCred (dormant since February 2023); Sensorica's value equation | Yes in form | Scores favor what is easy to count; **sponsors who buy tokens can sway scores**; profiles are sensitive | Depends on whether tokens convert to money (deliverable 5) |
| **7** | **Shared revenue from licensed data** | A share of what outsiders pay to use members' data, through a collective that bargains | Agreed per use, set collectively | Data as labor ("data labor unions"); MIDATA declines this; **no working, evaluated data dividend found** | Yes when outsiders pay | **Payment pressure on consent**; scaling by sensitivity turns privacy into a price | Compensation or program payments through the sponsor; data protection law on the licensing itself |
| **8** | **Recognition and governance** | Credit by role, a voice in decisions, visible contribution records | Roles agreed in advance | CRediT; MSC with contributors selecting | Yes as part of value; not alone | Does not feed anyone | None special |

Nodes, in order: `largent-lynch-paying-research-participants-2017`, `arrieta-ibarra-data-as-labor-2018`; `midata-cooperative-2026`, `ica-cooperative-identity-and-patronage-dividends`; `fiscal-sponsorship-and-charitable-class-2026`; the ICA node; `slater-jenkin-credit-commons-2016`, `irs-bartering-income-barter-exchange-2026`; `sourcecred-sensorica-contribution-scoring`; the data-as-labor and MIDATA nodes; `credit-contributor-role-taxonomy-2022`, `davies-dart-most-significant-change-2005`.

---

### 2. A default, by stage

*R1's reading*: a starting design for CoBuild's members to amend, not a recommendation from any one source.

| Stage | What CoBuild can do | Why |
|---|---|---|
| **Now, under a fiscal sponsor** | Options **1, 2, 3, 5 and 8**: pay for work and goods; return value collectively and in kind, with members choosing; needs-based help within a charitable class; an hours ledger for neighbor-to-neighbor help; credit by role | Each fits a charity's rules on the sources read; none conditions consent |
| **Before any surplus is shared** | **Write the return rule as a decision record** (deliverable 2): set before the earnings, the same for like contributions, a written notice to each person of what they received and why | § 1388's conditions and Publication 3833's records, kept as design rules even where neither binds |
| **When outsiders pay to use members' data** | Option **7**, through a body that bargains for members, with the price **never scaled to sensitivity** and consent asked separately from any payment | Data as labor, bounded by Largent and Lynch and MIDATA |
| **When a cooperative entity exists** (the CRC, or a CoBuild cooperative) | Option **4**: true returns by participation, with ICA principle 3's three-way split (an indivisible reserve, returns by participation, community purposes) | The only option found that matches "in proportion to each contribution" in law |

**Returning value in kind to a collective, with enforcement: community benefits agreements.** When an outside party creates value for a community, a CBA gives that value back to the community as a whole. Examples are an energy project, a biochar facility, or a partner licensing members' data. A CBA is a legally binding contract between developer and community. **The community names the benefits**, such as energy bill reduction, resilience, training or services. **Every party can enforce it**, and a community steering committee oversees delivery (`doe-community-benefits-agreements-faq-2024`). Tribal governments are typical parties. *R1's reading:* this is option 2's strongest form, measurable against deliverable 3's energy-burden baseline. **A CBA must never trade away members' consent to data use as part of "support".**

**Cooperative or union.** Inside the Hub, CoBuild governs members' data as a **cooperative**; when outsiders pay for data, it acts as a **union**, negotiating for members (`mendonca-data-cooperatives-survey-2025`). One body can hold both roles if consent stays separate from payment. *R1's reading.*

**Option 6 is a design reference, not a dependency.** Its lessons go into whatever rule CoBuild adopts: keep funders out of scoring, count the work that is hard to count, and let people see and contest their own record.

---

### 3. Working out a share

| Method | Use it for | Do not use it for | Node |
|---|---|---|---|
| **Recorded contribution** (consented, used, recorded in a decision) | The basis of every individual share | | Deliverable 2; `mayne-contribution-analysis-2008` |
| **Roles agreed in advance** | Crediting group work; weighting kinds of contribution, set by members | Deciding how much each was worth by itself | `credit-contributor-role-taxonomy-2022` |
| **Contribution analysis** | Testing whether a contribution plausibly made a difference | A percentage of cause | `mayne-contribution-analysis-2008` |
| **Outcome Harvesting** | Finding what changed and who contributed, with substantiation | Apportioning across everyone; it samples outcomes | `wilson-grau-britt-outcome-harvesting-2013` |
| **Data Shapley** | Insight into which data helped a **scored** task (an attendance forecast) | **Community outcomes**: no one observed the program without some members | `ghorbani-zou-data-shapley-2019` |
| **Most Significant Change** | Letting contributors say what mattered | Apportioning; it samples the exceptional | `davies-dart-most-significant-change-2005` |

**Count the work that is hard to count.** In CoBuild the most valuable contributions are the least digital: care, local knowledge, field labor (SourceCred node, claim 3). **A rule built from Hub activity alone would undervalue them.** Outcome descriptions and member-agreed roles are the way to bring them in. *R1's reading.*

**Watch who records contribution.** DFID warns of elite capture (`dfid-sustainable-livelihoods-guidance-1999`). A share "by contribution" can be skewed by whoever holds the pen. **Contributors should see and contest their own records**, and the conflict-of-interest field in the decision record should hold each allocation's deciders to account.

---

### 4. Guardrails that hold across every option

| Guardrail | Source |
|---|---|
| **Never make membership, services, event access or an earned return depend on consenting to a data use** | Largent and Lynch (threats, not offers, coerce); EDPB claim 8; Montana (no penalty for exercising rights); FAO ("free") |
| **Do not scale a return to how sensitive or revealing the data is** | Largent and Lynch (undue inducement); MIDATA |
| **Pay fairly for labor and goods; underpaying is its own wrong** | Largent and Lynch, claim 5 |
| **Keep funders' money out of contribution scoring** | SourceCred and Sensorica |
| **Treat contribution profiles as personal data**, with consent, minimization and aggregation | Sensorica's founder's warning; deliverable 1 |
| **Set the rule before the earnings; treat like contributions alike; give each person a written account** | § 1388 (ICA node); Publication 3833 records |
| **Return to collectives as collectives** where the contribution was collective, through the collective's own governance | CARE (collective benefit); deliverable 1, section 2c |
| **Keep contributors' records portable**, so leaving a sponsor or forming a cooperative does not strand them | Fiscal sponsorship node, claim 5 |
| **Members set and revise the rule** | SourceCred and Sensorica; Credit Commons; MIDATA (governance by the general assembly) |

---

### For counsel or a tax professional

1. **Which sponsorship model is CoBuild under, and what does the agreement say about who owns the Hub, its code and its data?** Under Model A, the program's assets belong to the sponsor.
2. **Can a program under a 501(c)(3) sponsor make any payment to contributors other than compensation or charitable assistance to a charitable class?** On R1's reading, patronage dividends are closed to it.
3. **Would payments for data contributions be compensation, and with what reporting?** Payments to members on means-tested benefits need particular care.
4. **Does an hours ledger of neighbors' help sit within the exclusion for informal, noncommercial exchange of similar services?** At what point would goods, business members or convertible credits make it a barter exchange?
5. **For the CRC or a CoBuild cooperative, could consented data contributions count as patronage?** Montana's cooperative statutes are unread.
6. **If outsiders pay for licensed member data,** how is the revenue treated under the sponsor, and what data protection obligations attach to the license?

### Gaps

- **The National Network of Fiscal Sponsors' guidelines** (403); CoBuild's own sponsorship agreement.
- **IRS guidance on reasonable compensation and private benefit** outside disaster relief; Montana nonprofit and cooperative statutes.
- **The data-as-labor paper itself.** **No working, evaluated data dividend was found**: the 2025 review of data cooperatives (`mendonca-data-cooperatives-survey-2025`) names dividends as a possible benefit and reports none paid; Driver's Seat's and Swash's own records were not found. **Evaluations of SourceCred, Sensorica or MIDATA in use** were not searched.
- **Time-bank-specific IRS guidance** was not found.
- **Community land trusts** were not walked; DOE's CBA toolkit page and evaluations of CBA delivery are unread.

---

## Deliverable 5: A Money-Flows Map

**Answers areas H (money flows).**

⚠ **Not legal, tax or financial advice.** Every legal limit is R1's reading, for counsel. **Lines marked *R1's reading* are inferences from the sources, not something a source says.**

---

### The answer in brief

1. **No open rail can carry CoBuild's money end to end today.** Open Payments is the right standard to build toward, and on its projects' own list (August 2026) one US provider supports it, whose users can pay only each other (`interledger-open-payments-rafiki-2026`). **Cross-provider payment is not yet available to Montana members.**
2. **The safe legal shape is simple, on R1's reading:**
   - CoBuild, or its sponsor, takes fees and contributions **as its own revenue**;
   - it pays returns **from its own funds**;
   - it **never holds members' money to pass to other members**, which could be money transmission (`money-transmission-montana-federal-2026`).
3. **Stablecoins are a regulated dollar rail, not an escape.** From 18 January 2027 at the latest, only permitted issuers may issue them. Holders are paid no interest, and issuers must be able to identify holders and freeze coins (`genius-act-payment-stablecoins-2025`). **They do not meet "not on US dollars alone".**
4. **Self-custody wallets should not be the default for members' returns.** Even a better-educated sample mismanaged keys and believed public chains private, and paying on a public chain publishes who received what (`mai-user-mental-models-cryptocurrency-2020`).
5. **Mutual credit is the strongest non-dollar rail, and it holds no one's money.** It works in hours or local units, with balances summing to zero, capped by trust and federable between communities (`slater-jenkin-credit-commons-2016`). Its tax line is drawn by the IRS bartering exclusion (`irs-bartering-income-barter-exchange-2026`).
6. **The current incoming rail is mature and costly at small amounts.** Its cost on a $10 card gift is about 8.2% before any sponsor fee (*ours*, from `donorbox-pricing-2026`).
7. **The design that works today, *R1's reading*:**
   - a **regulated incoming rail** (with ACH offered);
   - **payouts through ordinary channels**;
   - **an hours ledger** for non-money value;
   - **the Hub built as an Open Payments client from the start**, so it can move onto open rails as providers join.

---

### 1. The map

#### Money coming in (membership fees, tickets, contributions)

| Rail | What it is | Cost at small amounts | Legal limit (for counsel) | Maturity | Works with |
|---|---|---|---|---|---|
| **Donorbox, through the sponsor** (today) | Hosted donation forms; Stripe or PayPal processes | Platform 2.95% to 3.95% (free plan) + Stripe 2.2% + 30¢ (card) or **0.8% capped at $5 (ACH)**; PayPal 1.99% + 49¢. **$10 card gift ≈ 8.2%; $25 ≈ 6.4%** (*ours*) | The sponsor's own revenue; ordinary donation rules | **Mature**; Stripe in 46 countries, PayPal in 200+ | Card, ACH, PayPal; not outgoing |
| **ACH directly** | Bank-to-bank transfer | 0.8% capped at $5 through Stripe (Donorbox page) | As above | Mature; US only | US bank accounts |
| **Open Payments, Hub as client** | The Hub asks a member's own provider to pay CoBuild, under a scoped, revocable grant | **Not found**: fees at small amounts were not published in what was read | **The projects say a client app need not register as a money transfer business**; counsel to confirm for Montana and the sponsor | **Early**: one US provider, closed loop | Interledger, any currency the providers support |
| **Web Monetization** | Small streaming payments from a visitor's wallet to a site | Not found | As above | **A community draft**; not a dependable income | Open Payments wallets |
| **Stablecoin to a CoBuild wallet** | A payment stablecoin sent on chain | Network fees not read | GENIUS Act: permitted issuers only, by 18 January 2027 at the latest; no interest to holders; issuers identify and can freeze | Growing; regulation arriving | Dollar only, in practice |

#### Value going out (shares, payments for work, returns)

| Rail | What it is | Fit | Legal limit (for counsel) | Maturity |
|---|---|---|---|---|
| **Ordinary payouts by the sponsor** (check, ACH, payroll or contractor payment) | CoBuild's own funds to a person | **Today's workable route** for paying for work and for needs-based help (deliverable 4, options 1 and 3) | Compensation and charitable-assistance rules; records of each payment | Mature; needs a bank account |
| **Open Payments, Hub as client** | The Hub instructs CoBuild's provider to pay a member's provider | **The target**: currency-agnostic, small amounts, grants like consent records | As above; **CoBuild must not run Rafiki or hold member funds**, which is the regulated provider's role | **Early** (one US provider, closed loop) |
| **Stablecoin payout** | Coins to a member's wallet | Cheap to send, if the member has a wallet and understands it | Regulated, identity-checked, freezable; a public ledger **publishes who received what** | Growing |
| **Hours ledger (mutual credit)** | Credits in hours or local units, member to member, summing to zero | **Value that is not money**: help, care, skills (deliverable 4, option 5) | **Informal, noncommercial exchange of similar services is excluded from "barter exchange"**; goods, business members or conversion to money is not | Mature as practice (Community Exchange Systems since 2004); the Credit Commons protocol is a proposal |
| **In kind** | Services, goods, training, community benefits | For members without bank accounts or ID, **sometimes the only option** | Charitable purposes; community benefits agreements where an outside party pays (deliverable 4) | Mature |

Nodes: `donorbox-pricing-2026`; `interledger-open-payments-rafiki-2026`; `money-transmission-montana-federal-2026`; `genius-act-payment-stablecoins-2025`; `mai-user-mental-models-cryptocurrency-2020`; `slater-jenkin-credit-commons-2016`; `irs-bartering-income-barter-exchange-2026`; `fiscal-sponsorship-and-charitable-class-2026`; `doe-community-benefits-agreements-faq-2024`.

---

### 2. The legal shape, drawn as flows

*R1's reading of the money-transmission node, for counsel; the Division of Banking once asked applicants for exactly this kind of chart.*

| Flow | Shape | Reading |
|---|---|---|
| Member → CoBuild (fee, ticket, gift) | CoBuild's own revenue, for its own services or purposes | **Safe**: the exception for one's own goods and services |
| CoBuild → member (return, payment, assistance) | From CoBuild's own funds | **Safe**: paying from one's own funds is not transmission |
| Member → CoBuild → another member | CoBuild accepts value from one to pass to another | **Risky**: looks like money transmission |
| Member → member, through each one's own regulated provider, instructed by the Hub | The providers move the money; the Hub only instructs | **The Open Payments route**: the projects' stated way to stay outside transmission |
| Member ↔ member in hours | No money is held or moved | **Outside transmission**; tax depends on the barter line |

**Members in other states bring other states' laws.** Montana's silence on money transmission is not the whole map (money-transmission node).

---

### 3. Which rails work together

- **Open Payments and Interledger are the interoperability layer.** They are currency-agnostic and federated, so any provider that joins can pay any other (`interledger-open-payments-rafiki-2026`).
- **Credit Commons federates mutual-credit groups** with conversion rates between them, a design that mirrors Interledger's. The authors themselves warn against a central clearing hub (`slater-jenkin-credit-commons-2016`). *R1's reading:* an open protocol between community ledgers is the federated path for CoBuild and other community Hubs.
- **Payment grants and consent records can share one interface.** Open Payments grants are scoped, time-limited and revocable, like the consent events of deliverable 1. *R1's reading:* members manage what the Hub may do with their data and with their money in one place.
- **Stablecoins and card rails do not interoperate with the hours ledger**, and should not. Converting hours to money is what moves a ledger out of the bartering exclusion.

---

### 4. A path, by stage

*R1's reading*: a starting design for CoBuild's members to amend.

| Stage | Incoming | Outgoing | Non-money |
|---|---|---|---|
| **Now** | Donorbox through the sponsor; **offer ACH** and fee-covering at checkout | Ordinary payouts by the sponsor, for work and needs-based help | **An hours ledger** kept within the bartering exclusion; in-kind returns |
| **Build now, switch on later** | **The Hub as an Open Payments client**, tested on one provider without depending on it | The same client, for returns | Ledger protocol designed to federate |
| **When providers interoperate in the US** | Members pay from their own providers | Returns go to members' own providers, from CoBuild's funds | Federation with other community ledgers |
| **Never, on the sources read** | Holding a pooled fund members direct to each other | Self-custody wallets as the default | Converting hours to dollars |

---

### 5. What a payment record must hold

Deliverable 2's return record applies. **Every outgoing payment carries:**
- the rule in force;
- the basis;
- a written notice to the recipient;
- proof of arrival;
- the grant used.

Publication 3833's records add more where the payment is charitable assistance: the objective criteria, how the recipient was selected, the amount, and **any relationship between the recipient and the people who decide** (`fiscal-sponsorship-and-charitable-class-2026`). **Never put who-received-what on a public ledger** without the recipient's informed consent (`mai-user-mental-models-cryptocurrency-2020`).

---

### For counsel

1. Does the Hub, acting only as an Open Payments client, stay outside money transmission in Montana, federally, and in the states where members live?
2. Under the sponsorship agreement, may the sponsor make payouts to members as compensation or charitable assistance, and with what records?
3. Does an hours ledger of neighbors' help sit within the bartering exclusion, and what would take it out?
4. If CoBuild ever holds stablecoins, what do the GENIUS Act's custody and insolvency sections mean for a nonprofit treasury? Sections 10 and 11 are unread.

### Gaps

- **Fees at small amounts for Open Payments providers, stablecoin networks and outgoing payouts** were not found; Stripe's and PayPal's own fee pages and payout pricing are unread.
- **Whether any provider beyond GateHub serves US users in production** was not confirmed.
- **Newer wallet usability studies** (social recovery, passkeys) and **studies with low-income or rural users** were not searched.
- **FinCEN's interpretive guidance** and **Montana's 2025 digital-asset legislation** are unread.
- **Global members:** rails and limits outside the US were not walked.

---

## Deliverable 6: A Build-or-Adopt Map

**Answers areas I (build or adopt) and J (existing CRMs).**

⚠ **What this is.** For each link of the chain, and for the services around it, the open standards and open-source software found to build on, how mature each is, and **the real gaps CoBuild would have to build itself.** It rests on the projects' own repositories, specifications and documentation; **no software was installed or tested**, and feature coverage was read from READMEs, not from use. Deliverable 8 maps the CRM building blocks one by one.

---

### The answer in brief

1. **Almost every link has an open standard to adopt; almost none has software that does what CoBuild asks.** The standards are W3C PROV, ISO/IEC TS 27560 with DPV, Local Contexts Labels, GRADE's Evidence to Decision, Open Payments and the Model Context Protocol. **The ownership layer is the gap:** consent records tied to every use, collective consent, contributors holding their own records, and returns worked out from the record. **No CRM read implements it** (`open-source-crms-2026`). **CoBuild builds that layer; it adopts most of the rest.**
2. **CiviCRM is the natural base to evaluate first.** It is AGPL-3.0, self-hosted and built for nonprofits and advocacy. AGPL keeps a hosted, modified Hub open by obligation, which matches CoBuild's plan to publish an open protocol.
3. **A headline license is not the whole license.** Twenty is mostly AGPL, but files marked `@license Enterprise` require a paid subscription in production and give the vendor ownership of modifications. **Building on them would contradict the request.** Mautic is GPL-3.0, so a hosted, modified Mautic need not publish its changes.
4. **Owning the software removes the per-contact tax.** HubSpot's price rises with the people an organization reaches, and its property history keeps 45 revisions for a contact (`hubspot-marketing-contacts-and-history-2026`). Self-hosted software has no per-contact charge. **An append-only consent log keeps the history the law needs.**
5. **Email is the one service almost everyone still rents, and no cooperative bulk sender for nonprofits was found.** A community sending cooperative is technically feasible: Gmail itself states the shared-reputation principle, and reputation now attaches to each sender's own domain. **Its hard part is governance** (`gmail-sender-guidelines-shared-reputation-2026`). **This is a real gap CoBuild could help fill with partners.**
6. **Integrity has open building blocks, and they publish only hashes.** IETF SCITT (RFC 9943) standardizes signed statements and offline-verifiable receipts, and Sigstore's Rekor runs an append-only public log. *R1's reading:* anchor the Hub's log by publishing **hashes only**, never records, so integrity is public and content stays private.

---

### 1. Link by link

| Link | Adopt (standard or software) | Maturity | Build (the gap) | Nodes |
|---|---|---|---|---|
| **1. Consent** | **ISO/IEC TS 27560** record structure with **W3C DPV** terms and states; **Local Contexts** Labels for collective terms where a community uses them | 27560 is a technical specification issued for feedback; DPV is a community group vocabulary; Local Contexts is in use | **Collective consent beside individual consent**; the integrity section (hash-linked, signed events); a contributor-held copy; the consent check before every use; consent screens tested with members | `pandit-iso-27560-consent-records-dpv-2024`; `local-contexts-labels-notices-2026` |
| | **Seal on Sui**, optionally, for data whose decryption must pass a consent policy | Design documented; production terms unread | An immutable or member-governed policy package; a recall-free design stated plainly | `seal-sui-access-policy-encryption-2026` |
| **2. Contribution** | **W3C PROV** for attribution, derivation and delegation; a **CRediT-style** role list with identifiers | PROV is a W3C Recommendation (2013); CRediT is an ANSI/NISO standard (2022) | **CoBuild's own roles, agreed with members**; the contribution record pointing to the consent event in force | `w3c-prov-data-model-2013`; `credit-contributor-role-taxonomy-2022` |
| | **Solid** pods, optionally, for contributors who hold their own data | **A draft at version 0.11** | Collective pods; consent records beside access lists | `solid-protocol-2024` |
| **3. Decision** | **GRADE's Evidence to Decision** structure | Widely used by guideline bodies; its software (GRADEpro, iEtD) unread | **A light form for small decisions**; pointers from judgments to contributions carrying their consent; the monitoring field | `alonso-coello-grade-evidence-to-decision-2016` |
| **4. Value** | Standard indicators (USDA, CRS and ACS, DOE LEAD, CDC); **Most Significant Change**; **Outcome Harvesting**; **contribution analysis** | Methods mature; indicators federal | **Outcome records drafted by the Hub from its own records, for people to correct**; selection by contributors, not staff | Deliverable 3 |
| **5. Return** | **Open Payments**, with the Hub as a client; mutual-credit practice from **Community Exchange Systems** and the **Credit Commons** design | Open Payments early (one US provider, closed loop); CES practice since 2004; the Credit Commons protocol a proposal | **Allocation records with written notices**; the hours ledger kept within the bartering exclusion; never running Rafiki or holding member funds | `interledger-open-payments-rafiki-2026`; `slater-jenkin-credit-commons-2016` |
| **Integrity, across links** | **IETF SCITT** receipts (RFC 9943); **Sigstore Rekor** as a working public log | SCITT a Standards Track RFC (June 2026); Rekor widely deployed | **The append-only log itself, and the choice of anchor** | `ietf-scitt-rfc9943`; `sigstore-transparency-log` |

**SCITT's own limits, in its node:** registering a statement only proves who issued it, not that it is true. **A relying party must still trust at least one receipt issuer**, so SCITT standardizes the interface to a trusted party rather than removing one. For the Hub, the anchor proves the log was not rewritten. It does not prove what the log says.

---

### 2. Around the chain

| Service | Adopt | Maturity | Build or decide | Nodes |
|---|---|---|---|---|
| **Contact and relationship records** | **CiviCRM** (AGPL-3.0, for nonprofits); SuiteCRM 7 and EspoCRM (AGPL-3.0) as alternatives | Mature, self-hostable | The ownership layer beside it; **feature coverage against HubSpot is deliverable 8** | `open-source-crms-2026` |
| | **Not Twenty's enterprise files** | | | `open-source-crms-2026` |
| **Mailing lists and newsletters** | **Listmonk** (AGPL-3.0, small, single binary) | Mature | **Open and click tracking off by default**, on only by consent | `listmonk-mautic-email-automation-2026` |
| **Marketing automation** | **Mautic** (GPL-3.0) | Mature | Same tracking rule; GPL does not oblige a hosted service to publish changes, so CoBuild publishes by choice | `listmonk-mautic-email-automation-2026` |
| **Email delivery** | The **shared floor** of Gmail, Yahoo and Microsoft: SPF or DKIM, DMARC, spam under 0.3%, one-click unsubscribe honored within 2 days | The rules are in force | **A sending cooperative with partners**: shared infrastructure and abuse handling, each member on its own authenticated domain, consent-only lists enforced as a condition of membership. **None found to join** | `gmail-sender-guidelines-shared-reputation-2026` |
| **Mailboxes** | A cooperative provider such as **mail.coop**, or **May First** for movement organizations | Operating | May First's bulk terms are unread (anti-bot challenge) | `gmail-sender-guidelines-shared-reputation-2026` |
| **Donations and fees** | Today's **Donorbox** page through the sponsor, with **ACH** offered | Mature | The Open Payments client, for later | `donorbox-pricing-2026` |
| **The conversational assistant** | The **Model Context Protocol**; a small open-weights model with a permissive license | MCP specification versioned (2026-07-28); permissive small models exist | **The consent check outside the model**; confirmation before acting; logs and undo; an acceptance suite run on every candidate model (deliverable 9) | `model-context-protocol-spec-2026`; `owasp-llm-excessive-agency-prompt-injection-2025`; `small-open-weights-models-licenses-2026` |

---

### 3. Where CoBuild would build, in one list

*R1's reading, from the gaps above:*
1. **The consent layer:** 27560-shaped records with an integrity section; collective consent; contributor-held copies; the check before every use.
2. **The chain's records:** contribution, decision, outcome and allocation records on PROV, each pointing to the consent in force.
3. **The append-only log and its anchor.**
4. **The return engine:** allocation rules set as decisions, written notices, the hours ledger.
5. **The assistant's guardrails**, which sit outside whichever model is used.
6. **With partners: a community sending cooperative.**

**Everything else is adopted**, and the open protocol CoBuild publishes is mostly **items 1 to 4 as a specification**, so another community can implement them beside its own CRM.

---

### Gaps

- **No software was installed or tested.** Feature coverage is from READMEs; deliverable 8 reads the documentation per building block.
- **Maintenance health** (contributors, releases, security response) of each project was not assessed beyond last-push dates.
- **Time-bank software** (such as Community Exchange Systems' own platform, or hOurworld) was not walked.
- **Production terms for Seal's key servers**, **maintained Solid servers**, and **GRADE's software** are unread.
- **May First's deliverability wiki** is blocked; **no cooperative or shared-reputation bulk-sending pool for nonprofits** was found in one extended search.

---

## Deliverable 7: Risks and Guardrails

**Answers all areas, with K.**

⚠ **What this is.** One register of the ways the Hub could harm contributors or concentrate power, drawn from deliverables 1 to 6 and area K's security sources, each with the guardrail the sources support and where it is worked out. **The risks are those the sources show or name; none was observed in a running Hub, because none exists yet.** *R1's reading* throughout, unless a node is named.

---

### The answer in brief

1. **The largest risks are not technical.** They are:
   - consent that is not really free;
   - groups harmed by what is learned about them;
   - records the organization can quietly rewrite;
   - **power over the Hub and its data sitting with whoever holds the legal title** (a sponsor, a vendor or CoBuild itself).
2. **One principle answers most of them: trust in function, not in the organization.** Consent is checked at every use by the system, not promised by staff. Records are append-only and held in copy by contributors. Rules are set by members before they apply. The assistant cannot see what consent does not release.
3. **Power concentrates in five places** the sources name:
   - the sponsor's legal title;
   - who can upgrade a policy;
   - who funds the scoring;
   - who records contribution;
   - who decides what counts as value.

   Each has a guardrail below.
4. **The assistant must be assumed manipulable.** OWASP records no known complete defense against prompt injection (`owasp-llm-excessive-agency-prompt-injection-2025`), and MCP states consent principles it cannot enforce (`model-context-protocol-spec-2026`). **Every guarantee must sit outside the model.**
5. **The organizations CoBuild serves are the least equipped to manage these risks alone.** Smaller nonprofits lag on AI policies and expertise (`cep-ai-with-purpose-2025`). **That argues for guardrails built into the Hub and its open protocol, not left to each adopter.**

---

### 1. Harms to contributors

| # | Risk | How it happens | Guardrail | Where |
|---|---|---|---|---|
| 1 | **Consent that is not free** | Membership, services, event access or an earned return made to depend on consenting to a data use | **Never condition anything owed on consent**; separate consent for separate uses | D1 §1; D4 §4 |
| 2 | **Undue inducement** | A return scaled to how sensitive or revealing the data is | **Never scale returns to sensitivity** | D4 §4 |
| 3 | **Consent that is not informed, or excludes people** | Online-only screens; long choices left to individuals; people new to technology under-represented | Paper and in-person routes recorded the same way; sensible defaults with stronger governance; **test consent screens with each group of members** | D1 §6; D9 |
| 4 | **Withdrawal not honored** | Use continues on a stale consent state; history truncated (HubSpot keeps 45 revisions for a contact) | **The consent check before every use**; an append-only consent log; withdrawal effective at the next use | D1 §3–4; D6 |
| 5 | **Records rewritten** | The organization edits consent, decision or allocation records after the fact | **Append-only, hash-linked, signed records**; contributors hold copies; periodic anchoring of hashes | D2 §3; D6 |
| 6 | **Sensitive well-being data exposed** | Food, housing, energy and health answers stored raw; the linking key kept with the records | **Store the score or band, not the answers**; keep the linking key apart; minimization and retention limits | D1 §5; D3 §4 |
| 7 | **Payments made public** | Returns paid on a public chain publish who received what; people believe chains are private | **Never put who-received-what on a public ledger** without informed consent | D5 §5 |
| 8 | **Keys lost, returns lost** | Self-custody wallets as the default way to receive returns | **Not the default**; ordinary payouts or regulated providers | D5 |
| 9 | **Benefits or taxes affected** | Payments, or an hours ledger that strays into a barter exchange, count as income for members on means-tested benefits | A tax professional draws the ledger's line before launch; payments set with counsel | D4; D5 |
| 10 | **Contribution profiles become surveillance** | Accumulated records of each person's economic life, held privately | **Profiles are personal data**: consent, minimization, aggregation; members see and contest their own | D4 §4 |
| 11 | **The least digital work undervalued** | A score built from Hub activity misses care, local knowledge and field labor | **Roles agreed in advance**; outcome descriptions that name non-digital work | D4 §3 |
| 12 | **The assistant acts beyond consent** | A prompt injected through a form, email or note; an assistant running with an administrator's rights | **Act with the requesting person's permissions**; consent and authorization enforced by the Hub, not the model; narrow tools; confirmation before sending, changing or deleting; logs and undo | D6 §2; D9 |

---

### 2. Harms to communities and collectives

| # | Risk | How it happens | Guardrail | Where |
|---|---|---|---|---|
| 13 | **A group harmed by what is learned about it** | De-identified data released with community identifiers intact (OCAP®'s case); statistics that by design let group conclusions through | **The group's consent to each release about it**; coarse aggregates at small numbers | D1 §5 |
| 14 | **Community consent used to pressure individuals** | A collective's yes treated as each member's yes | **Both consents required, recorded separately**; the conflict rule set by the collective in writing beforehand | D1 §2c |
| 15 | **CoBuild writes a community's terms for it** | The data holder states conditions on the community's behalf | **Only the community states its terms** (Local Contexts' split between Labels and Notices) | D1 §2c |
| 16 | **Misrepresenting Indigenous data governance** | Calling CARE adopted for non-Indigenous contributors "Indigenous data governance"; calling the Hub OCAP®-compliant | **Say neither**; where CoBuild works with a tribe, the tribe's protocols govern | D1 §1 |
| 17 | **Tribal figures used without the Nation** | Publishing or comparing reservation baselines, even from public data | **Share with, and let the Nation govern, its figures and any comparison** | D3 §2b |
| 18 | **Modeled baselines mistaken for fact** | Small counties' public figures come mostly from models | Name the source and its basis every time; **local records confirm or correct, with consent** | D3 §2b |
| 19 | **Value defined for a community, not by it** | Investor-written frames, national proxies, or staff and funders choosing the stories | **The community names the ends and selects the stories**, and the record says who named them | D3 §1 |
| 20 | **A community benefits agreement trades away consent** | "Support" for a project read as consent to data use | **Consent stays individual and collective in its own right** | D4 |
| 21 | **One sender's bad list harms every member of a sending cooperative** | Shared reputation | **Consent-only lists enforced as a condition of membership**; each member on its own authenticated domain; removal for breach | D6 §2 |

---

### 3. Concentration of power

| # | Risk | Who would hold the power | Guardrail | Where |
|---|---|---|---|---|
| 22 | **The sponsor owns the Hub and its data** | Under Model A, the program's assets belong to the sponsor and its board decides | **Write the ownership layer into the sponsorship agreement**; keep records and the protocol portable | D4 |
| 23 | **Policies changed by whoever holds upgrade rights** | A Seal policy package the organization can upgrade at will | **Immutable policies, or upgrades only by a body contributors govern** | D1 §4 |
| 24 | **Funders sway contribution scores** | Sponsors who buy tokens influence scoring (SourceCred) | **Keep funders' money out of scoring** | D4 §4 |
| 25 | **Elite capture of contribution records** | Whoever records contribution shapes the shares | **Contributors see and contest their records**; deciders' conflicts recorded on every allocation | D4 §3 |
| 26 | **Vendor lock-in** | Per-contact pricing that rises with the mission; enterprise-licensed files that assign modifications to the vendor | **Self-hosted, copyleft software; never build on enterprise-licensed files** | D6 |
| 27 | **Dependence on one payment company** | A single processor or a single Open Payments provider | **Build the Hub as an Open Payments client**; keep more than one rail | D5 |
| 28 | **A central hub over community ledgers** | A central clearing point between mutual-credit groups (the Credit Commons authors' own warning) | **An open protocol between ledgers** | D5 §3 |
| 29 | **The return rule set by the organization alone** | Weights and rules imposed rather than agreed | **Members set and revise the rule, recorded as a decision before it applies** | D4 §2 |

---

### 4. Overclaiming

**A Hub that claims more than its mechanisms deliver harms trust when the gap is found.** The sources mark these limits:

| Do not claim | Because |
|---|---|
| That withdrawal recalls data already used or decrypted | Withdrawal is forward-only (EDPB; Seal; Solid) |
| That consent records or provenance prove themselves | Every standard read declares; integrity is added, not built in |
| That a transparency receipt proves a record true | Registration only proves who issued it, and a receipt issuer must still be trusted (SCITT) |
| That stablecoins are private or independent | Issuers identify holders and can freeze coins (GENIUS Act) |
| That "trustless access" exists | The corpus's own reading of Seal calls that premature |
| That any share is a measured causal share of a community outcome | Shapley needs counterfactuals no one observed; contribution analysis gives a substantiated story, not a percentage |
| That the assistant lowers costs for small organizations | The evidence is one large firm's field study; the need is shown in small organizations, the saving is not |
| That the Hub is OCAP®-compliant | OCAP® is a certification mark held by FNIGC |

---

### Gaps

- **No running system was assessed**; every risk is from the sources' cases, findings or stated limits.
- **A formal threat model** for the Hub was not written; Lemma's walk-first ruling defers threat modeling to after the walk, and the Hub is CoBuild's to model.
- **Evidence on harms from community data systems specifically** (as distinct from health data and platforms) was not searched.

---

## Deliverable 8: A CRM Map

**Answers area J (the addendum).**

⚠ **What this is.** For each building block CoBuild named, with HubSpot as the reference:
- what is known about HubSpot's version;
- the best open-source implementation found;
- the gap;
- the user-owned design under the consent model of deliverable 1.

**How it was read.** HubSpot was read from four of its own pages: pricing by marketing contact, property history, record export, and tracking code. **Its documentation for each building block was not read**, so the HubSpot column stays with CoBuild's own list unless a page read says more. CiviCRM was read from its user guide's table of contents, so a feature named there is documented, not tested. **Nothing was installed.**

---

### The answer in brief

1. **CiviCRM documents nearly every building block on CoBuild's list**, and more that a community organization needs: membership, events, donations, surveys, petitions, cases and grants (`civicrm-user-guide-2026`). **The gaps are appointment booking, deal pipelines as such, and a general workflow engine**, none of which has a chapter.
2. **The lock-in and extraction patterns CoBuild named are confirmed at HubSpot in its own words:**
   - **price rises with the people reached**;
   - **history is truncated** (45 revisions for a contact);
   - **an export carries current values, not history**;
   - **the tracking code feeds visitors' data into HubSpot's own commercial dataset by default** (`hubspot-marketing-contacts-and-history-2026`; `hubspot-export-and-tracking-code-2026`).
3. **The user-owned version of each block changes the same four things.** *R1's reading:*
   - every record points to the consent that permits it;
   - contributors see and hold their own records;
   - history is append-only and exported whole;
   - no third party watches.
4. **What small, mission-driven organizations actually use day to day, and what they pay for but rarely use, was not established.** One search returned vendor and review-site material only, which is not cited. **CoBuild's own staff and partners are the better source**, through the usability testing in deliverable 9.

---

### 1. Block by block

| Building block | HubSpot (reference) | Best open-source implementation found | Gap | User-owned design |
|---|---|---|---|---|
| **Contact and company records** | Records priced by marketing contacts reached; tier upgrades automatic and not reversed mid-term | **CiviCRM** contacts and relationships (organizations as contacts); SuiteCRM and EspoCRM | No contributor-held copy; no consent pointer; collectives as agents | The contact is the **contributor's own record**, with a copy they hold; **organizations and collectives are agents** acting through named representatives (PROV delegation) |
| **Custom fields** | Property history kept to **45 revisions for a contact** | CiviCRM custom fields and profiles | Fields are not tied to a purpose | **Every field is tied to the purpose a person consented to**; a field with no consented purpose is not collected |
| **Lifecycle stages** | On CoBuild's list | No CiviCRM chapter by that name; memberships and relationships come nearest | Stages are set by the organization | **Stages the member can see**, including the **engagement model they chose** (the learning tracker, deliverable 3) |
| **Forms** | On CoBuild's list; HubSpot's tracking code can track form submissions | **CiviCRM FormBuilder** and profiles | Consent is one checkbox | **Consent asked per purpose in the form**, recorded as a 27560-shaped event; **no third-party script on the page** |
| **Segments** | On CoBuild's list | **CiviCRM smart groups** | Segments ignore what people consented to | **Segments built only on consented purposes**; releases about a group need the group's consent |
| **Automated workflows** | On CoBuild's list | CiviCRM scheduled reminders; **Mautic** for marketing automation; CiviRules is an unread lead | No general workflow engine in CiviCRM's contents | **Every automated action is checked against consent and logged**; anything high-impact asks a person first |
| **Marketing email** | On CoBuild's list | **CiviMail** (with list-health and A/B chapters); **Listmonk**; Mautic | Tracking on by default in most tools; delivery still rented | **Open and click tracking off unless consented**; consent-only lists; **a sending cooperative with partners** (deliverable 6) |
| **Deal pipelines** | On CoBuild's list | No CiviCRM chapter; **pledges, grants and cases** are the nearest pipelines | Built for sales | **Pipelines for partnerships, grants and bench offers**, each stage a recorded decision (deliverable 2) |
| **Tasks** | On CoBuild's list | CiviCRM **activities** and **CiviCase** | | Tasks assigned to people, never to the assistant without a person's confirmation |
| **Booking** | On CoBuild's list | **CiviEvent** registration for events; **no appointment-booking chapter** | Appointment booking | **A gap to fill**; open-source booking tools were not walked |
| **Activity timelines** | **Exports carry current values, not history**; activities need separate exports | CiviCRM activities and **logging** | A change log the administrator controls is not tamper-evident | **An append-only, hash-linked timeline the contributor can see**, exported whole |
| **Dashboards** | On CoBuild's list | CiviCRM **dashlets**, **CiviReport**, **SearchKit** | | **Dashboards show aggregates**, with the learning-tracker indicators of deliverable 3; never lists of who did what |
| **Import and export** | **Current values and associations only**; associations capped at 1,000 per column by default | CiviCRM import and export | History lost on exit | **Export the full record in an open format** (PROV for provenance, 27560 for consent), so leaving costs nothing |
| **Team permissions** | On CoBuild's list | CiviCRM **permissions and access control** | Permissions do not check consent | **Permissions and the consent check together**; the assistant acts with the requesting person's rights, never an administrator's |

Nodes: `hubspot-marketing-contacts-and-history-2026`; `hubspot-export-and-tracking-code-2026`; `civicrm-user-guide-2026`; `open-source-crms-2026`; `listmonk-mautic-email-automation-2026`; `owasp-llm-excessive-agency-prompt-injection-2025`.

---

### 2. Where current CRMs extract value or lock people in

| Pattern CoBuild named | What was found | The user-owned answer |
|---|---|---|
| **Data held readable by the vendor** | **HubSpot's tracking code sends website visitors' data into HubSpot's own commercial dataset unless the customer turns sharing off**; the visitors never dealt with HubSpot | **Self-hosted software; no third-party tracking**; the Hub's own analytics consented, first-party and minimal |
| **Tracking scripts on websites** | The same tracking code monitors traffic and can track form submissions | No vendor scripts; forms post to the Hub only |
| **Per-contact pricing** | HubSpot prices by marketing contacts, upgrades a tier automatically at one over, and does not reverse it mid-term: **a tax on reaching more people** | Self-hosted copyleft software has no per-contact charge |
| **Exports that drop history** | HubSpot exports carry current values; property history is capped at 45 revisions for a contact | The full append-only record, exported in open formats |
| **Licenses that claim your changes** | Twenty's enterprise-licensed files require a paid subscription in production and assign modifications to the vendor | Build only on AGPL or GPL code; never on enterprise-licensed files |

---

### 3. What CoBuild builds beside CiviCRM

*R1's reading*, consistent with deliverable 6:
1. **The consent layer** (27560 records with integrity; collective consent; the check before every use).
2. **The append-only timeline and full export.**
3. **Purpose-bound fields and segments.**
4. **The assistant's tools and guardrails** (deliverable 9).
5. **Appointment booking**, unless an open-source tool is found that fits.

**Whether to build these as CiviCRM extensions or as a separate service beside it is a design choice for CoBuild's developers.** It is not settled by the documentation read.

---

### Gaps

- **HubSpot's documentation for each building block** was not read, so the reference column is thin by design.
- **CiviCRM's chapters** (logging, permissions, export, CiviMail tracking) were not read, only their titles. **No CRM was installed or tested.**
- **CiviRules and open-source booking tools** were not walked.
- **What small, mission-driven organizations actually use, and pay for but rarely use**: no neutral survey was found. The Sage and NTEN surveys are leads to find.
- **Other commercial CRMs' pricing and export terms** were not read, so HubSpot is not shown to be worse than its peers.

---

## Deliverable 9: A Conversational CRM Brief

**Answers area K (the addendum).**

⚠ **What this is.** The brief CoBuild asked for:
- recommended default models and hardware;
- the open standards to build on;
- consent and safety guardrails;
- the evidence on cost and failure;
- how to test with real users.

**No model was run.** Model abilities come from the publishers' cards and an independent benchmark. Sizes come from Ollama's packaged builds, and memory needs are *R1's reading*.

---

### The answer in brief

1. **No small open model is ready to act unsupervised in a CRM.** On the independent Berkeley Function Calling Leaderboard (standings of 12 April 2026), the best permissively licensed model under 10 billion parameters scores 51.40% overall, against the leader's 77.47%. Small models are weakest at multi-turn work and memory, which is the Hub's daily work (`berkeley-function-calling-leaderboard-live-2026`). **The design that follows: the assistant proposes, the person confirms, and the Hub holds the truth.**
2. **Shortlist permissive models only, and choose by CoBuild's own test.** On terms the candidates are:
   - Qwen3 (Apache-2.0), at 4B and 8B;
   - Granite 3.3 (Apache-2.0), at 2B and 8B;
   - Phi-4-mini (MIT).

   On the live board, the permissive leaders include Nanbeige4-3B and Qwen3-8B. **Ministral 8B's research license and the non-commercial tool-callers do not fit a production Hub**, and the gated Gemma and Llama licenses are unread (`small-open-weights-models-licenses-2026`).
3. **They run on ordinary hardware.** Packaged 4-bit builds are 1.5 GB to 2.5 GB at 2B to 4B, and about 5 GB at 8B (`ollama-small-model-sizes-2026`). *R1's reading:* a recent office computer or laptop with 8 GB of RAM for the small ones, 16 GB for 8B. **Phones were not established.** Running locally keeps contributors' data off a model vendor's servers.
4. **The Model Context Protocol keeps the model swappable.** The Hub's actions become MCP tools any compliant model can call. **MCP states consent principles and says the protocol cannot enforce them; the Hub must** (`model-context-protocol-spec-2026`).
5. **Every guarantee sits outside the model.** OWASP records no known complete defense against prompt injection (`owasp-llm-excessive-agency-prompt-injection-2025`). The assistant acts with the requesting person's permissions. The Hub enforces consent at every call, and anything that sends, changes or deletes waits for a person.
6. **The evidence for lower cost is real but narrow.** In one large firm's field study, an assistant raised productivity 14% on average and **34% for novices**, with the person deciding (`brynjolfsson-li-raymond-generative-ai-at-work-2023`). Nonprofits want exactly CRM-like help and most lack the expertise (`cep-ai-with-purpose-2025`). **A measured saving in small organizations was not found.**
7. **Since April, purpose-sized and frontier open models have both moved** (section 6).
   - **Inkling 2 Mini** (Apache-2.0, 3.4B active) runs on a 32 GB machine.
   - **SmolLM3** (Apache-2.0, 3B) speaks Spanish natively.
   - **OLMo 3** publishes its training data.
   - **DeepSeek, Kimi and Inkling 2 Small** are openly licensed and need data-center hardware.

   **A Bittensor subnet could run the assistant.** On Chutes, miners see requests. Targon claims attested enclaves, which must be verified first. **Keep members' personal data on a model CoBuild runs itself.**
8. **Test twice, from both sides.**
   - **A fixed acceptance suite of Hub tasks**, scored by the Hub's resulting state, run on every candidate model.
   - **Small usability rounds with each group of members**, at least three people per group, fixing between rounds (`nielsen-test-with-five-users-2000`).

---

### 1. Default models and hardware

| Model | License | Packaged size (default 4-bit) | Independent tool-calling evidence | Notes |
|---|---|---|---|---|
| **Qwen3 4B** | Apache-2.0 | 2.5 GB; 256K context | Card claims tool use; **Qwen3-8B is among the board's permissive leaders** | Multilingual on its card (100+ languages); untested with CoBuild's members |
| **Qwen3 8B** | Apache-2.0 | 5.2 GB; 40K context | Among the permissive leaders on the live board | |
| **Granite 3.3 2B** | Apache-2.0 | 1.5 GB; 128K context | Card claims tool use | The smallest; for the most limited hardware |
| **Granite 3.3 8B** | Apache-2.0 | 4.9 GB; 128K context | Card claims | |
| **Phi-4-mini (3.8B)** | MIT | 2.5 GB; 128K context | Card claims tool use | **Says plainly that non-English use is worse** |
| **Nanbeige4-3B-Thinking** | Apache-2.0 | Not read | **Best permissive small model on the board: 51.40% overall** | Its license file and card were not read |
| *Not for production* | Ministral 8B (research license); xLAM-2, Hammer, Arch-Agent (non-commercial or research) | | Ministral 8B: 100% at declining, **0% on multi-turn** | A high irrelevance score can mean a model that rarely acts |

**How to choose, *R1's reading* from the benchmark nodes:**
1. **Start from whatever board is current at build time.** The standings above are seven months old.
2. **Read the multi-turn column first, then irrelevance, then memory**; a single headline score misleads.
3. **Read the license and the score together.**
4. **Adopt only what passes CoBuild's own suite** (section 5), on the hardware CoBuild will actually use.
5. **Pin the exact build and record its license and hash in the Hub's provenance**, as a dependency like any other.

---

### 2. Open standards that keep the model swappable

- **The Model Context Protocol** (specification version 2026-07-28). The Hub exposes its actions as tools: find a contact, draft a message, add to a segment, record a withdrawal. **Any model that speaks MCP can use them, so swapping the default touches the host, not the tools.** Tool descriptions from servers CoBuild does not control are untrusted (`model-context-protocol-spec-2026`).
- **The consent record of deliverable 1** is what the host checks before every tool call, read fresh each turn. **The Hub is the only source of truth about contacts and consent**, because models misremember system state; that is BFCL's commonest failure (`patil-berkeley-function-calling-leaderboard-2025`).

---

### 3. Consent and safety guardrails

| Guardrail | What it prevents | Source |
|---|---|---|
| **Act with the requesting person's permissions**, never an administrator's | An assistant reaching data its user could not | OWASP |
| **Consent enforced by the Hub on every tool call**, never by asking the model | A manipulated model exceeding consent | OWASP; MCP |
| **Data released to the assistant only by consent policy** (optionally through a Seal-style policy check) | Even an injected model cannot read what consent does not release | `seal-sui-access-policy-encryption-2026` |
| **Narrow tools**, one job each | A single call doing broad damage | OWASP |
| **Confirmation before anything is sent, changed or deleted**, showing exactly what will happen | Costly mistakes; actions a person did not mean | OWASP; CoBuild's request |
| **Logs of every proposal, confirmation and action, and undo** | Silent errors; no way back | CoBuild's request; deliverable 2 |
| **The assistant asks or declines** when a recipient, a scope or a consent is missing | Guessing past a person's settings | BFCL's "ask or decline" categories |
| **Treat every text it reads as untrusted** (form entries, emails, notes) | Prompt injection through the CRM's own contents | OWASP |
| **If the Hub ever learns from members' conversations or templates, that is a contribution**, recorded and consented like any other | The field study's case: skilled workers' practice spread to others without credit or pay | `brynjolfsson-li-raymond-generative-ai-at-work-2023` |

---

### 4. Evidence on cost and expertise, and where it fails

**What the evidence shows:**
- **The need is real in small organizations.** Nonprofits most want routine, CRM-like tasks automated, more than half lack the expertise, and smaller ones lag (`cep-ai-with-purpose-2025`).
- **The gain is largest for people new to the work.** Productivity rose 34% for novice agents and little for experts. The assistant suggested and the person decided (`brynjolfsson-li-raymond-generative-ai-at-work-2023`).

**What it does not show:**
- **A measured cost saving in a small organization.** The field study is one large firm and one kind of work.
- **That small models handle multi-step work.** BFCL's best model scored 12% on memory in the paper, and small models trail most there.

**Where it fails for people new to technology.** *R1's reading* from the sources:
- an assistant that sounds sure while acting on a wrong picture of the system;
- confirmations people approve without understanding;
- **non-English requests**, where at least one candidate model is openly weaker.

These are what the user tests must look for.

---

### 5. Testing it with real users

**Two tests, neither replacing the other:**

| | System-side acceptance suite | Usability rounds with members |
|---|---|---|
| **What it checks** | The assistant does the right thing | People can say what they mean, understand what will happen before they confirm, and find and change their own consent |
| **How** | A fixed set of Hub tasks written from **real member requests, in members' languages**. Examples: add a contact, send to a segment, honor a withdrawal, decline an unauthorized request. **Scored by the Hub's resulting state and by whether the right tools were called** (BFCL's method) | **Small rounds, fixing between each**; at least **three testers from each distinct group**: staff, contributors, tribal members, Spanish speakers, people with little computer experience (Nielsen) |
| **When** | On every candidate model, and on every model swap | Before launch, then again after significant changes |
| **Pass rule** | Adopt only models that pass | Fix what people stumble on, then test again |

**Measures for whether it works for non-technical users**, *R1's reading*:
- tasks completed without help;
- confirmations correctly understood (asked back in the person's own words);
- consent found and changed unaided;
- errors caught before they happened;
- what changed for people once it is in use, gathered as stories (`davies-dart-most-significant-change-2005`).

**Testing sessions are data collection.** The test plan must say what is recorded, who keeps it and for how long, under the same consent the Hub is built to honor (`edpb-guidelines-consent-gdpr-2020`).

---

---

### 6. The wider field: frontier models, purpose-built models, and Bittensor

**The table in section 1 rests on the April 2026 leaderboard. Models have moved since.** This section reads the November 2026 releases from their own cards (`open-weights-models-survey-2026`), and Bittensor's two inference subnets from their own repositories (`bittensor-inference-chutes-targon-2026`). **Every figure is the publisher's claim; nothing was run.**

| Model | License | Size (total / active) | Runs on | Fit for the Hub |
|---|---|---|---|---|
| **SmolLM3 3B** (Hugging Face) | Apache-2.0; describes itself as fully open | 3B | An ordinary computer | **Smallest serious candidate; native Spanish among six languages; claims tool calling** |
| **OLMo 3 7B and 32B** (Allen Institute for AI) | Apache-2.0 | 7B; 32B | 7B on an ordinary computer; 32B needs a large GPU | **Its code, checkpoints and training details are released**, so what it learned from can be inspected; English |
| **Inkling 2 Mini** (Thinking Machines Lab) | Apache-2.0 | 26.4B / 3.4B (5.4B effective) | **A machine with 32 GB of memory**, per its card | **The most capable model found that fits one computer**; multimodal (text and images in); tool use among its evaluated areas |
| **Apertus v1.5 8B and 70B** (Swiss AI Initiative) | Apache-2.0 | 8B; 70B | 8B on an ordinary computer | **Built for many languages; gated, card unread** (the Steward's call) |
| **Inkling 2 Small** | Apache-2.0 | 594B / 17B | Data-center hardware | Frontier-class; not local |
| **DeepSeek V4.1-Flash** | MIT | 552B backbone plus 196B memory / 8B to 16B | Data-center hardware | Frontier-class; not local |
| **Kimi K3** (Moonshot AI) | Kimi K3 License: open, with attribution only above 100 million monthly users or $20 million monthly revenue | 2.8T / 104B | Data-center hardware | Frontier-class; not local |

**What this changes in the recommendation**, *R1's reading*:
1. **The shortlist for running locally grows.** It is SmolLM3, Qwen3, Granite 3.3, Phi-4-mini and OLMo 3 7B on ordinary computers, and **Inkling 2 Mini** on a 32 GB machine. All are under Apache-2.0 or MIT. **CoBuild's own acceptance suite still decides.**
2. **OLMo 3's openness is a design fit, not only a license.** A model whose training data is published is a model whose provenance can be checked, the same discipline the Hub applies to its own records.
3. **The frontier open models are no longer held back by their licenses.** DeepSeek is MIT, Inkling Apache-2.0, and Kimi's attribution clause sits far above CoBuild's scale. **They are held back by hardware.** Using them means sending members' data to whoever runs them.
4. **No card read claims Montana's Indigenous languages.** Apertus is the lead for many-language coverage, and any language claim must be tested with speakers (section 5).

**Could a Bittensor subnet run the assistant? Yes. The question is who sees members' data.**

| Subnet | What it offers | Who can see a request | Fit |
|---|---|---|---|
| **Chutes (SN64)**, second by emission | Serverless model hosting; code *"executed on the miners' hardware"*; checks that GPUs are genuine | **The miner**, on its README; it makes no confidentiality claim | **Only for work with no personal data in it** |
| **Targon (SN4)** | Claims GPU trusted execution environments, memory encryption and remote attestation | **An attested enclave, not the miner**, if the claims hold | **The form that could fit personal data**, after its attestation flow is read and tested, and with Targon named in members' consent |
| **Verified-inference subnets** (SN53, SN92, SN96) | Check which model produced an answer | Not addressed | **Integrity, not confidentiality**: they prove which model ran, not that data stayed private |

**R1's reading:**
- **Keep members' personal data on a purpose-sized model CoBuild runs itself.**
- Use a subnet or any hosted frontier model **only for work with no personal data in it**, such as drafting templates or summarizing public sources.
- **Route personal data through a confidential subnet only once its attestation is verified**, and name it in members' consent as a processor.

This keeps the Hub's guarantees independent of any one network or vendor, which is what the model-agnostic design is for. **It also connects this request to PC-62's finding**: Bittensor proves which computation ran, and here the further question is whether a subnet can be trusted with the inputs it is given.

---

### Gaps

- **No model was run**; sizes are packaged builds, and memory needs are estimates. **Phones** were not established.
- **The live board is seven months old**, and the permissive leaders' license files and cards (Nanbeige4-3B, ToolACE-2-8B, BitAgent-Bounty-8B) were not read. **None of the November 2026 models in section 6 has an independent tool-calling score here.**
- **Apertus v1.5's card** is gated; **Targon's attestation flow** and **Chutes' data terms** are unread.
- **Whether 4-bit builds keep their tool-calling scores** is untested.
- **Usability studies of conversational interfaces with people of low digital literacy**, and critiques of the five-user figure, were not read.
- **A measured cost saving in small organizations or with volunteers** was not found.

---

## References

**Every source node cited above, in APA 7th form, generated from `CITATIONS.md`.** Each slug names a node in the Lemma corpus, where the source's own words, what was read, and its limits are recorded. **None is ratified yet; none may be cited in anything CoBuild publishes until it is.**

| Node | Reference |
|---|---|
| `alonso-coello-grade-evidence-to-decision-2016` | Alonso-Coello, P., Schünemann, H. J., Moberg, J., Brignardello-Petersen, R., Akl, E. A., Davoli, M., Treweek, S., Mustafa, R. A., Rada, G., Rosenbaum, S., Morelli, A., Guyatt, G. H., Oxman, A. D., & GRADE Working Group. (2016). GRADE Evidence to Decision (EtD) frameworks: A systematic and transparent approach to making well informed healthcare choices. 1: Introduction. *BMJ*, 353, i2016. https://doi.org/10.1136/bmj.i2016 |
| `arrieta-ibarra-data-as-labor-2018` | Arrieta Ibarra, I., Goff, L., Jiménez Hernández, D., Lanier, J., & Weyl, E. G. (2018, February 21). *Should we treat data as labor? Let's open up the discussion*. Brookings TechTank. https://www.brookings.edu/articles/should-we-treat-data-as-labor-lets-open-up-the-discussion/ |
| `badgley-california-forest-offsets-overcrediting-gcb-2022` | Badgley, G., Freeman, J., Hamman, J. J., Haya, B., Trugman, A. T., Anderegg, W. R. L., & Cullenward, D. (2022). Systematic over-crediting in California's forest carbon offsets program. *Global Change Biology*, 28, 1433-1445. https://doi.org/10.1111/gcb.15943 |
| `ietf-scitt-rfc9943` | Birkholz, H., Delignat-Lavaud, A., Fournet, C., Deshpande, Y., & Lasker, S. (2026). *An architecture for trustworthy and transparent digital supply chains (RFC 9943)*. RFC Editor, Internet Engineering Task Force. IETF. https://www.rfc-editor.org/rfc/rfc9943.txt |
| `brynjolfsson-li-raymond-generative-ai-at-work-2023` | Brynjolfsson, E., Li, D., & Raymond, L. R. (2023). *Generative AI at work*. NBER Working Paper Series. National Bureau of Economic Research. https://doi.org/10.3386/w31161 |
| `solid-protocol-2024` | Capadisli, S., Berners-Lee, T., & Kjernsmo, K. (2024, May 12). *Solid protocol (Version 0.11.0)*. W3C Solid Community Group. https://solidproject.org/TR/protocol |
| `care-principles-indigenous-data-governance-2019` | Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., Holbrook, J., Lovett, R., Materechera, S., Parsons, M., Raseroka, K., Rodriguez-Lonebear, D., Rowe, R., Sara, R., Walker, J. D., Anderson, J., & Hudson, M. (2020). The CARE Principles for Indigenous Data Governance. *Data Science Journal*, 19, 43. https://doi.org/10.5334/dsj-2020-043 |
| `cdr-fyi-biochar-carbon-removal-market-snapshot-2025` | CDR.fyi. (2025, September 9). *Biochar carbon removal market snapshot 2025: Prices, volume & trends*. CDR.fyi. https://www.cdr.fyi/blog/biochar-carbon-removal-market-snapshot-2025 |
| `cep-ai-with-purpose-2025` | Center for Effective Philanthropy. (2025). *AI with purpose: How foundations and nonprofits are thinking about and using artificial intelligence*. Center for Effective Philanthropy. https://cep.org/report-backpacks/ai-with-purpose-how-foundations-and-nonprofits-are-thinking-about-and-using-artificial-intelligence/ |
| `cdc-healthy-days-hrqol-measures` | Centers for Disease Control and Prevention. (2018, October 31). *Health-related quality of life (HRQOL): Methods and measures*. CDC Archive. https://archive.cdc.gov/www_cdc_gov/hrqol/methods.htm |
| `bittensor-inference-chutes-targon-2026` | Chutes. (2026). *chutes [README]*. GitHub. https://github.com/chutesai/chutes |
| `open-source-crms-2026` | CiviCRM LLC; SuiteCRM Ltd; EspoCRM; Twenty.com, PBC. (2026). *CiviCRM, SuiteCRM, EspoCRM and Twenty [Computer software]*. GitHub. https://github.com/civicrm/civicrm-core |
| `civicrm-user-guide-2026` | CiviCRM. (2026). *CiviCRM user guide*. CiviCRM Documentation. https://docs.civicrm.org/user/en/latest/ |
| `crs-housing-cost-burdens-2024` | Congressional Research Service. (2026, May 13). *Housing cost burdens in 2024: In brief (CRS Report No. R48945)*. Congressional Research Service. https://www.everycrsreport.com/reports/R48945.html |
| `cutter-disaster-resilience-indicators-2010` | Cutter, S. L., Burton, C. G., & Emrich, C. T. (2010). Disaster resilience indicators for benchmarking baseline conditions. *Journal of Homeland Security and Emergency Management*, 7, Article 51. https://data.wvgis.wvu.edu/pub/NSF/General%20Studies%20&%20Papers/Disaster%20Resilience%20Indicators%20for%20Benchmarking%20Baseline%20Conditions.pdf |
| `davies-dart-most-significant-change-2005` | Davies, R., & Dart, J. (2005, April). *The 'most significant change' (MSC) technique: A guide to its use (Version 1.00)*. MandE. https://www.mande.co.uk/wp-content/uploads/2005/MSCGuide.pdf |
| `dfid-sustainable-livelihoods-guidance-1999` | Department for International Development. (1999, April). *Sustainable livelihoods guidance sheets: Framework*. Department for International Development. https://eeas.europa.eu/sites/default/files/1999_sustainable_livelihoods_guidance_sheet_dfid.pdf |
| `donorbox-pricing-2026` | Donorbox. (2026). *Pricing*. Donorbox. https://donorbox.org/pricing |
| `usda-household-food-security-six-item-2024` | Economic Research Service, U.S. Department of Agriculture. (2024). *U.S. household food security survey module: Six-item short form*. https://www.ers.usda.gov/topics/food-nutrition-assistance/food-security-in-the-us/survey-tools |
| `emery-fey-flora-community-capitals-2006` | Emery, M., Fey, S., & Flora, C. (2006). Using community capitals to develop assets for positive community change. *CD Practice*, 13. https://www.energizingentrepreneurs.org/file_download/6f646b62-77e9-4a7d-9e60-5a14f83ed382 |
| `edpb-guidelines-consent-gdpr-2020` | European Data Protection Board. (2020, May 4). *Guidelines 05/2020 on consent under Regulation 2016/679 (Version 1.1)*. European Data Protection Board. https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_202005_consent_en.pdf |
| `fader-hardie-projecting-retention-2006` | Fader, P. S., & Hardie, B. G. S. (2006). *How to project customer retention [Working paper]*. brucehardie.com. http://www.brucehardie.com/papers/021/sbg_2006-05-30.pdf |
| `fader-hardie-shang-bgbb-2010` | Fader, P. S., Hardie, B. G. S., & Shang, J. (2010). Customer-base analysis in a discrete-time noncontractual setting. *Marketing Science*, 29(6), 1086–1108. https://doi.org/10.1287/mksc.1100.0580 |
| `fnigc-ocap-path-to-first-nations-information-governance-2014` | First Nations Information Governance Centre. (2014, May). *Ownership, control, access and possession (OCAP™): The path to First Nations information governance*. The First Nations Information Governance Centre. https://achh.ca/wp-content/uploads/2018/07/OCAP_FNIGC.pdf |
| `fao-free-prior-informed-consent-manual-2016` | Food and Agriculture Organization of the United Nations. (2016). *Free prior and informed consent: An indigenous peoples' right and a good practice for local communities. Manual for project practitioners*. Food and Agriculture Organization of the United Nations. https://www.fao.org/3/i6190e/i6190e.pdf |
| `gamble-developmental-evaluation-primer-2008` | Gamble, J. A. A. (2008). *A developmental evaluation primer*. The J.W. McConnell Family Foundation. https://www.mcconnellfoundation.ca/report/developmental-evaluation-primer/ |
| `gholamahmadi-biochar-runoff-erosion-meta-analysis-2023` | Gholamahmadi, B., Jeffery, S., Gonzalez-Pelayo, O., Prats, S. A., Bastos, A. C., Keizer, J. J., & Verheijen, F. G. A. (2023). Biochar impacts on runoff and soil erosion by water: A systematic global scale meta-analysis. *Science of the Total Environment*, 871, 161860. https://doi.org/10.1016/j.scitotenv.2023.161860 |
| `ghorbani-zou-data-shapley-2019` | Ghorbani, A., & Zou, J. (2019). *Data Shapley: Equitable valuation of data for machine learning*. Proceedings of the 36th International Conference on Machine Learning. PMLR. https://proceedings.mlr.press/v97/ghorbani19c.html |
| `gmail-sender-guidelines-shared-reputation-2026` | Google. (2026a). *Email sender guidelines*. Google Workspace Admin Help. https://support.google.com/a/answer/81126?hl=en |
| `hubspot-export-and-tracking-code-2026` | HubSpot. (2026, November 12). *Export your records*. HubSpot Knowledge Base. https://knowledge.hubspot.com/import-and-export/export-records |
| `hubspot-marketing-contacts-and-history-2026` | HubSpot. (2026, November 19). *Understand marketing contacts billing*. HubSpot Knowledge Base. HubSpot. https://knowledge.hubspot.com/account/understand-marketing-contacts-billing |
| `impact-frontiers-five-dimensions-of-impact` | Impact Frontiers. (2024). *Five dimensions of impact*. Impact Management Norms. Impact Frontiers. https://impactfrontiers.org/norms/five-dimensions-of-impact/ |
| `interledger-open-payments-rafiki-2026` | Interledger Foundation. (2026a). *Open Payments: Getting started*. Open Payments documentation. https://openpayments.dev/overview/getting-started/ |
| `irs-bartering-income-barter-exchange-2026` | Internal Revenue Service. (2026b). *Topic no. 420, Bartering income*. IRS.gov. https://www.irs.gov/taxtopics/tc420 |
| `ica-cooperative-identity-and-patronage-dividends` | International Cooperative Alliance. (1995). *Cooperative identity, values & principles*. International Cooperative Alliance. https://ica.coop/en/cooperatives/cooperative-identity |
| `jeffery-biochar-tropical-temperate-yields-erl-2017` | Jeffery, S., Abalos, D., Prodana, M., Bastos, A. C., van Groenigen, J. W., Hungate, B. A., & Verheijen, F. (2017). Biochar boosts tropical but not temperate crop yields. *Environmental Research Letters*, 12, 053001. https://doi.org/10.1088/1748-9326/aa67bd |
| `kaye-dynamic-consent-2015` | Kaye, J., Whitley, E. A., Lund, D., Morrison, M., Teare, H., & Melham, K. (2015). Dynamic consent: A patient interface for twenty-first century research networks. *European Journal of Human Genetics*, 23, 141-146. https://doi.org/10.1038/ejhg.2014.71 |
| `largent-lynch-paying-research-participants-2017` | Largent, E. A., & Lynch, H. F. (2017). Paying research participants: Regulatory uncertainty, conceptual confusion, and a path forward. *Yale Journal of Health Policy, Law, and Ethics*, 17(1), 61–141. https://pmc.ncbi.nlm.nih.gov/articles/PMC5728432/ |
| `fiscal-sponsorship-and-charitable-class-2026` | Legal Food Hub & Northeastern University Community Business Clinic. (2025). *Fiscal sponsorships [Nonprofit Q&A resource]*. Northeastern University School of Law. https://law.northeastern.edu/wp-content/uploads/2025/11/Nonprofit-QA-Resource-Fiscal-Sponsorships.pdf |
| `listmonk-mautic-email-automation-2026` | listmonk contributors; Mautic community. (2026). *listmonk and Mautic [Computer software]*. GitHub. https://github.com/knadh/listmonk |
| `local-contexts-labels-notices-2026` | Local Contexts. (2026). *About the labels*. Local Contexts. https://localcontexts.org/labels/about-the-labels/ |
| `mai-user-mental-models-cryptocurrency-2020` | Mai, A., Pfeffer, K., Gusenbauer, M., Weippl, E., & Krombholz, K. (2020). *User mental models of cryptocurrency systems: A grounded theory approach*. Proceedings of the Sixteenth Symposium on Usable Privacy and Security (SOUPS 2020). USENIX Association. https://www.usenix.org/conference/soups2020/presentation/mai |
| `pheedloop-event-data-lab-attendance-2026` | Malinsky, M. (2026, November 5). *Event Data Lab report #11: Seven in ten attendees weren't at the previous edition*. PheedLoop Blog. https://pheedloop.com/blog/event-data-lab-report-11-seven-in-ten-attendees-werent-at-the-previous-edition |
| `mayne-contribution-analysis-2008` | Mayne, J. (2008). *Contribution analysis: An approach to exploring cause and effect*. ILAC Brief. Institutional Learning and Change Initiative. https://ageconsearch.umn.edu/record/52525 |
| `mendonca-data-cooperatives-survey-2025` | Mendonça, F., Di Marzo, G., & Abdennadher, N. (2025). *Data cooperatives: Democratic models for ethical data stewardship*. arXiv:2504.10058. https://doi.org/10.48550/arXiv.2504.10058 |
| `midata-cooperative-2026` | MIDATA Genossenschaft. (2026). *Cooperative: About us*. MIDATA. https://www.midata.coop/en/cooperative/ |
| `model-context-protocol-spec-2026` | Model Context Protocol. (2026, July 28). *Model Context Protocol specification (Version 2026-07-28)*. https://modelcontextprotocol.io/specification/2026-07-28 |
| `money-transmission-montana-federal-2026` | Montana Division of Banking and Financial Institutions. (2023, April 12). *The challenge of being the only state not regulating money transmitters*. Montana Department of Administration. https://banking.mt.gov/BFID/mortgage-consumer-finance/ |
| `montana-forest-action-plan-2020` | Montana Forest Action Advisory Council. (2020, December). *Montana forest action plan*. Montana Department of Natural Resources and Conservation. https://prod-dnrc.mt.gov/_docs/forestry/Montana_Forest_Action_Plan_12.22.2020.pdf |
| `montana-consumer-data-privacy-act-2025` | Montana Legislature. (2025). *Consumer Data Privacy Act, Mont. Code Ann. §§ 30-14-2801 to 30-14-2820*. Montana Legislature. https://archive.legmt.gov/bills/mca/title_0300/chapter_0140/part_0280/sections_index.html |
| `w3c-prov-data-model-2013` | Moreau, L., & Missier, P. (2013, April 30). *PROV-DM: The PROV data model*. World Wide Web Consortium. https://www.w3.org/TR/prov-dm/ |
| `seal-sui-access-policy-encryption-2026` | Mysten Labs. (2026b). *Seal design*. Sui Documentation. https://docs.sui.io/sui-stack/seal/design |
| `mysten-seal` | Mysten Labs. (n.d.). *Seal documentation*. Mysten Labs. https://docs.sui.io/sui-stack/seal/ |
| `credit-contributor-role-taxonomy-2022` | National Information Standards Organization. (2022). *CRediT: Contributor role taxonomy* (ANSI/NISO Z39.104-2022). National Information Standards Organization. https://credit.niso.org/ |
| `nist-sp-800-226-differential-privacy-2025` | Near, J. P., Darais, D., Lefkovitz, N., & Howarth, G. S. (2025, March). *Guidelines for evaluating differential privacy guarantees*. National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-226 |
| `nielsen-test-with-five-users-2000` | Nielsen, J. (2000, March 18). *Why you only need to test with 5 users*. Nielsen Norman Group. https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/ |
| `ollama-small-model-sizes-2026` | Ollama. (2026). *Model library: qwen3, phi4-mini and granite3.3 tags*. Ollama. https://ollama.com/library/qwen3/tags |
| `owasp-llm-excessive-agency-prompt-injection-2025` | OWASP Gen AI Security Project. (2025b). *LLM06:2025 Excessive agency*. OWASP Top 10 for LLM Applications 2025. OWASP Foundation. https://genai.owasp.org/llmrisk/llm062025-excessive-agency/ |
| `pandit-iso-27560-consent-records-dpv-2024` | Pandit, H. J., Lindquist, J., & Krog, G. P. (2024). *Implementing ISO/IEC TS 27560:2023 consent records and receipts for GDPR and DGA*. arXiv:2405.04528. https://arxiv.org/abs/2405.04528 |
| `patil-berkeley-function-calling-leaderboard-2025` | Patil, S. G., Mao, H., Yan, F., Ji, C. C.-J., Suresh, V., Stoica, I., & Gonzalez, J. E. (2025). *The Berkeley Function Calling Leaderboard (BFCL): From tool use to agentic evaluation of large language models*. Proceedings of the 42nd International Conference on Machine Learning. PMLR. https://proceedings.mlr.press/v267/patil25a.html |
| `berkeley-function-calling-leaderboard-live-2026` | Patil, S. G., Mao, H., Yan, F., Ji, C. C.-J., Suresh, V., Stoica, I., & Gonzalez, J. E. (2026, April 12). *Berkeley Function Calling Leaderboard [Dataset]*. Gorilla, UC Berkeley. https://gorilla.cs.berkeley.edu/leaderboard.html |
| `small-open-weights-models-licenses-2026` | Qwen Team; Microsoft; IBM; Mistral AI. (2025). *Model cards for Qwen3-4B, Phi-4-mini-instruct, Granite-3.3-2B-Instruct and Ministral-8B-Instruct-2410*. Hugging Face. https://huggingface.co/Qwen/Qwen3-4B |
| `raworth-doughnut-anthropocene-2017` | Raworth, K. (2017). A doughnut for the Anthropocene: Humanity's compass in the 21st century. *The Lancet Planetary Health*, 1, e48-e49. https://doi.org/10.1016/S2542-5196(17)30028-1 |
| `razzaghi-biochar-soil-water-retention-meta-analysis-2020` | Razzaghi, F., Obour, P. B., & Arthur, E. (2020). Does biochar improve soil water retention? A systematic review and meta-analysis. *Geoderma*, 361, 114055. https://doi.org/10.1016/j.geoderma.2019.114055 |
| `results-based-accountability-guide-2010` | Results Leadership Group. (2010). *The results-based accountability guide*. Results Leadership Group. https://doh.dc.gov/sites/default/files/dc/sites/opgs/publication/attachments/results_based_accountability.pdf |
| `schmidt-biochar-agriculture-26-meta-analyses-2021` | Schmidt, H.-P., Kammann, C., Hagemann, N., Leifeld, J., Bucheli, T. D., Sánchez Monedero, M. A., & Cayuela, M. L. (2021). Biochar in agriculture – A systematic review of 26 global meta-analyses. *GCB Bioenergy*, 13, 1708–1730. https://doi.org/10.1111/gcbb.12889 |
| `sigstore-transparency-log` | Sigstore. (2021). *Rekor transparency log*. Open Source Security Foundation. https://github.com/sigstore/rekor |
| `slater-jenkin-credit-commons-2016` | Slater, M., & Jenkin, T. (2016). *The credit commons: A money for the solidarity economy*. Credit Commons. http://creditcommons.org/assets/credit-commons.pdf |
| `sourcecred-sensorica-contribution-scoring` | SourceCred. (2023). *SourceCred [Computer software README]*. GitHub. https://github.com/sourcecred/sourcecred/tree/main/packages/sourcecred |
| `te-mana-raraunga-maori-data-sovereignty-principles-2018` | Te Mana Raraunga. (2018, October). *Principles of Māori data sovereignty (Brief #1)*. Te Mana Raraunga, Māori Data Sovereignty Network. https://www.temanararaunga.maori.nz/s/TMR-Maori-Data-Sovereignty-Principles-Oct-2018.pdf |
| `open-weights-models-survey-2026` | Thinking Machines Lab. (2026b). *Inkling 2 Mini [Model card]*. Hugging Face. https://huggingface.co/thinkingmachines/Inkling-2-Mini |
| `doe-community-benefits-agreements-faq-2024` | U.S. Department of Energy. (2024a). *FAQ: Community benefits agreements*. U.S. Department of Energy. https://www.energy.gov/sites/default/files/2024-12/CBA%20Guidance%20FAQ.pdf |
| `doe-lead-energy-burden-2026` | U.S. Department of Energy. (2026). *Low-Income Energy Affordability Data (LEAD) Tool*. Energy.gov, Office of State and Community Energy Programs. https://www.energy.gov/scep/low-income-energy-affordability-data-lead-tool |
| `undrip-free-prior-informed-consent-2007` | United Nations General Assembly. (2007, September 13). *United Nations Declaration on the Rights of Indigenous Peoples*. United Nations. https://www.un.org/development/desa/indigenouspeoples/wp-content/uploads/sites/19/2018/11/UNDRIP_E_web.pdf |
| `genius-act-payment-stablecoins-2025` | United States Congress. (2025, July 18). *Guiding and Establishing National Innovation for U.S. Stablecoins Act, Pub. L. No. 119-27, 139 Stat. 419*. United States Statutes at Large. https://www.govinfo.gov/content/pkg/PLAW-119publ27/html/PLAW-119publ27.htm |
| `montana-wellbeing-baselines-2026` | University of Wisconsin Population Health Institute. (2026, March 25). *County Health Rankings & Roadmaps: Supplemental data release (analytic dataset)*. County Health Rankings & Roadmaps. https://www.countyhealthrankings.org/health-data/methodology-and-sources/data-documentation |
| `wilson-grau-britt-outcome-harvesting-2013` | Wilson-Grau, R., & Britt, H. (2013). *Outcome harvesting*. Ford Foundation Middle East and North Africa Office. Ford Foundation. https://cnxus.org/wp-content/uploads/2022/04/wilsongrau_en_Outome20Harvesting20Brief_revised20Nov202013.pdf |
