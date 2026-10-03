# Research Frontiers

**Purpose:** Stage the capabilities that are **strategically central but research-grade** — they depend on advancing cryptography or unsolved problems, not just engineering time. This is deliberately separate from `PRIVACY_AND_INTEROP_ROADMAP.md`: the **roadmap** = "we will build this"; **frontiers** = "this needs a breakthrough / a hard problem to be solved first." Keeping them apart keeps the roadmap honest about what is actually buildable.

> **Honesty Floor:** nothing here is claimed as buildable now. Each item names the **goal**, the **hard part**, and the **honest current limit**. Promote an item to the roadmap only when its hard part is genuinely solved. (If a frontier grows into multiple documents, promote this file to a `researchFrontiers/` folder.)

> **Source:** the June 2026 verification-topology design thread (see `canon/USE_CASE_SIMULATIONS.md` S2). Cross-referenced from `canon/DESIGN_HARDENING.md` and `canon/PRIVACY_AND_INTEROP_ROADMAP.md`.

> **Boundary (to prevent redundancy):** this file holds **indelible's own open research problems** (RF-1..n). The **external research landscape** (what others are building/publishing, mapped node by node) lives in [`epistemic-stack/`](epistemic-stack/); it *feeds* this file, a frontier graduates here only when the external work plus our own reasoning defines a concrete indelible research problem.

---

## RF-1 — Provable longitudinal verification that survives re-encoding

**Goal:** verify a re-encoded, in-the-wild copy with a *binary, mathematically-provable* result, not a subjective confidence score.

**Hard part (a fundamental tension, not an engineering gap):** cryptographic collision-resistance requires **byte-exactness** (dies on any recompression); surviving the internet requires **tolerance** (inherently fuzzy and therefore forgeable). **No single mechanism is both crisp-cryptographic and re-encode-robust on the raw pixels.** The path is to carry a cryptographic signature *inside a robust channel* (steganographic mark / C2PA soft-binding) — but to make *that* provable it must be a **content-bound signature over a stable robust feature representation**, and extracting features that are both stable under re-encoding *and* specific enough to bind is the open problem.

**Honest current limit:** exact hash + hardware signature over the **original file** is the only AI-proof anchor (see DESIGN_HARDENING — Verification Integrity). The robust layer is **reach/discovery + graded evidence**, never proof; an AI-crafted feature-collision plus signature replay can forge a *"likely"* at the margins (never a *"verified"* — that rung is reserved for byte-identity at the anchor).

---

## RF-2 — Consented blind verifiability of a sovereign capture

**Goal:** let a verifier confirm a wild image matches a creator's **sovereign (encrypted)** capture *without* the plaintext being exposed to anyone — the creator's "blind-verify" opt-in dial.

**Hard part:** the comparison must touch plaintext *somewhere*, and every host is a problem — client-side decrypt = the verifier extracts the original (**content-extraction**, worse than the oracle, sovereign-specific harm); a server/enclave = a **honeypot** that regresses the trustless property; the creator authoring a **ZK proof of perceptual match** is the right shape but ZK-over-perceptual-similarity is impractical today. Decentralized confidential compute (Midnight-class ZK / threshold-MPC) **distributes** the trust rather than creating one honeypot — the correct direction — but relocates the hard ZK-similarity problem rather than solving it. (Note: Sui/Walrus are *public* and cannot host confidential compute; Monero=private payments, Matrix=private messaging — wrong tools.)

**Load-bearing constraint:** the **match-bit is itself the leak** — a "does P match X?" service is the **confirmation oracle reborn**, leaking *content* (the *what*) even when *identity* (the *who*) is decoupled. So this dial must be **oracle-first, consent-gated**: authorized verifiers, query caps, time windows — never a public endpoint — and the creator must consent to *content-confirmability*, not merely "anonymous verification."

**Honest current limit:** not buildable as a zero-leak + trustless dial today. Near-term realizable form: creator publishes a **consented robust descriptor** for a *specific* capture, queries hard-gated. Zero-leak form awaits practical ZK-similarity. Capped at *"likely"* regardless (RF-1 ceiling).

---

## RF-3 — Non-interactive, session-scoped hardware (TEE) capture signing

**Goal:** a **per-capture** hardware attestation (the B2 signature) that does **not** interrupt the capture flow with a secure-element prompt per shot.

**Hard part:** naive per-capture Seed Vault signing throws a prompt *mid-session*, shattering the frictionless gasless UX abstracted via the ephemeral/sponsored-key architecture (DECISIONS ADR-001). The solve is a **session-scoped secure-element signing key**, authorized **once** per session, that signs each capture **in-pipeline with no prompt** — reconciling hardware-rooted per-capture attestation with zero-popup flow. (Seed Vault = Solana Mobile's secure key store; TEEPIN = the broader attestation framework.)

**The second hard part, and it sits underneath the first. Added 9 September 2026 by 1G, from the escalation-20 walk.** The paragraph above describes a **user experience** problem. There is a **security** problem beneath it that is larger, and RF-3 read as though solving the prompt would deliver attested capture. It would not.

**A signing key that lives on a device the adversary controls can be used by that adversary.** They do not need to extract it. With root, they ask the secure element to sign whatever bytes they like, and the signature is valid. Android Key Attestation cannot detect a device rooted **by exploit** rather than by bootloader unlock, because the bootloader stays locked and the verified-boot keys are unmodified. **Buchanan demonstrated this with working forgeries against the highest C2PA assurance level in August 2026 and Google closed the report "Won't fix (infeasible)."** Krawetz named the same structure from first principles in February 2024. **The flaw is not an Android bug. It is inherent to TEEPIN, StrongBox, Titan M2 and the Secure Enclave alike.** See [[buchanan-c2pa-android-broken-2026]] and [[krawetz-c2pa-trust-model-critique]].

**The known defense, and its price.** *Vronicle* (arXiv 2109.12712) is the strongest academic construction here, and it resists root-by-exploit **only** in its TEE-camera variant, where **the camera application itself runs inside the TEE**. Its deployable SafetyNet-camera variant explicitly does not. That is the whole-pipeline rearchitecting Buchanan independently concluded nobody will do. **A session-scoped key signing in-pipeline is the SafetyNet shape, not the TEE-camera shape.** See [[vronicle-tee-video-provenance]].

**And the limit that binds us specifically.** Vronicle declares physical attacks, side channels and TEE vulnerabilities **out of scope** while correctly treating the camera operator as malicious. **A malicious operator is the one party with unlimited physical possession.** In insurance the claimant owns the phone, so **Vronicle's out-of-scope adversary is our actual adversary**, and no design in this literature addresses it.

**Honest current limit:** B2 on-chain signature verification is written + unit-tested (teammate Stream A, merged to source, **not deployed**); per-capture hardware signing on-device does **not** exist yet (the MWA "session bind" signs once at session start, not per capture). Today's integrity rests on `content_hash` (SHA-256). Solvable; not a near-term build.

**Honest limit on what RF-3 can ever claim, which is the part that was missing.** **Per-capture hardware attestation raises adversary cost. It never proves origin.** No result in this frontier will license *attested at capture*, *hardware-verified provenance*, or any phrase pairing a hardware word with a truth word, and claim law forbids all of them today for exactly this reason. **Writing this down while the mechanism is still being designed is what stops it becoming an overclaim once it works**, the same discipline already applied in RF-4. **The anchor tier is untouched by every attack in this paragraph**: that these exact bytes existed at this time and have not changed since never depended on device attestation, and a rooted attacker cannot make a file predate its own creation.

---

## RF-4 — Scene authenticity (the analog hole)

**Goal:** certify not just "real hardware captured these exact bytes, unaltered" (origin + integrity — what indelible proves) but "the lens saw the **physical 3D world**, not a convincing fake on a screen."

**Hard part:** distinguishing a real 3D scene from a high-fidelity replay or print is an open forensics problem. **Candidate signals, expanded 6 September 2026 at the Steward's direction. All experimental.**

**(a) Active probing.** The device emits and measures the response. **The Steward's primary direction: a time-constrained, random-beacon reflectance challenge.** The device emits an unpredictable illumination pattern and measures the light returning from the scene, within a bounded response window, so the returned signal is tied to the physical geometry in front of the lens at that instant. *Threat it addresses:* a replay attacker must reproduce the correct reflectance response to a pattern they could not have known in advance, fast enough to beat the window. *Also in this family:* structured light and dot projection, time-of-flight and LiDAR depth, illumination modulated outside the reproduction range of displays.

**(b) Passive scene physics.** No emission; read what is already there. **IMU parallax** (gyro and accelerometer motion against optical-frame flow, since a flat 2D screen shows zero parallax under motion), stereo depth, defocus and bokeh consistency against declared optics, specular highlight behavior under motion. **Newly surfaced 5 September: moiré from the display pixel grid; rolling-shutter banding against display refresh rate; polarization.**

> **Polarization deserves separate evaluation and may be the cheapest strong signal available.** LCD panels emit strongly polarized light. Natural scenes largely do not. This requires no active emission, no depth hardware, and no timing guarantee, which makes it structurally different from everything else in this frontier.

**(c) Sensor-intrinsic.** **PRNU (photo-response non-uniformity) fingerprinting**, established forensic science, which can bind captures to a specific physical sensor over time; fixed-pattern noise; dark-current signature; rolling-shutter timing signature. *Note:* this proves **which sensor**, not **what the sensor saw**. It belongs to origin, not to scene authenticity, and is listed here only because it constrains the same attack.

**Honest current limit:** out of scope for any claim today; roadmap only. indelible proves *capture*, never *scene-truth*. See DESIGN_HARDENING B6.

> **The limit that must travel with every mechanism in this frontier, recorded when the mechanism was designed rather than after it works.** A liveness probe **raises adversary cost. It does not prove.** High-refresh displays and real-time rendering make this an arms race in the same category as face-unlock anti-spoofing, where each defense has been met by a better replay. **No result here will ever license the phrase "we prove the scene is real."** The claim that survives every advance is the one already in claim law: *we do not judge what the photograph shows.*

> **Do not conflate RF-4 with the `cmos-image-sensor-puf` timing bound.** That bound is a **B3 anti-injection** mechanism: it proves a measurement came from a specific unclonable sensor and was not computed at leisure. **It says nothing about what the sensor was pointed at.** Two corpus nodes flag this conflation as exactly the overclaim the honesty floor forbids. RF-4 is **B6**.

> **A staged scene is permanently unsolvable.** Screen replay is attackable, and that is what this frontier is for. But a genuine photograph of a deliberately arranged scene is a genuine photograph, and no capture technology determines intent. **Distinguish the two when discussing the analog hole**; treating them as one problem produces either false despair or false confidence.

---

## RF-6 — Provable capture freshness (cryptographic time binding)

> **Surfaced 5 September 2026 during the threat-model scoping session. Proposed by 1G rather than long-established; it has not yet been through a design review.**

**Goal:** prove *when* a capture occurred, cryptographically, rather than trusting a device clock that the capture client controls.

**Hard part:** proving a capture happened **after** a known instant is cheap. Embed a value that could not have existed earlier: a public randomness beacon (NIST's beacon, drand) or a recent Sui block hash, folded into the content hash. **Proving it happened *before* a given instant is the hard half**, and it is what a tight time bound actually requires. The on-chain anchoring timestamp gives only a loose upper bound, since an adversary can capture, wait, and anchor later. Narrowing that gap needs distance bounding or a bounded response window, which puts this frontier in contact with RF-4 (a) and with the B3 timing work.

**Why it matters here specifically:** the current design binds **where** (GPS correlated against IMU, B5, implemented) but has no cryptographic binding on **when**. For insurance evidence, *when* is frequently the disputed fact. A claim turns on whether damage predates or postdates a policy date or a catastrophe event, and a device-reported timestamp is an assertion rather than a proof.

**Honest current limit:** nothing here is claimed today. `record_capture` stores a timestamp and **does not assert it** against the transaction epoch (DESIGN_HARDENING B4). The cheap half, an "after T" beacon, is buildable and is not built. **The tight bound is genuinely research-grade.** Anything shipped must say "anchored no earlier than T and no later than the anchoring transaction," never "captured at T."

---

## RF-5 — Multi-witness corroboration

**Goal:** strengthen *both* the analog-hole *and* AI-collision defenses by cross-corroborating an event captured by **multiple independent indelible devices** — forging an event from many independent hardware roots at once is far harder than faking one capture.

**Hard part:** spatial/temporal correlation of independent captures, consensus on "same event," and doing it without creating a location/identity-linking surveillance surface (must respect P1/P2/P4).

**Honest current limit:** conceptual; not designed. A strong future direction precisely because it raises the adversary's cost super-linearly.
