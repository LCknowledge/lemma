---
node: philippe-unclonable-neutron-sensor-2020
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, trust-in-function-not-org, anchor-vs-reach]
status: analyzed
title: "A physical unclonable neutron sensor for nuclear arms control inspections (Philippe and d'Errico, Scientific Reports 2020): a sensor whose readout electronics are supplied by the adversary, and the only demonstrated system in this corpus that addresses our structural problem head on"
author: "Sébastien Philippe (Program on Science and Global Security, Princeton University) and Francesco d'Errico (University of Pisa, INFN, and Yale University)"
url: https://doi.org/10.1038/s41598-020-77459-3
source_type: paper
date_published: 2020-11-26
date_captured: 2026-09-11
epistemic_status: "**primary, peer-reviewed, open access, READ IN FULL.** Downloaded from Nature's own PDF endpoint (2,248,984 bytes), extracted with pdftotext -layout at 6,696 words. **Read directly and in full: the abstract, the introduction and its threat-model framing, the sensor design and measurement protocol, the security considerations section with its cloning and simulation cost analysis, and the discussion.** ⚠ **Figures were not viewed**, and the experimental characterization results are taken from their numeric statements in the body text. ⚠ **The companion 2018 work by Philippe et al. on a physical zero-knowledge proof for warhead verification, named in tracker item PC-27 alongside this paper, was NOT read and is not cited here.**"
relevance: "the first system in this corpus whose trust model matches ours structurally rather than by analogy: the readout electronics may be supplied by the untrusted party. It also demonstrates in fabricated hardware the exact framing claim law permits for the sensor research, that two processes become one."
parents: [ruhrmair-secret-free-security-2022, pappu-physical-one-way-functions-2002, remote-inspection-adversary-controlled-environments-2023]
children: [philippe-warhead-zk-proof-2018, glaser-barak-goldston-warhead-zk-2012]
cite_authors: Philippe, S., & d'Errico, F.
cite_year: 2020
cite_title: A physical unclonable neutron sensor for nuclear arms control inspections
cite_container: Scientific Reports
cite_publisher: Nature Portfolio
cite_volume: 10
cite_pages: "20605"
cite_doi: 10.1038/s41598-020-77459-3
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# A physical unclonable neutron sensor for nuclear arms control inspections

## Summary

**A sensor with no electronics in it at all.** Superheated fluorocarbon droplets and glass microspheres suspended in a gel. Neutrons above a threshold energy vaporize droplets into bubbles, permanently displacing scattering centers, which permanently changes how coherent light travels through the medium. **The medium is simultaneously an optical PUF and a neutron detector, and those two functions are the same function.**

**The application is a nuclear arms-control inspection**: State B wants to verify that State A's facility contains no fissile material, at a site A controls, with no shared root of trust and enormous stakes.

⭐⭐⭐ **Read for one sentence above all: the readout electronics do not have to be trusted and may be provided by the inspected party.** **That is the only structural answer in this corpus to the problem that the subject owns the device.**

## Key claims (with quotes)

### 1. ⭐⭐⭐ Escalation 20's argument, third independent instance, 2020

> *"Classical sensor security relies on cryptographic algorithms executed on trusted hardware. This approach has significant shortcomings, however. Hardware can be manipulated, including below transistor level, and cryptographic keys are at risk of extraction attacks. A further weakness is that sensor media themselves are assumed to be trusted, and any authentication and encryption is done ex situ and a posteriori."*

**And the sharper form:** *"even when complete access to a sensor electronic hardware is provided, the presence of embedded malicious functionalities, known as hardware trojans, cannot be completely ruled out."*

**Full physical access does not establish trustworthiness.** That is a stronger statement than Buchanan's, made six years earlier, about a different attack surface.

### 2. The threat model, and it names our condition exactly

> *"Attackers are states with virtually unlimited resources and access to state-of-the-art technologies, **no common roots of trust exist between the participants**, only agreed upon information can be revealed, and the stakes are unusually high."*

**They then say the case generalizes:** *"designing secure sensors for arms control verification is not fundamentally different than for sensitive consumer or industrial applications."*

### 3. 🚨🚨 The sentence that matters most to us

> *"An important advantage of this approach is that **the electronic equipment for reading out the sensor media (and for communicating its responses) does not need to be trusted by the inspector and can be provided by the host.** Instead, the unclonability, uniqueness, complexity, and verifiability of the sensor alone suffice as trust anchor and for establishing security."*

**The host is the party being inspected. The adversary supplies the reader.**

### 4. ⭐⭐ Two processes become one, demonstrated

> *"Our approach is new with respect to other applications of PUFs to sensors in the sense that **the strong PUF and sensing properties of our non-electronic media are inseparable and indistinguishable.**"*

And in the discussion: *"The complex unclonable and hard-to-predict outputs of the sensor **automatically authenticate any measured values, avoiding the need for any cryptographic post-processing**."*

### 5. Verifying the absence of a trojan by having no electronics

> *"The fully-characterizable, non-electronic nature of the sensor provides a way to verify the absence of malicious functionalities."*

**The inspected party's own requirement is served by the same property:** B must demonstrate to A that B's sensors have no hidden or remotely actionable capabilities. **A passive gel cannot have a backdoor.**

### 6. The security numbers

**Cloning.** Up to **10^8 scatterers per cm³**. High-resolution 3D scans are obtainable by micro- or nano-CT or MRI, but manufacturing a clone is another matter: emulsifying a metastable superheated liquid is stochastic and has *"no known equivalent in 3D precision manufacturing and printing."* **"Each sensor is thus unique and impossible to reproduce exactly even by the original manufacturer."**

**Simulation.** Even assuming the 3D structure is perfectly known, prior estimates put emulation of a 1 cm³ optical PUF at **~10^26 operations**, which at exascale is **"about 3 years per cm³ of sensor media to simulate the response of a given challenge."** Against a protocol that needs answers in **"a few seconds."**

⚠ **Machine learning, and this is the claim that has aged.** *"To the best of our knowledge, however, no such attack has yet been successfully demonstrated against optical PUFs."* They flag transmission-matrix measurement and deep learning as *"an interesting avenue for developing modeling attacks"*, currently bounded by the optical memory effect.

### 7. The protocol, and the registrar inside it

Verification uses *"a list of challenge-response pairs collected during the PUF's **private enrollment stage on B's side**"*, compared during the measurement phase. **The inspector manufactures the medium, enrolls it privately, keeps the CRP list, and later checks responses against it.**

The logic of the measurement is elegantly negative: *"as long as the light scattering behavior of the sensor does not change, one can rule out its exposure to neutrons with energy above E_th."*

## Relevance to indelible

**All analysis in this section is 1G's.**

### 🚨🚨 This is the first demonstrated system whose trust model matches ours

**Every other mechanism in this cluster fails on the same point and it is always the same point.** Vronicle scopes out the malicious operator's physical access. Valente and Cárdenas need a verifier-controlled display in the scene. Rührmair's UNO scheme needs *"a trusted, external, mass-producible measurement apparatus on site."* **In our case the measurement apparatus is the claimant's own phone.**

⭐⭐⭐ **This paper says the reader can be the adversary's.** The trust anchor is moved entirely into a physical medium that the adversary cannot clone, cannot simulate in useful time, and cannot substitute. **That is a genuine structural answer and it is the first one.**

### ⚠ And the three reasons it does not simply transfer, stated before anyone asks

**One: the registrar is still there, and it is private.** B enrolls the medium and holds the CRP list. **That is a secret database operated by the verifier**, which is exactly the structure [[ruhrmair-secret-free-security-2022]] identifies as the thing SIMPLs remove and Complex PUFs do not. **A carrier holding a private CRP list per insured asset is an operational commitment we do not currently make anywhere.**

**Two: the medium must be manufactured and supplied by the verifier.** In arms control, B builds the sensor and installs it at A's site. ⚠ **Translated: the carrier would have to supply a physical unclonable object to the policyholder, in advance.** **That is plausible for a tagged asset, a vehicle, a serialized component or a monitored installation, and it is not plausible for a policyholder photographing storm damage to their own roof.**

**Three: it is non-electronic, and we need a digital file.** The medium records a physical event; the digital record is produced downstream by untrusted electronics. **That is fine for a yes-or-no neutron question and it does not obviously extend to producing a trustworthy image.** ⚠ **No artifact may imply this demonstrates trustworthy imaging. It demonstrates a trustworthy binary measurement.**

### ⭐⭐ It supplies an existence proof for claim law's own framing

**Claim law states that when describing the sensor research, the claim is that two processes become one, never that hardware proves reality.** ⭐ **This paper is a peer-reviewed, fabricated demonstration of exactly that, in a different sensing modality, and it uses almost our words: the PUF and sensing properties are "inseparable and indistinguishable."**

**That is worth having.** It means the framing our honesty floor already requires is not a rhetorical hedge; **it names a real design category with hardware behind it.** ⚠ **It does not license any claim about our own system, which has none of this.**

### ⚠ It is a UNO, and two nodes have now described the same object from opposite ends

**Rührmair's Unique Object is unclonable with respect to measurement by a standardized apparatus even when its properties are published, with the price being a measurement apparatus on site.** **This is that, with the apparatus explicitly untrusted and the measured property being the sensing result itself.** **Rührmair's §7.3 cites nuclear weapons inspections as the frontier application; this is the paper he is pointing at.**

⭐ **So the UNO line and the arms-control line are one line, and the corpus should stop treating them as two.**

### ⚠ A claim in this paper has aged, and we hold the source that aged it

**They state in 2020 that no machine-learning modeling attack had been successfully demonstrated against optical PUFs.** ⚠ **[[remote-inspection-adversary-controlled-environments-2023]], which this corpus already holds and which has Philippe himself among its authors, runs the machine-learning attack against its own system and publishes the scaling law.** **Roughly 11,000,000 challenge-response pairs against a 20-mirror system, about 50 days at their measured rate.**

**Two things follow.** **The 2020 "not yet demonstrated" must never be quoted as current**, and **the right citation for the ML-attack question is the 2023 paper, not this one.** ⭐ **It is also a good sign about the research community: the same author later attacked his own construction and published the result.**

### What this does not touch

**The anchor tier is untouched.** And ⚠ **nothing here addresses scene authenticity.** A neutron sensor answers whether neutrons arrived. **It says nothing about what a camera was pointed at, and the analog hole is unmoved.**

## Open questions

1. ⭐⭐ **Is there a version of this where the unclonable medium is in the SCENE rather than in the sensor?** That is the UNO-as-scene-object question, and it is the only route seen so far that could work with a phone the claimant owns. ⚠ **Asking it is a design act, so it is left as a question** per the standing method ruling.
2. **What would a public-enrollment variant cost?** The private CRP list is the weak structural point for us. **[[ruhrmair-secret-free-security-2022]] says SIMPLs remove exactly this; nobody has combined a SIMPL with a sensing medium.**
3. **What is the shelf life and drift of the medium?** Superheated droplets are metastable by construction. ⚠ **Not stated in what was read, and it is the same wear-and-tear question Pappu raises.**
4. **What did the 2018 warhead zero-knowledge paper establish?** Named in PC-27 and not read. **It is the protocol half of this hardware.**

## Child links to follow

- **philippe-warhead-zk-proof-2018**, Philippe et al., *A physical zero-knowledge proof and unclonable sensors for nuclear warhead verification*. Named in PC-27, not read. Forward reference: spawned but unwritten.
- **glaser-barak-goldston-warhead-zk-2012**, already queued as PC-38 with the version ambiguity noted there.
