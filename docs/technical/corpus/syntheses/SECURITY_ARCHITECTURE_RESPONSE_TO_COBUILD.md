# Security Architecture, Round 2: Lemma's Response to CoBuild Montana

**Lemma Cooperative, research corpus. Prepared by R1 Research Lead for the Steward, who sends it to CoBuild.** Request: `docs/technical/ledger/2026-11-28_cobuild-research-request_security-architecture.md` (PC-65), received 27 November 2026. **Begun 28 November 2026; questions 1 and 2 and part A of question 6 written 28 November; part B of question 6 and questions 3, 4, 5 and 7 written 30 November; written question by question, in CoBuild's order of urgency (1, 2, 6, then 3, 4, 5, 7).** **All seven questions are answered. Awaiting the Steward's review before it goes to CoBuild.**

> **Not for public citation.** No node cited here is ratified. **Only ratified nodes may be cited in anything CoBuild publishes**, as with earlier rounds. **Nothing here is legal advice**: every reading of law is R1's, and is a question for counsel.

---

## How to read this document

- **Each answer rests on source nodes in the corpus**, named by slug in double brackets (for example [[fincen-cvc-guidance-fin-2019-g001]]). Each node says exactly what was read, in full or in part, and records the hash of the copy read.
- **Status labels follow the corpus.** *Read in full* means the source itself was read end to end; *read in part* names the parts. **Nothing here rests on a search summary**; where a search summary disagreed with the source, the source was used and the disagreement is noted.
- **Lines marked *R1's reading*** are inferences from the sources, not statements the sources make.
- **This document builds on PC-64's response** (`PC64_RESPONSE_TO_COBUILD.md`), especially its deliverable 5, the money-flows map, and does not repeat it.

---

## Question 1: Payments without a percentage to a third party

### In brief

1. **The safe legal shape has not changed, and FinCEN's 2019 guidance sharpens it.** CoBuild receiving fees as its own revenue, and paying from its own funds, is not money transmission. **Whoever accepts value from one person and moves it to another is a money transmitter, nonprofit or not, software or not** ([[fincen-cvc-guidance-fin-2019-g001]]).
2. **Montana's 2025 digital-asset law does not touch money transmission.** It restrains Montana government and permits self-custody, nodes and staking. **It does not license, define or exempt transmission** ([[montana-financial-freedom-innovation-act-2025]]).
3. **GateHub is still the only provider on Open Payments' own list, and its users can pay only one another.** Fynbos is not on the list, and its site now describes a South African investment platform. **The protocol charges nothing; providers set prices; paying across providers needs a bilateral agreement** ([[open-payments-providers-and-interledger-fees-2026]]).
4. **FedNow is the cheapest rail read for CoBuild's own payouts.** It charges the institution 4.5 cents an item, discounted toward zero, with no percentage. **Twelve Montana institutions are live, including Clearwater Federal Credit Union in Missoula.** What a credit union charges its members is not published ([[fednow-fees-and-montana-participants-2026]]).
5. **The fiscal sponsor is the first gate.** Both sponsors read pay individuals only through stipends, contracts or approved aid programs. **Neither uses digital assets** ([[fiscal-sponsor-payments-to-individuals-2026]]).

### The three cases CoBuild named, against FIN-2019-G001

*R1's reading; each is a question for counsel.*

| Case | Reading | Why | What keeps it safe |
|---|---|---|---|
| **An organization paying from its own stablecoin holdings** | **Likely not transmission** | A user spending its own currency on goods or services is not a transmitter; nothing is accepted from one person to be moved to another | The holdings are the organization's own, never members' money held for them; no exchange service for members; the sponsor allows digital assets at all |
| **A Hub that instructs members' own providers** | **Likely not transmission, if the Hub never has control** | FinCEN's four criteria: who owns the value, where it is stored, whether the owner deals with the payment system directly, and **whether the intermediary has "total independent control"**. A provider that only adds a second key is not a transmitter | The Hub holds no member funds, keeps no balances, and holds no key that can move funds alone; the members' regulated providers execute. **FinCEN reads exemptions strictly** |
| **A contract that splits a licensee's payment between contributors and named organizations** | **Likely transmission, if the contract or Hub receives and routes the payment** | Acceptance from one person and transmission to others; conditional transmission is still transmission; **decentralized applications bring their owners and operators into the definition**, for profit or not | Either **the licensor of record receives the payment as its own revenue and pays from its own funds**, or **the licensee pays each named recipient directly** while the Hub only computes the split |

### The decision map: each way money could move

*Builds on PC-64's deliverable 5. Cost is what was read; "not read" means not established.*

| Flow | Likely money transmission? | What it requires | Cost, as read | Limits |
|---|---|---|---|---|
| **Member or funder → CoBuild** (fee, ticket, gift), as CoBuild's or its sponsor's revenue | **No**: one's own goods, services or purposes | The sponsor's processing; receipts | Donorbox today: a $10 card gift loses about 8.2% (PC-64, *ours*); ACH 0.8% capped at $5 | The sponsor's rails |
| **CoBuild → person, by ACH, FedNow or check, from its own funds** | **No**: paying one's own funds | Payee bank account; tax forms (W-9; 1099-NEC at the sponsor's threshold); **the sponsor's category**: pay for work, stipend, or an approved aid program | **FedNow: $0.045 an item to the sending institution**, discounted to zero for 2,500 a month in 2026; member fees not published | Banked payees only; the sponsor's rules |
| **CoBuild → person, in stablecoin, from a wallet it holds** | **Likely no**, as a user | A permitted issuer's coin under the GENIUS Act; **a sponsor willing to hold digital assets** (neither sponsor read does); payee wallet; custody the organization can survive (question 2) | Network fees not read | Public ledger shows who received what; issuers can freeze |
| **Member → member, each through their own regulated provider, instructed by the Hub** | **Likely no**, if the Hub never has control | Both members hold accounts at Open Payments providers that peer | Protocol fee none; provider fees not read | **In the US today, GateHub only, closed to other providers** |
| **Licensee → contributors, routed by a contract or the Hub** | **Likely yes** | FinCEN registration within 180 days; an AML program; identity checks; the travel rule from $3,000; other states' licenses | Compliance, not a percentage | **Avoid this shape** |
| **Licensee → licensor of record → contributors from its own funds** | **No** for the routing | **A licensor that can pay in proportion to contribution**: a 501(c)(3) gives to a charitable class on need, so proportional returns need a cooperative such as the CRC (PC-64) | As for payouts | The licensor's entity form |
| **Licensee → each recipient directly, split computed by the Hub** | **Likely no** for the Hub | Every recipient able to receive from the licensee; the licensee's agreement to pay many parties | As each rail | Burden on the licensee |
| **Pooled member fund that members direct; member-to-member marketplace** | **Likely yes** | As for routing | Compliance | Avoid |
| **Mutual credit (hours ledger)** | **Not on its own terms**, while it stays noncommercial and does not substitute for currency | Ledger rules; tax treatment within the bartering exclusion (PC-64) | No money moves | **FinCEN does not limit "value that substitutes for currency"**: credits convertible to dollars, or recognized as equivalent to currency, could fall inside |

### What each rail with no percentage fee costs and requires

| Rail | Cost | Payer needs | Payee needs | Limits |
|---|---|---|---|---|
| **FedNow, through a participating credit union** | Institution pays $0.045 an item (2026 and 2027 schedules); member price set by the institution | Account at a participant offering FedNow sending | Account at a participant receiving FedNow | Banked only; transaction limits not read; a listed institution may not offer sending to members |
| **ACH** | Not read at the Federal Reserve level (FedACH schedules listed, not read); 0.8% capped at $5 through Stripe (PC-64) | Bank account | Bank account | Slower settlement |
| **Open Payments** | No protocol fee; provider and peering prices not read | Account at a listed provider | Account at the same or a peered provider | One US provider, closed loop |
| **Stablecoins under the GENIUS Act** | Network fees not read | Wallet and coins from a permitted issuer | Wallet | Issuers identify holders and can freeze; effective by 18 January 2027 at the latest |
| **Mutual credit** | None in money | Membership in the ledger | Membership in the ledger | Not money; the currency-substitute line above |

### What is known about fiscal sponsors' rules on paying participants

From two sponsors' own documents, **not a survey**:
- **Stipends to program participants are allowed, not for work, taxable, with an agreement and a 1099-NEC at $2,000 a year** (Social Good Fund).
- **No grants to individuals without a pre-approved program** with charitable selection criteria, a committee and an application process.
- **Gift cards are cash**: prior approval and a signed log.
- **Rails: check, ACH, wire**; PayPal only by exception, for example for unbanked people; Venmo discontinued.
- **No cryptocurrency donations** (MAPS).

**What to ask CoBuild's own sponsor**: its stipend, gift card and individual-aid policies, its payment methods, and whether it will hold or send digital assets.

### What this does not establish

- GateHub's fees and US licensing (its pages refused automated reading).
- Any credit union's member price for FedNow; FedNow's transaction limits.
- Whether FinCEN has revised FIN-2019-G001 since 2019, and how the GENIUS Act's rules for service providers interact with it.
- Other states' money transmitter laws, where members live.
- Network fees on any stablecoin rail.

### Questions for counsel

1. Does a Hub that holds scoped Open Payments grants from members, and no keys or balances, stay outside money transmission under FIN-2019-G001's four criteria?
2. Which licensing shape for the patent commons keeps contributor shares outside transmission: licensor of record, or direct payment by licensees?
3. Can CoBuild's fiscal sponsor hold a stablecoin balance and pay from it, and would any state treat that as transmission?
4. At what point would hours credits become "value that substitutes for currency"?

---

## Question 2: Keys that can be lost without losing the organization

### In brief

1. **Five schemes, two jobs.** Multisig and threshold signatures keep authority split *while signing*. Shamir sharing keeps a secret split *while stored*, and makes it whole again at use. Social and time-delayed recovery decide *who may replace a lost key, and how fast*. An organization needs one from each group.
2. **On Sui, the native answer is a weighted multisig.** It allows up to 10 parties, mixes key types (including passkeys and zkLogin signers, per their pages), and holds privileged capabilities. It is visible: anyone can see who signed. Recovery and rotation are written down before launch ([[sui-key-schemes-multisig-zklogin-passkeys-2026]]).
3. **The known failures are seldom the mathematics.** They are key generation, nonce handling, shared code, and signers approving what they did not intend. A multisig protects against one stolen key, not against a shared library or a deceiving interface (R1's reading) ([[rfc-9591-frost-threshold-schnorr-2024]], [[key-custody-incidents-parity-2017-bybit-2025]]).
4. **Post-quantum status:**
   - Shamir needs none, because it is information-theoretic (R1's reading).
   - FROST says it is not post-quantum.
   - Multisig and recovery are as quantum-safe as the signatures they accept, and on Sui today none is.
   - Threshold ML-DSA and SLH-DSA are being gathered by NIST as reference material, not yet as a standard ([[post-quantum-sign-in-and-threshold-status-2026]]).
5. **Post-quantum sign-in exists in one product, not yet in a standard.** 1Password ships ML-DSA passkeys from version 8.12.44 (October 2026) for sites that ask for them. No FIDO Alliance specification was found. **Until then:** use passkeys or hardware keys, a multisig with a backup signer, and a sign-in stack ready to accept ML-DSA credentials.

### The schemes compared

| Scheme | How it works | Known failures | Post-quantum version |
|---|---|---|---|
| **Multisig** (k of n, weighted) | Each signer signs; the chain checks that the weights reach the threshold. **Visible**: observers see who signed | Shared contract code (Parity, 2017); signers approving a transaction other than the one they believe (reported for Bybit, 2025; mechanism not read at a primary); keys stored together | **As its accepted key types.** Sui's multisig accepts Ed25519 and ECDSA today. Its ML-DSA accounts are planned ([[sui-quantum-ready-post-quantum-accounts-2026]]); whether they join a multisig is not stated in what was read |
| **Threshold signatures** (FROST, RFC 9591) | A threshold of share holders produces one ordinary Schnorr or Ed25519 signature. **The policy and the signers are hidden** | Insecure key generation (out of the RFC's scope); nonce reuse gives complete key recovery; no robustness against a misbehaving signer; signing whatever is presented | **None, by the RFC's own statement.** Threshold ML-DSA and SLH-DSA are in NIST's 2026 call |
| **Shamir secret sharing** (1979; SLIP-0039 for wallets) | Any k of n shares rebuild a secret; k - 1 reveal nothing | The secret is whole at the moment of use; colluding shareholders; partial leaks of shares (no proof of security); unchecked share indices; lost tooling | **Not needed for the sharing itself** (information-theoretic); the key it protects keeps its own status |
| **Social recovery** | One everyday key; a majority of guardians can replace it; changing guardians takes a delay | Guardians colluding, compromised together, or unreachable | As the wallet's signatures |
| **Time-delayed recovery and vaults** | Withdrawals above a limit wait (one week in Buterin's design) and can be cancelled | An owner who misses the window | Independent of the signature scheme; it limits the damage of any stolen key |

### What Sui supports natively today

| Feature | What it gives | What it costs |
|---|---|---|
| **Multisig** | Up to 10 parties, weights per key, threshold up to u16; mixes Ed25519, secp256k1 and secp256r1 (phone secure enclaves use secp256r1) | Visible policy; Sui's own warning: decide k deliberately and spread keys across people and devices |
| **zkLogin** | An address from an OpenID sign-in (Google and others) plus a salt; two-factor by design | **Losing the salt or the OpenID account loses the address**; recovery is a multisig with a backup signer. It rests on the provider's RSA signature and a Groth16 proof with a trusted setup (111 contributions, 2023). The salt and proving services can link identity to address |
| **Passkeys** | The private key stays in the authenticator; can join a multisig | Recovery depends on the vendor's cloud account; Sui warns against a single passkey for administrative accounts |
| **Post-quantum accounts** (planned) | ML-DSA-65 accounts and SLH-DSA vaults, keeping addresses (held node) | Mainnet targeted for the first quarter of 2027 by Sui's own account; the migration of multisig and zkLogin addresses is not described in what was read |

### A pattern for CoBuild, from these sources (R1's reading, for the Steward to weigh)

- **The organization's authority** (treasury, upgrade rights, the Hub's administrative capabilities) **sits in a Sui multisig of officers.** Each officer uses a hardware key or a device passkey, held by different people on different devices. The threshold must keep any one person from acting alone and allow one key to be lost. Add a backup signer kept offline.
- **Recovery and rotation are written down before launch**, as Sui advises, with delays and limits on large withdrawals so a stolen key cannot empty the treasury at once.
- **An offline backup of any secret that must exist whole** (for example a vault key) **is split with SLIP-0039 shares** across trusted parties.
- **Members sign in with passkeys or zkLogin, with a second signer for recovery.** The design stays ready to rotate every key to ML-DSA when Sui's accounts and browsers support it.

### What this does not establish

- Whether Sui's multisig accepts passkey, zkLogin or ML-DSA keys today (its pages disagree; check the SDK or code).
- The mechanism of the Bybit theft, and Parity's own account of 2017 (not read at a primary).
- Threshold-wallet implementation flaws (Fireblocks' BitForge disclosure blocked; TSSHOCK not walked).
- The candidates in NIST's threshold call and their status.
- Any FIDO Alliance roadmap for post-quantum passkeys.

## Question 6: The field of cybersecurity, and how to model threats

*Written in two parts: **Part A**, methods and frameworks; **Part B**, how vulnerabilities are found, how the field shares what it knows, example threat models, and a learning path.*

### Part A in brief

1. **Threat modeling is four questions**: what are we working on, what can go wrong, what are we going to do about it, did we do a good enough job. It is done early and often, in scoped pieces, and kept as a living record ([[threat-modeling-methods-2026]]).
2. **The methods answer "what can go wrong" from different angles.** Start with STRIDE for a technical design, and add another only when the scope needs it, saying why (OWASP's own rule).
3. **ATT&CK and D3FEND are reference libraries, not methods.** ATT&CK catalogs observed attacker behavior; D3FEND catalogs countermeasures and links them to that behavior. Both are written for enterprise defenders.
4. **Frameworks sort into three layers:** an organizing frame (NIST CSF 2.0), a starter checklist (CIS Controls IG1) and depth for software (SSDF, ASVS, SLSA). SP 800-53 and ISO 27001 are for large institutions, or for when a partner requires them ([[security-frameworks-small-organization-2026]]).

### The methods

| Method | What it is for | Fit for CoBuild (R1's reading) |
|---|---|---|
| **STRIDE** (Microsoft) | Six threat categories, each the violation of a property: spoofing (authentication), tampering (integrity), repudiation (accounting), information disclosure (confidentiality), denial of service (availability), elevation of privilege (authorization). Applied to components, data flows and trust boundaries | **Yes: the default** for every Hub component |
| **LINDDUN** (KU Leuven) | Privacy threats STRIDE does not cover: linking, identifying, non-repudiation, detecting, data disclosure, unawareness and unintervenability, non-compliance. **LINDDUN GO** is a lean card-based version for teams | **Yes**, for every flow of member or community data; it fits PC-64's consent risks |
| **Attack trees** (Schneier 1999) | One attacker goal at the root, the ways to reach it as branches | **Yes, for a few existential goals**: the treasury emptied, consent records forged, community data exposed |
| **PASTA** (UcedaVélez) | Seven stages from business objectives to attack simulation and impact; risk-centric. The full method is in a commercial book | Later, if the Hub grows into many applications |
| **MITRE ATT&CK** | A knowledge base of adversary behavior, begun in 2013 for enterprise networks | Reference, for checking a model against what attackers actually do |
| **MITRE D3FEND** | A knowledge graph of countermeasures, mapped to offensive techniques; funded by NSA's Cybersecurity Directorate | Reference, for choosing defenses |

**Every threat gets a response**: mitigate, eliminate, transfer or accept, recorded with who owns what remains (OWASP, after Shostack).

### The standards and frameworks, by size

| Framework | What it is | Worth following at CoBuild's size? |
|---|---|---|
| **NIST CSF 2.0** (2024) | Outcomes in six Functions, led by **Govern**; prescribes no method; for any size | **Yes: the security document's structure**, entered through **SP 1300, the Small Business Quick-Start Guide** |
| **CIS Controls, IG1** | 56 safeguards, "essential cyber hygiene", for organizations with limited expertise, against non-targeted attacks | **Yes: the operating checklist** |
| **NIST SSDF** (SP 800-218) | Secure development practices to fold into any development cycle | **Yes, for the Hub's own code** |
| **OWASP ASVS 5.0** | Application security requirements in three levels; an early-stage organization with limited sensitive data may start at Level 1 | **Yes**: Level 1, rising to Level 2 for consent and payment features |
| **SLSA 1.2** | Supply-chain levels for builds (L1 provenance; L2 signed provenance from a hosted build platform; L3 hardened builds), now with a source track | **L1 to L2**, through a hosted build service |
| **OWASP SAMM** | A risk-driven maturity model for a software program | Later: useful once there is a program to score |
| **NIST SP 800-53 Rev. 5** | A catalog of controls for organization-wide risk processes | **For large institutions**, or a federal partner |
| **ISO/IEC 27001** | A certifiable management system (not read: sold, and its site refused R1) | **For later**, if a partner or funder requires certification |

### What Part A does not establish

- PASTA's full method (a commercial book) and the SEI's comparison of methods (cited by OWASP, not read).
- ISO 27001's text.
- Whether the SSDF has a newer revision in draft.
- How long a first threat model takes a small team; no source read measures it.

### Part B in brief

1. **Every way of finding vulnerabilities states its own limits** ([[vulnerability-research-methods-2026]]).
   - Testing never gives the full picture.
   - Static analysis misses authentication, access control and cryptographic misuse, which are the Hub's riskiest areas.
   - Fuzzing finds mostly simple bugs.
   - Formal methods catch design errors that testing cannot.
   - **Combine cheap continuous checks with design review and one external test before launch.**
2. **The field's shared memory has four parts a small organization can use** ([[vulnerability-disclosure-and-sharing-2026]]):
   - CVE names each flaw.
   - CISA's catalog of known exploited flaws says what to patch first: 1,808 entries on 27 November 2026.
   - Coordinated disclosure is the process for handling a report.
   - security.txt tells finders where to report.
3. **Two public threat models to learn from** ([[example-threat-models-and-learning-path-2026]]):
   - 1Password's white paper: principles first, deep sections marked so a general reader can skip them, and an honest list of its own gaps.
   - Tor's design paper: names the adversary it defends against and the one it does not.
4. **A learning path built from open resources**, in an order that is R1's, not any source's.

### How vulnerabilities are found

| Method | Finds | Misses | Tools named by the sources read |
|---|---|---|---|
| **Code review** | Logic, access control and design errors a person can reason about | Scale; reviewer fatigue (no source read measures it) | n/a |
| **Static analysis** | Patterns, at scale, on every build | **Authentication, access control and cryptographic misuse**; many false positives | Not named: OWASP's list did not render in what was read |
| **Fuzzing** | Crashes and memory errors from malformed input | Deeper logic; "fuzzers usually tend to find simple bugs" | libFuzzer, AFL++, Honggfuzz, Centipede (OSS-Fuzz, free for open source; over 10,000 vulnerabilities fixed by its own count, August 2023) |
| **Formal verification** | Design errors in concurrent and fault-tolerant logic, which testing cannot reach | Code that departs from the model; cost | TLA+ (Amazon, on 10 large systems) |
| **Penetration testing** | What a tester can actually reach and exploit, within a scope and a time budget | Everything outside scope; NIST: testing never gives a comprehensive picture | Not established here |
| **Red teaming** (covert testing) | The damage an adversary could do | "It does not focus on identifying vulnerabilities" (NIST) | Not established here |
| **Threat intelligence** | What attackers are exploiting now (the KEV catalog is the free, public form) | Threats not yet seen | CISA KEV feed |

**For the Hub (R1's reading):**
- Static analysis and dependency checks in continuous integration.
- Human review of access control, consent and cryptography against the threat model.
- Fuzzing of every parser of untrusted input.
- A formal model only for the consent and payment state machines.
- An external penetration test scoped by the threat model before launch.

### How the field shares what it knows, and how CoBuild takes part

| Part | What it is | CoBuild's step (R1's reading) |
|---|---|---|
| **CVE** | One record per publicly disclosed vulnerability, so everyone means the same flaw | Track CVEs in what the Hub depends on; request CVEs through a numbering authority if CoBuild ships software others run |
| **CISA KEV** | Flaws known to be exploited, each with a required action and due date; 1,808 entries, 324 added in 2026, 362 tied to ransomware (R1's count from CISA's feed, 27 November 2026) | **Patch against it first** |
| **Coordinated disclosure** (CERT's guide) | Take a finder's report, coordinate the fix, disclose with mitigations | Adopt the guide as the playbook; publish a short disclosure policy |
| **security.txt** (RFC 9116) | A machine-readable file saying where and how to report | **Publish one on CoBuild's sites now** |
| **ISACs** | Sector groups, typically nonprofit, sharing threat information among critical-infrastructure members | Join one if a sector fits; none identified here for small nonprofits |
| **Bug bounties** | Not covered by a source read | Later; a disclosure policy comes first |

### Two threat models to learn from

- **1Password, *Security Design* white paper**:
  - States its principles, then says where it has not met them, and collects those shortfalls in an appendix.
  - **Marks its deep technical sections as a "dangerous bend"**, so a general reader can skip them.
  - Says what the company deliberately cannot do: decrypt data, or recover or reset a password. This is the Steward's "unreadable except by contract" in another product's words.
- **Tor's design paper, section 3.1**: in a few sentences, names the adversary Tor defends against (one who sees some traffic and runs some relays) and the one it does not (a global passive observer).

**For CoBuild's document:** principles first, then a named adversary and named non-goals, what the system deliberately cannot do, an honest list of gaps, and technical depth marked as such.

### A learning path for the Steward

*The order is R1's; no source read ranks these resources or measures how long each takes.*

1. **Threat modeling first**, because it can be used at once: the Threat Modeling Manifesto, then Shostack's *Threat Modeling: Designing for Security in an AI World* (2nd edition).
2. **Foundations**: Anderson's *Security Engineering*, third edition, chapters free online. Start with chapters 1 to 6: what security engineering is, opponents, psychology and usability, protocols, cryptography, access control.
3. **Web attacks, hands-on**: PortSwigger's Web Security Academy (free, with labs), practiced on **OWASP Juice Shop**, a deliberately insecure application.
4. **Systems depth**: MIT OpenCourseWare 6.858, *Computer Systems Security* (Fall 2014).
5. **Practice**: OverTheWire's wargames, starting with Bandit (picoCTF's site refused R1).
6. **Naming the role**: NIST's NICE Framework, a common language for cybersecurity work and skills.

### What Part B does not establish

- A neutral list of open-source static-analysis tools.
- NIST's current guidance on penetration testing and red teaming beyond SP 800-115 (2008).
- CISA's own statement of the KEV catalog's purpose (its page and BOD 22-01 returned 403).
- Bug bounty platforms and safe-harbor terms.
- Which information-sharing group serves small nonprofits.
- 1Password's *Beware of the Leopard* appendix (not located in the text read).

## Question 3: Data unusable except by contract

### In brief

1. **The techniques split into two kinds:**
   - **Gate the key:** the data stays encrypted until a policy releases a key. This covers Seal, Lit and proxy re-encryption.
   - **Compute without revealing:** the data is used while it stays hidden. This covers TEEs, multi-party computation (MPC), fully homomorphic encryption (FHE) and zero-knowledge proofs.
2. **Every technique ends the same way.** A person who is allowed to read the data gets plaintext, and from then on no contract or policy controls that copy. The techniques decide **who** may decrypt and **when**. None can recall a copy once it has been read ([[seal-sui-access-policy-encryption-2026]], [[umbral-threshold-proxy-re-encryption-2018]]).
3. **Server TEEs are broken against anyone with physical access to the server.**
   - Four attacks from 2025 to 2026 read memory, extracted keys or forged attestation on Intel SGX and TDX and on AMD SEV-SNP.
   - Each used a device costing $50 to under $1,000 placed on the memory bus. Through Intel's stolen attestation key, the break also reached NVIDIA's GPU confidential computing.
   - Intel and AMD call physical attacks out of scope, and by the researchers' account no fix is planned ([[tee-memory-interposer-attacks-2025-2026]]).
   - **A TEE is therefore one layer, never the only barrier.**
4. **Lit Protocol now depends on exactly that hardware.**
   - On 31 March 2026 it replaced its two-thirds threshold network with keys held inside one Intel TDX virtual machine on Phala Cloud.
   - Its whitepaper says even someone with physical access to the RAM cannot read the plaintext. TEE.fail and DDRop show otherwise for this hardware ([[lit-protocol-chipotle-tee-key-release-2026]]).
   - **Seal, with threshold key servers chosen by whoever encrypts, is the closer fit for CoBuild.**
5. **Post-quantum status today:**
   - Only FHE is post-quantum: Zama's library is built on lattices ([[zama-tfhe-rs-performance-and-security-2026]]).
   - Seal, Lit and Umbral all rest on elliptic curves, which a quantum computer would break.
   - Zero-knowledge proofs vary by system.
   - **Records meant to stay confidential for decades need a re-encryption plan** ([[seal-sui-access-policy-encryption-2026]]).

### Each technique

| Technique | What it does | Maturity | Speed | Who must be trusted | Post-quantum | Documented attacks and limits |
|---|---|---|---|---|---|---|
| **Policy-gated key release: Seal** | Identity-based encryption; key servers release a key only when a Move policy on Sui approves; t of n servers | Live on Sui; held node read 21 November | A key request per decryption (not measured here) | Fewer than t key servers colluding; the policy package's upgrade rights; the reader once released | **No**: Boneh-Franklin IBE on BLS12-381; post-quantum "planned" | No recall of released data; the set of servers is fixed when data is encrypted |
| **Policy-gated key release: Lit (Chipotle)** | Code (a Lit Action) decides when a key may sign or decrypt | Generally available 31 March 2026; vendor's description only, no audit read | $0.01 per second of compute | **One Intel TDX enclave**, Phala's physical security, Lit's 2-of-4 release multisig, Phala's 2-of-3 image multisig, Base | **No** (its earlier scheme used BLS; the current key types were not established) | TEE.fail and DDRop apply to its hardware; its own risk table names only side channels |
| **Proxy re-encryption: Umbral** | t of N proxies turn the owner's ciphertext into one a new reader can open, never seeing the data | Specified 2018; reference libraries exist; the successor network (Threshold's TACo) not read | Not measured here | Fewer than t proxies colluding; the reader | **No**: secp256k1 | Revocation stops future grants only |
| **Server TEEs: Intel TDX, AMD SEV-SNP, NVIDIA CC** | Encrypted, isolated virtual machines, with signed attestation of what runs | Widely sold by cloud providers | Near ordinary speed (not measured here) | The chip maker's silicon and keys, **and the physical security of the server** | Attestation uses classical signatures (ECDSA keys were extracted) | **WireTap, Battering RAM (2025), TEE.fail (2025), DDRop (2026)**: memory read, keys extracted, attestation forged; no vendor fix |
| **AWS Nitro Enclaves** | Isolated VM with no storage, network or login; attestation to AWS's key service | Generally available | Not measured | AWS's hardware and hypervisor | Not established | Exposure to memory-bus attacks not established |
| **Multi-party computation: Arcium** | Nodes compute jointly on encrypted data; no node sees it | Mainnet alpha, February 2026 (held node, promotional sourcing) | Costly; not measured here | Fewer than a threshold of nodes colluding; **no hardware vendor** | Not established in the held node | Cost and latency; immaturity |
| **Fully homomorphic encryption: Zama TFHE-rs** | Arithmetic on data that stays encrypted | Open library with published parameters and benchmarks | 64-bit encrypted add 61.3 ms, multiply 262 ms, divide 3.36 s, on a 192-core server | **Whoever holds the decryption key** sees every result | **Yes**: Learning With Errors, at least 128 bits | Speed; the decryption key holder |
| **Zero-knowledge proofs** (zkVMs: RISC Zero, SP1) | Prove a statement about hidden data, or that a program ran correctly, without revealing inputs | In production for blockchains (held nodes) | Proving cost grows with the computation; verifying takes milliseconds | The proof system; some need a trusted setup (zkLogin's Groth16, question 2) | **Varies**: hash-based systems are believed resistant; pairing-based ones are not (R1's reading) | Proves facts about data; it does not keep data from someone who must read it |

### Consumer devices: what phone and laptop secure hardware protects

- **What they protect:**
  - **Apple's Secure Enclave** keeps sensitive data safe "even when the Application Processor kernel becomes compromised". It has its own immutable Boot ROM, and Apple designs its boot so that even a flaw in that Boot ROM does not expose operating-system-bound keys.
  - **Android's Keystore** keeps private keys out of user space and kernel space, either in a TEE or in a separate secure chip (StrongBox).
  - **Neither keeps data unreadable once it is on the screen.** Both protect keys and the code that uses them ([[secure-hardware-apple-android-aws-nitro-2026]]).
- **Known breaks:**
  - **checkm8 (2019)** is a "permanent unpatchable bootrom exploit for hundreds of millions of iOS devices". It affects older chips.
  - Breaks of current Secure Enclaves, Android TEEs and StrongBox chips were **not searched**.
  - For CoBuild, a member's phone is the right home for the member's own keys (passkeys, question 2). Any design that trusts device attestation must decide which devices it accepts.

### The honest limit: where data must become readable, and how others minimize that moment

R1's reading of all the sources above:

1. **Data becomes readable at three points:**
   - **When a person reads it** (the screen, the printout, the photograph of the screen).
   - **When a program computes on it in the clear**, unless the computation is FHE, MPC or a proof.
   - **When a key is released.** After that, whoever holds the key can copy the data.
2. **The minimizations found:**
   - **Release less.** Prove a fact instead of sharing the record (zero-knowledge), or compute a result without decrypting (FHE, MPC), so the reader receives an answer and not the data.
   - **Release later and to fewer people.** Check consent at each key release, on a public policy (Seal), so withdrawn consent stops future reads.
   - **Spread the release.** A threshold of key servers or proxies, so no single operator can decrypt alone.
   - **Contain the moment.** Decrypt only on the member's own device, where secure hardware guards the key.
   - **Record every release** as an auditable onchain event, so misuse after the fact is provable even when it cannot be prevented.
3. **What no technique does:** take back a copy once it has been read. **That limit is enforced by contract, licence and law, not by cryptography.** The Hub's terms with a licensee are the real control after release.

### What this does not establish

- **The four TEE attack papers themselves were not read.** Their claims come from the authors' project pages. Intel's August 2026 advisory returned 403.
- **Lit is described only by its own whitepaper.** No audit was read, and no response from Lit to the attacks was found.
- **Not established here:**
  - The current state of Threshold Network's TACo (NuCypher's successor).
  - Zama's threshold key management.
  - Arcium's post-quantum status.
  - Any lattice-based proxy re-encryption.
  - Breaks of current phone secure hardware.
  - Whether AWS Nitro is exposed to memory-bus attacks.
- **The Seal whitepaper v2 (MPC committees) is still blocked** (sprint file, research register item 9).

## Question 4: Building our own back end

### In brief

1. **No study was found that compares a small custom stack with adopted software like CiviCRM, for security or for upkeep.** What follows is built from evidence on each side, and the comparison is R1's reading.
2. **Mature software's flaws are visible; a custom stack's are not.**
   - CiviCRM has published every advisory since 2013: 6 to 24 a year until 2025, then **81 in 2026**, 29 of them on 18 November alone.
   - Most of the 2026 advisories are **access bypass**: users reading or changing records they weren't allowed to. They sit mainly in its newer Form Builder ([[civicrm-security-advisories-and-policy-2026]]).
   - A custom back end has no advisories because no one is looking, not because it has no flaws.
3. **Flaws concentrate in new code.**
   - Google reports that "the vast majority of vulnerabilities reside in new or recently modified code". Android's memory-safety share fell from 76% to 24% in six years as new code moved to memory-safe languages ([[secure-by-design-memory-safety-reproducible-builds-2026]]).
   - **A custom back end is all new code.** Adopted software's core has aged under review, though its new modules have not.
4. **Secure-by-design guidance asks CoBuild, as a maker, for four things:**
   - Own members' security outcomes.
   - Be transparent.
   - Use memory-safe languages, starting with new and smaller projects.
   - Keep what it builds small, so the attack surface stays small (R1's reading; the full guidance wasn't read).
   - Reproducible builds let anyone check that a binary matches its source.
5. **Both paths share the hard part.** The dominant flaw on both is access control on records and forms: who may see and change which member's data. Automated code scanning misses that class ([[vulnerability-research-methods-2026]]). **Whichever path is chosen, a person must review access control against the threat model, and someone must own security releases.**

### The two paths compared (R1's reading)

| | Adopt mature software (CiviCRM) | Build a small custom back end |
|---|---|---|
| **Who finds flaws** | A security team, outside reporters, other adopters; published as advisories | Only CoBuild, its reviewers, or an attacker |
| **Where flaws concentrate** | New modules (Form Builder in 2026); the aged core less so | Everywhere, since all code is new |
| **Upkeep** | Apply security releases on the first or third Wednesday, stay on a supported version; extensions and the host CMS (Drupal, WordPress or Joomla) have their own releases | Patch own code and every dependency; watch the dependencies' advisories (question 6: KEV, CVE) |
| **Attack surface** | Large: a full CRM with many features CoBuild may not use | Can be kept to what the Hub needs |
| **Fit to the Hub's design** | Consent records, keys and onchain links have to be built as extensions on top | Built to the consent and contribution model directly |
| **Language** | PHP (memory-safe for application code) | CoBuild's choice; the guidance asks for a memory-safe language |

### A pattern for CoBuild (R1's reading, for the Steward to weigh)

- **Don't build what is generic.** Contact lists, donations, email and event sign-ups are well served by adopted software or a hosted service. Building them adds new code where flaws concentrate.
- **Build only what is specific to the Hub**: consent records, the contribution ledger, the link to Sui and Seal. Keep it small, in a memory-safe language, with access control written down and reviewed against the threat model (question 6).
- **Whatever is adopted, name the person who applies its security releases, and subscribe to its notices.** CiviCRM's 2026 count shows this is regular work.
- **Publish a security.txt and a disclosure policy for what CoBuild builds** (question 6), so its own flaws become visible the way CiviCRM's are.
- **Use reproducible builds for anything members install** (an app, a signing tool).

### What this does not establish

- **No comparative study** of custom against adopted software for small organizations was found. The comparison above is R1's reading of each side's evidence.
- **Not established:**
  - Why CiviCRM's 2026 count is ten times its usual rate.
  - How severe those advisories are.
  - How quickly small organizations apply its releases.
- **The full secure-by-design guidance was not read.** CISA returned 403 and New Zealand's PDF link returned 404, so its three principles are quoted from New Zealand's summary page.
- **The upkeep cost in hours for either path was not found.**

## Question 5: AI coordination and constraint

### In brief

1. **Prompt injection is not solved inside the model.** It is text in a message, page or document that redirects an agent. OWASP says it is unclear whether any method fully prevents it ([[owasp-llm-excessive-agency-prompt-injection-2025]]). **The defenses that hold are architectural.** Once an agent has read untrusted input, that input must be unable to trigger any consequential action ([[prompt-injection-defenses-by-design-2023-2025]]).
2. **Six building blocks, each from a source read:**

| Building block | What it does | Source and maturity | Its limit |
|---|---|---|---|
| **Permissions per agent** | Each agent gets only the tools and data its task needs | OWASP LLM06 (excessive agency); MCP's consent principles, which the protocol says it cannot enforce itself | Only as good as the enforcement outside the model |
| **Policy checks outside the model** | The tool layer asks a policy engine before every call | **Cedar** (AWS, proved in Lean, Rust, open source); **OPA** (graduated CNCF project, Rego) ([[policy-engines-cedar-opa-2024-2026]]) | Neither source evaluates them as guards for AI agents |
| **Separating trusted instructions from untrusted input** | A privileged part takes instructions only from the user. Untrusted text is read by a part with no tools, or cannot change the program | Willison's dual LLM pattern (2023, which its author calls "pretty bad" and says CaMeL improves on); **CaMeL** (Google, 2025): 77% of benchmark tasks solved with provable security against 84% undefended; six design patterns (2025) | Each pattern restricts what the agent can do. CaMeL does not stop text-only deception and is open to side channels |
| **Human approval** | Actions that break policy go to a person to confirm | CaMeL's real-world mode; OWASP | Asking too often trains people to approve without reading (R1's reading; not measured in what was read) |
| **Spending and rate limits** | Caps on money and calls per agent and per period | Expressible as policy in Cedar or OPA (R1's reading). Time-delayed vaults limit a stolen key (question 2) | No source read treats agent spending limits directly |
| **Records of every input's source** | Each value carries where it came from and who may see it, checked at each tool call | CaMeL's capabilities | Records need the same protection as the data |

3. **What the agent-integrity cluster adds:**
   - **Assume the agent may be working against you.** AI control (Redwood Research) asks whether useful work can be had safely even from a model that is actively trying to subvert the controls. Its tools are weaker trusted models monitoring stronger untrusted ones, auditing, and blocking or deferring actions ([[redwood-ai-control]], [[redwood-control-measures]], [[controlarena]]).
   - **Agent networks cannot tie a claim's credibility to its evidence.** Five adjacent research fields each establish trust in something other than whether the world was as reported ([[multi-agent-observation-integrity]]). For CoBuild, an agent's report to a member should carry its sources, not just its conclusion.
   - **A protocol is not enforcement.** MCP states consent principles that each implementation must enforce itself ([[model-context-protocol-spec-2026]]).

### A pattern for CoBuild's assistant (R1's reading, for the Steward to weigh)

- **Give every agent its own identity and a written policy**, checked by an engine outside the model (Cedar suits the Hub's consent rules) before every tool call. Agents never hold standing credentials.
- **Match each task to a design pattern:**
  - *Filing a member's message* fits plan-then-execute: the plan comes from the trusted request, and the message can't change it.
  - *Sending anything outside the Hub* fits CaMeL-style capabilities, with confirmation when data would reach someone not already allowed to read it.
  - *Summarizing untrusted documents* fits a quarantined reader with no tools.
- **Ask for human approval only where policy is crossed**, so approvals stay meaningful.
- **Cap spending and calls per agent in policy**, with delays on anything above a limit.
- **Log every tool call with its inputs' sources** as an auditable record, the same idea as the Hub's consent records.

### What this does not establish

- **No production use** of CaMeL, Cedar or OPA as guards for AI agents was read.
- CaMeL's cost in tokens and latency.
- How often people approve agent requests without reading them.
- Any source treating spending limits for AI agents directly.
- The design-patterns paper's case studies and CaMeL's appendices were not read.

## Question 7: A standing watch

### The first quarterly brief (as of 30 November 2026)

**Quantum computing: the threat.** Estimates of what a quantum attack needs have fallen fast ([[quantum-attack-estimates-and-machines-2025-2026]]):

| Target | Estimate | Source |
|---|---|---|
| **256-bit elliptic curves** (Sui's Ed25519, secp256k1, secp256r1 passkeys; the encryption in Seal, Lit and Umbral) | Under 1,200 logical qubits (with under 90 million Toffoli gates), or under 1,450 (with under 70 million). **Minutes** of runtime on **fewer than half a million physical qubits** (superconducting, 0.1% error) | Google Quantum AI and co-authors, 30 March 2026. The circuit is withheld; a zero-knowledge proof backs the result |
| 256-bit elliptic curves, trapped-ion design | 1,457 logical qubits, **19,397 physical qubits**, about **26 days** per attempt | IonQ, 8 September 2026 (the company's own announcement) |
| **RSA-2048** | **Under a week** on **under a million noisy qubits**, down from 20 million in Gidney's 2019 estimate | Gidney, 21 May 2025 |

**Quantum computing: the machines.**
- Quantinuum: 48 error-corrected logical qubits from 98 physical (4 March 2026).
- IBM: plans 200 logical qubits by 2029 (Starling).

**The timeline.** Experts surveyed for the Global Risk Institute's 2025 report give a cryptographically relevant quantum computer:
- **28 to 49% within ten years,**
- **51 to 70% within fifteen,**
- and say the timeline has accelerated.

**What it means for CoBuild:**
- Elliptic-curve keys fall before RSA.
- The machines are over twenty times short of the logical qubits needed (48 against more than 1,000). The estimates, though, fell by about twenty times for RSA in six years.
- **Plan key rotation to ML-DSA, and re-encryption of long-lived records, now** (question 2; [[nist-ir-8547-final-pqc-transition-2026]]).

**Other changes that affect security:**
- **AI-assisted flaw discovery.** Google's Big Sleep agent found an exploitable flaw in SQLite in 2024, the first public case of its kind by its authors' account ([[ai-assisted-vulnerability-discovery-big-sleep-2024]]). The same tools help defenders and attackers.
- **Attacks on trusted hardware.** Four memory-bus attacks in 2025 and 2026 broke Intel's and AMD's server TEEs, with no vendor fix (question 3; [[tee-memory-interposer-attacks-2025-2026]]).
- **New side channels.** CaMeL's authors show side channels in AI agent defenses (question 5; [[prompt-injection-defenses-by-design-2023-2025]]).

### Proposed sources and format (R1's proposal, for the Steward and CoBuild to settle)

**Format.** One page each quarter (March, June, September, December), with four parts:
1. **What changed**, in three to five lines.
2. **The estimate table above**, updated, with a column for whether each estimate is open or withheld.
3. **Largest logical-qubit count demonstrated**, and the gap to the estimates.
4. **What CoBuild should do differently**, or "nothing".

Every figure is linked to a corpus node, and company announcements are marked as such.

**Sources to check each quarter:**

| Area | Sources |
|---|---|
| Resource estimates | arXiv quant-ph and cs.CR (Gidney, Google Quantum AI, IonQ, EUROCRYPT and CRYPTO papers) |
| Expert view | The Global Risk Institute's yearly *Quantum Threat Timeline* |
| Machines | Quantinuum, IBM, Google Quantum AI and QuEra announcements |
| Policy | NIST's post-quantum pages (IR 8547, FIPS 203 to 205, FN-DSA's status); the US executive order and OMB memos held in the corpus |
| Trusted hardware | Intel and AMD security advisories; the TEE attack groups' project pages (tee.fail, batteringram.eu) |
| AI and vulnerabilities | Google Project Zero; DARPA's AI Cyber Challenge; CISA's KEV catalog (question 6) |
| Sui itself | Its post-quantum account roadmap ([[sui-quantum-ready-post-quantum-accounts-2026]]) |

**Who.** R1 drafts each brief in the corpus's response format, and the Steward reviews it before CoBuild receives it.

### What this does not establish

- **Only abstracts and announcements were read.** The papers' bodies weren't, and IonQ's and Quantinuum's figures are the companies' own.
- A EUROCRYPT 2026 estimate (1,193 logical qubits) and a June 2026 open construction were seen in search results only.
- **Google's own 2026 hardware milestones were not read.**
- The Global Risk Institute's full report and its method were not read.
- DARPA's AI Cyber Challenge results were not read: its site returned 403.

---

## Nodes cited

**New for this round:** [[fincen-cvc-guidance-fin-2019-g001]], [[montana-financial-freedom-innovation-act-2025]], [[open-payments-providers-and-interledger-fees-2026]], [[fednow-fees-and-montana-participants-2026]], [[fiscal-sponsor-payments-to-individuals-2026]]; [[rfc-9591-frost-threshold-schnorr-2024]], [[shamir-secret-sharing-1979-and-slip-0039]], [[buterin-social-recovery-wallets-2021]], [[sui-key-schemes-multisig-zklogin-passkeys-2026]], [[post-quantum-sign-in-and-threshold-status-2026]], [[key-custody-incidents-parity-2017-bybit-2025]], [[threat-modeling-methods-2026]], [[security-frameworks-small-organization-2026]], [[vulnerability-research-methods-2026]], [[vulnerability-disclosure-and-sharing-2026]], [[example-threat-models-and-learning-path-2026]]; and for question 3, [[tee-memory-interposer-attacks-2025-2026]], [[lit-protocol-chipotle-tee-key-release-2026]], [[umbral-threshold-proxy-re-encryption-2018]], [[zama-tfhe-rs-performance-and-security-2026]], [[secure-hardware-apple-android-aws-nitro-2026]]; and for question 4, [[civicrm-security-advisories-and-policy-2026]], [[secure-by-design-memory-safety-reproducible-builds-2026]]; and for question 5, [[prompt-injection-defenses-by-design-2023-2025]], [[policy-engines-cedar-opa-2024-2026]]; and for question 7, [[quantum-attack-estimates-and-machines-2025-2026]], [[ai-assisted-vulnerability-discovery-big-sleep-2024]].

**Held from earlier rounds:** [[money-transmission-montana-federal-2026]], [[interledger-open-payments-rafiki-2026]], [[genius-act-payment-stablecoins-2025]], [[fiscal-sponsorship-and-charitable-class-2026]], [[slater-jenkin-credit-commons-2016]], [[sui-quantum-ready-post-quantum-accounts-2026]], [[slsa-for-models]], [[sigstore-transparency-log]], [[seal-sui-access-policy-encryption-2026]], [[intel-tdx-amd-sev]], [[nvidia-confidential-computing]], [[arcium-mpc]], [[zkvm-risczero-sp1]], [[nist-ir-8547-final-pqc-transition-2026]], [[owasp-llm-excessive-agency-prompt-injection-2025]], [[model-context-protocol-spec-2026]], [[redwood-ai-control]], [[redwood-control-measures]], [[controlarena]], [[multi-agent-observation-integrity]].
