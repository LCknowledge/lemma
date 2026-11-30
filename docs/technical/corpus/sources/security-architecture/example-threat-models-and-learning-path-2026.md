---
node: example-threat-models-and-learning-path-2026
cluster: security-architecture
themes: [threat-models, privacy]
status: analyzed
title: "Two public threat models that pair plain language with depth (1Password's Security Design white paper; the Tor design paper's threat model, 2004), and the open texts, courses and practice environments for a learning path"
author: "1Password (AgileBits); Dingledine, R., Mathewson, N. and Syverson, P.; Anderson, R.; Shostack, A.; MIT OpenCourseWare; PortSwigger; OWASP; OverTheWire; NIST NICE"
url: https://1passwordstatic.com/files/security/1password-white-paper.pdf
source_type: report
date_published: "1Password white paper PDF modified 10 December 2024; Tor design paper 2004; the others current at capture"
date_captured: 2026-11-30
epistemic_status: "**Primary:** *1Password Security Design* white paper, 62 pages (sha256 prefix ae067b8d9ca04221), read at its key features, principles, the Emergency Kit passage and its *dangerous bend* convention; **its appendix *Beware of the Leopard* was not located in the extracted text and was not read**; the Tor design paper (03e42dd79d92a173), read at section 3.1, Threat Model, opening. **Learning resources, each read at its own description only:** Anderson's *Security Engineering* third-edition page (eb4eea4b7270b8ac); Shostack's book page for *Threat Modeling: Designing for Security in an AI World*, 2nd edition (e2bc679264e87ba6; publication date not read); MIT OpenCourseWare 6.858, Computer Systems Security, Fall 2014 (c7fa96a20ddcce18); PortSwigger's Web Security Academy (8d23945366dc8634); OWASP Juice Shop (297b4e756f5c7253); OverTheWire (a2b1287728f9006c); NIST's NICE Framework Resource Center (378280b21b464f45). **picoCTF returned HTTP 403.** **The ordering of the learning path is R1's**, not any source's; no source read evaluates these resources. Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 6: one or two well-written public threat models, and a learning path for the Steward."
parents: [threat-modeling-methods-2026]
children: []
cite_authors: "1Password"
cite_year: 2024
cite_title: "1Password security design"
cite_publisher: "AgileBits"
cite_url: "https://1passwordstatic.com/files/security/1password-white-paper.pdf"
cite_type: report
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Examples to learn from, and a path to fluency

## Summary

**Two public threat models show the pairing CoBuild asked for.** **1Password's white paper** states its design principles, says plainly where it has not met them, collects those shortfalls in an appendix, and **marks its deep technical sections so a general reader can skip them**; it also states what the company cannot do (recover or reset a password) and why that is deliberate. **The Tor design paper** states, in a few sentences, which adversary it defends against and which it does not: not a global passive observer, but one who sees some traffic and controls some relays. **For learning, open resources exist at every stage**: Anderson's *Security Engineering* (chapters free), Shostack's threat modeling book, MIT's computer systems security course, PortSwigger's free Web Security Academy, OWASP Juice Shop (a deliberately insecure application), OverTheWire's wargames, and NIST's NICE Framework for naming roles and skills.

## Key claims (with quotes)

**1. 1Password admits its gaps.** *"we haven’t been able to deny ourselves the knowledge of when you use 1Password in contrast to Principle 1; some finer grained access control features are enforced by server or client policy instead of cryptographically"*. *"We do attempt to be clear about these and other issues as they come up and will collect them in the appendix in “Beware of the Leopard.”"*

**2. Plain language with marked depth.** *"some sections will be marked as a dangerous bend. Most of the text should flow reasonably well if you choose to ignore said sections."* *"Principle 5: Know your tools We must understand what security properties a tool has and doesn’t have so we use the correct tool the right way for a particular task."*

**3. Denying itself a capability.** *"AgileBits has no ability to decrypt your or your team’s data, nor do we have the ability to recover or reset passwords."* *"We therefore deny ourselves this capability."*

**4. Tor names its adversary.** *"A global passive adversary is the most commonly assumed threat when analyzing theoretical anonymity designs. But like all practical low-latency systems, Tor does not protect against such a strong adversary."*

**5. Learning resources, in their own words.** Anderson: *"You can also download the chapters for free here"*. PortSwigger: *"Free, online web security training from the creators of Burp Suite"*. Juice Shop: *"Probably the most modern and sophisticated insecure web application for security trainings, awareness demos and CTFs."* OverTheWire: *"The wargames offered by the OverTheWire community can help you to learn and practice security concepts in the form of fun-filled games."* NICE: *"The NICE Framework establishes a common language that describes cybersecurity work and the knowledge and skills needed to complete that work."*

## Relevance to indelible

- **A model for CoBuild's own document**: principles first, then what the system does, what it deliberately cannot do (claim 3 is the Steward's "unreadable except by contract" in another product's words), **a named adversary and a named non-goal** (claim 4), and an honest list of gaps (claim 1), with technical sections marked (claim 2).
- **A learning path, as R1's ordering** (no source ranks these): (1) Shostack's threat modeling book and the Manifesto ([[threat-modeling-methods-2026]]), to start threat modeling at once; (2) Anderson's *Security Engineering*, chapters 1 to 6 (opponents, psychology, protocols, cryptography, access control); (3) PortSwigger's Academy with Juice Shop for web attacks hands-on; (4) MIT 6.858's lectures for systems depth; (5) OverTheWire's wargames for the command line and exploitation; (6) the NICE Framework to name which role the Steward is growing into. **No source read measures how long each takes.**
