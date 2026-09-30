---
node: gao-virtual-proof-applications-2015
cluster: sensor-roots
themes: [sensor-root-of-trust, verification-rnd, threat-models, applied-stack]
status: analyzed
title: "Secure Key Exchange Protocol based on Virtual Proof of Reality and Secure Goods Supply Chain and Key Exchange with Virtual Proof of Reality (Gao et al., IACR ePrint 2015/524 and 2015/1239): the first electrical construction of a virtual proof of destruction, and a lineage correction, the sensor PUF came before the virtual proof"
author: "Yansong Gao (2015/524); Yansong Gao, Damith C. Ranasinghe, Said F. Al-Sarawi and Derek Abbott (2015/1239), University of Adelaide and Auto-ID Labs"
url: https://eprint.iacr.org/2015/1239
source_type: paper
date_published: 2015-12-23
date_captured: 2026-09-11
epistemic_status: "**primary, both read from IACR ePrint** (339,600 and 711,484 bytes, extracted with pdftotext -layout at 1,975 and 7,696 words). **Read directly: both abstracts, 2015/524's introduction and its account of the sensor-PUF-to-virtual-proof lineage, and 2015/1239's three stated contributions, organization and conclusion.** ⚠ **NOT read: the protocol constructions, the experimental data, and the memristor-PUF circuit analysis in either paper.** ⚠ **Both are ePrints, not peer-reviewed venue papers**, and 1G did not establish whether either was subsequently published. ⚠⚠ **INDEPENDENCE NOTE: these authors are the same Adelaide group behind [[gao-puf-sensor-unreliability-2017]] and [[gao-puf-review-nature-electronics-2020]].** **The PUF-sensor line, the virtual-proof application line and the field's flagship review are substantially one laboratory, and the corpus should stop treating them as three independent sources.**"
relevance: "PC-31 asked what applications of virtual proofs exist beyond the framework. They supply two, including the first electrical-circuit construction of a virtual proof of destruction, and they correct the lineage this corpus has been carrying."
parents: [ruhrmair-vp-physical-implementation-2015, gao-puf-sensor-unreliability-2017]
children: [rosenfeld-sensor-pufs-2010, memristor-puf-hybrid]
cite_authors: Gao, Y., Ranasinghe, D. C., Al-Sarawi, S. F., & Abbott, D.
cite_year: 2015
cite_title: Secure goods supply chain and key exchange with virtual proof of reality
cite_container: IACR Cryptology ePrint Archive
cite_publisher: International Association for Cryptologic Research
cite_identifier: "Report 2015/1239, read with Report 2015/524"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# Virtual proofs applied: key exchange and goods supply chains

## Summary

**Two 2015 ePrints taking Rührmair's virtual proofs out of the framework and into applications.** The first uses a virtual proof to establish a shared symmetric key without public-key cryptography. The second extends that and adds **the first electrical-circuit construction of a virtual proof of destruction**, using a hybrid memristor-PUF, applied to securing goods through an untrusted supply chain.

## Key claims (with quotes)

### 1. ⭐⭐ A lineage correction: the sensor PUF came first

> *"The sensor PUF is a variant PUF that co-mingles sensing with challenge-response processing... **The sensor PUF makes sensor and crypto module inseparable by merging sensing with cryptography**, which ensures authenticity and veracity of measurements in a untrusted remote environment. Recently, **Ruhrmair et al. generalize the application of sensor PUF and named it as VP**."*

**On this account the order is: sensor PUFs (Rosenfeld et al. 2010), then the virtual proof as their generalization (Rührmair 2014 and 2015), then applications (these papers).**

### 2. The key exchange property

> *"The key transfered in this protocol is only seen by the prover and hidden from **not only the adversary but also the verifier**. While only the verifier can successfully discover it."*

### 3. ⭐ The three contributions of 2015/1239

1. *"we extend the VP of temperature and position to secure key exchange as an alternative to resorting to public key cryptography."*
2. ⭐⭐ *"we demonstrate **the first electrical circuit-based construction of VP of modification/destruction of an object** based on a new hardware security primitive combining memristors and the PUF (**memristor-PUF**), which utilizes the dynamic randomness of memristor inherent in its reprogramming and the static random responses of the PUF."*
3. *"the VP of modification/destruction of the memristor-PUF is able to secure transmission of goods even the supply chain is untrusted."*

### 4. What a virtual proof is, in their words

> *"The VP allows one party, the prover, making a physical statement to the other party, the verifier, over a digital communication channel **without using any secret keys except the message sent between these two parties**. The physical statement could be a physical feature, eg. temperature, or phenomena, eg. destruction."*

## Relevance to indelible

**All analysis in this section is 1G's.**

### ⚠⚠ The independence correction, and it matters across several nodes

**The corpus now holds four sources from the Adelaide group: these two ePrints, the PUF Sensor paper, and the Nature Electronics review that the cluster used to calibrate every maturity claim.** ⭐ **Gao, Al-Sarawi and Abbott appear on all of them.**

⚠ **That is not a criticism of the work, and the review remains the field's flagship.** **But the cluster has been treating a review, a construction and two applications as mutually corroborating, and they are substantially one laboratory.** ⭐ **The same discipline the corpus applied to Krawetz and PASAWG applies here: say the overlap where it exists.** **Where the Adelaide work and Rührmair's agree, that IS two independent groups; where three Adelaide papers agree, it is one.**

### ⭐ Virtual proof of destruction is a different shape from anything else in this cluster

**Every other mechanism here proves a property is present.** ⭐ **A virtual proof of destruction proves that something was destroyed or modified**, which is a proof about an irreversible event rather than about a current state.

⚠ **It does not transfer to capture and it is worth understanding why, because the reason is instructive.** **Destruction is verifiable because it is monotonic: once the object is altered, it cannot be restored, so a later measurement cannot be forged back into the earlier state.** ⭐ **That monotonicity is exactly what our anchor exploits in a different medium: a public append-only record is monotonic in the same sense, and it is why an adversary cannot make a file predate its own anchoring.**

**Stated carefully: the analogy is structural and not an equivalence.** ⚠ **They prove a physical irreversibility; we rely on a ledger's append-only property, which is an operational assumption about Sui rather than a law of physics.** **Claim law's dependency rule already requires us to say that, and this is a clean illustration of the difference.**

### The memristor thread appears for the third time

**Nano-PPUF in 2012, the CMOS-compatible PPUF proposals PC-40 surfaced, and the memristor-PUF here.** ⭐ **Memristors are the recurring answer when this literature wants dynamic, reprogrammable randomness in a circuit.** ⚠ **Nothing in it is a sensor and nothing is an image sensor**, so it does not advance the imaging question. **Recorded because a component that keeps reappearing across fifteen years is worth knowing about before a design conversation, not during one.**

### What this does not give us

⚠ **Neither paper concerns imaging, capture, or anything we would anchor.** **Their physical statements are temperature, position and destruction.** ⭐ **They are useful as evidence that the virtual-proof framework has been applied beyond its origin paper, which is what PC-31 asked, and that is all they establish.**

## Open questions

1. **Were either of these published beyond the ePrint archive?** ⛔ **Not established.** ⚠ **An ePrint that never reached a venue is weaker evidence than one that did, and the corpus should know which.**
2. ⭐ **What is in Rosenfeld, Gavas and Karri, *Sensor physical unclonable functions*, IEEE HOST 2010?** **It appears to be the origin of the sensor-PUF concept that the virtual proof generalizes.** ⚠ **The corpus holds a Rosenfeld node already; whether it is this paper should be checked before a duplicate is written.**
3. **Has a virtual proof of destruction been built for anything other than a memristor circuit?** ⛔ **Unknown.**
4. ⚠ **How much of this cluster's apparent consensus is one laboratory?** **A question about our own reading rather than about the sources, and worth answering before any synthesis.**

## Child links to follow

- ~~**rosenfeld-sensor-pufs-2010**~~ ✅ **CHECKED 11 Sep: no duplicate needed.** Rosenfeld is already covered in [[puf-sensor-securing-physical-measurements]], which this cluster holds. ⚠ **Open question 2 narrows to whether that node covers the HOST 2010 paper specifically**, and should be answered by reading the existing node rather than by capturing a new source.
- **memristor-puf-hybrid.** The third appearance of the memristor thread. Forward reference: spawned but unwritten.
