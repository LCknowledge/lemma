---
node: disordered-camera-question-status
cluster: sensor-roots
themes: [sensor-root-of-trust, verification-rnd, threat-models, indelible-positioning]
status: analyzed
title: "The disordered-camera question, traced: Rührmair asked in 2014 whether unclonable cameras could prove picture authenticity via virtual proofs, and on the evidence checked it was dropped rather than answered, while the adjacent literature went after camera IDENTITY instead"
author: "1G Research and Dev Lead, tracing a question posed by Ulrich Rührmair (2014)"
url: https://eprint.iacr.org/2009/255
source_type: reading-list
date_published: 2026-09-11
date_captured: 2026-09-11
epistemic_status: "⚠⚠ **THIS IS A NEGATIVE RESULT AND IT IS OURS, NOT A SOURCE'S. Read the limits before the finding.** **What was actually checked: the full text of [[ruhrmair-secret-free-security-2022]] and [[ruhrmair-simpl-systems-2009]] for every occurrence of camera, photograph, picture, movie and image authenticity, searched programmatically rather than by impression, plus Section 7.3 on secret-free sensing and Section 8.4 future work in the 2022 survey, both read in full; and three web searches aimed directly at follow-up work.** ⚠ **A prior session's forward-citation search over 52 papers citing Rührmair 2015 found nothing answering it, and that finding is carried forward rather than re-derived.** 🚨 **THREE SEARCHES AND TWO FULL TEXTS ARE NOT A LITERATURE REVIEW.** **The corpus rule is that two failed searches are not evidence of absence, and it applies to this node more than to any other in the cluster.** **The honest claim is: not found in the places named. Not: does not exist.** ⚠ **No patent database was searched systematically; the patents listed below surfaced incidentally in a general web search and none was opened.**"
relevance: "PC-32 asked whether the disordered-camera question was dropped, judged infeasible, or pursued under another name. The answer bears directly on whether the virtual-proofs line has ever been aimed at imaging, which is the question the whole sensor-roots dive exists to settle."
parents: [ruhrmair-virtual-proofs-of-reality, ruhrmair-secret-free-security-2022, cmos-image-sensor-puf]
children: [ed-puf-event-driven-camera-authentication-2020, cis-puf-2mpixel-postprocessing-2021, sensor-authentication-patent-cluster]
cite_authors: 1G Research and Dev Lead
cite_year: 2026
cite_title: The disordered-camera question, traced
cite_container: indelible research corpus, sensor-roots cluster
cite_publisher: indelible
cite_type: report
cite_status: unverified
cite_provenance: ours
---

# The disordered-camera question, traced

## Summary

**Rührmair's 2014 concept paper closes with a Future Work question this cluster has been circling since it opened:**

> *"Can disordered, unclonable cameras be designed in order to prove the authenticity of pictures or movies via virtual proofs?"*

**PC-32 asked what happened to it.** ⭐ **On everything checked, it was dropped rather than answered, and the adjacent literature went after a different question.**

## What was found

### 1. ⭐⭐ The question does not reappear in Rührmair's own later work

**In the 2022 survey, 11,590 words, the word "camera" occurs exactly twice and both times it is an INSTRUMENT**: the *"CCD-camera of HV"* reading a response, and the *"limits of the CCD camera"* bounding how fast an adversary can collect challenge-response pairs.

**In the 2009 SIMPL paper, once, also as an instrument:** readout *"not necessarily have to be carried out by slow CCD cameras."*

⚠ **In neither is a camera ever the witness object.** **It is always the thing doing the measuring.**

### 2. Section 7.3 is where it would have gone, and it is not there

**The 2022 survey's secret-free sensing section posits `Ri = F(Ci, CIS(P), EnvVar)` and names the environmental variables it has in mind: temperature, humidity, pressure.** **The demonstrated cases are destruction, distance and temperature. The frontier application named is nuclear weapons inspection.**

**And Section 8.4's commercial future work asks for** *"secret-free sensors for physical variables beyond temperature"*. ⚠ **Still a scalar physical variable, not an image.**

### 3. What the adjacent literature did instead, and it is a different question

**Searches surfaced real work on cameras and PUFs, none of it answering the question as posed:**

- ⭐ **Ed-PUF: Event-Driven Physical Unclonable Function for Camera Authentication in Reactive Monitoring System** (IEEE, 2020), built on a Dynamic Vision Sensor, aiming to *"fill the forensic gap of simultaneously authenticating event data integrity and the authenticity of the camera originator."* **The closest thing found, and it authenticates the camera and the data stream, not the scene.**
- **Area-Efficient Post-Processing Circuits for Physically Unclonable Function with 2-Mpixel CMOS Image Sensor** (2021), a third CMOS image sensor PUF alongside Cao and Cam PUF.
- **Cao's CMOS image sensor PUF**, already in this corpus, which fingerprints the sensor.

⭐ **Every one of these answers "which camera," not "what did the camera see."** ⚠ **That is precisely the distinction RF-4 already draws between B3 origin and B6 scene authenticity, and the literature has gone almost entirely to the first.**

### 4. 🚨 A patent cluster surfaced incidentally, and it belongs to L1

**None opened, none verified, listed exactly as encountered:**

- **US 10503890, *Authentication of images extracted from unclonable objects***
- **US 8817123, *Method for authenticating a charge-coupled device (CCD)***
- **US 10742915 and US 10200643, *Unique identification value for a sensor***
- **US 9659035, *Authenticated digital photography system and method***
- **US 11516028, US 11044108 and US 11374775, *Temperature sensing physical unclonable function (PUF) authentication system***

## Relevance to indelible

**All analysis in this section is 1G's.**

### ⭐⭐ The negative result is the useful part, and it should be stated carefully

**The question our whole sensor-roots dive is aimed at was asked, by the field's own originator, in 2014, and on everything checked here nobody answered it.** ⭐ **That is worth knowing in both directions.**

**In our favour: it is not a solved problem somebody else already owns.** ⚠ **Against us: twelve years of a well-funded literature moved past it, and the burden is on anyone who thinks that was an oversight rather than a judgement.**

🚨 **And the honest framing must survive contact with a sceptical reader.** **We checked two full texts and ran three searches.** **We did not run a systematic literature review or a patent search.** ⚠ **No artifact may state that nobody has built an unclonable camera.** **The defensible sentence is that the question was posed in 2014 and we have not found work answering it.**

### ⭐⭐⭐ The literature went to identity, and that is the same split we already made

**Ed-PUF, Cao, Cam PUF and the 2-Mpixel work all authenticate the sensor.** **RF-4 already records that sensor-intrinsic signals prove which sensor, not what the sensor saw, and belong to origin rather than scene authenticity.**

⭐ **So the field's revealed preference confirms our own taxonomy: the tractable problem is camera identity, and scene authenticity is the one everyone leaves alone.** ⚠ **Combined with the three-level resolution ceiling in [[gao-puf-sensor-unreliability-2017]], the picture is consistent: PUF-based sensing has gone to coarse scalars and device fingerprints, and not toward imaging.**

### 🚨 The patents go to L1 and this is the third such routing today

**The corpus already routes Attestiv's three granted patents and the Birthmark Standard to L1.** ⭐ **This adds a cluster in the sensor-authentication space specifically, including one titled *Authenticated digital photography system and method* and one on authenticating a CCD.**

⚠ **1G has no standing to assess patentability and has not tried, and none of these was opened.** **They are a list of titles and numbers from a general web search.** **Their value to L1 is that they exist and are findable, not that we have assessed them.**

⚠ **And the disclosure question in blocker 26a applies with force here**, because the C.I.C. has recorded that the indelible-built portfolio is intended to transfer to Lemma and this repository has an external teammate remote.

### What this closes, and what it does not

⭐ **It closes PC-32 as posed: the question was dropped, not pursued under another name, on the evidence checked.** ⚠ **It does not establish that an unclonable camera is infeasible**, and nothing here is a judgement about whether the question was right.

## Open questions

1. ⛔ **Was the question ever addressed in a venue this search would not reach?** **A systematic review and a proper patent search are both unrun.** ⚠ **Until one is, this node's finding is provisional and labelled as such.**
2. ⭐ **What does Ed-PUF actually do?** **The closest work found and it is not captured.** **An event-camera PUF authenticating both data integrity and camera identity is worth reading properly.**
3. **Why was it dropped?** ⛔ **Unanswerable from published sources.** ⚠ **The only route is asking Rührmair, which is an outreach decision and the C.I.C.'s, not 1G's**, and it sits alongside the standing Krawetz outreach item.
4. **How many CMOS image sensor PUF constructions exist?** **Cao, Cam PUF, the 2-Mpixel work, and Ed-PUF on a different sensor type.** ⚠ **The corpus held one this morning and now knows of at least four.**

## Child links to follow

- **ed-puf-event-driven-camera-authentication-2020.** ⭐ Open question 2. Forward reference: spawned but unwritten.
- **cis-puf-2mpixel-postprocessing-2021.** A third CIS PUF construction. Forward reference: spawned but unwritten.
- **sensor-authentication-patent-cluster.** 🚨 For L1, eight patent numbers listed above, none opened. Forward reference: spawned but unwritten.
