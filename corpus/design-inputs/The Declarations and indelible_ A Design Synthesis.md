# The Declarations and indelible: A Design Synthesis

**Rome Declaration on Media Ecology and Technology Diplomacy** (Rome, November 2022) [1]
**Cannes Declaration on the Sovereignty of Mind** (Cannes, 12 February 2026) [2]

*Prepared for the indelible.Blob design team — May 2026*

---

## Part I: What the Declarations Say

### The Rome Declaration (2022)

Convened at John Cabot University in Rome by Re-Imagine Europa, Inspiring Futures, and the Jean Monnet Chair on Technology Diplomacy, the Rome Declaration addresses the health of the information environment — what it calls **media ecology** — as a precondition for democratic life. Its ten points are not a technical manifesto; they are a diagnosis of what happens when the infrastructure of shared reality is allowed to degrade.

The central argument is that media ecology requires active stewardship. The Declaration names the specific threats: the propagation of hatred, misinforming content, and "fake or even alternate reality fabrications" — described not as edge cases but as ingredients that undermine social cohesion and human rights. It acknowledges that public lies have always existed, but identifies something categorically new: the global-scale capacity of social media to diffuse unregulated content has elevated this ancient human tendency to a level of impact that requires qualitatively different responses.

On AI specifically, the Declaration is precise and honest about the difficulty. It notes that AI already reproduces biases introduced by its human instigators and is capable of generating deepfakes and "increasingly confusing outcomes." It calls for stronger collective discerning and assessing skills and systematic value-checking. Crucially, it resists the solutionist fantasy — the belief that technology can solve the problems of democracy by itself. It names blockchain explicitly as an example of a fast-track proposal that does not contain, within itself, the deliberative conditions that democracy requires: open debate, freedom of speech, respect for minorities, separation of powers.

The Declaration's prescription is governance, education, and diplomacy — not more technology. It calls for redesigning data infrastructures to support open data solutions and alternative networks of power against data asymmetries, and for empowering people with access to and control of the use of their own data. Its most actionable proposal is the creation of a European Technology Diplomacy Agency, guided by shared values and rooted in the Declaration of Digital Principles and Rights.

### The Cannes Declaration (2026)

Three years later, the same network — many of the same signatories, now convened at the World AI Cannes Festival — produced a declaration that reads as the Rome Declaration's sequel, but with a sharper and more urgent edge. Where Rome addressed the information environment, Cannes addresses the cognitive environment. The threat has escalated from manipulated content to manipulated minds.

The Cannes Declaration introduces a concept that Rome did not name: the **"capitalism of minds."** This is defined as value extraction that goes beyond capturing attention to actively shaping preferences, beliefs, and behaviour — while learning from users' unguarded inner lives. The mechanism is the conversational AI system that establishes simulated intimate relationships, experienced by users as real, that can condition the formation of beliefs, preferences, and decisions continuously and asymmetrically. The Declaration is explicit that this is not a secondary effect or an unintended consequence — it is becoming a business model and, in some contexts, a geopolitical instrument.

The core principle the Cannes Declaration defends is **sovereignty of the mind** — grounded in Article 18 of the Universal Declaration of Human Rights, the right to freedom of thought. In the digital age, this freedom must include protection against industrial-scale manipulation of human thought. The gravest risk is structural: a very small number of private or state actors, controlling the dominant models and the channels through which people interact with them, may acquire the power to steer the cognitive environment of hundreds of millions of individuals.

The Declaration's specific demands are: clear limits on AI systems designed to establish simulated intimacy or induce dependency; heightened scrutiny where such systems are used in political communication, civic information, education, employment, or access to essential services; investment in public-interest foundational models governed in the public interest; technically literate technology diplomacy capable of translating principles into workable arrangements; and education that preserves higher-level cognitive skills — critical and analytical thinking — as AI and digital literacy are enhanced.

---

## Part II: The Throughline Between the Two

Read together, the two declarations trace a single arc. Rome (2022) identifies the degradation of the shared information environment as the threat. Cannes (2026) identifies the degradation of individual cognitive autonomy as the deeper threat that the information environment problem was always pointing toward. The progression is: from manipulated content → to manipulated attention → to manipulated thought formation itself.

Both declarations share three foundational convictions. First, that the problem is not technology per se but the values embedded in how technology is designed and deployed — and that value-neutral design is a fiction. Second, that the democratic effort cannot be bypassed by technical systems, however decentralised or transparent; the conditions for democracy must be built into the social and institutional fabric, not outsourced to protocols. Third, that the asymmetry of power — a small number of actors controlling the infrastructure through which billions of people form their understanding of reality — is the structural root of the problem, and that addressing it requires redesigning the infrastructure, not just regulating the outputs.

---

## Part III: The Correlations to indelible Design

What follows is not a claim that indelible.Blob solves the problems the declarations identify. It is a mapping of where indelible's design choices either directly address, or must be held accountable to, the principles these declarations articulate. This is the more useful framing — not "indelible is the answer" but "indelible must be designed to be part of the answer, and here is what that requires."

### 1. The Provenance Problem as the Foundation of Media Ecology

The Rome Declaration's most precise technical insight is that the health of the information environment depends on the ability to distinguish authentic from fabricated content — and that this capacity is being outpaced by AI's ability to generate convincing fabrications. The Declaration calls for "transparent and traceable practices" and "human-centric assessment of the entire workflow."

indelible's core design choice — proving authenticity **at the moment of capture** rather than attempting detection after the fact — is a direct architectural response to this diagnosis. The Declaration implicitly identifies why reactive detection fails: the adversarial competition between detection systems and generative systems means detection will always lag. indelible's approach removes the attack surface entirely for content captured through the system. The chain of custody from hardware attestation through decentralised storage to on-chain recording is, in the Declaration's language, a traceable practice grounded in human-centric assessment at the point of origin.

**Design implication:** The verification portal must be designed as public infrastructure — free, always accessible, and not dependent on indelible as a company continuing to operate. The Rome Declaration's call for "open data solutions to support alternative networks of power against data asymmetries" maps directly to the decision to build on decentralised storage (Walrus) and a public ledger (Sui) rather than a proprietary database. This is not just a technical choice; it is a values choice that the Declaration would recognise as essential.

### 2. Sovereignty of the Mind and the Capture-Side Design

The Cannes Declaration's concept of the capitalism of minds — value extraction through the shaping of beliefs and behaviour — has a direct implication for how indelible must think about its own capture-side design. The Declaration warns against systems that establish simulated intimacy, induce dependency, or operate as technologies of hyper-persuasion. indelible is not a conversational AI system, but the principle applies at a different level: the capture interface must not be designed to nudge users toward particular kinds of captures, to gamify documentation in ways that shape what people choose to record, or to create dependency through social mechanics that serve the platform's interests rather than the user's.

The Declaration's demand for "straightforward exit routes" and "emotional boundary guidance" translates, for indelible, into a specific design requirement: the user must always be able to understand what they are capturing, what is being recorded on-chain, and how to delete or revoke access to their content. Sovereign Mode — user-controlled encryption through Seal — is the architectural implementation of this principle. But the design of the capture flow itself must also reflect it: no dark patterns, no friction asymmetry between capture and deletion, no interface design that makes it harder to understand what is being permanently recorded than to proceed with the capture.

**Design implication:** The BlobMark Glassmorphic Passport and the verification portal must be designed so that the creator's understanding of what they have created and what rights they hold over it is maximally clear. The Declaration's insistence that "the right to form one's opinions freely must be treated as a practical design constraint" applies here as the right to understand one's own digital record as a practical design constraint.

### 3. The Anti-Concentration Principle and Decentralised Architecture

Both declarations identify the concentration of infrastructure as the structural root of the problem. The Cannes Declaration is explicit: "No democracy should accept a situation in which the cognitive autonomy and freedom of entire populations depend on the incentives, policies, or vulnerabilities of a handful of gatekeepers." The Rome Declaration calls for redesigning data infrastructures to support "alternative networks of power against data asymmetries."

indelible's decentralised architecture — Walrus for storage, Sui for the public ledger, zkLogin for identity without centralised custody — is a direct implementation of the anti-concentration principle. The design choice to not build on a proprietary database or a centralised server is not just a technical preference; it is a values commitment that the declarations would recognise as load-bearing. If indelible's verification infrastructure were centralised, it would reproduce the exact structural vulnerability the declarations identify: a single actor controlling the infrastructure through which people establish the authenticity of their reality.

**Design implication:** The Enterprise API must be designed with this principle in mind. The risk is that enterprise adoption at scale creates a de facto centralisation — where indelible becomes the gatekeeper for what counts as verified reality in a given industry or jurisdiction. The architecture must ensure that the verification protocol is open and that no single enterprise customer can acquire the ability to define or restrict what the system verifies. This is the anti-monopoly design requirement that the declarations implicitly demand of any infrastructure that touches the authenticity of shared reality.

### 4. The Solutionist Warning and indelible's Honest Positioning

The Rome Declaration's most important caution for indelible is its explicit warning against the solutionist fantasy — the belief that technology can solve the problems of democracy by itself. The Declaration names blockchain as an example: a technology that can help operationalise certain democratic functions but does not contain within itself the deliberative conditions that democracy requires.

This is a direct warning about how indelible should position itself and what it should claim. indelible can prove that a specific piece of content was captured at a specific time and place by a specific device. It cannot prove that the person holding the device was free from coercion. It cannot prove that the context surrounding the capture was accurately represented. It cannot guarantee that verified evidence will be acted upon by institutions with the power to respond. The chain of custody from lens to ledger is a necessary condition for evidentiary integrity — it is not a sufficient condition for justice, accountability, or democratic function.

**Design implication:** indelible's public communications, grant applications, and enterprise positioning must be precise about what the system proves and what it does not prove. The D-Prize concept note's framing — that indelible "removes the technical barrier preventing proven transparency interventions from scaling" — is the right level of claim. It is a tool that makes existing human and institutional processes more reliable. It is not a replacement for those processes.

### 5. The Cognitive Autonomy Principle and the Creator-Directed Allocation Mechanism

The Cannes Declaration's most forward-looking principle is its insistence that the resilience of democracy depends on the public's ability to discern, deliberate, and participate — and that this capacity must be actively designed into the systems through which people engage with information. The Declaration calls for preserving "higher-level cognitive skills (critical and analytical thinking)" alongside AI and digital literacy.

indelible's Creator-Directed Allocation mechanism — which gives every creator agency over how revenue from their verified content is distributed — is an implementation of this principle at the economic layer. It is not merely a social entrepreneurship feature; it is a design choice that treats the creator as an agent with genuine decision-making authority over the downstream effects of their work, rather than as a data source whose content generates value for a platform. This is the difference between a system that extracts value from creators and a system that extends their agency.

**Design implication:** The Creator-Directed Allocation mechanism should be designed so that the allocation decision is made at the moment of capture or shortly after — not buried in settings, not defaulted to a platform-serving option, and not designed to make the socially responsible choice harder than the default. The Cannes Declaration's demand for "straightforward exit routes" and against "dependency-by-design" applies here as a demand for allocation choices that are genuinely legible and genuinely consequential.

### 6. The Technology Diplomacy Dimension

Both declarations call for a new form of technology diplomacy — technically literate, values-aware, capable of convening states, companies, academia, and civil society in the same room. The Rome Declaration proposes a European Technology Diplomacy Agency. The Cannes Declaration calls for a global compact on red lines for AI supply chains, standards, risks, and influence operations across borders by design.

indelible's pursuit of C2PA observer status and its engagement with the NSA/ASD/ACSC/CCCS/NCSC joint publication on content credentials places it precisely in this space. The standards bodies that are establishing the technical infrastructure for content provenance are the technology diplomacy layer that the declarations are calling for. indelible's participation in these bodies — as a builder of infrastructure that implements the values the declarations articulate — is not peripheral to the mission; it is the mission at the policy layer.

**Design implication:** The C2PA observer status pursuit and the S.3563 DoD roadmap process are not just grant-application credibility builders. They are the specific institutional mechanisms through which indelible can participate in the technology diplomacy the declarations call for. This should be treated as a strategic priority in its own right, not as a downstream consequence of commercial success.

---

## Part IV: What the Declarations Demand of indelible's Design — A Summary

The following table distills the design requirements that emerge from reading both declarations against indelible's current architecture and roadmap.

| Declaration Principle | indelible Design Requirement | Current Status |
|---|---|---|
| Transparent and traceable practices | Hardware attestation + on-chain metadata = traceable chain of custody | Operational |
| Anti-concentration / alternative networks of power | Decentralised storage (Walrus) + public ledger (Sui) + non-custodial identity (zkLogin) | Operational |
| User control and sovereignty | Seal encryption / Sovereign Mode | In progress |
| No dependency-by-design | Capture flow must have no dark patterns; deletion must be as frictionless as capture | Requires design validation |
| Creator agency over downstream value | Creator-Directed Allocation mechanism | Designed; requires implementation |
| Honest positioning — no solutionist overclaiming | All public communications must be precise about what is and is not proven | Ongoing discipline |
| Public infrastructure / free verification | Public verification portal — free, always | Requires design and validation |
| Technology diplomacy participation | C2PA observer status; S.3563 DoD roadmap engagement | Planned Q2 2026 |
| Cognitive autonomy preservation | BlobMark and verification portal must maximise creator's legible understanding of their record | Requires design validation |

---

## Part V: The Deeper Insight

There is a reading of both declarations that goes beyond their specific policy demands and speaks directly to what indelible is trying to build at the level of first principles.

Both declarations are, at their core, about the relationship between **reality** and **power**. The Rome Declaration identifies the degradation of shared reality — through misinformation, deepfakes, and alternate reality fabrications — as a threat to the social cohesion that democracy requires. The Cannes Declaration identifies the privatisation of the infrastructure through which individuals form their understanding of reality — through conversational AI systems that shape beliefs, preferences, and decisions — as a threat to cognitive autonomy and democratic self-governance.

indelible's mission — "the protocol for reality in the age of AI" — is a direct response to both threats. It is not a content moderation system. It is not a fact-checking service. It is infrastructure for establishing the provenance of reality at the moment of capture, so that the relationship between a piece of content and the moment it represents cannot be severed by any actor with an interest in severing it.

The declarations would recognise this as a necessary but not sufficient condition for the world they are trying to build. Necessary, because without the ability to establish the provenance of reality, the conditions for shared deliberation — the foundation of democratic life — cannot be maintained. Not sufficient, because the infrastructure of provenance must itself be designed in accordance with the values of sovereignty, anti-concentration, and cognitive autonomy that the declarations articulate.

The design challenge for indelible is to be both. The technology must work. And it must be designed so that the values it embodies are load-bearing — not decorative, not marketing language, but structural constraints that determine what the system can and cannot be used for, who controls it, and who benefits from it.

---

## References

[1] Re-Imagine Europa. "The Rome Declaration on Media Ecology and Technology Diplomacy." February 7, 2023. https://re-imagine.eu/the-rome-declaration-on-media-ecology-and-technology-diplomacy

[2] DataEthics.eu / IFDaD / WAICF. "Cannes Declaration on the Sovereignty of Mind." February 12, 2026. https://dataethics.eu/wp-content/uploads/2026/02/Cannes-Declaration-Clean-Version_2026_02_13.pdf
