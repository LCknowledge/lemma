---
node: threat-modeling-methods-2026
cluster: security-architecture
themes: [threat-models, privacy]
status: analyzed
title: "Threat modeling methods from their own sources: the Threat Modeling Manifesto's four questions, OWASP's method chooser, STRIDE (Microsoft), LINDDUN (KU Leuven), attack trees (Schneier 1999), PASTA (UcedaVélez 2012), MITRE ATT&CK and MITRE D3FEND"
author: "Threat Modeling Manifesto working group; OWASP Cheat Sheet Series; Microsoft; LINDDUN team (KU Leuven); Schneier, B.; UcedaVélez, T.; MITRE"
url: https://www.threatmodelingmanifesto.org/
source_type: org-site
date_published: "Schneier 1999-12; PASTA deck 2012 (OWASP AppSec EU); the Manifesto page undated (it lists talks from 2020); the others current at capture"
date_captured: 2026-11-28
epistemic_status: "**Primary, each read at its defining passages, not end to end:** the Threat Modeling Manifesto (sha256 prefix 9ff3837689c36fd5; definition, four questions, values and principles read in full); OWASP's *Threat Modeling Cheat Sheet* from its repository (5102d1557d58fdc1; threat identification, technique choice and responses read in full); Microsoft Learn's *Threat Modeling Tool threats* page (16e191f458394bc8; its STRIDE introduction); linddun.org (dd25803ec360b708; home page); Schneier, *Attack Trees*, Dr. Dobb's Journal, December 1999, from schneier.com (6bec6d55b982b18e; opening section); UcedaVélez's PASTA slides, OWASP AppSec EU 2012 (92f78b709f3a1b63; stage titles; **PASTA's full method is in a commercial book, not read**); MITRE ATT&CK's FAQ (317e6a1fc8566c91; *What is ATT&CK* and its origin); MITRE D3FEND's About page (c5e60b2af445b54f, read in full). **The SEI's comparison of methods, cited by OWASP, not read.** Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 6: what each threat-modeling method is for, and which a small organization should use."
parents: []
children: []
cite_authors: "Threat Modeling Manifesto Working Group"
cite_title: "Threat modeling manifesto"
cite_container: "Threat Modeling Manifesto"
cite_url: "https://www.threatmodelingmanifesto.org/"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Threat modeling: four questions, and a method for each kind of question

## Summary

**Threat modeling is analyzing a representation of a system for security and privacy concerns, organized by four questions**: what are we working on, what can go wrong, what are we going to do about it, did we do a good enough job. **The methods answer the second question from different angles**: STRIDE for a technical design (six threat categories, each the violation of a property); **LINDDUN for privacy harms STRIDE does not cover**, with a lean card-based variant (GO) for teams; attack trees for one high-value attacker goal; PASTA for linking business objectives to application threats in seven stages; **ATT&CK and D3FEND are not modeling methods but knowledge bases**, of observed adversary behavior and of countermeasures, used to inform and check a model. **OWASP's own advice: start with STRIDE, add a technique only when the scope needs it, and say why.** On R1's reading, for a small organization holding personal and community data that means **STRIDE plus LINDDUN GO, run in short sessions as the design changes**, with attack trees for the two or three outcomes that would end the organization.

## Key claims (with quotes)

**1. Definition and the four questions.** *"Threat modeling is analyzing representations of a system to highlight concerns about security and privacy characteristics."* *"What are we working on? What can go wrong? What are we going to do about it? Did we do a good enough job?"*

**2. Values.** *"A culture of finding and fixing design issues over checkbox compliance. People and collaboration over processes, methodologies, and tools."* *"Doing threat modeling over talking about it. Continuous refinement over a single delivery."*

**3. Early, frequent and scoped.** *"The best use of threat modeling is to improve the security and privacy of a system through early and frequent analysis."* It *"must align with an organization’s development practices and follow design changes in iterations that are each scoped to manageable portions of the system."*

**4. STRIDE.** *"STRIDE groups threats into one of six general prompts"*; *"Each STRIDE threat may be considered a violation of a desirable security attribute"* (spoofing against authentication, tampering against integrity, repudiation against accounting, information disclosure against confidentiality, denial of service against availability, elevation of privilege against authorization). Microsoft *"uses the STRIDE model, which categorizes different types of threats and simplifies the overall security conversations."*

**5. OWASP's chooser.** *"Start with STRIDE for a technical design, and select another technique when the scope requires a different view."* For privacy, LINDDUN applies *"privacy-specific prompts that are not fully represented by STRIDE's security properties."* For attack trees: *"Start with the attacker's goal and decompose the alternative or required paths to reach it."* For PASTA: *"Connect business objectives and technical requirements to application threats."* *"Do not add techniques only to make the model appear comprehensive. State why each technique fits the scope and record any concerns it does not address."*

**6. Responses.** OWASP lists Shostack's four: mitigate, eliminate, transfer, accept; *"Each threat identified earlier must have a response."*

**7. LINDDUN.** *"LINDDUN is a recognized privacy threat modeling framework, developed by privacy experts at KU Leuven."* *"LINDDUN GO takes on a lean, cross-team approach in finding privacy issues."*

**8. Attack trees.** *"Basically, you represent attacks against a system in a tree structure, with the goal as the root node and different ways of achieving that goal as leaf nodes."*

**9. PASTA.** *"Process for Attack Simulation & Threat Analysis"*, a *"Risk or asset based approach; great for business integration"* in *"7 stages building up to impact"*.

**10. ATT&CK is a knowledge base of behavior.** *"ATT&CK is a knowledge base of cyber adversary behavior and taxonomy for adversarial actions across their lifecycle."* It began in 2013 *"to document common tactics, techniques, and procedures (TTPs) that advanced persistent threats use against Windows enterprise networks."*

**11. D3FEND is a knowledge graph of countermeasures.** It exists because *"practitioners know not only what threats a capability claims to address, but specifically how those threats are addressed from an engineering perspective"*; *"the graph supports queries that can inferentially map cybersecurity countermeasures to offensive tactics, techniques, and procedures."* *"This research was funded by the Cybersecurity Directorate of the National Security Agency"*.

## Relevance to indelible

- **For CoBuild's second iteration**: the four questions are the document's skeleton; STRIDE per component and data flow; LINDDUN GO for every flow of member or community data (consent, linking, identifying, unawareness are the PC-64 risks); attack trees for a few existential goals (treasury emptied, consent records forged, community data exposed). ATT&CK and D3FEND are reference shelves for later, written for enterprise defenders.
- **A threat model is a record that ages** (claims 2 and 3): kept with the design, revised at each change.
