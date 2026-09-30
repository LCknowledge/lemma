---
node: pappu-physical-one-way-functions-2002
cluster: sensor-roots
themes: [sensor-root-of-trust, threat-models, verification-rnd, anchor-vs-reach]
status: analyzed
title: "Physical One-Way Functions (Pappu, Recht, Taylor and Gershenfeld, Science 2002), read through Pappu's MIT dissertation of the same name: the ancestor of the whole PUF family, its formal definition, and the sentence that explains why its security does not transfer to a silicon sensor"
author: "Ravikanth Srinivasa Pappu, with Ben Recht, Jason Taylor and Neil Gershenfeld on the Science paper (MIT Media Laboratory)"
url: https://cba.mit.edu/docs/theses/01.03.pappuphd.powf.pdf
source_type: paper
date_published: 2001-03-01
date_captured: 2026-09-11
epistemic_status: "⚠ **PRIMARY SOURCE SUBSTITUTION, stated plainly.** The *Science* 2002 paper (10.1126/science.1074376) is **PAYWALLED and was NOT read.** **What was read is Pappu's MIT dissertation of the same title** (cba.mit.edu/docs/theses/01.03.pappuphd.powf.pdf, 2,187,330 bytes, extracted with pdftotext -layout at 51,697 words), **which the tracker item PC-34 names explicitly and which is the fuller treatment the four-page Science paper condenses.** ⚠ **Every claim in this node is sourced to the dissertation, and nothing is attributed to the Science paper.** **Read directly: the full table of contents, Chapter 6 (the formal POWF definition and its discussion), the scattering-matrix and simulation-cost analysis in Chapters 5 and 10, the Gabor hash entropy statistics in Chapter 8, the tamper-resistance experiment in 8.3, and Chapter 11's conclusions and future work.** ⚠ **NOT read line by line: Chapter 5's full optical-physics derivations, Chapter 7's system engineering, and Chapter 9's protocols.** ⚠ **Figures were not viewed**; the tamper-resistance result is taken from its numeric statement in the body text, not from the images it describes."
relevance: "the ancestor cited from four nodes in this corpus and captured in none until now. Its priority was raised the same day by Brzuska et al., who state that only optical PUFs met their challenge-space requirement. Reading it supplies the reason, and the reason is what decides whether a CMOS image sensor PUF can inherit any of this."
parents: [brzuska-pufs-universal-composition-2011, ruhrmair-secret-free-security-2022]
children: [cis-puf-sorting-attacks, ruhrmair-vp-physical-implementation-2015]
cite_authors: Pappu, R. S.
cite_year: 2001
cite_title: Physical one-way functions
cite_container: Doctoral dissertation, Massachusetts Institute of Technology
cite_publisher: MIT Media Laboratory
cite_identifier: "Read in place of the paywalled Science 2002 paper (Pappu, Recht, Taylor & Gershenfeld, Science 297(5589), 2026-2030, 20 September 2002, 10.1126/science.1074376, PMID 12242435), which was NOT opened. Retrieval re-attempted by S0 on 20 September 2026 and failed: the publisher is paywalled, the MIT Media Lab mirror at web.media.mit.edu returns 404, and PubMed and Semantic Scholar returned consent walls rather than content. The dissertation remains the read source."
cite_type: thesis
cite_status: ratified
cite_provenance: external
---

# Physical One-Way Functions

## Summary

**The origin of the field.** Pappu builds an authentication token from an epoxy slab with glass microspheres scattered through it, illuminates it with a laser, and turns the resulting speckle pattern into a short binary identifier via a Gabor hash. **The claim is that the token cannot be cloned and its identifier cannot be predicted, because the physical disorder inside it is both unrepeatable to manufacture and impractical to characterize.**

**This is the paper every PUF node in this corpus descends from, and it had never been captured here.** ⭐ **Reading it now, one day after Brzuska et al. said only optical PUFs meet their challenge-space bar, supplies the reason why, and the reason does not transfer to silicon.**

## Key claims (with quotes)

### 1. The formal definition, in four parts

A physical one-way function `f: {0,1}^l x {0,1}^k -> {0,1}^n` where `l` is polynomial in a physical resource such as volume, energy, space or matter:

- **"a deterministic physical interaction between P and Σ which outputs y in O(1), i.e. constant, time"**
- **"Inverting f using either computational or physical means requires Ω(exp(l)) queries to the system Σ"**
- **Simulating `y` given `X` and `P` requires polynomial resources (a *weak* POWF) or exponential resources (a *strong* POWF)**
- **"Materially constructing a distinct physical system Σ' such that its unknown state X' = X is hard"**

**The weak/strong split exists for a specific attack:** *"If the simulation in the forward direction were O(poly(l)), then the adversary could potentially mount a brute-force attack to discover the probe state by simulating the interaction between the all possible probes and the given system."*

### 2. ⭐ Fabrication complexity, which is Pappu's own contribution and the ancestor of the UNO argument

> *"the concept of fabrication complexity... bounds the information, energy, and time required to fabricate a physical system in a specific internal state... As far as I can tell, previous authors have not addressed the question of the total computational and physical resources required to construct a specific instance of a physical system."*

And the reason it matters, stated bluntly: **"In our case, all security vanishes if a physical system is cloned. It is therefore important to know the minimum effort required to clone a given physical system."**

### 3. 🚨 The sentence that decides whether this transfers, and it is easy to miss

For a 10x10mm slab at 0.5 micron wavelength, the scattering matrix is `N x N` with **`N ≈ 10^10`, so 10^20 elements**, and storing it **"would require disk space well beyond the capabilities of modern storage devices."** He concludes it is impractical to discover the scattering matrix.

**Then, immediately:**

> *"If, however, the scattering matrix were made available, determining a single response would require O(N) ≈ 10^10 operations, **which is practical, given current computing speeds**."*

🚨 **The security of the optical PUF rests on the DESCRIPTOR BEING TOO LARGE TO OBTAIN OR STORE, not on simulation being hard.** **Given the descriptor, simulation is practical and he says so.**

### 4. Tamper evidence, demonstrated with a drill

A 1mm drill was used to make **"a very shallow indentation"** whose **diameter was smaller than the laser beam** used to interrogate the token. Re-interrogating gave a Gabor hash with **fractional Hamming distance 0.464, meaning 1,113 differing bits.** **A sub-beam-width physical disturbance produces a near-maximally different identifier.**

### 5. ⚠ The blessing and the curse, in his words

> *"the high sensitivity of the speckle pattern is both a blessing and a curse. High sensitivity makes tamper resistance possible while it also amplifies the effects of wear-and-tear on the authentication token. This trade-off must be considered in the design of the features used to derive the unique identifier."*

### 6. ⚠ Nominal bits are not independent bits

The Gabor hash string is 2,400 bits. **The effective number of independent binary degrees of freedom is 228**, derived from the experimental mean and variance (`p = 0.4981`, `σ² = 0.0011`), and confirmed by fitting an `(N = 228, p = 0.5)` binomial to the distribution of unlike-token Hamming distances. **"each bit in the Gabor Hash is not statistically independent of its neighbors."**

### 7. The definition is admitted to be implementation-shaped

From future work: *"some work needs to be done to sharpen the definitions of physical one-way functions and fabrication complexity to make them as general and physical-system-independent as possible. **The influence of coherent multiple scattering is writ large on the existing definitions.**"*

## Relevance to indelible

**All analysis in this section is 1G's.**

### 🚨 This closes the loop on the CMOS image sensor PUF, and the three sources now form one argument

**Yesterday and today the cluster accumulated three constraints from three directions. Pappu supplies the mechanism that unifies them.**

- **Brzuska 2011 said** withstanding even temporary adversarial access needs a super-polynomial challenge space, and **"currently only optical PUFs satisfy this."** He did not say why.
- **Pappu says why.** An optical PUF's descriptor is a `10^10 x 10^10` scattering matrix. **The security is that you cannot obtain or store the descriptor.**
- ⭐⭐⭐ **A CMOS image sensor PUF's descriptor is a per-pixel fixed-pattern-noise map.** **That is on the order of the pixel count, so megabytes, and it is entirely storable.** **The property that makes Pappu's construction secure is precisely the property a sensor-derived PUF does not have.**
- **Rührmair 2022 reaches the same place by taxonomy:** the CIS PUF is case (ii), a secret that is merely hard to extract.
- **And PC-35's sorting attack attacks exactly that**, via transitive relations among pixel-address pairs. ⛔ **Still read from abstract only and still not relied on.**

⚠ **This is the most consequential finding of the walk so far and it should be stated carefully: it does not kill the sensor-root direction.** **It says that a sensor-root design cannot inherit the optical PUF's security argument, and must supply its own.** **Any design that cites Pappu or Cao as precedent without addressing descriptor size is making an argument it has not earned.**

### The three security arguments in this cluster are now distinct, and conflating them would be an error

**Naming them properly, because the corpus has been treating them as one family:**

| Construction | What makes it secure | What breaks it |
|---|---|---|
| **Pappu's optical PUF** | The descriptor is too large to obtain or store | Obtaining the scattering matrix. Simulation is then *practical* |
| **SIMPL / PPUF** (Rührmair) | The descriptor is PUBLIC; simulation is deliberately slower than measurement | Closing the time gap `tPred` |
| **UNO** (Rührmair) | Physical fabrication of a clone is infeasible even given published properties | Better 3D fabrication |

⚠ **Pappu's is the only one of the three whose security argument is indexed to a technology curve rather than to a complexity claim.** *"Beyond the capabilities of modern storage devices"* was written in 2001. **10^20 elements remains infeasible today, so the conclusion holds; the form of the argument is worth noticing, because storage curves move and complexity bounds do not.**

### ⚠ The wear-and-tear tension is a deployment problem for us specifically

**A sub-beam-width drill mark produced a 0.464 fractional Hamming distance.** ⭐ **That is excellent tamper evidence and a serious reliability warning in the same number.**

**Pappu's token sits in a reader under controlled conditions. A phone sensor spends three years in a pocket**, through thermal cycling, mechanical shock, and lens contamination. ⚠ **A root of trust whose identifier changes when you scratch it is a root of trust that changes when the device ages.** **Any sensor-root proposal has to state its expected drift over a device lifetime, and none of the nodes in this cluster does.**

### The entropy honesty point, which we should adopt for ourselves

**2,400 nominal bits, 228 independent ones.** ⭐ **If we ever state an entropy figure for a physical root, it must be the measured independent-degrees-of-freedom figure and not the string length**, and Pappu's method for getting there, fitting a binomial to the distribution of unlike-pair Hamming distances, is the standard to copy. **This is the same class of discipline as the margin ladder: state the number that survives the obvious question.**

### What this does not touch

**Nothing here bears on the anchor tier**, which does not rest on any physical root. **And the constraint is about sensor-derived PUFs specifically, not about the broader question of whether a physical property can be proven remotely**, which is the virtual-proofs line and remains open.

## Open questions

1. ⭐⭐⭐ **What is the descriptor size of Cao's CMOS image sensor PUF, precisely?** **This is now the single most decision-relevant open question in the cluster.** It is a calculation against a paper already in the corpus, not new reading. **If the descriptor is storable, the construction cannot borrow Pappu's or Brzuska's security argument and needs its own.**
2. **Does any published sensor-based PUF have a super-polynomial challenge space?** **If none does, that is a finding about the whole sub-field and should be stated as one.**
3. **What drift do sensor-derived PUFs show over a device lifetime?** Not addressed in any node here. **A design cannot be assessed without it.**
4. **Has fabrication complexity been developed by anyone since 2001?** Pappu says nobody had addressed it before him and proposes Kolmogorov complexity as the tool. ⛔ **Whether that programme went anywhere is unknown to this corpus.**

## Child links to follow

- **cis-puf-sorting-attacks** (PC-35). ⛔ Blocked. **Its value rises again: it is the empirical test of the descriptor-size concern.**
- **ruhrmair-vp-physical-implementation-2015.** Already captured. ⚠ **Its optical proofs use exactly Pappu's construction, and this node should be read alongside it when that one is next edited.**
- **Fabrication complexity as a research programme after 2001.** Open question 4. Forward reference: spawned but unwritten.

---

## Verification pass by S0, 20 September 2026

**The dissertation was supplied by the C.I.C. and re-extracted locally with `pdftotext -layout` at 51,697 words.** **This confirms the node's existing reading and adds one precision that changes how the source should be used.**

**Pappu names three required properties, verbatim:**

> Unique: The number of independent degrees of freedom in the output space should be large.
>
> Tamper-resistant: The output of the physical system must be very sensitive to changes in the state of the probe or the system itself.
>
> Unforgeable: It must be very difficult to clone the physical system in such a way that the cloned version produces identical responses to all probe states.

**The precision: Pappu's "tamper-resistant" is defined as OUTPUT SENSITIVITY, not as resistance to interference.** **A tampered system still responds; it responds differently, and the difference is detectable.** **In the vocabulary this corpus uses that is tamper-EVIDENCE, not tamper-proofing.**

**So the founding paper of the entire PUF family already made the move that Moran and Naor made independently four years later: the useful property is detectability rather than prevention.** **Unforgeability is the separate, preventive property, and Pappu keeps the two apart.**

**Two further things the full text establishes:**

**The physical-to-algorithmic correspondence is explicit and demonstrated rather than asserted.** Physical one-way hash functions are shown to be *"collision-resistant"* and to *"exhibit the avalanche effect, i.e., a small change in the physical system causes a large change in the hash value."*

**"Fabrication complexity" is introduced** as a way of quantifying the difficulty of materially cloning a physical system with an arbitrary internal state. **The work is philosophically descended from Wiesner's quantum money.**

**The 2002 *Science* paper remains unread and the citation stays pointed at this dissertation.** **Retrieval of the Science version was attempted again on 20 September and failed at the publisher, at the MIT Media Lab mirror, and at two indexes.**
