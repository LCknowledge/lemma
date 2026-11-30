# Trustworthy spatial reconstruction: what the field shows, from sensor to anchor

**Synthesis of strand (e) of the trustworthy-record walk: Proposal I's threads 2 to 6, with sensors throughout and Proposal G. Written 24 November 2026 by R1, for the Steward and, through the Steward, `indelible.Infrastructure`.** It rests on 27 nodes captured on 23 and 24 November (24 in `reconstruction-provenance`, 2 in `spatial-data-vendors`, 1 in `verification-stack`; one of them refines a held C2PA node), with held nodes on DJI, Skydio, Remote ID, Starling and the post-quantum transition. It also draws on held nodes, chiefly the foundations synthesis, [`TRUSTWORTHY_RECORD_FOUNDATIONS.md`](TRUSTWORTHY_RECORD_FOUNDATIONS.md). **None of the 27 is ratified, so nothing here may be cited outside Lemma until it is.** ⚠ **Blocker 9 governs this whole document**: Proposal I's threads 2 to 6 stay out of every public artifact until the Steward names a disclosure decider. **It records findings about sources, not candidate mechanisms**; where a finding suggests a design, that reasoning belongs with the Steward, off the corpus.

---

## The question

**Proposal I asked how a 3D reconstruction can be trusted**, in five threads after thread 1's licenses (`THREAD_1_RECONSTRUCTION_LICENSES.md`):
- **thread 2**: was this model built from these captures?
- **thread 3**: which parts were observed and which filled?
- **thread 5**: can the reconstruction carry evidence toward reliability and accuracy, not only authenticity?
- **thread 4**: what makes a rendered view checkable?
- **thread 6**: where can a signer sit on a drone?

The walk added **sensors throughout** and **Proposal G**, the post-quantum durability of the anchor. The frame is the design scope: authenticity, reliability and accuracy built into how the whole system functions, reaching into the sensors.

## The answer in brief

1. **The pieces exist in the literature and in standards. What is missing is that they are kept.** Every reconstruction method read computes some reliability signal: a provenance label, a coverage count, a confidence, a hallucination score. All of them use it during training and keep none of it in the finished model.
2. **"Built from these captures" can be checked by exact re-run in principle, not as reconstruction is shipped today.** GPU training can replicate bit for bit across hardware. Photogrammetry can be seeded deterministically. Splat training, as shipped, cannot, because it accumulates gradients with atomic operations.
3. **"Observed" has two halves, and the literature mostly conflates them.** A splat's color can come from a captured pixel while its position comes from a learned depth predictor. C2PA already draws the line for depth: measured, not inferred.
4. **Accuracy against independent checkpoints is settled practice, not research.** ASPRS standardizes it, OpenDroneMap ships it, and a field study shows why it is necessary: errors at control points understate real error several times over. What is missing is a binding between the accuracy report and the model it describes.
5. **The formats lag the methods.** Point clouds have a per-point "not directly observed" flag and only a proposal for per-point uncertainty. The ratified splat format has neither. The provenance vocabulary C2PA uses has no honest term for a rendered view.
6. **A rendered view is the easiest part to check.** The reference renderer's forward pass has no atomic operations, so a view recorded with its model, pose, renderer and hardware could be re-rendered and compared. Abstract rendering can bound what a model shows over a range of poses.
7. **On a drone, sealing at the sensor means owning the sensor.** On DJI, only a third-party payload with its own camera can seal at capture. Open autopilots authenticate their radio link but keep no signed record of the flight.
8. **The anchor's durability turns on the half not yet examined.** Sui's post-quantum plan covers account signatures. The validator signatures that make an anchor's history believable are not addressed in the source read.

---

## 1. Was this model built from these captures? (thread 2)

**Two published routes, and the code that decides between them.**
- **Exact re-run.** Srivastava, Arora and Boneh made model training replicate exactly across three GPU types, by training at higher precision and logging rounding decisions near boundaries. A Merkle tree of checkpoints lets an auditor find the exact step where two runs diverge, which a judge can check by recomputing one step ([[srivastava-optimistic-verifiable-training-2024]]).
- **Re-run within a tolerance, plus statistics.** Choi, Shavit and Duvenaud derive the training run's seed from the hashes of every data point, so a substituted dataset changes everything. Memorization tests show each checkpoint followed its data, at about 1.3% of training cost. Their footnote assumes *"no two training runs return exactly the same final weight vector"*, which the later paper bounds. Their tests cannot catch small additions of data ([[choi-shavit-duvenaud-proof-of-training-data-2023]]).

**The reconstruction code read decides which route is open today** ([[reconstruction-code-determinism-colmap-3dgs-2026]]; [[mallick-taming-3dgs-2024]]):
- COLMAP's global pipeline is deterministic with a fixed seed, by its own comment; by default it seeds from the clock. Its CUDA and OpenGL feature extractors give slightly different results.
- The reference splat rasterizer, gsplat and Taming 3DGS all add gradients with floating-point atomic operations, so splat training as shipped is not reproducible by seed alone. Taming's "deterministic" means a fixed number of Gaussians, not a repeatable result.
- No published splat trainer read claims bit-identical training.

**Lineage between models is inferred, not recorded.** GaussTrace reconstructs which splat was edited from which by statistics and an LLM's judgment, about 89% of edges on its authors' data, because edit histories are not kept ([[han-luo-wan-gausstrace-2026]]).

**R1's reading:** the corpus's held view, that a reconstruction is not a checkable function of its inputs ([[simon-verifiable-reality-nerf-3dgs-2026]]), holds for splat training as usually run, not by nature. **The choice for thread 2 is exact re-run, where checking is a hash equality, or re-run within a tolerance, where someone must choose the tolerance and that choice is where forgery hides.** In both cases a re-run shows the model came from those inputs. It says nothing about whether the inputs were true captures; that is the seal's job.

## 2. Observed or filled? (thread 3)

**Methods that mark what was invented:**
- **DPGS-SLAM** labels each Gaussian OBSERVED or GENERATED and keeps generated ones out of tracking. Its observed Gaussians take color from real pixels and depth from a learned predictor ([[luo-dpgs-slam-provenance-labels-2026]]).
- **HAD** shows that diffusion-assisted reconstruction introduces *"semantically plausible but incorrect content"*, and scores it with a learned judge, on seen regions only ([[liu-had-hallucination-aware-diffusion-2026]]).
- **ConFixGS** checks each generated pixel by reprojecting it onto the captured images, with no learned judge. That gives three states: checked, unverifiable, and meaningless to check ([[song-confixgs-reprojection-confidence-2026]]).
- **PRIMU** records how many training views saw each Gaussian and how strongly. It opens with the warning that splats can look right while their geometry is wrong ([[gottwald-primu-splat-uncertainty-coverage-2025]]).
- **GTLR-GS** uses LiDAR as measured geometry, applied as a weighted constraint, and states LiDAR's own error near edges ([[fang-gtlr-gs-lidar-regularized-splatting-2026]]).

**Measured and inferred, in a standard.** C2PA's depthmap assertion requires depth that *"shall be captured optically, not inferred from a single 2D image via, for example, a machine learning model."* ([[c2pa-2-4-depthmap-and-digital-source-type-2026]]).

**R1's reading:**
- **A truthful account of a reconstruction needs at least two provenance axes, appearance and geometry**, and for each, whether it was measured, inferred, generated or unverifiable.
- **Only two signals found can be recomputed by someone else**: reprojection against the captures (ConFixGS) and coverage counts (PRIMU). The rest rest on a model's judgment.
- **Every signal is discarded after training.** No method read writes it into the output.

## 3. Toward the whole record: accuracy and reliability (thread 5, with sensors)

**Accuracy against independent checkpoints is standard practice.**
- **ASPRS (2024):** RMSE against at least 30 checkpoints, twice as accurate as the product and held out of processing. Bias is investigated, and *"Blunders may not be discarded without proper investigation."* Low-confidence areas are drawn as polygons. **Two statements keep the routes apart: "tested to meet" against independent checkpoints, and "produced to meet" by documented process** ([[asprs-positional-accuracy-standards-ed2-v2-2024]]).
- **Why independence is necessary:** across 3,465 control combinations in one drone survey, error at the control points understated real error by a factor of 3 to 8. *"Accuracy should not be measured using the ground points used to control the BA."* ([[sanz-ablanedo-uav-sfm-accuracy-gcp-checkpoints-2018]]).
- **It ships in open software:** OpenDroneMap reports residuals, RMSE and 90th-percentile errors at checkpoints, separately from control, and its code excludes checkpoints from alignment and adjustment. Its report is a loose file, bound to nothing ([[opendronemap-opensfm-quality-report-checkpoints-2026]]).

**Sensor characterization and observation models:**
- **EMVA 1288** defines how a camera's noise, linearity and defects are measured and published. A datasheet must say whether its data are typical, individual or guaranteed ([[emva-1288-linear-4-0-camera-characterization-2021]]).
- **EPA's PM2.5 targets** judge low-cost sensors by collocation with reference monitors; testing is not certification ([[epa-pm25-air-sensor-performance-targets-2021]]).
- **ISO 19156:2023** gives every observation optional slots for result quality and calibration parameters ([[ogc-iso-19156-observations-measurements-samples-2023]]). That narrowed the foundations synthesis's finding: the gap is in capture-provenance standards, and the slots that exist elsewhere are optional.

**Formats:**
- **LAS 1.5** has a per-point Synthetic flag, for points made by a *"technique other than direct observation"*, and only a proposal, open since 2017, for per-point uncertainty ([[asprs-las-1-5-synthetic-flag-and-uncertainty-2025]]).
- **KHR_gaussian_splatting**, the ratified splat format, stores geometry and color only ([[khronos-gltf-khr-gaussian-splatting-2026]]).
- **EXT_structural_metadata** could carry per-splat values, with no shared meaning defined ([[cesium-ext-structural-metadata-property-attributes-2026]]).

**R1's reading:** thread 5's accuracy half is the profession's existing method, and its reliability half is the profession's existing process record (flight logs, control, held-out checkpoints). **What no source provides is the binding**: a sealed record that ties the captures, the run's settings and seed, the checkpoints and their residuals, and the per-part provenance to the model they describe. That is where the design scope's reach would go. It is a finding about what is missing, not a design.

## 4. What makes a rendered view checkable? (thread 4)

- **A view cannot yet declare honestly what it is.** C2PA requires its source type to come from IPTC's vocabulary, and none of IPTC's 20 terms fits a view rendered from a reconstruction of real captures ([[iptc-digital-source-type-vocabulary-2024]]; [[c2pa-2-4-depthmap-and-digital-source-type-2026]]).
- **A view can be re-rendered.** The reference renderer's forward pass is a sort and a sequential blend with no atomic operations. A view recorded with the model's hash, pose, renderer and hardware could be reproduced and compared; this is untested ([[splat-forward-render-determinism-code-2026]]).
- **A view can be bounded.** Abstract rendering gives sound per-pixel bounds on everything a splat scene shows over a range of camera poses: uncertainty propagated through rendering ([[li-abstract-rendering-gaussian-splats-2025]]).
- **No cryptographic proof of a splat render was found.**

**R1's reading:** the rendered view is the most checkable step in the chain. Rendering is deterministic where training is not, and the renderer is part of the record's form. **Checking a render checks it against the model, never against the world.**

## 5. A signer on a drone (thread 6)

- **DJI** signs what it sends to the drone, not the capture ([[dji-drone-security-white-paper-v3-1-2025]]). Its Payload SDK lets third-party payloads carry their own sensors, receive DJI's live view, and download or delete files on DJI's cameras after capture, under a DJI-registered identity ([[dji-payload-sdk-third-party-onboard-2026]]).
- **Open autopilots** authenticate the link to the ground station with a shared key, and strip signatures before logging. On PX4 1.18 signing is off until a key is placed on the SD card; PX4 builds now emit a software bill of materials ([[mavlink-2-message-signing-2026]]).
- **Skydio** claims hashing at the point of capture, in its own system ([[skydio-evidence-integrity-claims-2025]]).

**R1's reading:** for Proposal I's choice between sideloading and building airframes, the sources say this. **On DJI, sealing at the sensor requires the third party's own sensor. On open airframes, no signer for the record exists, and one must be added.** Either way, time comes from GNSS through the aircraft, and is only as trustworthy as that chain (Casey; the GNSS spoofing nodes).

## 6. Durability of the anchor (Proposal G)

**The held node established the split:** the digest is a hash, the durable primitive; the anchor's history rests on the ledger's signatures, which share public-key risk ([[post-quantum-transition-anchor-durability]]).

**Sui's plan** (August 2026) brings ML-DSA-65 to accounts and SLH-DSA to vaults, with migration that keeps addresses. It notes that on chain *"the key is already published, exposed permanently the moment an account transacts."* **It does not address the validator signatures behind the chain's history** ([[sui-quantum-ready-post-quantum-accounts-2026]]).

**R1's reading:** whether a 2026 anchor remains verifiable after a post-quantum migration is still unanswered, and it is the question that decides durability. **Mysten's migration paper, read 25 November from the Steward's copy, covers future account signatures and is silent on the validator half too** ([[baldimtsi-post-quantum-readiness-eddsa-chains-2026]]). The full walk of the transition is synthesized in [`POST_QUANTUM_DURABLE_RECORD.md`](POST_QUANTUM_DURABLE_RECORD.md).

---

## The chain, property by property

R1's reading, joining this strand to the foundations' three properties. Each cell says what the sources read provide today.

| Step | Authentic (untampered) | Reliable (process recorded) | Accurate (error known) |
|---|---|---|---|
| **Sensor** | Sealing at capture where the third party owns the sensor | EMVA datasheet, EPA collocation, flight logs | Characterization exists; per-capture uncertainty has optional slots (ISO 19156) and no capture-standard field |
| **Reconstruction** | Hash of the output; lineage between models only inferred | Seeds, settings and code can be recorded; splat training not reproducible as shipped | Provenance and coverage computed, then discarded |
| **Accuracy report** | Not bound to the model | Checkpoints held out (ODM, ASPRS) | RMSE at independent checkpoints: settled practice |
| **Rendered view** | No honest source-type label | Re-renderable from a recorded model, pose and renderer | Bounds over pose uncertainty (abstract rendering) |
| **Anchor** | Hash durable; history's signatures exposed | Ledger history | Not applicable |

## What claim law allows from this strand

- A sealed capture can be described as protected against tampering from the moment of sealing, and a recorded process as documented.
- **A reconstruction may not be described as accurate without independent checkpoints**, and a producer's own residuals are not evidence of accuracy.
- **No reconstruction, render or record may be described as tamper-proof, verified as true, or quantum resistant.**
- **Design scope is not a claim.** Nothing here says any prototype carries the provenance, accuracy or binding the sources show to be missing.

## Links to the Steward's ideas

*The Steward's own ideas, from the listening sessions (`docs/foundation/transcriptions/2026HintonLecturesAndBittensorWhitepaperRead_listening-sessions-analysis.md`); they are the Steward's, not source material.*
- **C1, physically tethered inputs.** Thread 3's measured-or-inferred split, and C2PA's rule that depth be measured, are the same distinction C1 draws for an AI system's inputs.
- **C2, a subnet scored against trust that reaches the ground.** Checkpoints and collocation are the scoring against an independent reference that C2 needs; Sanz-Ablanedo et al. show what happens when the reference is not independent.

## What this does not establish

- **Nothing was run.** Every claim about determinism is read from code. Training and rendering reproducibility, and COLMAP's seeded determinism, are untested; a test needs a GPU and the Steward's direction.
- **Many nodes are partial reads**, recorded in each `epistemic_status`. Several are preprints, and results are their authors'.
- **Searches were not exhaustive.** "Not found" means not found in the searches and sources read: per-Gaussian geometry provenance, a cryptographic proof of a splat render, a bit-identical splat trainer.
- **Not read:** ISO 19157, ISO/IEC 17025, SensorML, FIPS 204 and 205, NIST IR 8547's final timeline, Sui's validator signature plan, ArduPilot.
- **Blocked:** USGS's Lidar Base Specification history and Mysten's ePrint 2025/1368 (both in the sprint's blocked-sources table).

## Open leads

- **Thread 2:** a run test of seeded COLMAP and seeded 3DGS; a fixed-order reduction for splat gradients.
- **Thread 3:** an exportable per-Gaussian provenance with separate appearance and geometry axes; calibration of splat uncertainty.
- **Thread 5:** whether any system binds an accuracy report to its model; ISO 19157's measures.
- **Thread 4:** CUB's sort stability and cross-GPU rendering differences; IPTC or C2PA work on 3D or rendered media.
- **Thread 6:** ArduPilot's signing; DJI's developer documentation on payload approval.
- **Proposal G:** Sui's validator and checkpoint signatures; what happens to old anchors in a migration.
