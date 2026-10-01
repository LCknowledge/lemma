---
node: vronicle-tee-video-provenance
cluster: adversarial-analysis
themes: [capture-provenance, hardware-tee, threat-models, attested-computation, anchor-vs-reach, indelible-positioning]
status: analyzed
title: "Vronicle: A System for Producing Videos with Verifiable Provenance"
author: "Yuxin (Myles) Liu, Yoshimichi Nakatsuka, Ardalan Amiri Sani, Sharad Agarwal, Gene Tsudik"
url: https://arxiv.org/abs/2109.12712
source_type: paper
date_published: 2021-09-26
date_captured: 2026-09-09
cite_authors: Liu, Y., Nakatsuka, Y., Amiri Sani, A., Agarwal, S., & Tsudik, G.
cite_year: 2021
cite_date: 2021, September 26
cite_title: "Vronicle: A system for producing videos with verifiable provenance"
cite_identifier: arXiv:2109.12712
cite_type: preprint
cite_status: agent-verified
epistemic_status: "primary, **READ IN FULL via the ar5iv rendering of the full paper**, not from the abstract. Section structure, the complete threat model, the enumerated 11-attack list, all of section 8.3, and the operator-trust and scene-truth statements were pulled verbatim. Academic preprint; the arXiv landing page states no peer-reviewed venue. Authors are UC Irvine and Microsoft. **The paper is five years old and its deployability expectations are dated. Its adversary model is not, and that is what this node is for.**"
relevance: "the strongest academic TEE-based capture-provenance design available, read specifically to answer the constructive half of escalation 20: does any attestation design resist an adversary who controls the capture device. It answers yes in principle and names the price, and its own out-of-scope list is where our actual adversary lives."
parents: [buchanan-c2pa-android-broken-2026, krawetz-c2pa-trust-model-critique]
children: []
---

# Vronicle: TEE-rooted video provenance, and the adversary it declines to model

> **Filing note.** Discovered as **tracker item 43**, which sits in the competitive-landscape walk. Filed in `adversarial-analysis` because it was read under the escalation-20 adversarial walk and its whole value here is its threat model. Recorded so the filing decision is visible rather than inferred.

## Summary

A 2021 system from UC Irvine and Microsoft that produces video with verifiable provenance by rooting the capture signature in a Trusted Execution Environment and post-processing inside fixed-function Intel SGX enclaves. A consumer can authenticate the camera that originated a video **and the exact sequence of filters applied to it afterward**.

**It is the most complete academic answer to the question escalation 20 raises.** It was designed against an adversary who can root the device, five years before Buchanan demonstrated that attack against C2PA. **It offers a real defense, states what that defense costs, and then declares out of scope precisely the attacker we actually face.**

## Key claims (with quotes)

### Section structure

Introduction, Background, Vronicle Design Overview, Provenance Info, **Threat/Adversary Model**, Post-Processing w/ Fixed-Function Enclaves, Implementation, **Security Analysis**, Performance Evaluation, Discussions & Future Work, Related Work, Conclusions.

### The adversary model, and it anticipates Buchanan

Two adversaries. The second is the one that matters to us:

> "We assume that the second adversary type can: **install arbitrary apps on the camera device, unlock the bootloader and install a custom OS, root the device, install rootkits, and/or exploit OS kernel vulnerabilities.**"

**Root by kernel exploit is inside their model, in 2021.** That is the exact capability Buchanan demonstrated in August 2026.

### What is trusted

> "In case of the SafetyNet-camera device, which uses a TEE as well as in the case of the TEE-camera, we assume that the consumer can trust **the TEE, the code running inside it and its publisher, the camera vendor's certificate.**"

> "Intel SGX implementation and its remote attestation functionality used in the post-processor is assumed to be trusted."

The consumer also trusts "(1) Intel IAS servers, if IAS is used, or (2) the data center DCAP quoting enclave implementation, if DCAP is used."

**Count the trusted parties: the TEE, the code in it, that code's publisher, the vendor certificate, Intel's SGX implementation, and Intel's attestation service or a datacenter quoting enclave.** Set against Krawetz's seven-trust enumeration of C2PA, this is the same shape of trust chain relocated into silicon, not the removal of one.

### The two camera designs, and the difference is the whole answer

**SafetyNet-camera:** runs "as an Android app, which uses the SafetyNet API to capture an attestation report." It assumes the attacker "cannot bypass, tamper with, or spoof Google SafetyNet checks," and the authors concede it "cannot detect all types of OS compromises, such as those exploiting kernel vulnerabilities."

**TEE-camera:** "the camera app deployed within a TEE, running inside an ARM TrustZone." Stronger, and in 2021 "not ready for immediate adoption" though "likely to become commercially available soon."

### Section 8.3, quoted in full, and it is the most useful paragraph in the paper

> "To compromise the camera device, the attacker could: (1) modify the camera app, (2) root the device, (3) install a custom OS image, (4) install a rootkit, (5) bypass the attestation framework, e.g., SafetyNet attestation, (6) exploit a kernel vulnerability, (7) mount a code reuse attack on the kernel, (8) mount a physical attack to extract keys, (9) use a side-channel attack to extract keys, (10) exploit a vulnerability in the TEE, and (11) mount a code reuse attack on the TEE. **Our SafetyNet-camera protects against attacks (1)-(5). Our TEE-camera further protects against attacks (6) and (7). Although both camera types are susceptible to attacks (8)-(11), they are out of scope of Vronicle threat model.**"

### Out of scope, stated plainly

> "Out-of-Scope attacks include: **side-channel attacks**, Return-oriented Programming (RoP) as well as other code-reuse attacks, and **physical attacks against enclaves and camera device TEEs.**"

> "We assume that all algorithms and cryptographic primitives implemented within enclaves and other TEEs are correct and immune to such attacks."

### The operator is untrusted, explicitly

> "the consumer authenticates the applied filters, but does not verify that the applied filters were the ones requested by the operator of the camera device (i.e., the producer of the video). This derives from our threat model... **in which the consumer does not trust the operator of camera device, who might be malicious.**"

### Scene truth is disclaimed

The paper addresses "veracity of videos (i.e., their authenticity and integrity)" as **source and processing**, and does not claim the depicted scene is genuine. **It contains no discussion of the analog hole at all**: no re-filming, no photographing a screen, no presenting a staged scene to the lens.

## Relevance to indelible

### 1. It answers the constructive half of escalation 20, and the answer is yes-with-a-price

**Escalation 20 asked whether any attestation design resists an adversary who controls the device. Vronicle says yes, and names the price exactly: put the camera application itself inside the TEE.**

Their SafetyNet-camera, the deployable one built on shipping technology, **explicitly does not defend against attack (6), exploiting a kernel vulnerability.** That is Buchanan's attack. Their TEE-camera does defend against it, and in 2021 it was "not ready for immediate adoption."

**This is the same conclusion Buchanan reached from the attacker's side five years later**, and the convergence matters because the two sources are independent. Buchanan: fixing this "is going to involve completely rearchitecting the software stack. The entire image processing pipeline, including all the fancy AI stuff, would need to run inside a secure enclave with strong hardware memory protection." **Vronicle is the academic construction of exactly that, for video.**

**So the defense is real and it is known. Neither source disputes the cost.**

### 2. The finding that matters most: their out-of-scope list is our threat model

**Attacks (8) through (11) are out of scope of Vronicle: physical attacks to extract keys, side-channel key extraction, TEE vulnerabilities, and code reuse against the TEE.**

**And yet the paper simultaneously and correctly treats the camera operator as malicious.** Those two positions are in tension, and the tension is not a flaw in the paper. It is a scoping convention the TEE provenance literature shares: **a malicious operator is by definition the one party with unlimited physical possession of the device**, so declaring physical attacks out of scope while modelling an adversarial operator quietly assumes the adversary declines to open the box.

**For journalism and general media that is defensible.** The adversary who tampers with a war correspondent's footage is usually not the correspondent.

**For insurance fraud it is the wrong way round, and this is the sharpest thing in the node.** The fraudulent claimant **owns the phone**, has it on the desk, has unlimited time, and has a financial motive proportional to the claim. **Our adversary is precisely the adversary Vronicle declares out of scope**, and Vronicle is the strongest design in the literature.

**Consequence: there is no design in this literature that addresses our actual threat model.** Not because the field is careless, but because our beachhead inverts the standard assumption about who holds the device.

### 3. It confirms claim law from the constructive side rather than the destructive one

Buchanan and Krawetz establish that device attestation **fails** against root. Vronicle establishes that a design built specifically to survive root **still declines to claim anything against an adversary with physical possession.**

**Both directions land on the same sentence: device attestation raises adversary cost and never proves.** That is what claim law already says, and it is now supported by the best defensive work in the field as well as by the offensive work. **The prohibition on pairing a hardware word with a truth word is not caution. It is the literature's own position, stated in its own scoping sections.**

### 4. It does not touch the anchor tier, and for a new reason worth recording

Every one of the eleven attacks concerns **the signature over the frames**. None concerns whether a record existed at a given time and is unchanged since.

**Our anchor claim survives all eleven**, including (8) through (11), because a compromised TEE that signs arbitrary bytes still cannot make those bytes predate their own creation, and cannot alter them afterward without the hash failing. **The anchor tier is not merely unaffected by escalation 20; it is unaffected by the entire attack surface the strongest academic system in this space enumerates.**

That is a stronger statement than we have been making, and it is defensible.

### 5. What it means for RF-3, concretely

RF-3 currently frames per-capture hardware signing as a **user experience** problem: how to sign every shot without a secure-element prompt interrupting the session. **Vronicle shows the security problem sits underneath the UX problem and is larger.** A session-scoped signing key that signs in-pipeline is the SafetyNet-camera shape: the signing happens outside the enclave that would have to contain the whole image pipeline for the signature to mean what a reader assumes.

**Solving the prompt does not get us to attested capture. It gets us to a signature whose meaning is bounded by attacks (6) through (11).** RF-3 should say so.

### 6. The filter-chain idea is good and independent of the above

Vronicle authenticates **the exact sequence of filters applied after capture**, so a consumer sees processing history rather than origin alone. **That is a second independent answer to the derivative problem**, alongside the Birthmark Standard's `parent_image_hash` lineage recorded in blocker 16. **Two independent sources have now built structured edit lineage into a provenance record, and ADR-008 leaves it open.** Worth carrying into that design conversation.

## Open questions

- **Did the TEE-camera ever become commercially available?** The paper expected it "soon" in 2021. Buchanan's 2026 position implies nobody did the rearchitecting, but that is inference rather than a checked fact. **Resolving it would tell us whether the known defense is available on shipping hardware today**, and it bears directly on whether B2 is worth building.
- **Was Vronicle peer-reviewed or published at a venue?** The arXiv landing page does not say. Affects how it may be cited under APA.
- **Is there later work, 2022 to 2026, that addresses attacks (8) through (11)** rather than scoping them out? **That is the literature gap that matters to us specifically**, and nothing found so far fills it.
- **Was the promised open-source release made?** The paper says "to be open sourced."

## Child links to follow

- Later TEE capture-provenance work citing Vronicle, specifically anything modelling a physically present adversary
- Whether ARM TrustZone camera applications shipped commercially after 2021
- Gene Tsudik's and Yoshimichi Nakatsuka's subsequent attestation work
- [[buchanan-c2pa-android-broken-2026]] and [[krawetz-c2pa-trust-model-critique]], which this converges with from the defensive side
