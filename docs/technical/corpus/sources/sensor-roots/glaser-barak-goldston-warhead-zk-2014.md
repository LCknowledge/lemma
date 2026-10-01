---
node: glaser-barak-goldston-warhead-zk-2014
cluster: sensor-roots
themes: [threat-models, verification-rnd, trust-in-function-not-org, sensor-root-of-trust]
status: analyzed
title: "A zero-knowledge protocol for nuclear warhead verification (Glaser, Barak and Goldston, Nature 2014): the origin of the physical zero-knowledge thread, and the clearest statement anywhere of why an information barrier is the wrong answer"
author: "Alexander Glaser (Princeton University), Boaz Barak (Microsoft Research, then Harvard), Robert J. Goldston (Princeton Plasma Physics Laboratory)"
url: https://doi.org/10.1038/nature13457
source_type: paper
date_published: 2014-06-26
date_captured: 2026-09-11
epistemic_status: "**primary, peer-reviewed, read from a publicly hosted institutional copy** at the University of Michigan Consortium for Verification Technology (760,982 bytes, extracted with pdftotext -layout at 5,532 words). ⚠ **The Nature version itself is paywalled and was NOT opened**; this is a hosted copy of the same article and is treated as such. **Read directly: the abstract, the introduction and its critique of information barriers, the marbles exposition of the zero-knowledge idea, and the framing of the neutron differential measurement.** ⚠ **NOT read line by line: the Monte Carlo diversion-scenario calculations and their statistical treatment.** ⚠ **Figures not viewed.** ✅ **This node resolves the PC-38 version ambiguity: the artifact is Nature 510(7506), 497-502, 2014**, confirmed independently from the bibliographies of two later primaries rather than from a search."
relevance: "the origin of the thread that runs through Philippe's experimental work to the 2023 Nature Communications remote-inspection paper. Its critique of information barriers is the sharpest available statement of why hiding a measurement inside trusted electronics is a weaker answer than never making the measurement."
parents: [philippe-warhead-zk-proof-2016]
children: [goldwasser-micali-rackoff-zk-1985]
cite_authors: Glaser, A., Barak, B., & Goldston, R. J.
cite_year: 2014
cite_title: A zero-knowledge protocol for nuclear warhead verification
cite_container: Nature
cite_publisher: Nature Portfolio
cite_volume: 510
cite_pages: 497-502
cite_doi: 10.1038/nature13457
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# A zero-knowledge protocol for nuclear warhead verification

## Summary

**The paper that started the physical zero-knowledge thread.** Inspectors must confirm a submitted object is a genuine warhead while learning nothing about its design. **The established answer, an "information barrier", is an automated box that measures classified data and reports only yes or no. This paper argues that box is the problem, and proposes never measuring the sensitive quantity at all.**

[[philippe-warhead-zk-proof-2016]] is the experimental demonstration of this protocol; this is the protocol.

## Key claims (with quotes)

### 1. ⭐⭐ Why an information barrier is the wrong answer, stated better than anywhere else in the corpus

> *"These barriers consist of sophisticated automated systems that process highly classified information measured during an inspection, but only display results in a yes/no manner. Such systems are inherently complex, and require both parties to trust that they have no 'trapdoors' hidden from the inspector, which could be used to cause a system to declare invalid objects as authentic, nor side channels unknown to the host, which could leak classified information to the inspector or others. **These concerns are serious obstacles to adopting such systems.**"*

**And the alternative, in one line:** the protocol is *"designed in such a way that sensitive information is never measured and so does not need to be hidden."*

### 2. The marbles, which is the clearest exposition of the complement trick

> *"Alice (the host) has two small cups both containing X marbles... She wants to prove to Bob (the inspector) that both cups contain the same number of marbles, without revealing to him what this number X is. To do so, Alice prepares two buckets, which she claims each contain (100 - X) marbles. Bob now randomly chooses into which bucket which cup is poured. Once this is done, Bob verifies that both buckets contain 100 marbles."*

**Two properties fall out of that one paragraph.** The sum is always 100 regardless of `X`, so **a passing result carries no information**. And **Bob's random assignment** is what stops Alice preparing buckets matched to a spoof.

### 3. Zero knowledge required making a proof interactive

> *"To achieve zero knowledge, Goldwasser et al. extended the traditional notion of a proof from a static text to a protocol, which involves randomization and interaction between the prover and verifier."*

**In their mapping, the host is the prover and the inspector is the verifier.**

### 4. The authors say the idea generalizes past warheads

> *"Our ideas for a physical zero-knowledge system could have applications beyond the context of nuclear disarmament. The proposed technique suggests a way to **perform comparisons or computations on personal or confidential data without measuring the data in the first place**."*

## Relevance to indelible

**All analysis in this section is 1G's.**

### ⭐⭐ The information-barrier critique is our escalation-20 argument in a different vocabulary

**An information barrier is a trusted black box that measures something sensitive and emits a verdict.** Their objection is that it requires trusting both that there is no trapdoor producing false verdicts and no side channel leaking data. **Complexity plus required trust equals unadoptable.**

⭐ **A capture device asserting "this image is authentic" from inside a TEE is an information barrier.** **The same two objections apply: trapdoor and side channel, plus Buchanan's third, that the box can be made to sign whatever the holder wants.** **This is the fourth independent literature to reach that conclusion, and the earliest of the four at 2014.**

### ⚠ But their answer is not available to us, and the reason is specific

**Their move is to arrange the measurement so the sensitive quantity never exists as data.** ⚠ **That works because the thing being protected is a secret the host wants kept, and the thing being proven is equality with a reference.**

**We have neither.** **There is no secret in a photograph of hail damage that the claimant wants protected, and there is no reference object to compare against.** ⚠ **The structure that makes physical zero knowledge work is a mutual interest in non-disclosure, and an insurance claim has no such interest on the claimant's side.**

⭐ **That is worth stating precisely, because "physical zero-knowledge proofs exist" is true and could easily be mis-carried into an artifact as though it were applicable to us. It is not, on this reading, and the reason is structural rather than technical.**

### The thread is now complete in the corpus

**2014 protocol, 2016 experimental demonstration, 2020 unclonable sensor, 2023 remote inspection of an adversary-controlled environment.** ⭐ **Boaz Barak is on the first and the last.** **This corpus now holds all four, and they are one research programme rather than four papers.**

## Open questions

1. **Does the zero-knowledge framing have anything to offer a case with no secret to protect?** ⚠ **Provisionally no, and that is worth confirming rather than assuming**, because it is the kind of negative result that saves effort later.
2. **Goldwasser, Micali and Rackoff 1985, the origin of zero-knowledge proofs**, is cited here and not in this corpus. **Foundational, and its absence is an odd gap.**

## Child links to follow

- **goldwasser-micali-rackoff-zk-1985.** The origin of interactive zero-knowledge proofs. Forward reference: spawned but unwritten.
