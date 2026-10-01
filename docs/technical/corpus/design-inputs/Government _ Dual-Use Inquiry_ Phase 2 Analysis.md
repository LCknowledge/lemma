# Government / Dual-Use Inquiry: Phase 2 Analysis

**Document Type:** Internal Strategic Analysis — Phase 2 (Analysis)
**Date:** April 26, 2026
**Prepared by:** Coordination Hub (Manus)
**Counterparty:** 1864 Capital — Bozeman, Montana
**Status:** Draft — for C.I.C. review and decision-making
**Precondition:** This document follows the approved 127-question framework (Phase 1). It does not answer every question individually; it synthesizes findings across all 9 domains into actionable analysis.

---

## Executive Finding

**1864 Capital is a defense and national security commercialization intermediary, not a traditional venture investor.** Their business model is to connect frontier technology companies to government buyers and federal funding mechanisms. The inquiry they sent is not an investment offer — it is a scouting inquiry on behalf of potential government customers. The claim of "extensive technology assessment work for federal entities including identity verification tools from TSA" is not corroborated by their public federal contract record and should be treated as unverified until confirmed directly.

The current DHS environment — unprecedented surveillance expansion, collapsed internal oversight, and $191 billion in new funding — makes this the highest-risk moment in recent history to engage with DHS-adjacent capital. The risk is not that 1864 Capital has bad intentions. The risk is that the downstream use cases they would broker indelible.Blob into are structurally incompatible with the organization's values, and that the architecture itself has unresolved vulnerabilities that need to be addressed before any government conversation occurs.

There is, however, a legitimate and values-aligned pathway for government engagement that does not involve surveillance procurement — and that pathway is worth understanding clearly before the meeting.

---

## Domain 1: Understanding the Counterparty

### Who 1864 Capital Actually Is

1864 Capital is a Montana public benefit corporation that describes its mission as accelerating "the modernization of the defense, national security, and critical infrastructure supply chains by uniting capital, markets, and innovators."[^1] Their stated goal is to "restore national security independence and bolster long-term economic growth." This is not the language of a media technology investor. It is the language of a defense industrial base intermediary.

Their business model is built around an investment syndicate platform — meaning they aggregate capital from other investors rather than deploying a proprietary fund. Their partner company, Shadow Ridge Analytics (SRA), handles pre-investment commercialization work: technology transfer, IP management, SBIR/STTR proposal support, and go-to-market strategy for deep tech companies.[^2] SRA holds a CAGE code (9G6L5) and has $1.3 million in verified federal contracts — with the General Services Administration (Federal Acquisition Service) and the Small Business Administration, not with DHS or TSA.[^3]

Their stated technology interests are critical minerals and rare earths, semiconductor and telecom supply chain, quantum-enabling technology, smart sensing and autonomous systems, and advanced manufacturing.[^1] Media authenticity, content provenance, and identity verification are absent from this list. The gap between their stated focus and the inquiry they sent is the first significant signal that requires explanation.

### The Team

**Elle Gahl, CLP** is the Managing Director of 1864 Capital and CEO of Shadow Ridge Analytics. Her background is in chemical engineering and technology licensing and commercialization. She founded SRA in 2020. There is no public record of prior work in surveillance technology, identity verification, or law enforcement technology.[^4]

**Chris Haase, PhD., MBA** is the Chief Investment Officer. He holds a DOE Oppenheimer Fellowship and a DOD Fellowship (ASEE/Office of Naval Research, 1990) and describes himself as a "Critical Materials and Defense Technology Executive."[^5] His government relationships are in the defense research and critical materials space, not in surveillance or identity technology.

**Morgan Weidow, MBA** is the Principal and COO of SRA. Her background is in the medical industry, business case analysis, and marketing.[^2]

**Robert McCreary** is listed as a Strategic Advisor. There are two individuals with this name in the public record — one is a private equity founder (CapitalWorks LLC), and one is a national security and diplomacy professional with OSAC membership and US Embassy Baghdad experience. Which individual holds this role at 1864 Capital cannot be confirmed from public sources and should be clarified before the meeting.

**Max Scheder-Bieschin** is a Strategic Advisor with a background in cross-border M&A, climate advocacy, and board governance. He is CFO at Drover AI and is based in Big Sky, Montana.[^6]

### The Principal vs. Agent Question

The most important structural question about this inquiry is whether 1864 Capital is acting as a principal (investing their own capital in indelible.Blob) or as an agent (brokering indelible.Blob to a third party who is the actual buyer or funder). Based on their business model — investment syndicate platform, commercialization readiness team, federal network — they are almost certainly acting as an agent. The meeting they are proposing is almost certainly a scouting conversation to assess whether indelible.Blob is a viable candidate for introduction to a government buyer or federal funding mechanism.

This changes the nature of the meeting entirely. The question is not "will they invest in us?" The question is "who are they planning to introduce us to, and what would that introduction require us to become?"

### The Credibility Claim — Assessment

The inquiry states: "We've done extensive technology assessment work for federal entities, including identity verification tools from TSA and others." This claim cannot be verified from public federal contract databases. SRA's contracts are with GSA and SBA. There is no public record of TSA or DHS contracts. This claim either refers to informal advisory work not captured in federal databases, refers to work done through Chris Haase's historical DOD fellowship relationships, or overstates their actual government relationships to establish credibility with a prospective portfolio company. This should be one of the first questions asked in any meeting: "Can you tell us specifically what work you did for TSA and in what capacity?"

---

## Domain 2: Understanding the Use Case They Are Envisioning

### What "Dual-Use" Means in This Context

The term "dual-use" in the inquiry — "creating a product that would be relevant to government/military entities in addition to commercial customers" — is doing significant work. In the defense technology context, dual-use typically means a technology developed for commercial markets that can be adapted for military or government applications. The implication is that indelible.Blob would remain a commercial product while also being sold or licensed to government customers.

The specific agencies named — TSA, DHS, law enforcement — point toward three distinct use case categories, each with different implications:

**TSA** is primarily concerned with identity verification at checkpoints. The use case would likely involve using indelible.Blob's TEEPIN attestation and verification infrastructure to verify the authenticity of identity documents or biometric captures at security checkpoints. This is a narrow, bounded use case with relatively limited civil liberties implications if implemented correctly.

**DHS broadly** encompasses ICE, CBP, USCIS, CISA, and the Secret Service, among others. The civil liberties implications vary enormously by sub-agency. ICE and CBP are currently at the center of the most serious civil liberties concerns in the DHS ecosystem — surveillance of protesters, tracking of US citizens, and the documented mission creep from immigration enforcement to broader domestic surveillance.[^7] CISA, by contrast, is focused on critical infrastructure protection and has a more defensible civil liberties posture.

**Law enforcement** is the broadest and most ambiguous category. The use cases range from documenting evidence at crime scenes (defensible) to building databases of verified captures of individuals (not defensible under the Constitution).

The critical distinction — which the inquiry does not specify — is whether the government would use indelible.Blob to document its own actions (accountability) or to document the actions of others (surveillance). These are not the same use case, and they have opposite implications for the mission.

### What the Technology Would Actually Enable

TEEPIN attestation proves that a specific device captured a specific moment without post-capture manipulation. It does not prove the identity of the subject of a capture. A government agency using indelible.Blob to document an arrest would have a verified record of what the arresting officer's device captured — but that record would also be immutable and public, meaning it could be used against the agency as easily as for it.

The on-chain metadata record — device ID, wallet address, GPS coordinates, timestamp — is public by design. Any government agency that uses indelible.Blob in the field would be creating a permanent, public, immutable record of where their agents were and what they captured. This is a double-edged sword that 1864 Capital and their government contacts may not have fully considered.

Walrus decentralized storage means no single party can delete a stored capture. A government agency that uses indelible.Blob to document an action it later wants to suppress cannot delete that record. This is a feature from the mission's perspective, but it is a significant operational constraint for a government customer that is accustomed to controlling its own records.

---

## Domain 3: Constitutional Alignment Analysis

### The Five-Value Test Applied to Government Use Cases

The indelible.Blob Constitution establishes five values: simple representation of reality, decentralization and censorship resistance, community and genuine relationships, privacy and refusal of surveillance, and transparency and accountability. Applying these values to the use cases implied by the inquiry produces the following analysis:

| Use Case | Reality | Decentralization | Community | Privacy | Transparency | Pass/Fail |
|---|---|---|---|---|---|---|
| Government documents its own actions (body cam equivalent) | Pass | Pass | Neutral | Pass (subject is the government) | Pass | **Conditional Pass** |
| Law enforcement documents crime scene evidence | Pass | Pass | Neutral | Conditional | Pass | **Conditional Pass** |
| TSA identity verification at checkpoints | Conditional | Fail (centralized deployment) | Fail | Fail (no consent) | Conditional | **Fail** |
| DHS/ICE field identity verification | Fail | Fail | Fail | Fail | Fail | **Hard Fail** |
| Building database of verified captures of individuals | Fail | Fail | Fail | Fail | Fail | **Hard Fail** |
| Surveillance of protesters or political dissidents | Fail | Fail | Fail | Fail | Fail | **Hard Fail** |

The accountability use cases (government documenting its own actions, crime scene evidence) are conditionally compatible with the Constitution. The surveillance use cases are not. The problem is that the inquiry does not specify which use case is being proposed, and the current DHS environment — documented mission creep, collapsed oversight, $191 billion in new funding — makes it structurally likely that any government deployment would drift toward surveillance use cases over time regardless of the initial stated purpose.

### The Two-Tiered Verification Risk

There is a specific risk that deserves attention: if indelible.Blob becomes associated with government use, it creates the possibility of a two-tiered verification system in which government-captured media is treated as authoritative and civilian-captured media is treated as suspect. This would be a direct inversion of the mission. The value of indelible.Blob to a journalist documenting police misconduct depends on the public understanding that the verification standard is the same for everyone — that a civilian's verified capture is as authoritative as a government agent's. A government-grade version of the product, or a government endorsement of the product, could subtly undermine this equivalence in public perception.

---

## Domain 4: Technical Abuse Resistance Analysis

### What the Current Architecture Can and Cannot Do

The following analysis is based on the verified operational components of the indelible.Blob stack. Components that are still in design and validation (neural fingerprint/pHash, BlobMark Glassmorphic Passport, public verification portal) are noted as such.

**What the architecture prevents:**
- Post-capture manipulation of media (TEEPIN attestation + on-chain hash)
- Deletion of stored captures from Walrus (decentralized, censorship-resistant)
- Modification of the on-chain metadata record (immutable ledger)
- Access to Seal-encrypted content without the creator's key (assuming Seal is implemented correctly and indelible.Blob does not hold keys)

**What the architecture does not prevent:**
- Correlation of captures across creators using public on-chain metadata (device ID, GPS, timestamp, wallet address are all public)
- Secondary analysis of verified captures using facial recognition or other biometric tools applied externally
- A government agency building a surveillance database using the public verification portal (once built) to query and aggregate verified captures by location, time, or device
- A government agency using the Enterprise API to automate bulk verification queries at surveillance scale
- Retroactive timeline reconstruction of a creator's activity using the public on-chain record

**The metadata exposure problem** is the most significant unresolved vulnerability. Even if capture content is encrypted, the on-chain metadata layer exposes enough information to identify and locate a creator. A device ID linked to a wallet address linked to a GPS coordinate and timestamp is, in combination, a surveillance-grade identifier. This is not a hypothetical risk — it is a structural feature of the current architecture that would need to be addressed before any government engagement occurs.

**The zkLogin correlation question** requires a technical answer before the meeting. zkLogin is designed to be unlinkable across sessions, but the strength of that guarantee against a sophisticated state actor with access to the on-chain record has not been publicly audited. This is a question for the technical team, not for the meeting with 1864 Capital.

### The Legal Compulsion Question

If indelible.Blob receives a government subpoena for data about a specific creator or capture, what can the organization actually produce? The answer depends on what data the organization holds in custody:

The on-chain metadata record is public and requires no legal process to access. Any government agency can query it directly without a subpoena. The organization cannot prevent this.

Seal-encrypted content stored on Walrus: if indelible.Blob does not hold the encryption keys (which is the design intent), it cannot produce the content even under legal compulsion. This is a genuine technical protection — but only if the key management architecture is correctly implemented and the organization has no backdoor access.

User account data (if any is held in a centralized database): this would be subject to the Stored Communications Act and could be compelled with a warrant or, for non-content metadata, with an administrative subpoena alone. The organization's legal exposure here depends on what data it actually holds in centralized custody.

The jurisdictional question is genuinely complex. Sui is a global blockchain. Walrus is a global decentralized storage network. Which country's laws govern a government data request for data stored on these networks is not settled law. A US government subpoena served on a US-incorporated entity (indelible.Blob) would likely be enforceable for any data the organization holds in custody, regardless of where that data is physically stored. But the organization cannot be compelled to produce data it does not hold.

### Design Changes to Consider Before Any Government Engagement

Three architectural decisions should be evaluated before any government conversation proceeds:

First, the on-chain metadata schema should be reviewed for minimization. The question is whether GPS coordinates, device IDs, and wallet addresses need to be in the public record, or whether some of this data could be stored off-chain in encrypted form with only a hash committed on-chain.

Second, Seal encryption should be evaluated for mandatory deployment in certain contexts. If Seal is optional, a government customer could deploy indelible.Blob in a configuration where captures are unencrypted and therefore accessible without the creator's key.

Third, the Enterprise API (once built) should include use-case restrictions and audit logging that make surveillance-scale use detectable. Rate limiting alone is insufficient — a government agency with a large contract could simply purchase a high-rate tier.

---

## Domain 5: Business and Legal Risk Analysis

### The Reputational Calculus

The core user base that indelible.Blob is built to serve — journalists, activists, independent professionals, creators — is precisely the population that is most at risk from the current DHS surveillance expansion. The documented mission creep from immigration enforcement to surveillance of protesters and US citizens[^7] means that the communities most likely to use indelible.Blob to document government misconduct are the same communities that DHS is currently surveilling.

If it becomes known that indelible.Blob has a government contract with DHS or a DHS-adjacent entity, the reputational damage to the organization's core user base would be severe and likely irreversible. The journalists and activists who need indelible.Blob most would stop using it — not because the technology changed, but because the trust relationship changed.

The grant funding pipeline is equally at risk. The Knight Foundation, MacArthur Foundation, and Mozilla Foundation — the primary grant targets for indelible.Blob — are all organizations with explicit commitments to press freedom, civil liberties, and the protection of vulnerable communities. A DHS contract would likely disqualify indelible.Blob from these funding streams.

The C2PA partnership and content authenticity ecosystem present a more nuanced picture. The NSA/ASD joint publication endorsing Content Credentials for government use[^8] suggests that government engagement with content authenticity standards is not inherently disqualifying in that ecosystem. But there is a meaningful difference between participating in standards development and becoming a government contractor. The former strengthens credibility; the latter may undermine it.

There is also a positive reputational signal worth naming: a public refusal to engage with DHS surveillance procurement, if it became known, would be a significant positive signal to the journalist, activist, and civil liberties communities. This is not a reason to make the refusal public — but it is a reason not to treat refusal as purely a loss.

### The Legal Risk Landscape

**Government contracting compliance** would require, at minimum, FISMA compliance for any system handling federal information. FedRAMP authorization — required by 75% of federal agencies for data exchanges[^9] — costs $500,000–$1,500,000 upfront for Moderate impact level and $200,000–$500,000 per year in ongoing compliance costs.[^10] For a decentralized architecture built on Walrus and Sui, there is no established FedRAMP pathway. The compliance cost would likely require architectural changes that are incompatible with the decentralized design.

**ITAR (International Traffic in Arms Regulations)** could apply if the technology is classified as a defense article or defense service. Given that indelible.Blob's stack is built on open-source components and global blockchain infrastructure, ITAR classification is unlikely but not impossible — and the legal cost of navigating that determination is non-trivial.

**Civil rights liability** is a real exposure if a government customer uses indelible.Blob in a way that contributes to a civil rights violation. The legal theory would likely be negligence or products liability — that the organization knew or should have known that the technology could be used for surveillance and failed to implement adequate safeguards. Contractual indemnification provisions can limit but not eliminate this exposure.

**The subpoena exposure** described in Domain 4 is manageable if the architecture is correctly implemented — but only if the organization has done the legal work to understand exactly what data it holds in custody and what its obligations are under the SCA and ECPA.

### The Financial Risk

Government contracts are slow to close (12–24 months from initial contact to signed contract is typical for federal procurement), require significant compliance overhead, and can be cancelled, modified, or weaponized by changes in administration. The opportunity cost of pursuing government customers during indelible.Blob's current stage — when the commercial pipeline, grant applications, and Solana Mobile Builder Grant are all active — is significant.

The FedRAMP compliance cost alone ($500K–$1.5M initial) would consume the organization's entire projected runway for the next 12–18 months. This is not a viable path for a company at indelible.Blob's current stage.

---

## Domain 6: The Regulatory and Policy Landscape

### The Current Federal Environment

The federal regulatory environment for AI-verified media is nascent. The US Digital Authenticity and Provenance Act (2025) mandates content provenance disclosure for federally regulated media contexts — but this is a disclosure requirement, not a procurement mandate. It creates a policy engagement opportunity for indelible.Blob as a standards participant, not a government contractor.

The DHS procurement environment for blockchain-based technologies has no established pathway. Federal procurement policy requires FedRAMP authorization for cloud services handling federal data, and there is no FedRAMP framework for decentralized storage protocols. A serious government contract would require either a waiver (rare and slow) or architectural changes that compromise the decentralized design.

The political environment is the most significant risk factor. The current administration has given DHS $191 billion in new funding, ousted the agency's privacy officers, and is actively expanding surveillance capabilities with reduced oversight.[^7] Engaging with DHS-adjacent capital in this environment is not the same as engaging with DHS-adjacent capital in a different political moment. The risk is not just what the technology could be used for — it is what the technology will be used for, given the documented trajectory of the agency.

### The Policy Engagement Pathway

There is a legitimate and values-aligned pathway for government engagement that does not involve surveillance procurement. The NSA, ASD, ACSC, CCCS, and NCSC jointly published a document in January 2025 explicitly endorsing Content Credentials for government and legal records.[^8] CISA is engaged with C2PA standards. The US Digital Authenticity and Provenance Act creates a legislative context in which indelible.Blob's technology is directly relevant to federal policy.

This pathway involves participating in standards bodies (C2PA, NIST), engaging with oversight bodies and inspectors general who need verified media tools to document government actions, and potentially working with civil liberties organizations within government (like the DHS Privacy Office — before it was dismantled) to use indelible.Blob to hold government actors accountable. This is a fundamentally different posture than becoming a government contractor. It strengthens the mission rather than compromising it.

---

## Domain 7: Ecosystem and Stakeholder Impact

### The Communities Most at Risk

The communities that would be most harmed by a government misuse of indelible.Blob are the same communities that indelible.Blob is most important for: undocumented immigrants, political dissidents, activists in high-surveillance environments, and journalists covering government misconduct. The documented mission creep at DHS — tools justified for immigration enforcement now used to surveil protesters and US citizens[^7] — means that a technology deployed for one purpose will predictably be used for another.

The obligation to these communities is not abstract. It is the reason the Constitution exists. The question is not whether indelible.Blob could theoretically be used for good by a government customer. The question is whether the organization can guarantee that it will not be used for harm — and given the current DHS environment, that guarantee cannot be made.

### The Ecosystem Response

The Solana and Sui ecosystems have both made explicit commitments to decentralization, censorship resistance, and user sovereignty. A government contract that required architectural changes to accommodate centralized government control would be viewed negatively in both ecosystems. The Solana Mobile relationship and dApp Store listing depend on indelible.Blob being perceived as a tool for individual empowerment, not government surveillance.

The C2PA ecosystem presents a more nuanced picture. Content authenticity standards are being adopted by government agencies for legitimate purposes — evidence documentation, record integrity, deepfake detection. Participation in that standards ecosystem is compatible with the mission. Becoming a government contractor is a different matter.

---

## Domain 8: Personal Preparation for the C.I.C.

### The Pressure Dynamics to Anticipate

1864 Capital's business model depends on connecting companies to government buyers. Their incentive in the meeting is to assess whether indelible.Blob is a viable candidate for that introduction. They will likely present the opportunity as larger and more certain than it is, use credentialed confidence to establish authority, and frame the mission in ways that sound aligned but subtly shift the values.

The specific pressure moves to anticipate:

**The urgency move:** "We have a window with this agency right now." This is a standard tactic for compressing decision timelines. The correct response is that indelible.Blob does not make decisions under time pressure, and that a window that closes before due diligence can be completed is not a window worth taking.

**The reframing move:** "You want to fight misinformation, and so does DHS." This is the most dangerous move because it is partially true. DHS does have an interest in combating misinformation — but its definition of misinformation and indelible.Blob's definition are not the same. The correct response is to agree that fighting misinformation matters and then ask specifically what DHS means by it and what they would do with verified media.

**The "why wouldn't you help law enforcement" move:** This is a moral pressure tactic designed to make refusal seem like complicity with crime. The correct response is that the question is not whether law enforcement should have good tools — it is whether indelible.Blob is the right tool for law enforcement, given the architecture, the values, and the current environment.

**The NDA request:** If they ask for an NDA before the meeting, this is a signal that they are planning to share information about specific government clients or opportunities that they do not want disclosed. Signing an NDA before understanding what information will be shared is not advisable. The correct response is to ask what specifically they need protected and why, before agreeing to any NDA.

### The Ground to Stand On

Three things about indelible.Blob's design that cannot be weaponized against the people it is meant to serve:

First, the on-chain provenance record is immutable and public — meaning a government agency that uses indelible.Blob creates a permanent record that can be used against it as easily as for it. This is a genuine protection for accountability.

Second, Walrus decentralized storage means no single party — including the government — can delete a stored capture. This is a structural guarantee, not a policy promise.

Third, Seal encryption, when correctly implemented, means the organization cannot produce the content of encrypted captures even under legal compulsion. This is a genuine technical protection for creator privacy.

Three things that require more technical clarity before speaking confidently:

First, the metadata exposure question — whether the on-chain public record exposes enough information to identify and locate a creator even when content is encrypted.

Second, the zkLogin unlinkability guarantee against a sophisticated state actor.

Third, the Enterprise API's susceptibility to surveillance-scale use — whether rate limiting and use-case restrictions can be enforced at the protocol level.

### The One-Sentence Answers

These are proposed formulations. The C.I.C. should adapt them to their own voice.

**"How do you ensure your technology cannot be used for surveillance?"**
> "The architecture makes certain forms of surveillance impossible by design — no one can delete a capture, no one can access encrypted content without the creator's key, and every use of the system creates a permanent public record that can be used to hold any user accountable, including a government user."

**"Would you be willing to modify the architecture to meet government security requirements?"**
> "We would need to understand specifically what modifications are being asked for and whether they are compatible with the design values that make the technology trustworthy. Changes that centralize control or create backdoors would undermine the technology's core value proposition."

**"What would it take for you to walk away from a government contract?"**
> "Any requirement that the technology be used to document the actions of individuals without their knowledge or consent, rather than to document the actions of the government itself."

**"Why wouldn't you want to help law enforcement catch criminals?"**
> "We want law enforcement to have good tools. The question is whether this is the right tool for that purpose, given that its value depends on being trusted equally by everyone — including the people law enforcement is investigating."

---

## Domain 9: The Broader Strategic Question

### What Kind of Organization indelible.Blob Is

indelible.Blob is a product, not a neutral protocol. It is designed for specific users with specific values, and those values are encoded in the architecture. This means the organization has both the right and the obligation to make choices about who it serves.

The distinction between accountability and surveillance — government documenting its own actions versus government documenting the actions of its citizens — is the clearest expression of where the line is. A tool that helps a police department document its own use of force is an accountability tool. A tool that helps ICE build a database of verified captures of individuals at protests is a surveillance tool. The same technology, deployed differently, crosses the line.

The question of whether there is a version of government engagement that strengthens the mission — working with oversight bodies, inspectors general, or civil liberties organizations within government — is worth taking seriously. The DHS Inspector General's office, before it was obstructed, was trying to investigate DHS's surveillance practices. The Government Accountability Office has published reports on identity verification tools. These are government actors who need verified media tools to hold other government actors accountable. This is a use case that is directly aligned with the mission.

### The Precedent Question

If indelible.Blob takes a government contract with a surveillance-oriented agency, it sets a precedent that the organization's values are negotiable under the right financial conditions. This precedent will be cited in every subsequent decision about who the organization will and will not serve.

If indelible.Blob declines government engagement with surveillance-oriented agencies, it sets a precedent that the values are not negotiable — and that the organization is willing to leave money on the table to protect them. This precedent will be cited in every subsequent conversation with grant funders, enterprise customers, and community members who need to trust that the tool will not be turned against them.

The version of this story that is worth being proud of, ten years from now, is the one in which indelible.Blob became the trusted infrastructure for accountability — used by journalists to document government misconduct, by communities to protect themselves from false narratives, by legal professionals to establish the truth of what happened. That version requires maintaining the trust of the people who need the tool most. That trust is incompatible with a DHS surveillance contract.

---

## Synthesis: The Decision Framework

The analysis across all nine domains points toward the following framework for the meeting with 1864 Capital:

**What to learn in the meeting:**

The meeting should be treated as an intelligence-gathering exercise, not a pitch. The primary objectives are to understand who they have actually worked with at TSA and DHS (and in what capacity), to understand what specific use case they are envisioning for indelible.Blob, to understand whether they are acting as principals or as agents for a third-party buyer, and to understand what they know about the architecture and whether their understanding is accurate.

**What not to do in the meeting:**

Do not provide a technical deep-dive on the architecture before the abuse resistance analysis is complete. Do not agree to an NDA without understanding what it covers. Do not accept a financial offer or agree to a next step that involves a government introduction without completing the analysis. Do not allow the conversation to be framed as a binary choice between government engagement and missing an opportunity.

**The three viable outcomes:**

First, the meeting reveals that their government relationships are in accountability-oriented contexts (oversight bodies, inspectors general, civil liberties organizations within government) and that the use case is compatible with the Constitution. In this case, further engagement is worth exploring with careful architectural safeguards.

Second, the meeting reveals that their government relationships are in surveillance-oriented contexts (ICE, CBP, DHS field operations) and that the use case is incompatible with the Constitution. In this case, the correct response is a respectful but clear decline, with an explanation of why.

Third, the meeting is inconclusive — they are vague about the specific use case, the specific agencies, and the specific nature of their relationships. In this case, the correct response is to ask for specifics before agreeing to any further engagement.

**The architectural work that must happen regardless:**

The metadata exposure question, the zkLogin unlinkability analysis, and the Enterprise API abuse resistance design are not contingent on the outcome of the meeting with 1864 Capital. These are questions that need answers before any government engagement — and before the public verification portal and Enterprise API are built. This work should begin now.

---

## Appendix: Key Facts for the Meeting

| Fact | Source | Significance |
|---|---|---|
| 1864 Capital is a Montana public benefit corporation | 1864.capital website | They have a legal obligation to serve the public benefit — this can be invoked in the conversation |
| SRA's verified federal contracts are with GSA and SBA, not TSA or DHS | HigherGov federal contract database | Their claim of "extensive TSA work" is unverified and should be probed |
| DHS received $191B from the One Big Beautiful Bill (July 4, 2025) | FedScoop, March 2026 | The scale of DHS surveillance expansion is unprecedented |
| DHS privacy officers were ousted in 2026 | FedScoop, March 2026 | Internal oversight has collapsed — any policy promises about responsible use are unenforceable |
| FedRAMP Moderate costs $500K–$1.5M initial + $200–500K/year | Paramify, 2026 | Government contracting compliance is cost-prohibitive at current stage |
| NSA/ASD/ACSC/CCCS/NCSC jointly endorsed Content Credentials for government use | DoD publication, January 2025 | There is a policy engagement pathway that does not require becoming a contractor |
| US Digital Authenticity and Provenance Act (2025) mandates content provenance disclosure | C2PA Viewer, 2026 | Legislative context makes indelible.Blob relevant to federal policy without procurement |
| On-chain metadata (device ID, wallet address, GPS, timestamp) is public by design | Sui/Walrus architecture | No legal process required for government to access this data |

---

## References

[^1]: 1864 Capital, "About," https://www.1864.capital/about
[^2]: Shadow Ridge Analytics, "About Us," https://www.shadowridgeanalytics.com/about-us
[^3]: HigherGov, "Shadow Ridge Analytics," https://www.highergov.com/awardee/shadow-ridge-analytics-llc-363120112/
[^4]: Elle Gahl LinkedIn profile, https://www.linkedin.com/in/elle-gahl-clp-a82266b8
[^5]: Chris Haase LinkedIn profile, https://www.linkedin.com/in/chris-haase
[^6]: Max Scheder-Bieschin LinkedIn profile, https://www.linkedin.com/in/max-scheder-bieschin
[^7]: Lindsey Wilkinson, "DHS-built surveillance apparatus to surge in year ahead, documents show," FedScoop, March 16, 2026, https://fedscoop.com/dhs-surveillance-technology-ai-funding-document-spyware/
[^8]: NSA/ASD/ACSC/CCCS/NCSC, "Content Credentials: Strengthening Multimedia Integrity in the Generative AI Era," January 2025, https://media.defense.gov/2025/Jan/29/2003634788/-1/-1/0/CSI-CONTENT-CREDENTIALS.PDF
[^9]: MeriTalk, "The FedRAMP High Supply Crisis Is a Federal Security Problem," March 24, 2026, https://www.meritalk.com/the-fedramp-high-supply-crisis-is-a-federal-security-problem-not-a-procurement-footnote/
[^10]: Paramify, "This is How Much FedRAMP Authorization Costs in 2026," https://www.paramify.com/blog/fedramp-cost

---

*This document was prepared by the Coordination Hub. All findings are grounded in verified public sources. The analysis represents the Coordination Hub's assessment based on available information — it is not a legal opinion and does not constitute legal advice. The C.I.C. should consult legal counsel before making any decisions about government engagement.*

*Last updated: April 26, 2026*
