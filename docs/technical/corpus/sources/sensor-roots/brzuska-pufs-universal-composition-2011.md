---
node: brzuska-pufs-universal-composition-2011
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, attested-computation]
status: analyzed
title: "Physically Uncloneable Functions in the Universal Composition Framework (Brzuska, Fischlin, Schröder and Katzenbeisser, CRYPTO 2011): the formal bridge from PUFs to composable security, and the two sentences in it that bound the whole sensor-roots direction"
author: "Christina Brzuska, Marc Fischlin, Heike Schröder and Stefan Katzenbeisser (Darmstadt University of Technology, CASED)"
url: https://eprint.iacr.org/2011/681
source_type: paper
date_published: 2011-08-14
date_captured: 2026-09-11
epistemic_status: "**primary, peer-reviewed at CRYPTO 2011, READ IN FULL from the IACR ePrint version** (eprint.iacr.org/2011/681.pdf, 667,749 bytes, extracted with pdftotext -layout at 18,384 words). **Read directly and in full: the abstract, the introduction and both of its subsections on the UC framework and non-programmability, the PUF definition and security sections, the UC modeling section, and the conclusion.** ⚠ **NOT read line by line: the oblivious transfer, commitment and key exchange protocol constructions in Sections 5 to 7, and their security proofs.** **Nothing in this node rests on those**; the findings are from the modeling assumptions and the stated limits, which is what the tracker item asked for. ⚠ **This is the ePrint version, not the Springer LNCS published version** (10.1007/978-3-642-22792-9_4, LNCS 6841, pp. 46-64); **the two were not diffed** and the node says so rather than implying they are identical."
relevance: "the formal bridge the cluster needed between the PhysicalZK framework and every PUF node here. It also states the access-asymmetry point three years before Fisch, Freund and Naor, and it contains two explicit limits that bound the whole sensor-roots direction more tightly than anything read so far."
parents: [fisch-freund-naor-physical-zk-2014, ruhrmair-secret-free-security-2022]
children: [cis-puf-sorting-attacks, pappu-physical-one-way-functions-2002, armknecht-formal-foundation-physical-functions-2011]
cite_authors: Brzuska, C., Fischlin, M., Schröder, H., & Katzenbeisser, S.
cite_year: 2011
cite_title: Physically uncloneable functions in the universal composition framework
cite_container: Advances in Cryptology (CRYPTO 2011), Lecture Notes in Computer Science 6841
cite_publisher: Springer
cite_pages: 46-64
cite_doi: 10.1007/978-3-642-22792-9_4
cite_type: conference
cite_status: agent-verified
cite_provenance: external
---

# Physically Uncloneable Functions in the Universal Composition Framework

## Summary

**The paper that puts PUFs inside Canetti's universal composition framework**, so that PUF-based protocols can carry composable security guarantees rather than standalone ones. It supplies a deliberately minimal PUF model, works through the awkward consequences, and builds oblivious transfer, commitment and key exchange on top.

**It was queued as the formal bridge between the PhysicalZK framework and the PUF nodes in this cluster, and it is that.** ⭐ **It is also, unexpectedly, the source of the two sharpest limits yet found on the sensor-roots direction, and both are in plain sentences rather than in the formalism.**

## Key claims (with quotes)

### 1. ⭐⭐ The access-asymmetry point, three years before Fisch, Freund and Naor

From the abstract:

> *"since the functional behavior is unpredictable even for the creator of the PUF, this causes an asymmetric situation in which only the party in possession of the PUF has full access to the secrets."*

**Fisch, Freund and Naor (CRYPTO 2014) state that the asymmetry a physical proof rests on is access rather than secrecy.** **This says the same thing about PUFs in 2011, at the same venue, three years earlier.** ⚠ **The corpus should stop treating the 2014 statement as the origin of that idea.**

### 2. 🚨 The sentence that bounds our case, and it is explicit

Their ideal functionality gives the adversary **temporary** access to a PUF during handover, then assumes the possessing party controls it:

> *"we assume that a PUF, once in possession of the user, can only be accessed by this user. This approach corresponds to the case that the user somewhat prevents further unauthorized access then."*

They then consider the stronger model and say what it costs:

> *"In a stronger version one could also allow further 'uncontrolled' interaction between the environment, i.e., other protocols, and the PUF even then. This would somehow correspond to a permanently shared PUF functionality in the GUC model. **However, many advantages of deploying PUFs for designing efficient protocols would then disappear.**"*

🚨 **The stronger model is our model.** An insurance claimant permanently possesses the device and is the adversary, which is uncontrolled permanent access rather than temporary handover access. **The authors state that the advantages largely disappear there.**

### 3. 🚨 Only optical PUFs had a large enough challenge space, and the reason generalizes

From the conclusion:

> *"our protocols withstanding temporary adversarial access requires that the challenge space of the PUF is super-polynomial. Else the adversary could perform a full read-out. **From a technological point of view, currently only optical PUFs satisfy this.**"*

And earlier, the same requirement with its caveat: *"the intermediate access of the adversary also necessitates that the challenge space of the PUF is super-polynomial; else the adversary could clone the PUF easily. **This domain requirement may currently not be true for all kinds of PUF technology.**"*

**The remedy they offer is not free:** enlarging the challenge space technologically or by domain extension works *"but at the cost of efficiency, essentially increasing the number of PUF tokens to be used."*

### 4. The gap between the formal claim and any real PUF, stated by the authors

> *"PUFs are not known to be implementable by probabilistic polynomial-time (PPT) Turing machines; the manufacturing process seems to be inherently based on physical properties. Hence, while the claims in the hybrid model are technically sound, **any realization in practice through actual PUFs leaves a gap in the security claim of the composed protocol**."*

They argue the composition theorem still applies via a broader class of interactive Turing machines, and sketch it in an appendix. ⚠ **The gap is acknowledged rather than closed.**

**A design consequence follows and it is useful:** because a PUF grants *"more than probabilistic polynomial-time power"*, any additional computational assumption in a PUF protocol must hold against that. **"It is therefore advantageous to avoid additional cryptographic assumptions in protocols and provide solutions with statistical security."**

### 5. Non-programmability, and why it is specific to PUFs

> *"Even the manufacturer usually has no control over the functional behavior."*

They follow Nielsen's treatment of non-programmable random oracles, and note why PUFs are harder: a random oracle can be programmed consistently by supplying independent random values, whereas for a PUF *"one would need to take the (not necessarily efficiently computable) conditional distribution of the specific PUF type into account."*

### 6. ⚠ The field had no agreed security definition, and said so

> *"there does not seem to be a general agreement upon common security properties of PUFs even for a single type only (e.g., whether a PUF is one-way or not, or if the output is pseudorandom)."*

**Their response is a deliberately minimal model:** only the possessor can evaluate it, and learning some responses does not help predict others.

### 7. Tamper-evidence is assumed, not provided

> *"we assume some kind of tamper-evidence in the sense that the receiver can later verify the authenticity and integrity of the PUF. **We note that this need not be ensured by the PUF technology itself.**"*

## Relevance to indelible

**All analysis in this section is 1G's.**

### 🚨 Three independent literatures now converge on one constraint, and this is the third

**The constraint: the CMOS image sensor PUF class appears not to survive an adversary who permanently holds the device, and each source reaches that from a different direction.**

1. **Rührmair 2022, by taxonomy.** Manufacturing variation is a *permanent nonvolatile physical secret*; Cao's construction is case (ii), secrets that are merely hard to extract, not case (i), no secrets at all.
2. **Brzuska 2011, by challenge space.** Withstanding even **temporary** adversarial access needs a super-polynomial challenge space, and *"currently only optical PUFs satisfy this."* ⚠ **A CMOS image sensor PUF challenged by pixel-address pairs is not an optical PUF in this sense.**
3. **PC-35's sorting attack, by construction.** Its abstract describes exploiting *transitive relation pairs of pixel addresses*, which is precisely a challenge-space structural weakness of the kind Brzuska's requirement exists to prevent. ⛔ **Read from the abstract only and therefore not relied on here; see the blocked note in the tracker.**

⭐ **Any sensor-root design this programme produces has to answer the challenge-space question in its first paragraph, not its last.** **That is a genuinely useful constraint to have this early, and it is cheap to have learned it from three papers rather than from a prototype.**

### 🚨 And the adversary-model finding, which is the sharper half

**Brzuska's assumption is that the possessor protects the PUF. Ours is that the possessor attacks it.** The authors name the stronger model explicitly, call it the permanently-shared GUC case, and say **"many advantages of deploying PUFs for designing efficient protocols would then disappear."**

⭐⭐ **This arrives at the same place as PC-39 from a completely different direction.** PC-39 asks whether the covert-adversary model fits an insurance claimant. **This asks nothing about covertness and still lands on our case being the hard one**, purely from who holds the device and for how long. **Two independent formal frameworks, two different reasons, same conclusion.**

⚠ **Recorded as convergence, not as a taxonomy**, per the 11 September ruling. **It is exactly the kind of evidence the threat-model mapping will need, and it is not itself that mapping.**

### The design guidance worth carrying forward

⭐ **"It is therefore advantageous to avoid additional cryptographic assumptions in protocols and provide solutions with statistical security."** **That is a direct and unusually actionable instruction for anything we design on a physical root**, and it argues against composing a sensor root with, say, a discrete-log assumption, because the assumption would have to hold against an adversary holding a super-polynomial oracle.

### One correction to our own record

⚠ **The corpus has been treating Fisch, Freund and Naor (2014) as where the access-versus-secrecy asymmetry is stated.** **Brzuska et al. state it in 2011, and the `fisch-freund-naor-physical-zk-2014` node's framing should be softened accordingly when it is next edited.** **Not edited in this pass**, because cohesion-on-edit means re-reading that whole node and this session did not.

### What this does not touch

**Nothing here bears on the anchor tier.** Composable security for PUF protocols is about what a PUF can be used to build. **Our claim that specific bytes existed at a time and are unchanged since does not rest on any PUF**, and none of these limits reach it.

## Open questions

1. **Does a CMOS image sensor PUF have a super-polynomial challenge space?** ⭐ **The single most decision-relevant question in the cluster after this reading.** Cao's construction should be checked against Brzuska's requirement directly. **This is a calculation against a paper we already hold, not new reading.**
2. **Has anyone extended the UC treatment to PUFs under permanent adversarial possession?** The authors gesture at the GUC model and decline it. ⛔ **Fifteen years have passed and this corpus does not know the answer.**
3. **Does the ePrint differ from the published LNCS version?** Not diffed. **Low priority, but the version rule says say so.**
4. **What does "statistical security" cost in our setting?** Their advice to avoid computational assumptions is clear; its price is not stated.

## Child links to follow

- **cis-puf-sorting-attacks** (PC-35). ⛔ **Blocked, see tracker.** This node raises its value further: it is the empirical test of the challenge-space concern.
- **pappu-physical-one-way-functions-2002** (PC-34). The optical PUF that Brzuska says is the only technology meeting the challenge-space requirement. ⭐ **Its priority rises sharply on this reading.** Forward reference: spawned but unwritten.
- **armknecht-formal-foundation-physical-functions-2011**, *"A formal foundation for the security features of physical functions,"* IEEE S&P 2011. Cited here as concurrent work on formalizing PUF security. Forward reference: spawned but unwritten.
