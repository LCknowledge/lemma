---
node: saxena-visual-channel-device-pairing-2006
cluster: sensor-roots
themes: [formal-models, adversary-models, sensor-roots, visual-channel]
status: analyzed
title: "Saxena, Ekberg, Kostiainen and Asokan, Secure Device Pairing based on a Visual Channel (2006): the visual channel's security is an ASSUMPTION, the participants are assumed honest, and the field already has a name for the weaker property a visual challenge actually buys, which is PRESENCE"
author: "Nitesh Saxena, Jan-Erik Ekberg, Kari Kostiainen, N. Asokan"
url: https://eprint.iacr.org/2006/050.pdf
source_type: academic
date_published: 2006-02-14
date_captured: 2026-09-13
epistemic_status: "**Read in full from the IACR ePrint, fetched and extracted locally with `pdftotext -enc UTF-8`.** **Every quotation below was verified present in the extracted text.** ⚠ **VERSION NOTE, and it matters: this ePrint states in its own footnote that *\"A shorter version of this paper appears in [16]\"*, which is the IEEE S&P 2006 version the tracker row cited. **The copy read here is the LONGER one and anything quoted must be attributed to it.** 🚨 **A second correction to the retrieval: the fetching summarizer reported the title as *Seeing is Believing: A Method for Secure Device Pairing Based on a Visual Channel*. That is McCune et al.'s earlier paper, which this one builds on and improves. The extracted title page says *Secure Device Pairing based on a Visual Channel*, so the tracker row was right and the summarizer conflated two papers.**"
relevance: "PTM-4 called this the visual-channel primitive underneath the whole Valente line, on the grounds that the corpus holds nothing on visual channels as a security construct. It turns out to supply something more useful than a primitive: the established name for the property a visual challenge can actually establish, and an explicit statement that the channel's security is assumed rather than proved."
parents: [valente-cardenas-visual-challenges]
children: []
cite_authors: "Saxena, N., Ekberg, J.-E., Kostiainen, K., & Asokan, N."
cite_year: 2006
cite_title: "Secure device pairing based on a visual channel"
cite_container: "Cryptology ePrint Archive, Report 2006/050"
cite_identifier: "eprint 2006/050"
cite_type: academic
cite_status: agent-verified
cite_provenance: external
---

# Secure Device Pairing based on a Visual Channel

## Summary

⭐⭐⭐ **The single most useful thing in this paper is a word.** **"Presence" is an established, defined, 2006-vintage security notion, and it is formally weaker than authentication.** **It is also, precisely, what a visual challenge to a camera can establish.**

---

## 1. 🚨 PRESENCE: the literature already names what a visual challenge buys

**Verbatim:**

> If a device A is not equipped with a camera, it can only achieve a weaker property known as "presence," by including a secret key K in the barcode. The camera-equipped device B that reads the barcode can use K to compute message authentication code (MAC) over the message it sends to A. If the MAC is correct, A can conclude that it was sent by some device that was able to "see" its barcode, and thus was "present". **Presence is a weaker security notion than authentication because A has no means of knowing if B is really the device that the user of A intended to communicate with.**

⭐⭐⭐ **Strip the pairing context and the structure is exactly RF-4(a) and RF-6.** **A challenge is displayed; something that could see it responds correctly; the verifier learns that *something able to see the challenge* responded.** **It learns nothing about which thing, and nothing about what else that thing was doing.**

⛔ **Per the C.I.C.'s standing ruling that the literature's citable terminology prevails over house coinage, PRESENCE is the term for this property and it should replace any informal phrasing in RF-4 and RF-6.** ⭐ **It is also better for us than a coinage would be: it is twenty years old, it is defined against authentication rather than in isolation, and its weakness is stated by the people who introduced it.**

⚠ **And it sets the ceiling honestly.** **A visual challenge establishes presence. It does not establish authentication, and it does not by itself establish that the scene is real.** **Any artifact describing a freshness challenge must not imply more than presence.**

---

## 2. The channel's security is an assumption, stated as one

**Verbatim:**

> The adversary is assumed to be capable of listening to or modifying messages on the communication channel between the devices... **The adversary is assumed to be incapable of modifying messages on the OOB channel, although it can listen to them.**

🚨 **That assumption is the whole construction, and it is the assumption PTM-2's attack breaks.** **Valente and Cárdenas cite a camera-movement attack in which the adversary physically moves or rotates the camera while relocating the display, so the challenge still arrives correctly while the camera no longer observes the intended scene.** ⭐ **That is not a cryptographic break. It is a violation of the out-of-band channel's integrity assumption, by an adversary with physical access.** ⛔ **Which is our adversary again, and the third time in this batch that a security argument rests on an access restriction our deployment does not have.**

**The paper also assumes the parties are honest, verbatim:** *"(Note that the entities taking part in the protocol are always assumed to be honest.)"* ⚠ **In a claim, the party holding the camera is the one with the incentive to cheat.**

---

## 3. The visual-attack note, which is a real warning for any challenge design

**Verbatim, from a footnote on the constrained-display variant:**

> In a more general case, where somebody might be feeding random visual data, the receiver also needs to check the signal history if the match is done later than after the first n received bits (with k errors). The history should give an indication that there is a repetition of the intended sequence (with possible errors) - if this is not the case the receiver is subject to a "visual attack" and accidentally found a match in a big sample of random input.

⚠ **A challenge-response over a noisy visual channel can match by accident if the adversary floods it.** ⭐ **Any freshness design has to verify the sequence rather than a match, and that is a design constraint rather than a parameter.**

---

## 4. Channel bandwidth, which bounds what can be carried

**Verbatim:** *"Assuming that the attackers have access to today's state-of-the-art computing resources, the bandwidth needed is at least 48 bits in the case of ephemeral keys, rising to 80 bits in the case of long-lived keys. **These numbers can only increase over time.**"*

⭐ **Written in 2006 and correct: the security parameter of a visual channel grows while the channel's physical bandwidth does not.** ⚠ **Relevant to any design that puts a challenge on a screen for a camera to read, and it argues for ephemeral rather than long-lived values.**

**The paper's contribution is that mutual authentication is achievable over a UNIDIRECTIONAL visual channel**, upgrading what SiB could only get to presence, by adding a short user-verified comparison step. ⚠ **That upgrade depends on a human: *"The security of the authentication of B to A depends, in addition, on the user correctly reporting the comparison result reported by B back to A."*** ⛔ **A human-in-the-loop confirmation is not available to us in an unattended claim capture.**

## Connections

- **[[valente-cardenas-visual-challenges]]**, the child line this primitive sits under. **PTM-2's attack is a violation of this paper's OOB integrity assumption.**
- **RF-4(a) and RF-6 in `canon/RESEARCH_FRONTIERS.md`**, which should adopt PRESENCE as the name for what they establish. ⚠ **Proposed, not made. The canon amendment stack is already four deep.**
- **[[saroiu-wolman-trusted-sensors-2010]]**, read in the same batch, which also assumes away the possessing adversary.
