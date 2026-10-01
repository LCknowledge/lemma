---
node: ruhrmair-secret-free-security-2022
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, hardware-tee, verification-rnd, unforgeability-vs-surveillance]
status: analyzed
title: "Secret-free security: a survey and tutorial (Rührmair, J. Cryptographic Engineering 2022), read with its earlier concept paper Towards Secret-Free Security (ASHES 2020 / IACR ePrint 2019/388): the named research programme under the whole virtual-proofs line, and the primitive that turns a secret enrollment registry into an authenticated public record"
author: "Ulrich Rührmair (LMU München and University of Connecticut)"
url: https://doi.org/10.1007/s13389-021-00283-6
source_type: paper
date_published: 2022-01-24
date_captured: 2026-09-11
epistemic_status: "**primary, peer-reviewed, open access, BOTH SOURCES READ IN FULL.** The 2022 survey was downloaded as the publisher open-access PDF via the German National Library mirror (d-nb.info/1258706695/34, 1,224,803 bytes) and the 2019 concept paper from IACR ePrint (eprint.iacr.org/2019/388.pdf, 262,437 bytes); both extracted locally with pdftotext -layout at 21,384 and 15,287 words. **Read directly and in full: the taxonomy of secrets, Section 3 on secrets in SRAM and XOR Arbiter PUF identification, Sections 4 to 6 defining Complex PUFs, SIMPLs/PPUFs and UNOs with their identification and tagging schemes, Section 7 including 7.3 on secret-free sensing and virtual proofs of reality, and Section 8 on limits, the unclonability distinction and future work.** **Extended 11 September while working PC-42: Definition 14 (Standard Measurement Apparatuses), Definition 15 (Unique Objects) and its CloneGame, and Section 6.2 on UNO implementation and history, all now read line by line.** ⚠ **Table 1 of the 2022 survey did not survive PDF text extraction and its contents are NOT asserted here.** The equivalent Table I of the 2019 concept paper did extract and is used instead, with that substitution stated in Key claims. ⚠ **Version distinction checked programmatically rather than by impression, per the standing rule: these are two different papers.** The 2019/2020 work is self-described as a concept paper; the 2022 work is a survey and tutorial, is longer, and adds the secret-free sensing treatment. The ACM version (10.1145/3411504.3421220, titled with a SoK prefix) was NOT opened; the ePrint preprint was."
relevance: "the named research programme that the entire virtual-proofs and sensor-roots line sits inside, and the single most load-bearing item in the cluster because it is the only source that addresses the registrar problem head on. It supplies a formal adversary model that matches ours better than anything else in the corpus, and it forecloses one tempting overclaim about escalation 20."
parents: [ruhrmair-virtual-proofs-of-reality, ruhrmair-vp-physical-implementation-2015, fisch-freund-naor-physical-zk-2014]
children: [pappu-physical-one-way-functions-2002, cis-puf-sorting-attacks, brzuska-pufs-universal-composition-2011, philippe-unclonable-neutron-sensor-2020]
cite_authors: Rührmair, U.
cite_year: 2022
cite_title: "Secret-free security: a survey and tutorial"
cite_container: Journal of Cryptographic Engineering
cite_publisher: Springer
cite_pages: 387-412
cite_doi: 10.1007/s13389-021-00283-6
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Secret-free security: a survey and tutorial

## Summary

**A survey and tutorial defining a research programme: hardware that contains no security-critical information at all, rather than hardware whose secrets are merely hard to extract.** Rührmair's framing is that classical keys, meaning secret keys stored permanently in digital form in nonvolatile memory, are an obvious attack target, and that physical unclonable functions were introduced to remove them. **His central and uncomfortable point is that standard PUFs did not finish the job.** SRAM PUFs and Arbiter PUFs still contain secrets deeper in their physical structure, namely the manufacturing variations and signal delays that determine their behavior, and most of those have already been extracted in practice.

**A second generation of primitives is claimed to close the gap: Complex PUFs, SIMPLs (equivalently Public PUFs), and Unique Objects (UNOs).** The promise, stated in the abstract, is hardware where *"adversaries could hypothetically be allowed to inspect every bit and every atom, and learn any information present in any form in the system, without being able to break security."*

**Read here for one reason above all others: Section 7.3 is the only treatment in this corpus of what a secret-free sensor would require, and it answers the registrar question that Fisch, Freund and Naor left closed.**

## Key claims (with quotes)

### 1. The ladder, and standard PUFs sit lower on it than the field's own vocabulary implies

The progression is **classically key-free, then key-free, then secret-free**, each strictly stronger than the last. In the SRAM PUF identification analysis, the prover's hardware is free of classical keys but still holds, in Rührmair's taxonomy, volatile digital secrets, transient digital secrets, and **"permanent, nonvolatile physical secrets: Namely the physical manufacturing variations that determine the power-up states of the SRAM cells."**

⚠ **This is the finding that lands on our own candidate construction.** Manufacturing variation is a permanent nonvolatile physical secret by this taxonomy, and manufacturing variation is exactly what a CMOS image sensor PUF harvests.

### 2. Unclonability and secret-freeness are different properties, and the difference is where our cluster sits

Section 8.3 is explicit. Secret-free implies unclonable; **unclonable does not imply secret-free.** *"A practically secure, i.e., digitally and physically unclonable PUF, may still contain secrets."*

He then names the two reasons a PUF-like primitive can be practically secure: **"(i) The primitive contains no secrets at all. (ii) The primitive does contain secrets, but these are infeasible to extract in practice."** And: *"While the PUF-literature has largely focused on case (ii) in the past, we would like to put forward in this paper that realizing case (i) seems, first of all, realistically possible."*

### 3. SIMPLs, and the sentence that changes the registrar problem

A SIMPL ("SIMulation Possible, but Laborious"), equivalently a Public PUF, has **a publicly known description Des(S)** of its physical disorder and **a publicly known simulation algorithm SIM**, such that `Ri = SIM(Ci, Des(S))`, where simulation is detectably slower than physically measuring the real device.

**The operative sentence for our architecture:**

> *"We comment that all which Scheme 13 requires for remote identification is an authenticated, but public piece of information at the verifier. Intuitively, this appears as a minimal requirement: The verifier has to know at least something about the prover, otherwise the task of identification makes no sense and is ill-defined in the first place."*

**The hierarchy he draws around it:** public key cryptography removes secrets from the verifier but still needs a secret key at the prover; Complex PUFs remove secrets at the prover but leave digital secrets at the verifier; **"SIMPLs combine the best of both worlds: They remove secrets from both parties, the prover and the verifier."**

### 4. The formal adversary model, and it is ours

**Definition 12, the FastPredGame.** The adversary is given the complete internal state CIS(S), the public description Des(S), the simulation algorithm SIM, and **physical access to the device for one year**, during which they *"may conduct physical measurements on S (including determination of CRPs), carry out computations (including machine learning attacks or pre-computations), and fabricate physical systems (including special simulation devices and attempted physical clones of S)."*

**This is a formal, bounded security game handing the adversary the hardware.** It is a materially stronger statement of the same adversary the 2014 concept paper described in prose, and it remains the only adversary model in this corpus that matches an insurance claimant who owns the phone.

### 5. The timing inequality, and the honest ceiling on it

Security holds as long as **tPred is at least 2·tLat + l·tMeas**, where tLat is one-way communication latency and tMeas the prover's measurement time. **The protocol is latency-bound by construction**, which places it structurally beside distance bounding.

⚠ **The ceiling is stated plainly and it is low.** Discussing why secret-free encryption fails, Rührmair notes it would need a tPred on the order of years or decades, whereas *"the implementation of Complex PUFs and SIMPLs/PPUFs currently is already highly challenging for medium values of tPred, which lie on the order of seconds or minutes."*

⚠ **A trap in the obvious optimization.** Pre-simulating challenge-response pairs to speed the verifier up *"unwantedly induces new secrets in the verifier's hardware, namely the pre-computed and stored CRPs. This makes the scheme no longer completely and permanently secret-free."*

### 6. Secret-free sensing, which is this cluster's subject, and it cuts both ways

Section 7.3 posits a primitive whose responses depend on an environmental variable, `Ri = F(Ci, CIS(P), EnvVar)`, so that its challenge-response pairs *"can prove the actual value of the environmental variable to remotely located parties."*

**For Complex PUFs the registrar burden gets worse, not better:** *"The verifier in the set-up phase first needs to collect a different CRP-list for each discrete value of the environmental variable within a certain range."* **A separate enrolled list per discrete value of the measured quantity.**

**For SIMPLs it is removed on both sides:** *"They can even be made secret-free for both the verifier and prover by using SIMPLs/PPUFs whose responses depend on the desired environmental variable."*

### 7. Maturity, stated by the source and consistent with what this cluster already holds

Virtual proofs with secret-free provers *"have already been demonstrated in experiment for (i) the destruction of a physical object, and for (ii) the spatial distance of two objects, using optical Complex PUFs in both cases. Also temperature sensors based on electrical PUFs have already been realized in practice."* Virtual-proof techniques *"have been suggested in nuclear weapons inspections."*

⚠ **And the qualification that matters, recovered from Table I of the 2019 concept paper because the 2022 survey's Table 1 did not extract.** The two virtual proofs that were actually demonstrated are listed as leaving **non-volatile physical secrets** at the prover: the temperature proof used XOR Bistable Ring PUFs, the distance proof used optical Complex PUFs. **Only the SIMPL and UNO rows reach secret-free.** **The secret-free virtual proof is proposed, not demonstrated.**

### 8. UNOs, the third primitive, and the one with the best deployment story

A Unique Object is unclonable with respect to measurement by a standardized apparatus **even when its measured properties are fully published.** *"UNOs therefore for the first time enforce real, physical cloning for adversaries. This can substantially enhance attack resilience, especially against adversaries who have no direct access to sophisticated fabrication equipment or clean rooms, such as standard consumers or small, non-state-funded hacker groups."*

⚠ **The price, stated by the source:** *"the presence of a trusted, external, mass-producible measurement apparatus on site, which can physically measure the UNOs."*

**Scheme 16, unforgeable item tags**, attaches the object plus its signed measured properties to an item of value. Its stated properties: *"it conveniently allows an offline verification of tags, without an online channel to a central authority. This preserves the privacy of verifiers, and also maintains the non-traceability of tagged items."* The item itself *"acts as a store-and-forward channel."* Only the manufacturer holds a key; **the tags and the testing devices, the two components existing in millions or billions of samples, are secret-free.**

### 9. What secret-freeness does not do, in the author's own scoping

Section 8.2 refuses the strong reading. Secret-free primitives rest on two unproven assumptions, the time gap and physical unclonability, and *"may potentially be attacked and broken by sophisticated adversaries in the future."* What they deliver is narrower: **"They can completely disable one (of many) attack vectors, namely physical and malware-based key extraction."**

### 10. The field names our exact gap as open work

Section 8.4, commercial future work: **"The development of CMOS-compatible Complex PUFs or SIMPLs/PPUFs; of secret-free sensors for physical variables beyond temperature."**

### 11. One concrete security margin, from the concept paper

For Pappu's optical PUF, allowing an adversary continuous measurement at roughly 100 CRPs per second, *"after one year of continuous CRP-measurements, a realistic adversary A still will only have obtained a fraction of 13.3% of all CRPs."*

## Relevance to indelible

**Everything in this section is 1G's analysis of the source, not the source's claims about us.**

### The overclaim this node forecloses, and it is the most important thing here

**Secret-free security does not answer escalation 20, and it would be very easy to say that it does.** Rührmair scopes the benefit himself: it disables *physical and malware-based key extraction.* **Key extraction was never Buchanan's attack.** His own words, already in this corpus, are that *"an attacker does not need the raw key material! As root, they can ask StrongBox to use these keys to sign whatever data they like."*

**That is an authorization failure, which the corpus already records under its precise name, a confused deputy attack.** Secret-freeness closes custody. It does not close authorization. **This is the same category error the corpus records Google making to PASAWG in November 2025**, when it rebutted the attestation critique by pointing out that keys cannot be extracted, which was true and not responsive. **No artifact, and no future design argument, may present secret-free hardware as a response to escalation 20.**

### The registrar problem changes class, and that is architecturally significant for us

Fisch, Freund and Naor closed the general escape on 11 September: there is no known method for converting an arbitrary physical zero-knowledge protocol into a public-setup one, because *"we do not know of any general analogous method for hashing physical messages."* **This source supplies the other half: for one specific primitive, public setup is native rather than converted.**

**A SIMPL needs only an authenticated public piece of information at the verifier.** **An authenticated public record with no server in the path is precisely the object our architecture already produces.** So the registrar does not disappear, but it stops being a secret database somebody must operate and becomes a public record anyone can mirror, which is the distinction claim law already draws when it says an assertion can be revoked by whoever made it while a record can only be lost.

⚠ **Three things must travel with that observation or it becomes an overclaim.** No SIMPL has been built into an image sensor, or into any camera. Achievable tPred is seconds to minutes and that is described as highly challenging. And the pre-simulation optimization reintroduces secrets, so a naive performance fix undoes the property.

### Our candidate construction is case (ii), not case (i)

**By this taxonomy, Cao's CMOS image sensor PUF is a standard PUF containing a permanent nonvolatile physical secret**, namely the fixed-pattern noise arising from manufacturing variation. Its security rests on that secret being infeasible to extract, which is exactly the assumption **PC-35's sorting-attack paper attacks directly.** This does not retire the construction; it locates it, and it means the CIS PUF inherits the whole modelling-attack literature rather than standing outside it. **Rührmair's own future-work list treats a CMOS-compatible Complex PUF or SIMPL as an open goal, which is a reasonable reading of the gap between what Cao built and what this programme wants.**

### The covert-adversary constraint is narrower than it looked, and this partitions PC-39

**PC-39 records that the PhysicalZK framework protects only against adversaries who avoid being caught, and that an insurance claimant is by definition already willing to be caught doing something.** That constraint is a property of the Fisch, Freund and Naor framework.

**The UNO security argument does not appear to depend on covertness at all.** It rests on the adversary being unable to fabricate a physical clone, and Rührmair aims it explicitly at *"standard consumers or small, non-state-funded hacker groups."* **A claimant who does not mind being caught still cannot operate a clean room.** If that reading holds, PC-39 gates one literature in this cluster rather than the whole direction, and it should be split accordingly.

✅ **CONFIRMED against the formalism, 11 September 2026, working tracker item PC-42.** **Definition 15's CloneGame contains no covertness assumption of any kind.** The adversary **is handed the object O, the measurement apparatus M, and the complete internal state of both**, may **destroy or alter the original**, gets **one year**, and is *"only being limited in his actions by his technological capabilities and equipment."* **To win, they must output two physical objects whose measured properties match.**

⭐ **And Rührmair names the asymmetry the whole primitive rests on:** *"the existence of UNOs is motivated by the fundamental and well-known **asymmetry between measuring and fabricating** a physical object with a given precision. Measuring is both more accurate and more cost effective, in 2D as well as in 3D."* **He adds that "no other known primitive exploits this asymmetry more directly than UNOs, since their attack model in Definition 15 forces the adversary to physically clone the UNO itself."**

🚨 **So the answer is yes: UNO security survives an adversary who does not care about being caught.** **It rests on fabrication infeasibility and on nothing else.** ⚠ **The covert-adversary limit is a property of the Fisch, Freund and Naor PhysicalZK framework, not of the UNO line.**

⚠⚠ **This does NOT split PC-39, and must not be used to.** **The C.I.C. ruled on 11 September that the threat model is mapped across many adversarial models before anything is partitioned, and that ruling stands over this finding.** **What is established here is one fact about one definition.**

### Two deployment situations this source separates, NOT a taxonomy

🚨 **Read the constraint before the content.** An earlier version of this section named these two situations **Structure A** and **Structure B** and presented them as a partition that mechanisms could be labeled against. ⚠ **The C.I.C. ruled on 11 September 2026 that this is premature and it is withdrawn as a framework.** The threat model has to be **mapped fully across many adversarial models first**, it will very likely **not land in a two-way split**, and **we do not label against a precedent that has not been constructed and validated formally.** The notion was called wise and is expected to be returned to; **it is not adopted, it has no standing, and no other node, tracker row or artifact may label against it.**

**What survives is the observation itself, stated as an observation.** This source draws a sharp practical line between two deployment situations, and the line is the source's own rather than ours, because it follows directly from where each primitive puts its trust.

**Where the party supplying the image benefits from the decision and holds the device.** The insurance claimant, the offset operator, the shipper photographing their own container. ⚠ **The UNO scheme fails here on its own stated terms**, because it requires *"a trusted, external, mass-producible measurement apparatus on site"* and here the measurement apparatus is the untrusted party's own phone. **SIMPL-based sensing is the only candidate in this paper that survives that situation**, and it is undemonstrated.

**Where the measuring instrument is operated by someone other than the party who benefits.** A fixed monitoring installation, a supply-chain checkpoint, a warehouse scanner, an inspection regime. **A trusted measurement apparatus on site is an ordinary assumption in these**, so UNO-based tagging fits, and it is the most mature primitive in the paper. **Scheme 16's offline, no-central-authority verification is a better match to an air-gapped or intermittently connected deployment than anything anchor-based.**

**The inversion worth carrying, and it is the reason the observation is kept at all: the primitive that suits our own beachhead worst is the one furthest from being built, and the one that suits fixed-instrument deployments best already has working demonstrations.**

⚠ **Do not generalize that inversion past this paper.** It is a reading of three primitives in one survey, not a finding about the field, and the adversarial mapping that would license a general claim has not been done.

### Verifier privacy: a real answer, and an honest tension we must not resolve in our favor

**Blocker 24 records that we are not clean on verifier privacy**, because a client must read the chain from somewhere and a default public RPC sees which anchor is queried, and that C2PA hit the same tension and chose privacy over the check.

**Scheme 16 resolves it structurally**, with offline verification, no online channel to a central authority, preserved verifier privacy and maintained non-traceability. **But it buys that by carrying the signed properties on the item itself, as a store-and-forward channel.** ⚠ **That is sidecar carriage, and sidecar stripping is the exact C2PA failure mode this corpus documents at length.** **So the mechanism that fixes our privacy problem reintroduces their durability problem.** Recorded as a genuine tradeoff between two failure modes rather than as a solution, and routed to 1D alongside the existing verifier-privacy input.

### Camera as witness, camera as instrument

**This source sharpens a distinction the cluster has been making implicitly.** In Cao and in the sensor-roots framing generally, **the camera is the witness**: the sensor itself is the unclonable thing. In Rührmair's optical work, in the UNO paper-surface example and in the CD/DVD application, **the camera is the instrument**: a cheap, ubiquitous, standardized measurement apparatus reading an unclonable object that is somewhere else. The concept paper's own account of the optical PUF readout is limited by *"the frequency and data transfer limits of the CCD camera,"* which is an image sensor appearing as the reader rather than the read.

**The second architecture needs no sensor modification and therefore works on the installed base**, at the cost of requiring an unclonable object in the scene. **That cost is prohibitive for a claimant photographing hail damage and entirely reasonable for a tagged asset, a shipping container, a monitored installation or a calibration target.**

## Open questions

1. ~~**Does the UNO security argument genuinely survive a non-covert adversary?**~~ ✅ **ANSWERED 11 September, PC-42 complete.** **Yes. Definition 15 assumes nothing about covertness.** See the section above. ⚠ **The consequence for PC-39 remains deferred by C.I.C. ruling and is not drawn here.**
2. **What tPred does a capture-freshness bound actually require?** The inequality is stated for interactive remote identification against a live verifier. **RF-6 asks for a bound on when a capture happened, which is not obviously the same quantity**, and the mapping between them has not been worked out. **Do not assume seconds-to-minutes is either sufficient or insufficient until it is.**
3. **Has anyone attempted a CMOS-compatible SIMPL or Complex PUF since 2022?** The survey names it as open commercial work. **If it has been attempted, that is the most important unread item in this cluster; if it has not, that absence is itself reportable.**
4. **Is there a variant of Scheme 16 whose authenticated public information is anchored rather than carried?** That would be the natural question to ask of the sidecar tension above, and asking it is a design act rather than a reading act, so it is deliberately left as a question.
5. **What does Des(S) cost to publish for a device with sensor-scale disorder?** The survey does not size it, and a per-device public description that is megabytes rather than kilobytes changes the deployment story completely.

## Child links to follow

- **pappu-physical-one-way-functions-2002** (PC-34). Pappu, Recht, Taylor and Gershenfeld, *Physical one-way functions*, Science 2002. **Cited throughout both papers as the origin of the whole family and still uncaptured in this corpus.** Forward reference: spawned but unwritten, tracked as PC-34.
- **cis-puf-sorting-attacks** (PC-35). The attack paper aimed at the CMOS image sensor PUF. **This node raises its priority: it attacks the case (ii) assumption that Cao's construction rests on.** Forward reference: spawned but unwritten.
- **brzuska-pufs-universal-composition-2011** (PC-37). The formal bridge between PhysicalZK and the PUF line. Forward reference: spawned but unwritten.
- **philippe-unclonable-neutron-sensor-2020** (PC-27). The nuclear-inspection application Section 7.3 points at, and the clearest existing instance of secret-free sensing inside a real adversarial verification regime. Forward reference: spawned but unwritten.
- **SIMPL and PPUF implementation candidates**, cited as references 4, 15, 16, 20, 30, 38, 42, 49 to 51, 53, 63 to 65 and 75. **Not yet enumerated into tracker rows.** The optical and differential-equation designs are the ones relevant to imaging.
