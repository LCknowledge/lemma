---
node: puf-sensor-securing-physical-measurements
cluster: sensor-roots
themes: [sensor-root-of-trust, capture-provenance, hardware-tee, anchor-vs-reach, verification-rnd]
status: analyzed
title: "A PUF Sensor: Securing Physical Measurements (Ma, Gao, Kavehei, Ranasinghe, 2017), and the literature it names"
author: Hua Ma, Yansong Gao, Omid Kavehei, Damith C. Ranasinghe (Auto-ID Labs, University of Adelaide; RMIT)
url: https://ieeexplore.ieee.org/document/7917639/
source_type: paper
date_published: 2017-03-01
date_captured: 2026-09-10
epistemic_status: "**NODE REPLACED 10 September 2026 because the full text arrived. Read in full from the IEEE version of record supplied by the C.I.C.**, extracted locally with `pdftotext -layout`. **The previous version of this node was written from the abstract and introduction alone** while the paper was paywalled, and it was correctly held at `cite_status: unverified` for that reason. **This replacement follows the corpus rule that a node written from a partial source is replaced, not amended, when the full source arrives.** Peer-reviewed workshop paper, IEEE PerCom Workshops 2017. **Results are a feasibility demonstration on Ring Oscillator PUFs using experimental data, not a deployed or fabricated sensor product.**"
relevance: "the clearest statement in the literature of the property the sensor-roots dive is chasing, that cryptographic processes and sensing become inseparable. It is also the paper that names the two top-venue research programmes on proving physical facts, neither of which this corpus holds."
parents: [cmos-image-sensor-puf]
children: [ruhrmair-virtual-proofs-of-reality, fisch-freund-naor-physical-zk, rosenfeld-sensor-pufs-2010, rajendran-sensorpuf-pressure]
cite_authors: Ma, H., Gao, Y., Kavehei, O., & Ranasinghe, D. C.
cite_year: 2017
cite_date: 2017, March
cite_title: "A PUF sensor: Securing physical measurements"
cite_container: IEEE International Conference on Pervasive Computing and Communications Workshops
cite_publisher: Institute of Electrical and Electronics Engineers
cite_doi: 10.1109/PERCOMW.2017.7917639
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# A PUF Sensor: Securing Physical Measurements

## Summary

**The design that does what Cao's deliberately does not: it folds the measured physical quantity into the response itself.**

The mechanism inverts a standard assumption. PUF designers treat **response unreliability as a defect** to be corrected before a key can be derived. This paper treats that unreliability as **the sensing channel**. A PUF's response varies with supply voltage; drive the supply voltage from a transducer, and the response becomes a function of both the device's manufacturing randomness and the physical quantity being measured.

Because almost any physical phenomenon can be converted to a voltage, the authors argue this yields a **universal PUF sensor**.

## Key claims (with quotes)

### The property, stated in one sentence

> "for a PUF sensor, **cryptographic processes and sensing are inseparable**."

> "we investigate the possibility to exploit **unreliability** of a physical unclonable function (PUF) resulting from its **sensitivity to variations in supply voltage** conditions **to guarantee the veracity of physical measurements** from potentially **any transducer** capable of converting a physical phenomenon to a voltage signal."

**Note the word the authors chose: veracity of the measurement.** Not identity of the device.

### Why voltage rather than a specific quantity

> "Instead of only sensing a specific PQ, eg., temperature or light, sensing electrical signals, eg., voltage, is more attractive, because the chosen electrical parameter is versatile. Various types of PQs such as **temperature, humidity, sound energy**, can eventually be converted into electrical signals using a transducer that can be used to influence the reliability of a PUF."

Supply voltage is chosen because it is **"the most dominant external condition responsible for response unreliability"** in Arbiter and Ring Oscillator PUFs, both realizable in standard CMOS.

### ⭐⭐ The two research programmes it names, and neither is in this corpus

**This is the most valuable content in the paper for us.** The related-work section maps the branch:

* **Rosenfeld, Gavas and Karri (HOST 2010)** *"first conceived the use of a PUF as a sensor to overcome the need for a separate crypto module."* They sensed light, **using simulated data**.
* **Rajendran, Tang and Karri (ISCAS 2016)** validated a **MEMS-relay-based PUF sensor sensing pressure**, also **using simulation results**.
* **⭐⭐ Rührmair et al., *Virtual Proofs of Reality and their Physical Implementation*, IEEE Symposium on Security and Privacy, 2015, pp. 70 to 85.** A **virtual proof (VP)** *"assures the proof of a physical statement over an untrusted digital communication channel from the prover to the verifier **without relying on cryptographic algorithms**. In this approach, a prover first claims a physical statement and then proves it to the verifier."* **Demonstrated experimentally on temperature.**
* **⭐⭐ Fisch, Freund and Naor, *Physical Zero-Knowledge Proofs of Physical Properties*, CRYPTO 2014, pp. 313 to 336.** Named here as the concept VPs are **"complementary to."**
* **Rührmair et al., US Patent Application 13/250,534, *Method for security purposes*, filed 30 September 2011.**

> **The sentence that closes the section: "All the above works demonstrate that PUF sensors can actually sense and hide from an adversary specific physical measurements."**

### What was actually validated

**Experimental data from Ring Oscillator PUFs.** Sensing capability is quantified by how far the intra-distance moves across the measured range: response instability **"increased from less than 10% to more than 30%"** as the physical quantity varied. The method selects challenges that produce *unreliable* bits, the exact bits a conventional design discards.

### The stated future work, which is the honest limits section

> "Further work is required to address several challenges: i) **to increase the resolution of sensing** and avoid employing a larger number of CRPs, the **sensitivity of responses to the PQ needs to be amplified**; ii) further **improving p^intraPQ by reducing the influence from unwanted PQs**... may be achieved by PUF designs invariant to temperature changes, more specifically, from -20C to 120C; and iii) **a lightweight protocol that can be employed with a PUF sensor should be developed**."

### ⚠ And it is a prover-verifier protocol with an enrolment phase

The scheme has **two phases, enrolment and sensing**. The verifier obtains RO frequencies and generates challenge-response pairs during enrolment, holds them, and later compares received responses against the enrolled set. The enrolment interface is **disabled or destroyed once enrolment completes**.

## Relevance to indelible

**1. This is the branch Cao rejected, and the two papers together define the gap precisely.** [[cmos-image-sensor-puf]] states that its response is **independent of external illumination**, and presents that as a security feature, because it makes sensor decoupling infeasible. **This paper makes the response dependent on the measured quantity on purpose.** The same property is a defect in one paper and the entire contribution in the other.

> **The trade, as the two papers jointly establish it: a sensor PUF whose response is independent of the measurement is robust enough to be a key and blind to the world. A sensor PUF whose response depends on the measurement can witness the world and is correspondingly harder to keep stable. Both were published, by overlapping groups, and neither claims to have both properties at once.**

**2. It supplies the vocabulary we have been missing.** Our own canon reaches for phrasings like *two processes become one*. **The literature's term is a PUF sensor, and the security property is a virtual proof of a physical statement.** Using the field's language rather than ours makes our position checkable by outsiders and much harder to dismiss.

**3. ⚠ It inherits the registrar problem, which is now a pattern rather than an incident.** Cao requires a secure CRP database held by a trusted party. This paper requires an enrolment phase and a verifier holding enrolled responses. **Every design in this family so far assumes a party that knows the device before the measurement matters.** Our stated invariant is that anyone re-derives the proof with no backend. **That tension is not a detail and it recurs at every node in this cluster.**

**4. The maturity of the field must be stated accurately.** Rosenfeld sensed light **in simulation**. Rajendran sensed pressure **in simulation**. Ma demonstrated **on RO-PUF experimental data**, not a fabricated sensor. Rührmair demonstrated a VP **on temperature**. **Nobody in this chain has built a camera.** No artifact may imply this is a shelf technology.

**5. It bears directly on RF-4 and RF-6 and does not resolve either.** The sensitivity the paper wants to amplify is sensitivity to a physical quantity, not to time. **Nothing here bounds when a response was produced**, which is the same gap [[cmos-image-sensor-puf]] leaves and which RF-6 names.

## Open questions

1. **Does the light-sensing case survive contact with reality?** Rosenfeld's light PUF was simulated, and Cao rejects it as decouplable, meaning an adversary controls the illumination and therefore the measurement. **For a camera, the adversary controlling the light is the ordinary case, not an attack.**
2. **What does Rührmair's virtual proof actually prove, and under what assumptions?** ⭐ **The single highest-value unread item in this cluster.** IEEE S&P 2015 is a top venue and the concept is the problem statement we have been circling.
3. **What do physical zero-knowledge proofs of physical properties establish?** Fisch, Freund and Naor at CRYPTO 2014. **Naor is foundational, so this is unlikely to be a fringe idea.**
4. **Can any of it be made to work without an enrolled registrar?** Asked at every node in this cluster and answered at none.
5. **Is the resolution problem fatal for imaging?** Sensing capability here is measured as a shift in bit instability. **An image is a very large number of measurements, and whether per-pixel resolution is even the right frame is unexamined.**

## Child links to follow

- ⭐⭐ [[ruhrmair-virtual-proofs-of-reality]]: *Virtual Proofs of Reality and their Physical Implementation*, IEEE S&P 2015. **Highest priority in the cluster.**
- ⭐⭐ [[fisch-freund-naor-physical-zk]]: *Physical Zero-Knowledge Proofs of Physical Properties*, CRYPTO 2014.
- [[rosenfeld-sensor-pufs-2010]]: the origin of the PUF-as-sensor idea, light, simulated.
- [[rajendran-sensorpuf-pressure]]: MEMS relay pressure PUF sensor, ISCAS 2016, simulated.
- **Rührmair et al., US Patent App. 13/250,534**, for L1 alongside the sensor-roots prior-art sweep.

```refs
- key: ruhrmair-virtual-proofs-2015
  authors: Rührmair, U., Martinez-Hurtado, J., Xu, X., Kraeh, C., Hilgers, C., Kononchuk, D., Finley, J. J., & Burleson, W. P.
  year: 2015
  title: Virtual proofs of reality and their physical implementation
  container: 2015 IEEE Symposium on Security and Privacy
  pages: 70-85
  publisher: Institute of Electrical and Electronics Engineers
  type: journal
  status: unverified
- key: fisch-freund-naor-physical-zk-2014
  authors: Fisch, B., Freund, D., & Naor, M.
  year: 2014
  title: Physical zero-knowledge proofs of physical properties
  container: Advances in Cryptology (CRYPTO 2014)
  pages: 313-336
  type: journal
  status: unverified
- key: rajendran-sensorpuf-pressure-2016
  authors: Rajendran, J., Tang, J., & Karri, R.
  year: 2016
  title: Securing pressure measurements using SensorPUFs
  container: 2016 IEEE International Symposium on Circuits and Systems (ISCAS)
  pages: 1330-1333
  publisher: Institute of Electrical and Electronics Engineers
  type: journal
  status: unverified
- key: ruhrmair-method-for-security-purposes-patent
  authors: Rührmair, U., Stutzmann, M., Finley, J., Jirauschek, C., Csaba, G., Lugli, P., Biebl, E., Dietmueller, R., Mueller, K., & Langhuth, H.
  year: 2011
  title: Method for security purposes
  identifier: U.S. Patent Application No. 13/250,534
  publisher: U.S. Patent and Trademark Office
  type: patent
  status: unverified
```
