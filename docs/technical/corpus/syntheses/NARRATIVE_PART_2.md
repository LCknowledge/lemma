# Part 2. The lifecycle of a spatial record: where manipulation can get in

> What this is. The second part of the corpus narrative. [Part 1](NARRATIVE.md) asked what a cryptographic anchor gives a record and what it does not. This part follows one kind of record, a 3D or 4D model of a physical place, from the moment it is captured to the moment someone relies on it, and asks at each step what the published research and current practice show can get into it.
>
> Who it is for. Anyone building, buying or relying on spatial records: an engineer choosing where to sign, an investigator deciding which copy to trust, a regulator writing a data requirement, a founder entering wildfire or mineral work. As in part 1, every unusual element gets one plain sentence saying what it is and one saying why, before any sentence that assumes it.
>
> How it relates to part 1. It points to part 1 rather than restating it. Where a finding here bounds or extends a section or gap there, it says which.
>
> One rule before anything else. Nothing here may appear in an external artifact until the entries it rests on are ratified. The gate and the status of every node cited are stated at the back, under Provenance and status.

---

## The question, in plain terms

A spatial record is a measured model of a physical place: a laser scan of a room, a point cloud of a hillside, a mesh built from drone photographs, a satellite map of a burn scar. A 3D model fixes the shape of a place at one moment. A 4D model is a series of them, or one model with time as a dimension, which is what monitoring a slope, a tailings dam or a recovering forest produces.

The question this part asks is narrow on purpose. **Can digital manipulation or digital generation get into such a record at any point between capture and use: when it is captured, when it is processed, while it is stored and held, and when it is shared?** Each of those four phases is a movement below. The capture platform, the drone or robot carrying the sensor, has a movement of its own, because it is a distinct way in.

What is outside the question, stated before anything assumes it: **a physical scene arranged to deceive.** If someone stages a scene and a sensor records it faithfully, the record is a true record of a real moment. Stopping deception in the physical world is not what a record's integrity can do, and it is not what this part examines. One case sits right on that line and is included because of where it sits: rock samples falsified before measurement (section 1.3).

Two domains run through the material, because they are where the questions are being asked in practice. **Wildfire resilience**: identifying risk before a fire, and assessing damage after one. **Minerals**: documenting sites, monitoring them, permitting them and reporting what is in the ground. Where the research speaks to either, the text says so.

---

## How to read this

The order follows the record.

| | Movement | The question it answers |
|---|---|---|
| 1 | Capture | Can a false measurement enter at the moment of capture, before anything is digital or signed? |
| 2 | Processing | Where does the integrity claim stop once a capture is processed, and which processing steps can be fooled or can invent content? |
| 3 | Storage and custody | Who holds the record, in what form, and which copies count? |
| 4 | The capture platform | When the capture device is a drone or a robot, can its own commands and reports be trusted? |
| 5 | Sharing and use | What happens when the record leaves the platform and is relied on? |

Each movement ends with a short statement of what it found. The close says what this part changes in part 1, and turns the findings into questions a builder has to answer.

---

# Movement 1. Capture

**The question:** can a false measurement enter a spatial record at the moment of capture, without any physical object being staged and before any digital step has happened?

**The finding:** yes, in two ways. The first is **signal injection**: light or radio aimed at a sensor makes it record something that is not there, so the device honestly reports a measurement that was falsified at its input. The second is **software injection on the device**: once a capture device is compromised, data can be inserted into its sensor stream before anything is hashed or signed. Neither is visible to anything that checks the bytes afterwards.

That is the main limit this part places on part 1. Part 1's deployed system establishes origin (the record came from a real device) and integrity (the bytes have not changed since). A record falsified at the sensor satisfies both. A hash or signature computed afterwards faithfully protects a false measurement. That conclusion is ours, drawn across the sources below; none of them is about provenance systems.

## 1.1 LiDAR: points that were never there, and points that were removed

LiDAR measures distance by timing how long its own laser pulse takes to come back. Terrestrial and airborne laser scanners, the instruments behind survey-grade 3D capture, work on the same principle. The published attacks read here were run against automotive LiDARs, which are the nearest studied relatives of survey scanners rather than the same instruments.

The diagnosis was made in 2015, on a lab bench, with under 60 US dollars of parts. Petit and colleagues relayed and delayed a LiDAR's pulses and made it report walls 40 to 70 meters away that did not exist [[petit-remote-attacks-camera-lidar-blackhat-2015]]:

> This attack shows that pulses are not encoded for the LiDAR that emits them, and that pulses can be replayed and relayed to generate fake echoes.

A sensor whose pulses carry nothing identifying them as its own cannot tell its own echo from a copy. Every later paper in this line works from that weakness.

*   **Closer than the attacker, and outdoors.** Shin and colleagues placed fake points closer to a Velodyne VLP-16 than the attacker stood, in sunlight, and blinded a sector of its view with a laser module [[shin-illusion-dazzle-lidar-ches-2017]]. They looked for a product that randomized its pulses and found none: *"We could not find any product with a random ping waveform as part of the specification."*
*   **Into a driving stack.** Cao and colleagues turned about 60 spoofed points into an obstacle Baidu Apollo's perception acted on, roughly 75 percent of the time, and forced a stop in Apollo's simulator [[cao-adv-lidar-ccs-2019]]. They state why the sensor cannot notice: the attack *"doesn't interfere with the processing and transmission of the digital sensor measurement."*
*   **Removal, not only injection.** Cao and colleagues later made a LiDAR discard the real points of a pedestrian or a car, by placing fake returns in the near zone the sensor ignores by design; 92.7 percent success removing 90 percent of an obstacle's points with a car moving at 5 km/h [[cao-physical-removal-attack-lidar-usenix-2023]]. The data the stack received was well formed and wrong.
*   **Through the air, at scale.** Jin and colleagues injected up to 4,200 points with commodity lasers, and ran the attack physically through two LiDARs into three detectors: a fake wall hid real objects in every trial, and a recorded pedestrian was created up to 98 percent of the time, in sun, cloud and night [[jin-pla-lidar-physical-laser-attacks-sp-2023]].
*   **Newer sensors.** Sato and colleagues measured nine LiDARs [[sato-lidar-spoofing-new-gen-ndss-2024]]. Newer models' timing randomization and pulse fingerprinting break the precise spoofing earlier attacks assumed. A new attack that needs no synchronization still removed objects from most of them, including five real vehicles from a detector's view for over ten seconds. The authors' reading of why: *"likely because it is currently designed only for anti-interference purposes instead of security."*

That last sentence is the one to carry. The features that make newer LiDARs harder to spoof were built so that two LiDARs on the same road would not confuse each other. A signal that identifies its sender well enough to avoid accidents is not authenticated against someone trying to forge it. Part 1 draws the same line for content provenance; here it is drawn by the sensor researchers.

**Limits, stated by the sources.** Every result above is on automotive sensors at short range, mostly against one older model; the moving tests were at walking pace; no attack on a vehicle at road speed is reported. No paper read attacks a survey-grade terrestrial or airborne scanner. Two of the papers disagree about whether daylight and distance weaken removal attacks: Cao 2023 reports that they do, Sato 2024 reports the opposite with different optics, and Jin 2023 found no effect of light conditions on injection. Neither replicated the other's setup.

## 1.2 Position and time: the georeference rests on an unauthenticated signal

Drone surveys, and many scanner captures, are placed on the earth by satellite navigation. GNSS (the family of systems that includes GPS and Galileo) tells a receiver where it is by timing signals from satellites. If the signal is forged, the position is forged, and so is the georeference of everything recorded with it.

The weakness is stated plainly in the field's systematization: *"The lack of signal authentication makes GPS vulnerable to spoofing attacks"* [[xu-sok-sensor-spoofing-robotic-vehicles-2023]].

*   **A drone captured, and nothing noticed.** In 2012 and 2013 field tests, Kerns and colleagues used a GPS spoofer to drive a hovering rotorcraft off its position; in the second test it crashed [[kerns-uav-capture-gps-spoofing-jfr-2014]]. The attack *"went undetected because the UAV’s GPS receiver and navigation system were not designed with even rudimentary checks against spoofing."*
*   **Consumer drones, by design.** Noh and colleagues redirected four popular consumer drones of 2015 to 2017, because their fail-safes were built for losing GPS in a city, not for an adversary [[noh-tractor-beam-drone-gps-spoofing-tops-2019]]. Of one model: *"it automatically recovers from the fail-safe when it locks onto any GPS signal even a GPS spoofing signal."* The authors name photography among the affected uses.
*   **Fusion usually holds, and then does not.** Combining GPS with other sensors usually resisted spoofing in Apollo's production-grade localizer, but in the noisy moments real driving produces, spoofed GPS took over and drove a simulated car off the road [[shen-drift-with-devil-gps-msf-usenix-2020]]. The authors' fundamental fix is authenticating the signal at its source, which they say *"is still vulnerable to replay attacks"*.

That fix now exists in part. Since July 2025, Galileo signs its open navigation message (OSNMA), and its operator is exact about what that covers [[euspa-galileo-osnma-info-note-2021]]. It authenticates the data that says where the satellites are, not the measured distances to them: *"if/when this PVT is computed using non-verified ranging information, it cannot be considered authenticated."* It detects rather than prevents. And everything after the receiver is *"totally out the reach of the Galileo programme"*. Range authentication, renamed the Signal Authentication Service, produced its first authenticated civil position fix in a demonstration on 16 September 2026, with an initial service planned for 2027.

So the accurate statement for 2026 is narrower than "GNSS is unauthenticated": one constellation authenticates its navigation data; ranges were authenticated once, in a demonstration; receivers must implement both; and a position computed by an authenticated receiver is then handed to an application the operator does not vouch for. That last step is our reading of the operator's own trust perimeter.

## 1.3 Falsified at the sample: Bre-X

The same limit appears without any sensor at all. Bre-X was a mining company whose claimed gold deposit at Busang, Indonesia, proved to rest on drill samples that had been salted with gold before they were assayed. Assaying is the laboratory measurement of how much metal a sample contains, and estimates of what is in the ground are built from it.

The Ontario Securities Commission prosecuted one of the company's senior officers and directors, John Felderhof, for insider trading and for authorizing misleading press releases; in 2007 he was found not guilty on all counts. The reasons for judgment set out what the evidence said about how well the falsification fitted [[r-v-felderhof-2007-oncj-345-verdict]]. A covering letter from Strathcona, quoted by a defense expert, called it a fraud *"cleverly disguised in the context of real mineralization that withstood the close scrutiny of many experienced practitioners from the minerals industry."* The same expert testified that whoever did it *"had actually gone to the trouble of titrating their assays with the amount of alteration in the samples."* And the court records that the firm estimating the reserves accepted the numbers: *"Kilborn believed the assay results. They lined up with their computer model used to estimate ore reserves for Busang."*

Every step after the sample, the assay, the database, the resource model and the consultants' review, faithfully processed a false input and agreed with every other step. A signature on each assay certificate would have been an honest signature on a salted sample. That is our reading, and it is the same limit as signal injection, in rock: a record honest about its bytes and wrong about the world. The same expert's account of the period: *"Generally speaking, at that time the necessity of auditing, tampering, security, all that sort of thing was basically not even thought about."*

The case sits on the scope line drawn at the start. Salting is a physical act. It is included because what it corrupted was a sample taken for measurement, not a scene, and because the response to it (section 3.4 and Movement 5) is the clearest record in the corpus of a whole industry rebuilding its trust in measurements.

## 1.4 Software injection after compromise

The second way in needs no laser or radio. On a capture device that has been compromised, sensor data can be replaced before anything downstream sees it.

The clearest statement is spoken, in a recorded conference talk on a Unitree quadruped robot running a commercial AI model [[bt6-kinetic-prompt-injection-2026]]:

> none of the data transmissions on these devices from its inputs are signed in any kind of way. So they can be spoofed if someone happens to have access to the device through say, you know, a shell, some kind of exploit, you know, those kinds of things.

The condition is in the sentence and travels with it: the spoofing shown was fake LiDAR data inserted inside a device the speakers already controlled. It is not evidence that the sensors can be spoofed from outside. On the same family of robots, an internal message bus accepted any participant without authentication [[laflamme-unitree-go2-rce-cves-2026]]: *"The critical security assumption is that all participants on the DDS network are trusted."* Movement 4 takes up what that means for the platform.

## 1.5 Defenses at the sensor, and what their authors say about them

The research has tried to defend the sensor itself, and its own authors are clear about how far that goes.

*   **A physical challenge.** PyCRA switches an active sensor's emitter off at secret random moments and treats anything that arrives during the silence as an attack, so the sensor checks its own input physically and needs no shared key [[shoukry-pycra-active-sensors-ccs-2015]]. It was shown on a wheel-speed encoder and an RFID reader. It was then bypassed with low-cost parts, because detection reduces to a race between the attacker's reaction time and the sensor's sampling rate [[shin-sampling-race-pycra-bypass-woot-2016]], and it does not apply to ranging sensors at all: *"PyCRA is applicable only to active sensors with fixed channels, where such timings become predictable (e.g. magnetic encoders). However, this does not hold for active sensors for ranging: radars, lidars, and sonars."* Those authors' conclusion: *"design of robust and generalizable defense mechanism for active sensors remains as an open problem."*
*   **Plausibility checks, with an expiry date.** The two detectors the field names against LiDAR spoofing both check whether the points obey physics. CARLO's authors exclude the sensor from what a defender may change: *"We also assume that defenders can only strengthen the software-level design, but cannot modify the AV hardware (e.g., sensors) due to cost concerns."* And they state the ceiling: a physically plausible spoof leaves *"arguably no way to distinguish them at the model level"* [[sun-carlo-lidar-spoofing-usenix-2020]]. Shadow-Catcher works only inside 10 meters, and its authors write: *"If the adversary's capability matches the LiDAR point density, no defense would be viable."* [[hau-shadow-catcher-esorics-2021]]
*   **Fusion assumes the sensors are honest.** *"Unfortunately, sensor fusion approaches [13, 31] rely on the assumption that a majority of the sensors are not under attack."* [[hau-shadow-catcher-esorics-2021]]
*   **The field's own survey.** Across 53 papers on autonomous-driving AI security: *"all existing defenses focus on attack detection and mitigation, and none studied prevention, which is a more ideal form of defense."* And: *"So far, no existing works consider authenticity in AD context"* [[shen-sok-semantic-ai-security-ad-2022]]. When those authors suggest what authenticity might mean, they name authenticating people, not sensor data. The survey covers work through 2021.

The same survey carries the caveat that bounds every attack figure in this movement: fooling a detector is not the same as changing what a vehicle does. *"This means that even with high attack success rates shown at the AI component level, it is actually possible that such an attack cannot cause any meaningful effect to the AD vehicle driving behavior."* For a survey record the analogous question is whether an injected or removed set of points would survive the processing in Movement 2 and change a decision; no source read tests that.

## 1.6 Broadcast identity without authenticity

Drones are required to say who and where they are. Neither of the two regimes read requires that statement to be checkable.

Remote ID is a rule that a drone broadcast its identity and position, so that anyone nearby can tell which drone is overhead and where its pilot is. In the United States the FAA forbids encrypting it, on the ground that the information should be public: *"the FAA clarifies that encryption of the required message elements is not permitted."* Commenters proposed authenticity and sender verification; the final rule's requirements contain no authentication requirement, and the FAA wrote that *"broadcasting the message elements does not raise cybersecurity concerns."* [[faa-remote-id-final-rule-2021]] Readable by everyone and verifiable by someone are different properties, and the rule asks only for the first.

In the European Union the 2019 regulation required that the user *"cannot modify"* the serial number, position, route and pilot location in the broadcast. The 2020 amendment replaced that with a duty that the system *"reduces the ability of tampering the functionality of the direct remote identification system;"*, and nothing in either version signs or authenticates the broadcast [[eu-delegated-regulation-2019-945-remote-id]].

The largest drone maker signs in one direction. DJI's security white paper describes firmware, its no-fly-zone database and unlock certificates as signed, and the position data passing from the drone's own GNSS module to its flight controller as signed and verified inside a trusted execution environment. It describes flight logs, photographs and video as encrypted or optionally access-protected, and nowhere as signed [[dji-drone-security-white-paper-v3-1-2025]]. A signature on the module's output proves the module sent it, not that the satellite signal it heard was real. The technology for device-bound signing is on the aircraft, applied to the vendor's control of the drone rather than to the evidence the drone produces. That last sentence is our reading of a vendor's own description, which was not audited.

## Movement 1 in short

A capture can be false before it is digital. Laser pulses can add or remove points in a LiDAR scan; forged satellite signals can move the position every capture is placed by; a salted sample produced a coherent, internally consistent and false resource model; and on a compromised device, sensor data can be replaced in software. Defenses at the sensor are either narrow, bypassed, or plausibility checks whose authors have written down the condition under which they fail, and the field's own survey finds none aimed at prevention and none at the authenticity of sensor data. Authenticated satellite navigation is arriving, for one constellation, for its data first and its ranges later. Regulators require drones to announce themselves and do not require the announcement to be checkable.

---

# Movement 2. Processing

**The question:** once a capture is processed into something people use, where does the integrity claim stop, and which processing steps can be fooled or can add content that was never captured?

**The finding:** where vendors sign at capture, **the signature ends at the first processing step**. Forensic practice starts hashing later than capture, and the draft standard for forensic laser scanning does not require hashing at all. **The learned steps that turn captures into models can be fooled by real objects, or can fill in content that was never captured.** And the products people act on, a damage label or a burn-severity class, carry a person's judgment that the record does not show.

## 2.1 Laser scanners sign the raw scan, and processing drops it

The two forensic laser-scanner makers read both protect the raw scan at capture.

FARO scanners hash every scan when it is captured, by default, and with newer firmware sign it [[faro-scan-digital-signature-hashing]]: *"FARO scanners automatically calculate a hash value for the data every time a scan is captured. This feature is enabled by default and no setup is required, so there is no way for a user to forget to hash the data."* The protection covers the raw scan only. *"If the scan data is registered and filters applied in SCENE software, the SCENE project would have a different hash value."* And: *"SCENE removes the signatures when saving into the " revisions" folder."* From there, integrity rests on the processing software's revision history, which is not described as signed. FARO's own verification tool marks a manually entered hash as verified *"If you clear the field or enter the first five correct values"*.

Leica's RTC360 hashes each scan with SHA3-256 and lets the user sign the finished job *"with an authentic device signature (Public Private Key) upon completion"*, verified in Leica's own office software [[leica-rtc360-data-security-signing]]. Leica's 2025 patent describes a chain of signatures from scanner to aggregator to editor. Its first claim places the scanner's private key elsewhere: *"the first private key corresponding to the laser scanner is located in an off-system data storage and is not stored locally on the laser scanner"*. As claimed, a valid signature shows that a hash was submitted to a signing service under the scanner's identity, not that the scanner's hardware computed it. That reading is ours.

Neither vendor describes a way to carry the protection from the signed raw scan to the processed model that is shown in court. Leica's product manager says the workflow *"enables prosecutors to easily argue and demonstrate that the same data shown in court **is** the original data taken in the field"*. What the pages read support is narrower: that imported raw files match what was signed.

## 2.2 Practice hashes on transfer, and the draft standard not at all

The US practice guide for forensic laser scanning, funded through the National Institute of Justice, starts integrity at the computer [[ftcoe-terrestrial-lidar-criminal-justice-guidelines-2022]]: *"Immediately upon transferring the TLS data to a computer, a hash value should be calculated using the software to provide a baseline value."* The interval between capture and transfer is covered by custody, not by cryptography. The guide also records that, at publication, no maker's software logged what was done to a scan: *"Ideally, the manufacturer's software would automatically record user's input and processing of the dataset; however, at the time of publication, this feature is not available by any manufacturer known to the authors."* Its legal appendix found no reported US case in which laser-scan data was seriously challenged: in one case, *"The data and the technology used were not challenged, only the expert's interpretation of it"*.

OSAC, the US body that writes forensic science standards, drew its 2025 draft standard for laser-scan capture largely from that guide, and left the integrity sections behind [[osac-2025-n-0022-tls-data-capture-draft-standard]]. Its one integrity requirement is that *"Scanner operators shall document their activities in notes and/or diagrams to support transparency, repeatability, and the integrity of the scan data."* No clause uses a hash, a signature or a chain of custody; hashing appears only in its bibliography. Its listed companion standard for scene documentation defers 3D data to a later standard: *"Enhanced use of 3D data is subject to coverage in a separate standard of operation (e.g., point clouds, 3D models, etc.)."*

## 2.3 Drones and Earth observation

*   **A hash the vendor checks.** Skydio, which makes drones for police and public safety, says *"Each capture is hashed with SHA256 at the point of capture and verified in Skydio Cloud"* [[skydio-evidence-integrity-claims-2025]]. The pages read describe a hash checked by the vendor, not a device signature anyone else can verify, and most of the security they describe is encryption, which keeps data secret rather than proving where it came from.
*   **Silence.** Planet's 92-page imagery product specification never mentions a checksum, hash, signature, authenticity or provenance [[planet-imagery-product-specifications-2023]]. That is an absence finding, bounded to that document.
*   **Lineage that says it is incomplete.** Airbus delivers Pléiades imagery by FTP, DVD, hard drive or flash drive, with a processing-lineage file, and neither document read describes a checksum or signature on what is delivered [[airbus-pleiades-imagery-user-guide-2021]]. The lineage file *"describes the processing steps and the ground image processing parameters (GIPP) files activated during the process from the archiving system to standard level production. Downstream steps might not be documented."*

## 2.4 Reconstruction fills in what was not captured

Turning photographs or scans into a 3D model is not a copy. The software estimates surfaces between measured points, and some methods estimate a great deal.

*   **Holes are filled silently.** Repeated open-source photogrammetry models of the same footwear impression agreed closely, but commercial pipelines mesh automatically: *"This is a natural hole filling profile, and it is essential that in all cases the original point clouds, that is the raw data, is examined"* [[larsen-bennett-sfm-footwear-reliability-jfs-2020]].
*   **Black boxes cannot show their work.** A forensic thesis concludes that a model from commercial software whose steps are hidden is *"not likely to be admitted, as there is no explicit understanding of the parameters used to render the 3D model."* It carries a forensic field's own principle: *"A third party should be able to reproduce all stages of an analysis independently"* [[church-forensic-photogrammetry-thesis-2019]].
*   **Newer methods fill more.** NeRF and Gaussian splatting are recent techniques that build a 3D scene from photographs by learning it rather than measuring it point by point. A provenance lab places them between documentation and generation: *"While they don’t completely fabricate content, they do algorithmically “fill in the gaps” between captured data points, creating a middle ground between documented reality and generation."* And it warns that *"Tomorrow’s technologies may not present such clear indicators."* [[simon-exploring-authenticity-nerf-3dgs-2025]]
*   **Two days, one scene.** A Maryland State Police crash team, writing on Pix4D's blog, merged phone captures and a later drone flight into one model, used in a prosecution that ended in a vehicular-manslaughter conviction: *"Despite data collection occurring over two separate days, the resulting model accurately represented the scene as if it were on the date of the crash."* [[pix4d-forensic-reconstruction-claims-2025]] Nothing in the account says how the model records which parts were captured when.

Part 1, gap G5, records that provenance through a non-deterministic transform is open. These sources show what is at stake in it for spatial records: the processed model is the thing shown and relied on, and what in it was measured, what was estimated, and when each part was captured are not carried with it.

## 2.5 Learned interpretation can be fooled by real objects

This section sits close to the scope line, so it is worth saying why it is inside. The objects below are real and the captures of them are faithful. What is false is what a learned model concludes from the capture: a depth that is wrong, a car that is not there, a building missed. The manipulation enters at processing, which is in scope. Any 3D pipeline that uses learned depth estimation, object detection or learned reconstruction inherits it.

*   **Cameras on the road.** Stickers made a stop-sign classifier read "Speed Limit 45" [[eykholt-robust-physical-attacks-cvpr-2018]]; stickers on the road steered a 2018 Tesla on Autosteer toward the oncoming lane [[keen-lab-tesla-autopilot-2019]]; a half-second image on a billboard stopped a Tesla on autopilot [[nassi-phantom-of-the-adas-2020]]; a dirt-like patch bent a production lane-centering system's lanes [[sato-dirty-road-lane-detection-usenix-2021]].
*   **Depth from one camera.** A printed patch on the back of a real car made a depth model misjudge its distance by more than six meters: *"Field tests on three different driving routes with a real vehicle indicate that we cause over 6 meters mean depth estimation error and reduce the object detection rate from 90.70% to 5.16% in continuous video frames."* [[cheng-mde-adversarial-patch-eccv-2022]] Ordinary objects placed beside the road shifted depth estimates by about ten meters [[zheng-pijack-mde-usenix-2024]].
*   **Bird's-eye 3D detection.** Printed road posters made camera-only 3D detectors report phantom cars [[wang-adversarial-poster-bev-tip-2025]] [[wang-advroad-road-poster-bev-aaai-2026]]; an object placed beside a vehicle cut detectors' accuracy even in views where it was not visible [[li-saber-adversarial-objects-bev-cvpr-2026]]; a static vehicle wrap shifted estimates enough to make simulated planners brake hard [[ju-still-camouflage-trajectory-2026]]; every leading camera-based 3D detector tested was vulnerable [[xie-camera-3d-detection-robustness-tmlr-2024]].
*   **Fusion.** One 3D-printed object evaded camera and LiDAR together [[cao-msf-adv-fusion-sp-2021]]; radar jamming erased a detected car from a Tesla's view with no alarm [[yan-tesla-sensor-attacks-defcon-2016]]. A poster that fooled cameras failed against a camera and LiDAR fusion detector [[wang-adversarial-poster-bev-tip-2025]], while an attack on LiDAR alone cut detection in three fusion models (section 1.1). Fusion helps against attacks on the sensor the fused system trusts less; that reading is ours, across the papers.
*   **From above.** Patterns covering a small part of an aircraft sharply reduced an aerial detector's ability to find it, and the authors name the consequence of automated triage: *"Indeed, when the military asset is not detected by the automatic analysis, it will not be forwarded to the operator."* [[denhollander-patch-camouflage-aerial-spie-2020]] Printed patterns on real cars reduced an overhead detector's confidence in images from 40 and 60 meters [[du-physical-attacks-aerial-detector-wacv-2022]]; imperceptible alterations to aerial and satellite images misled most classification and land-cover networks tested [[xu-universal-adversarial-remote-sensing-tgrs-2022]] [[czaja-adversarial-examples-remote-sensing-2018]]. A survey across 23 classifiers and 20 detectors records that most of this research is digital, and its own physical test was at 1:400 scale [[mei-robustness-remote-sensing-survey-benchmark-2023]]. **No physical attack imaged from orbit is reported in any source read.**

The caveat from section 1.5 applies to all of it: success against a model is not success against a decision. Tracking across frames absorbs many single-frame attacks; one study puts the per-frame success needed above 98 percent [[jia-fooling-detection-alone-not-enough-iclr-2020]]. For post-fire damage classification, which is increasingly automated (section 2.7), the relevant question is whether a decision rests on one image or many; no source read tests an attack on a damage classifier.

## 2.6 Forging the image after capture

Satellite imagery can be edited like any other image, and the tools have improved.

*   **Watermarks help only at the source.** *"While methods using watermarks for assessing an image’s integrity are certainly effective, they are rendered useless if the watermark is not inserted at image acquisition time by a trusted source."* [[horvath-satellite-manipulation-detection-cvprw-2019]]
*   **Removal can hide from detectors.** Objects removed from satellite images by a generative model were not distinguished from originals by two simple detectors, in a small preprint study [[mansourifar-gan-object-removal-satellite-2023]].
*   **Whole landscapes can be generated.** A 2021 study generated satellite-style images of a real city with a landscape it does not have; its authors write that a universal detector is *"perhaps a mission impossible"* [[zhao-deep-fake-geography-cagis-2021]].
*   **Detection lags.** A 2024 survey: *"the financial cost and technical difficulty of falsified satellite images are continually declining, leading to increasing challenges in verifying their authenticity and integrity."* Research datasets cover only one kind of local edit, splicing, and supervised detectors *"may struggle to achieve effective generalization when faced with tampering operations that have not appeared in the training data."* [[ding-satellite-image-forgery-forensics-survey-air-2024]]

## 2.7 Judgment enters at processing, and the programs say so

The records used in wildfire work are mostly processed products, and the programs that make them say plainly where a person's judgment enters.

*   **Burn severity.** Monitoring Trends in Burn Severity (MTBS) is the US national record of large-fire perimeters and burn severity since 1984, built from public Landsat and Sentinel-2 imagery. The index is computed automatically; the perimeter is digitized by an analyst; and the severity classes are a judgment: *"The process of developing a categorical burn severity product is subjective and is dependent on analyst interpretation."* [[mtbs-burn-severity-mapping-methods]] The program's founding paper manages that judgment by consensus among its analysts, with results *"registered in a reference database."* [[eidenshink-mtbs-project-fire-ecology-2007]]
*   **Structure damage.** CAL FIRE's Damage Inspection database (DINS) is California's statewide record of structures damaged by wildfire since 2013. Each damage label is an inspector's visual call: *"All inspections are conducted using a systematic inspection process, however not all structures impacted by the fire may be identified due to these factors. Therefore, a small margin of error is expected."* [[calfire-dins-damage-inspection-database]]
*   **Training data for automated assessment.** xBD, the public dataset behind much automated post-disaster damage assessment, labels buildings on a scale its authors describe directly: *"This scale is not meant as an authoritative damage assessment rating."* To make labels line up, its post-event images were moved: *"we processed the post-disaster imagery to shift the image pixels slightly."* Its baseline model scored 0.0094 F1 on major damage [[xbd-building-damage-dataset-2019]].
*   **Federal aid.** FEMA's Preliminary Damage Assessment Guide, the process that decides whether a disaster qualifies for federal aid, says *"FEMA validates damage, it does not identify damage"*, may validate from photographs, and lists automated classification as an option: *"Advanced analytics could be used to automatically identify and categorize damaged structures from imagery."* [[fema-preliminary-damage-assessment-guide-2025]] The file read is marked as not a final draft.

For post-fire damage intelligence, then, the damage label is itself a processed product, with its own provenance: who judged, by what rule, from which image. None of the four sources records that alongside the label in a form a later user can check; that reading is ours.

## 2.8 Building models prove the tool, not the building

In architecture, engineering and construction, the building model is exchanged as an IFC file, an open format for building information. buildingSMART, the body that maintains it, released signing for IFC files in 2025, and is exact about its purpose: authenticity *"verifies that an IFC file truly originates from the software tool and vendor it claims to be from."* [[buildingsmart-ifc-digital-application-authentication-2025]] A valid signature proves which software produced the file. It says nothing about whether the model matches the building. Revocation is not yet in place.

A 2025 thesis shows why finer-grained signing is hard: per-object signing nearly doubled file size, so the final design signs collections, and a change *"within a collection is detected without identifying the specific object altered."* [[fakour-ifc-object-level-digital-signatures-thesis-2025]] A peer-reviewed 2023 prototype records building-model events on a blockchain test network, and its own descriptions of what is stored disagree; its conclusion that data loss *"can be prevented"* is not supported by what it records [[celik-blockchain-bim-data-provenance-2023]].

## Movement 2 in short

Signing at capture exists for forensic laser scans, and it stops at the first processing step. Practice hashes when data reaches a computer; the draft standard for laser-scan capture requires no hash at all; satellite imagery is delivered with lineage its maker calls incomplete and with no integrity mechanism described. Reconstruction estimates surfaces it did not measure, newer methods estimate more, and a model merged from two days was used to convict. Learned depth, detection and classification can be made wrong by real objects placed in view, and satellite images can be edited or generated faster than detectors generalize. The products wildfire decisions run on carry a person's judgment, which the programs name and the records do not carry.

---

# Movement 3. Storage and custody

**The questions:** who holds the actual record, and in what form? Are there authoritative copies besides the original, and in what forms?

**The finding:** in almost every case read, **the record is held by the party it is about, or by the party that sells the platform it lives on.** Copies multiply as files moving between parties, and **no source read defines an original that a copy can be checked against.** Where a record held up in an investigation or in court, it was a record someone other than the interested party had made.

## The cases, side by side

| Case | Who holds the record | In what form | Copies, and which count |
|---|---|---|---|
| Post-fire structure damage, California (DINS) | CAL FIRE | Point records in a hosted database; only the latest edit's date and login kept | A public layer, filtered (45 of 60 fields, no photographs), published when a record is approved |
| Federal damage validation (FEMA) | Local, state and tribal governments, and FEMA | Geotagged photographs, survey records, spreadsheet and geodatabase exports | Each level keeps its own copy, on FEMA's recommendation; none is named the original |
| Utility inspection, before the Camp Fire (PG&E) | The utility | Signed inspection forms and patrol reports | Investigators' own 3D scans of the failed hardware and LiDAR scans of the towers, which became the evidence |
| Utility data since then (PG&E, SCE) | The utility's systems of record | Databases, more than 11 million images, LiDAR | Copies in analytics platforms, validated against the utility's own system; spatial reports to the regulator, some not public |
| Reality-capture and building platforms (Trimble, Autodesk, Bentley, Matterport, Pix4D) | The vendor's cloud | Project files, activity logs, change ledgers | Exports; logs held, and in some cases called immutable, by the vendor; Pix4D deletes projects 60 days after a license lapses |
| Forensic laser scans (FARO, Leica; FTCoE, OSAC) | The agency, from the scanner's storage | Raw scans, signed at capture by two makers | Hashed when copied to a computer; the signature lost when processing software saves revisions |
| Mineral exploration (NI 43-101, JORC, S-K 1300) | The company | Assay certificates, drill logs, databases | The technical report filed publicly, vouched for by a qualified person; the data beneath it is kept for seven years (NI 43-101), not filed |
| Bre-X | The company's Jakarta office; the physical core at site | Paper reports, letters, faxes; skeleton core and core photographs | Copies of major reports in Calgary; no retained half-core for independent re-assay |
| Tailings dam (Brumadinho; the global tailings standard) | The operator | Instrument readings, radar maps, drone video | Public summaries of findings; one contractor withheld information from the investigation |
| Battery passport (EU) | The operator placing the battery on the market | An electronic record behind a data carrier | Must outlive the operator; integrity required, mechanism unspecified |
| Burn severity (MTBS) | USGS and the Forest Service | Raster products and perimeters; per-fire inputs and parameters in an internal database | Inputs in a public satellite archive; the published record revised in place; partner products not official |
| Vehicle crash (NTSB) | The manufacturer | A proprietary internal log | Readable only with the manufacturer; no independent tool |

The sections below draw out what the table shows.

## 3.1 The record is held by the interested party

The utility holds its inspection records, the company holds its assay data, the operator holds its dam monitoring and its battery passport, the manufacturer holds its vehicle's log, and the platform vendor holds the activity history of every project on it.

The Camp Fire shows what that can mean. It killed 84 people, and PG&E pleaded guilty to 84 counts of involuntary manslaughter. The report filed as the factual basis for that plea found the utility's inspection records of the line that started the fire unreliable in ways a reader of the records could not have seen [[butte-county-da-camp-fire-public-report-2020]]. Six towers that *"ceased to exist in December 2012 due to the catastrophic failure"* were recorded as inspected afterwards: *"according to this 2014 report, those missing towers were physically inspected in August 2014"*. Clearance times were estimated and added later, and a supervisor signed anyway: *"Despite specific knowledge the report was not accurate; the Transmission Line Supervisor approved and signed the report."* Who did the work was not recorded: *"No records indicate which towers were inspected on August 27, 2014 and which lineman inspected which tower."* And of the aerial patrols, a retired employee *"stated the flight records reflected the aerial patrols are "fly bys" not patrols or inspections."* The report's findings are ones PG&E did not contest in court; its wording and inferences are the prosecution's.

After the fire, California's two largest utilities describe inspection at scale with drones, infrared and LiDAR, and machine learning over millions of field images [[utility-wmp-asset-data-governance-workshop-2022]]. Their "data governance" checks that copies match their own records: *"Data Fidelity Validation ensures data delivered to Foundry is a faithful representation of the System of Record."* Nothing in either utility's presentation describes how the record itself is shown to match what happened in the field. The regulator's 2025 guidelines ask utilities to describe their data systems in *"a summary narrative of no more than three pages"*, with data integrity defined as *"accuracy, completeness, and quality of data"* and retention set by the utility's own policy [[energy-safety-wmp-guidelines-2025]]. None of the words authentic, tamper, chain of custody, hash or digital signature occurs in the 255 pages. The regulator had earlier judged requirements on utilities' machine-learning data and models *"not yet feasible"*, and noted that some of the spatial data it analyzes *"is not public"* [[energy-safety-wsab-recommendations-evaluation-2024]].

The same pattern holds for vehicles. In the NTSB's investigation of a fatal Tesla crash, what Autopilot was doing could be reconstructed only from the manufacturer's own log, and the NTSB found that *"no commercially available tools are currently able to retrieve and review any non-EDR vehicle recorded data, and other manufacturers of vehicles with driving automation systems similarly control access to the postcrash proprietary information associated with their vehicles."* [[ntsb-har-20-01-mountain-view-tesla-2020]]

## 3.2 Platforms describe history they hold themselves

Most spatial records now live on a vendor's platform, and the vendors describe the history they keep in strong terms.

*   Trimble's 2026 security whitepaper claims *"immutable activity trails"* and *"a secure, vendor-neutral audit trail for all stakeholders"*. Trimble's own help pages describe the activity page as *"a summary of most events that happen within your project"*, exportable to a spreadsheet, and reverting a file as downloading and re-uploading an old version. No section explains what makes the trail immutable or how anyone could check it [[trimble-connect-security-audit-trail-claims-2026]].
*   Autodesk's construction platform keeps an activity log viewable for up to 12 months, and its published list of tracked events contains no file deletion, no file upload and no new version [[autodesk-construction-cloud-security-activity-log]].
*   Bentley's infrastructure platform keeps each model's history as a chain of changes, each identified by *"a hash value based on the contents of ChangeSet file and its parentId"*, and describes it as *"an immutable ledger of all changes to an iModel"* [[bentley-itwin-imodelhub-changeset-ledger]]. A hash chain does make the history tamper-evident. The chain is held by Bentley.
*   Matterport's trust page describes encryption, hosting and audits, and says nothing about the integrity of captures [[matterport-trust-center]].
*   Pix4D deletes cloud projects 60 days after a paid license expires: *"Once deleted, datasets cannot be recovered."* [[pix4d-forensic-reconstruction-claims-2025]]

A history kept by the party that hosts the record, in a form only that party can check, is the trust relocation part 1 describes in section 2.1, applied to spatial data. Part 1's gap G6, durable readability, appears here in its plainest form: a record that disappears when a subscription ends.

## 3.3 Copies multiply, and no original is defined

FEMA recommends that every level of government keep its own copy: *"FEMA recommends that SLTT government staff maintain their own copies of PDA information."* Data moves as exported files, *"as either an Excel file or a Geospatial Database file."* [[fema-preliminary-damage-assessment-guide-2025]] DINS publishes a filtered public layer of its records, with no photographs [[calfire-dins-damage-inspection-database]]. Bre-X kept *"Copies of the major reports such as Kilborn and Normet"* in Calgary, separate from the Jakarta office where the documents were made [[r-v-felderhof-2005-oncj-406-business-records]].

None of the sources read says which copy is authoritative, or how a copy would be checked against an original. Parallel copies held by different parties are useful for availability. They are only useful for verification if there is something to check them against.

## 3.4 The authoritative copy is "the latest"

The national burn-severity record shows a different answer to "which copy counts": the newest one. MTBS revises its products in place. Of 6,588 large fires reviewed, 794 were flagged and 123 remapped; burned area did not change significantly, but *"significant changes did exist in the distribution of unburned, low, and moderate burn severity pixels within the thematic product."* The authors warn that *"These burn severity changes could alter the results of studies using classified severity product"*, and tell users they *"should al- ways download the most recent individual fire data- sets or mosaics"* (as printed). Fires mapped for federal partners are *"not considered to be official MTBS data records"* [[picotte-mtbs-procedure-changes-fire-ecology-2020]].

Revising a record as better data arrives is good science. The consequence for anyone who relied on an earlier version is that no source read gives them a way to show which version they used. Official status, here, is a label the program applies to some copies and not others.

MTBS also shows the most checkable arrangement in the table. Its inputs are public satellite imagery whose primary repository is the USGS national archive, and its internal database records *"input data, output products, processing and analysis parameters, and other metadata information collected for each mapped fire"* (as printed) [[eidenshink-mtbs-project-fire-ecology-2007]] [[picotte-mtbs-procedure-changes-fire-ecology-2020]]. Anyone can fetch the inputs again. The one step that cannot be repeated from them is the analyst's choice of thresholds, which the program calls subjective (section 2.7).

## 3.5 What held up was a record someone else made

In the cases where a record was tested, what held was not the interested party's record.

*   **The Camp Fire.** The cause was established from physical evidence and new 3D capture: *"The FBI Lab scanned all of the hooks and transposition arms. The scans were used to build 3D models of each of the components."*, together with LiDAR scans of the towers performed by CAL FIRE's LiDAR team. Investigators were directed *"to treat the fire origin site as a crime scene and to prevent anyone, including PG&E, from entering."* [[butte-county-da-camp-fire-public-report-2020]]
*   **Brumadinho.** On 25 January 2019 a tailings dam at Vale's Córrego do Feijão iron ore mine near Brumadinho, Brazil, collapsed. A tailings dam holds back the wet waste left after ore is processed. It was *"extensively monitored"*, and *"None of these methods detected any significant deformations or changes prior to failure."* Its ground radar had shown movements of up to 700 mm a month that turned out to be noise. Only satellite radar (InSAR), analyzed after the failure, found slow movement of under 36 mm a year, which the expert panel judged was creep and not a warning sign. The panel, commissioned by the operator, also records that one engineering firm *"did not provide this information"* when asked [[brumadinho-feijao-dam-i-expert-panel-report-2019]].
*   **Bre-X.** Barrick could re-assay because the company had kept skeleton core, though no split half-core had been retained for that purpose: another project *"had retained one-half of the core in case anyone wanted to go back and do more assaying, or review the core, whereas that record did not exist at Busang."* [[r-v-felderhof-2007-oncj-345-verdict]]

Independence of custody, not the holder's assurance, is what made these records checkable. That is our reading across the three cases.

## 3.6 Courts ask about the making, not the keeping

In the Bre-X trial the prosecution tendered ten exploration documents as business records, meaning as evidence of the truth of what they said without calling their authors. The court excluded eight [[r-v-felderhof-2005-oncj-406-business-records]]:

> There is an important difference between "kept" and "made". A business may in the usual and ordinary course keep documents it makes or others make, document s it receives or otherwise gets possession of but only some may meet the 2 prong test in s. 35(2).

(The spacing in "document s" is the judgment's as extracted.) The only witness could say no more than *"I would t hink so"* (as extracted). The common law, as that court quotes it, *"has always looked to the trustworthiness of the duty or system as a guarantee of the accuracy of the material recorded in the record."*

Possession of a record does not establish how it was made. A platform's log, a utility's database or a company's archive establishes the first; the court asked for the second.

## 3.7 Rules ask for integrity without saying how

The rules that govern these records increasingly use the word integrity and leave the mechanism to the party being regulated.

*   **Mineral reporting.** Canada's NI 43-101 defines data verification as confirming that data *"has been accurately transcribed from the original source"*, requires a qualified person's signed and sealed certificate and a site inspection, and requires the company to keep assay certificates and drill logs for seven years. It says nothing about how kept records are protected from alteration [[ni-43-101-mineral-project-disclosure-standards]]. The court in the Bre-X case states that the technical report NI 43-101 requires came in after the tampering at Bre-X [[r-v-felderhof-2007-oncj-345-verdict]]. Australasia's JORC Code asks directly for *"Measures taken to ensure that data has not been corrupted by, for example, transcription or keying errors, between its initial collection and its use for Mineral Resource estimation purposes."*, answered in the Competent Person's prose on an "if not, why not" basis [[jorc-code-2012-mineral-reporting]]. The US rule, S-K 1300, asks the qualified person for an opinion on sample security and data verification, and allows that person to be the company's employee if disclosed [[sec-regulation-s-k-1300-mining-disclosure]].
*   **Tailings.** The global tailings standard requires monitoring *"appropriate for verifying design assumptions"*, independent review and whistleblower protection, and publishes summaries of findings rather than the monitoring data [[global-industry-standard-tailings-management-2020]].
*   **Batteries.** The EU's battery passport, required from 18 February 2027 for electric-vehicle and large industrial batteries, carries critical-raw-material and responsible-sourcing information, is stored by the operator placing the battery on the market, and must meet the requirement that *"data authentication, reliability and integrity shall be ensured"*. The articles read name no mechanism [[eu-batteries-regulation-2023-1542-passport-due-diligence]].

## Movement 3 in short

The party a record is about usually holds it, or the platform that hosts it does. Vendors describe their histories as immutable and do not say how anyone else could check that. Copies are kept at every level, and none is named the original; one national record answers "which copy counts" with "the latest", and offers no way to show which version an earlier study used. The records that settled what happened, in the Camp Fire and at Brumadinho, were made by someone other than the interested party. The Bre-X court drew the line exactly: keeping a record is not making it. And the rules now ask for integrity in words while leaving the means to the party being regulated.

---

# Movement 4. The capture platform

**The question:** when the capture device is a drone or a robot, can its own commands and its reports about itself be trusted?

**The finding:** drones and robots are capture devices, and the ones studied **accept commands and report their own state over channels that trust any sender.** The pattern recurs from 2015 to 2026, across a surgical robot, an industrial arm, a social robot, robot middleware, a quadruped and a humanoid. A platform's account of where it was and what it did is a record too, and on these platforms it is no better protected than the commands.

## 4.1 The same weakness, eleven years running

*   **2015, a surgical robot.** The Raven II research surgical robot accepted valid command packets from any source: *"The injection attacks we demonstrated were successful due to the fact that valid packets were accepted by the robot from any source."* An attacker on the network could modify a surgeon's commands or take the robot over, and trip its emergency stop with a single packet [[bonaci-teleoperated-surgical-robot-security-2015]].
*   **2017, an industrial arm.** The first systematic security analysis of an industrial robot controller found static credentials shared across every device of a model, unsigned firmware, and internal components that trust one another; the vendor patched after disclosure [[quarta-industrial-robot-controller-security-sp-2017]].
*   **2018, a social robot.** On two units of SoftBank's Pepper: *"As long as the messages comply to the API, by-design, Pepper accepts packets from whoever sends them."* The interface reaches *"all the sensors, cameras, and microphones included, as well as, all the moving parts"* [[giaretta-adding-salt-to-pepper-ares-2018]].
*   **2022, the middleware.** DDS is the messaging layer under ROS 2, an open software framework for robots. Its discovery data is unauthenticated by design: *"Confidentiality and authenticity for this data is not protected even with DDS Security, making it possible for an attacker to spoof the information."* The same study found over 600 DDS services answering from the public internet in 34 countries, and on a small physical robot showed that a crafted packet could leave the controller blind to its LiDAR [[maggi-dds-protocol-security-analysis-2022]].
*   **2025 and 2026, a quadruped.** On the Unitree Go2: a hardcoded handshake key and a wormable fleet [[unipwn-unitree-disclosure-2025]]; ten weaknesses from provisioning to firmware, including a debug mode that allows arbitrary firmware to be written with no authentication [[huang-ten-sins-embodied-ai-security-2025]]; and a message bus that accepted any participant, with supplied code then run as root [[laflamme-unitree-go2-rce-cves-2026]].

Shared static credentials, an internal network trusted by default, and unsigned code recur across these sources. That observation is ours, across them. Huang and colleagues state where they think the fix has to start: *"Without these foundational guarantees, any upper-layer security improvement can be trivially bypassed by persistent firmware tampering."*

## 4.2 A device's report of itself can be false

The industrial-arm study made the clearest case in the corpus of a machine misreporting its own state. By replacing the teach pendant's unsigned firmware (the pendant is the handheld unit an operator uses to watch and drive the robot), the authors made it display manual mode with motors off while the robot was in automatic with motors on, so that an operator would conclude it was safe, *"and thus it is safe to get close to it."* [[quarta-industrial-robot-controller-security-sp-2017]]

The robot knew its true state; the human's only window onto it lied. That is falsified state, not falsified sensor input, and it is a different problem from Movement 1. The same study shifted a robot's path by under 2 mm through the compromised controller, which *"can be enough to destroy the workpiece."* A survey drone or scanning robot reports its own position, path and settings alongside what it captured, and on the platforms studied those reports travel the same untrusted channels. That application to capture platforms is ours; no source read tests it.

The surgical-robot study names the version of this that would reach a record directly. Altering the video or haptic feedback a surgeon sees, which it calls intention manipulation, *"may be harder to detect and prevent, since they are quite subtle."* It was defined and discussed in that paper, not tested [[bonaci-teleoperated-surgical-robot-security-2015]].

## 4.3 Fixes that hide rather than authenticate

When the Go2's vendor responded to the message-bus finding, its next firmware stopped advertising the bus topics, which broke the first attack on the consumer model. The researchers checked whether that was protection: *"DDS encryption simply wasn't in the release."* Discovery was suppressed and authentication was still absent [[laflamme-unitree-go2-rce-cves-2026]]. The vendor later patched the second path and introduced review of marketplace programs; the researchers did not retest the patch. A change in what an attacker can see is not a change in what the device trusts.

## 4.4 Data leaving the device

A capture platform that sends data home is a second holder of the record. On the Unitree G1 humanoid, connections to the vendor's servers *"begin within seconds of boot and continue uninterrupted throughout the robot's operation"*, with *"no evidence of privacy policies, data collection disclosures, user consent mechanisms, or opt-out options that would allow local-only operation."* [[mayoral-vilches-humanoid-cybersecurity-g1-2025]] What the author captured in transit is state data: battery, motion sensors, motors, services. The report's abstract claims audio, video and spatial data were transmitted; its own body shows them present on the robot's internal streams with a cloud-streaming capability, not captured leaving it. Capability is shown; transmission of imagery is not.

## Movement 4 in short

The machines that carry sensors accept commands from any sender on their network, trust their own internal components by default, and run code nobody signed, across eleven years of published work. One showed an operator a safe state while it was live. Vendor fixes have sometimes hidden the weakness rather than removed it. A platform's own account of where it went and what it did is part of the record of any capture it makes, and on these platforms nothing protects that account better than it protects the commands.

---

# Movement 5. Sharing and use

**The question:** what happens when a spatial record leaves the platform that made it and someone relies on it?

**The finding:** once a record leaves the platform, **trust in it has rested on who controls the imagery and on how hard it is to fake**, and generation tools are removing the second. The defense practitioners describe is corroboration from a second, independent source. And where a measurement becomes the basis of money or permission, in the cases read the dispute is not over the bytes; it is over the method, and the person who vouches for it.

## 5.1 The generator next to the verifier

Satellite imagery has been trusted because it was hard to make. A Bellingcat investigator, quoted by NPR: *"Satellite imagery has been kind of a safe bet when it comes to verifying an event because it's hard to fake,"* [[npr-google-earth-ai-satellite-images-2026]]

On 30 July 2026 Google added a generator to Google Earth, the tool investigators use to check where and when an image was taken: *"For the first time, you can generate custom images using Google Earth’s satellite, aerial, and 3D imagery alongside Nano Banana, which creates concepts grounded in the real world."* One suggested use was *"to see a photorealistic rendering of your future house nestled perfectly in the actual landscape."* A day later Google withdrew it: *"we’ve also seen people sharing screenshots of generated imagery that appear to violate our policies."* Google states that generated images *"didn’t appear in the main Google Earth experience for others to see and were watermarked as AI generated."* The watermark, as NPR reports Google's account, is flagged *"in other Google tools such as Gemini."* A researcher NPR quotes put the problem in one line: *"the fake is made inside the thing people use to check whether pictures are true."*

So the case is not fakes inside the reference record. It is the reference record supplying the base layer for fakes, which then left as screenshots, carrying a watermark that only the generator's owner's tools are described as reading.

## 5.2 What is documented about fakes in circulation

The claim that a state is already faking satellite imagery is widely repeated. Its origin, in the sources read, is a spoken remark by an official of the US National Geospatial-Intelligence Agency at a 2019 summit, with no example given [[tucker-deepfake-earth-defense-one-2019]]. The same article carries the defense practitioners use: *"For every collect, you have to have a duplicate collect of what occurred from different sources,"* he said. *"Otherwise, you're trusting the one source."* A 2024 survey of satellite forgery describes real-world fakes without citing any [[ding-satellite-image-forgery-forensics-survey-air-2024]].

The documented case runs the other way: real imagery, falsely dated. After Malaysia Airlines flight MH17 was shot down over Ukraine in July 2014, Russia's Ministry of Defence released satellite images presented as taken on 17 July. By comparison with Google Earth's historical imagery and a DigitalGlobe image bought with reader donations, Bellingcat showed they were taken weeks earlier [[bellingcat-mh17-mod-satellite-images-2015]]. Its further claim, that the images' content had been altered, rested on error level analysis (ELA), a technique that looks for regions of a compressed image that respond differently to recompression, as an edited region may. The author of the tool it used rejected that reading: *"Using ELA, we cannot determine the authenticity of this picture: we cannot tell if it is real, and we cannot tell if it is fake."* Nothing read disputes the dating. Independent imagery settled the date; forensic analysis of the image itself did not settle the content.

## 5.3 The verification channel is also the fake channel

FEMA lists, among the imagery sources for validating disaster damage, *"Photographs or news footage from traditional media can be geo-located in order to determine locations of damaged houses."* and *"Geo-tagged photographs or videos posted to social media sites."* [[fema-preliminary-damage-assessment-guide-2025]]

During the January 2025 Los Angeles fires, those channels carried both [[la-fires-2025-generated-and-misdated-imagery-fact-checks]]. Generated images and videos of the Hollywood sign burning spread across platforms; one set of posts reached 12.6 million views, and one image carried a visible watermark from X's own AI tool. Real satellite footage was recirculated with the wrong date: *"The footage in the video was from a satellite that captured the smoke from three Southern California wildfires in September 2024."* Each was refuted against an independent record of the place: an official fire map, a webcam (*"A webcam recording on the Hollywood sign taken on Jan. 12 – two days after the fake posts were published – showed the landmark unblemished by the raging wildfires."*), an agency statement, the footage's real date.

The pattern is the same as MH17, at the speed of a disaster: the refutation came from a second record that someone else held.

## 5.4 When the measurement is the evidence

Some spatial records are not pictures to be believed but measurements that pay out. In those, the bytes are rarely what is disputed.

*   **Forest carbon.** Carbon credits for avoided deforestation (REDD+) are issued against a baseline of how much forest would have been lost without the project. Comparing projects against satellite-measured controls, West and colleagues found that *"only 5.4 million (6.1%) of the 89 million expected offsets from the REDD+ projects would likely be associated with additional carbon emission reductions."* [[west-redd-offsets-synthetic-control-science-2023]] [[west-redd-brazilian-amazon-pnas-2020]] A rebuttal, by authors including five employed by a monitoring-data company, argues that the satellite product used is unsuited to the comparison, quoting its providers: *"definitive area estimation should not be made using pixel counts from the forest loss layers"*. Its corrections raise the 6.1 percent to 9.8 percent: *"an increase in effectiveness from 6.1% to 9.8% is still far from 100%"* [[mitchard-rebuttal-west-redd-2023]]. In California's compliance offsets, Badgley and colleagues found that comparing forests with coarse regional averages *"has led to systematic over‐crediting of 30.0 million tCO2e"*, and recommend evaluation *"conducted by financially disinterested parties."* [[badgley-california-forest-offsets-overcrediting-gcb-2022]] Nobody in these disputes questions the satellite pixels. The fight is over baselines, controls and method.
*   **Minerals.** Public mineral claims rest on a credentialed person's signed opinion: the qualified person under NI 43-101 and S-K 1300, the Competent Person under JORC, who answers to bodies with *"enforceable disciplinary processes including the powers to suspend or expel a member."* [[jorc-code-2012-mineral-reporting]] [[ni-43-101-mineral-project-disclosure-standards]] [[sec-regulation-s-k-1300-mining-disclosure]]
*   **Tailings.** The public sees summaries of risk and review findings, not the monitoring data [[global-industry-standard-tailings-management-2020]].
*   **Post-fire aid.** FEMA validates damage from photographs local governments supply, under no prescribed method [[fema-preliminary-damage-assessment-guide-2025]].

In every domain read, the person or the summary is public and the underlying record is not. That is our reading across the sources in this section.

## Movement 5 in short

Satellite imagery was trusted because it was hard to fake, and a generator built on the reference imagery itself was live for a day. The documented deception in the corpus is real imagery with a false date, caught by comparison with imagery someone else held; the forensic claim about the image's content did not hold up. During a disaster, the channels emergency validation draws on carried generated and misdated imagery, and the refutations came from independent records of the place. Where measurements pay out, in carbon, minerals and disaster aid, the fight is over method and the credibility of the person vouching for it, and the record beneath is not public.

---

# Close

## What this part changes in part 1

*   **Origin and integrity do not reach the input** (part 1, "The thing itself" and section 1.5). A record falsified at the sensor, at the satellite signal or at the sample passes both checks (Movement 1). Part 1's section 1.5 says a proof of physical presence holds only against the physical operations its designers assumed; signal injection is a concrete case of an operation outside that list.
*   **G3, context without self-report.** Part 1 locates the problem in values the capture client writes. Movement 1 adds that even a device reporting honestly can be told a false position by the sky, and that authenticated satellite navigation is arriving for one constellation, for data first and ranges later.
*   **G5, provenance through a non-deterministic transform.** Movement 2 shows what that gap costs for spatial records: signatures that stop at the first processing step, models that fill in what was not captured, a model merged from two days used as evidence, and learned steps that can be fooled by objects in view.
*   **G7, reliability.** Movements 2 and 3 show the controlled procedure of creation in practice: analysts' thresholds, inspectors' visual calls, qualified persons' opinions, and, in the Camp Fire, inspection records that described towers that no longer existed.
*   **Section 2.1, trust relocated.** Movement 3 finds it relocated, for spatial records, to the party the record is about or the platform that hosts it.
*   **G6, durable readability.** Movement 3 adds the plainest form of it: a cloud project deleted 60 days after a license lapses, and a passport required by law to outlive the company that holds it.

## The gaps this part adds

Six gaps between a place and its record are now in part 1's gaps table, where every gap in the corpus is indexed:

| | The gap | Where in this part |
|---|---|---|
| G9 | True record, false reading | Movement 1 |
| G10 | Seen or filled in | 2.4 and 2.5 |
| G11 | Who decided | 2.7 and 3.7 |
| G12 | Which copy is the record | 3.3 and 3.4 |
| G13 | Kept by the people it is about | 3.1, 3.5 and 3.6 |
| G14 | The machine's word for itself | Movement 4 |

## What to decide before building

Code level.

*   Where in your pipeline does the signature stop, and what carries the claim from the signed capture to the model people actually look at?
*   Does your processed model record which parts were measured, which were estimated, and when each part was captured?
*   If your pipeline uses learned depth, detection or reconstruction, which of its outputs are decisions, and does any decision rest on a single frame?
*   When your record is revised, can someone who relied on an earlier version show which version they used?

Hardware level.

*   What does your sensor do with a signal it did not emit, and is that written into your threat model?
*   Where is your position coming from, and is it authenticated in its data, its ranges, both or neither?
*   Does your capture platform sign what it records, or only what it is sent?
*   Can your platform's report of its own state and path be altered by anything that can reach its internal network?

Entity level.

*   Who holds the record, who else holds a copy, and which one is the original?
*   Is there a party other than the one the record is about that makes or keeps an independent record of the same place?
*   Who vouches for the judgment steps (the threshold, the label, the opinion), and is their identity and rule kept with the product?
*   What happens to the record when the subscription, the company or the program ends?

---

# Provenance and status

The ratification gate binds this document exactly as it binds part 1. This is an internal corpus document; nothing in it may appear in an external artifact until the entries that claim rests on are ratified. Ratification is done by the person working the material: they confirm the node is a complete record, that its link opens the source, that the source is openly accessible, and that every quotation and reference matches the source. Each entry's status is recorded in `CITATIONS.md`.

**Status.** Every node cited here is `agent-verified`: opened and judged against its source by the research seat. None is `ratified`. Every quotation in this document was checked against the node that holds it, and every node's quotations were checked against the source when the node was written.

**Sources not to cite for numbers.** Some sources read here contain errors of their own: abstracts that claim more than their bodies show, counts that disagree with their own tables, attributions to work that does not say what is attributed. Each is recorded in the fabrication register's series of findings inside sources, `ledger/FABRICATIONS.md`, SRC-001 to SRC-009, and the passages named there are not cited here.

**Statements marked as ours.** Where this document draws a conclusion across sources that none of them states, it says "our reading" or "ours" in the sentence. Those statements rest on the sources cited beside them and are not findings of any one of them.

## Citation keys

Cited by key, per the corpus citation schema. The APA strings are generated in [`CITATIONS.md`](../CITATIONS.md) and are copied from there, not retyped, at the point this document is prepared for any external use. Status is the node's own `cite_status`.


### Movement 1

| Key | Status | Note |
|---|---|---|
| `petit-remote-attacks-camera-lidar-blackhat-2015` | `agent-verified` |  |
| `shin-illusion-dazzle-lidar-ches-2017` | `agent-verified` |  |
| `cao-adv-lidar-ccs-2019` | `agent-verified` |  |
| `cao-physical-removal-attack-lidar-usenix-2023` | `agent-verified` |  |
| `jin-pla-lidar-physical-laser-attacks-sp-2023` | `agent-verified` |  |
| `sato-lidar-spoofing-new-gen-ndss-2024` | `agent-verified` |  |
| `xu-sok-sensor-spoofing-robotic-vehicles-2023` | `agent-verified` | Venue not confirmed from a primary; cite the counts as modeled vectors, not demonstrations |
| `kerns-uav-capture-gps-spoofing-jfr-2014` | `agent-verified` |  |
| `noh-tractor-beam-drone-gps-spoofing-tops-2019` | `agent-verified` |  |
| `shen-drift-with-devil-gps-msf-usenix-2020` | `agent-verified` |  |
| `euspa-galileo-osnma-info-note-2021` | `agent-verified` |  |
| `r-v-felderhof-2007-oncj-345-verdict` | `agent-verified` | Scoped read of a 609-page judgment, cited by page in the node; the CanLII URL is to be opened before ratification |
| `bt6-kinetic-prompt-injection-2026` | `agent-verified` | Quoted from a transcript of the official recording; the recording itself is the referent for ratification |
| `laflamme-unitree-go2-rce-cves-2026` | `agent-verified` |  |
| `shoukry-pycra-active-sensors-ccs-2015` | `agent-verified` |  |
| `shin-sampling-race-pycra-bypass-woot-2016` | `agent-verified` |  |
| `sun-carlo-lidar-spoofing-usenix-2020` | `agent-verified` |  |
| `hau-shadow-catcher-esorics-2021` | `agent-verified` |  |
| `shen-sok-semantic-ai-security-ad-2022` | `agent-verified` | Peer-review status not verified; covers work through 2021 |
| `faa-remote-id-final-rule-2021` | `agent-verified` |  |
| `eu-delegated-regulation-2019-945-remote-id` | `agent-verified` |  |
| `dji-drone-security-white-paper-v3-1-2025` | `agent-verified` |  |

### Movement 2

| Key | Status | Note |
|---|---|---|
| `faro-scan-digital-signature-hashing` | `agent-verified` |  |
| `leica-rtc360-data-security-signing` | `agent-verified` |  |
| `ftcoe-terrestrial-lidar-criminal-justice-guidelines-2022` | `agent-verified` |  |
| `osac-2025-n-0022-tls-data-capture-draft-standard` | `agent-verified` |  |
| `skydio-evidence-integrity-claims-2025` | `agent-verified` |  |
| `planet-imagery-product-specifications-2023` | `agent-verified` |  |
| `airbus-pleiades-imagery-user-guide-2021` | `agent-verified` |  |
| `larsen-bennett-sfm-footwear-reliability-jfs-2020` | `agent-verified` |  |
| `church-forensic-photogrammetry-thesis-2019` | `agent-verified` |  |
| `simon-exploring-authenticity-nerf-3dgs-2025` | `agent-verified` |  |
| `pix4d-forensic-reconstruction-claims-2025` | `agent-verified` |  |
| `eykholt-robust-physical-attacks-cvpr-2018` | `agent-verified` |  |
| `keen-lab-tesla-autopilot-2019` | `agent-verified` |  |
| `nassi-phantom-of-the-adas-2020` | `agent-verified` |  |
| `sato-dirty-road-lane-detection-usenix-2021` | `agent-verified` |  |
| `cheng-mde-adversarial-patch-eccv-2022` | `agent-verified` |  |
| `zheng-pijack-mde-usenix-2024` | `agent-verified` |  |
| `wang-adversarial-poster-bev-tip-2025` | `agent-verified` |  |
| `wang-advroad-road-poster-bev-aaai-2026` | `agent-verified` |  |
| `li-saber-adversarial-objects-bev-cvpr-2026` | `agent-verified` |  |
| `ju-still-camouflage-trajectory-2026` | `agent-verified` | Preprint |
| `xie-camera-3d-detection-robustness-tmlr-2024` | `agent-verified` |  |
| `cao-msf-adv-fusion-sp-2021` | `agent-verified` |  |
| `yan-tesla-sensor-attacks-defcon-2016` | `agent-verified` |  |
| `denhollander-patch-camouflage-aerial-spie-2020` | `agent-verified` |  |
| `du-physical-attacks-aerial-detector-wacv-2022` | `agent-verified` |  |
| `xu-universal-adversarial-remote-sensing-tgrs-2022` | `agent-verified` |  |
| `czaja-adversarial-examples-remote-sensing-2018` | `agent-verified` |  |
| `mei-robustness-remote-sensing-survey-benchmark-2023` | `agent-verified` |  |
| `jia-fooling-detection-alone-not-enough-iclr-2020` | `agent-verified` |  |
| `horvath-satellite-manipulation-detection-cvprw-2019` | `agent-verified` |  |
| `mansourifar-gan-object-removal-satellite-2023` | `agent-verified` | Preprint |
| `zhao-deep-fake-geography-cagis-2021` | `agent-verified` |  |
| `ding-satellite-image-forgery-forensics-survey-air-2024` | `agent-verified` |  |
| `mtbs-burn-severity-mapping-methods` | `agent-verified` |  |
| `eidenshink-mtbs-project-fire-ecology-2007` | `agent-verified` |  |
| `calfire-dins-damage-inspection-database` | `agent-verified` |  |
| `xbd-building-damage-dataset-2019` | `agent-verified` |  |
| `fema-preliminary-damage-assessment-guide-2025` | `agent-verified` | The file is marked as not a final draft |
| `buildingsmart-ifc-digital-application-authentication-2025` | `agent-verified` |  |
| `fakour-ifc-object-level-digital-signatures-thesis-2025` | `agent-verified` |  |
| `celik-blockchain-bim-data-provenance-2023` | `agent-verified` |  |

### Movement 3

| Key | Status | Note |
|---|---|---|
| `butte-county-da-camp-fire-public-report-2020` | `agent-verified` |  |
| `utility-wmp-asset-data-governance-workshop-2022` | `agent-verified` |  |
| `energy-safety-wmp-guidelines-2025` | `agent-verified` |  |
| `energy-safety-wsab-recommendations-evaluation-2024` | `agent-verified` | URL found by search; to be confirmed live before ratification |
| `ntsb-har-20-01-mountain-view-tesla-2020` | `agent-verified` |  |
| `trimble-connect-security-audit-trail-claims-2026` | `agent-verified` |  |
| `autodesk-construction-cloud-security-activity-log` | `agent-verified` |  |
| `bentley-itwin-imodelhub-changeset-ledger` | `agent-verified` |  |
| `matterport-trust-center` | `agent-verified` |  |
| `pix4d-forensic-reconstruction-claims-2025` | `agent-verified` | Also cited in an earlier movement |
| `fema-preliminary-damage-assessment-guide-2025` | `agent-verified` | The file is marked as not a final draft (also cited in an earlier movement) |
| `calfire-dins-damage-inspection-database` | `agent-verified` | Also cited in an earlier movement |
| `r-v-felderhof-2005-oncj-406-business-records` | `agent-verified` |  |
| `picotte-mtbs-procedure-changes-fire-ecology-2020` | `agent-verified` |  |
| `eidenshink-mtbs-project-fire-ecology-2007` | `agent-verified` | Also cited in an earlier movement |
| `brumadinho-feijao-dam-i-expert-panel-report-2019` | `agent-verified` |  |
| `r-v-felderhof-2007-oncj-345-verdict` | `agent-verified` | Scoped read of a 609-page judgment, cited by page in the node; the CanLII URL is to be opened before ratification (also cited in an earlier movement) |
| `ni-43-101-mineral-project-disclosure-standards` | `agent-verified` |  |
| `jorc-code-2012-mineral-reporting` | `agent-verified` |  |
| `sec-regulation-s-k-1300-mining-disclosure` | `agent-verified` |  |
| `global-industry-standard-tailings-management-2020` | `agent-verified` |  |
| `eu-batteries-regulation-2023-1542-passport-due-diligence` | `agent-verified` |  |

### Movement 4

| Key | Status | Note |
|---|---|---|
| `bonaci-teleoperated-surgical-robot-security-2015` | `agent-verified` |  |
| `quarta-industrial-robot-controller-security-sp-2017` | `agent-verified` |  |
| `giaretta-adding-salt-to-pepper-ares-2018` | `agent-verified` |  |
| `maggi-dds-protocol-security-analysis-2022` | `agent-verified` |  |
| `unipwn-unitree-disclosure-2025` | `agent-verified` |  |
| `huang-ten-sins-embodied-ai-security-2025` | `agent-verified` | Preprint; internally inconsistent on one weakness (S5) |
| `laflamme-unitree-go2-rce-cves-2026` | `agent-verified` | Also cited in an earlier movement |
| `mayoral-vilches-humanoid-cybersecurity-g1-2025` | `agent-verified` | Cite the body, not the abstract (SRC-006) |

### Movement 5

| Key | Status | Note |
|---|---|---|
| `npr-google-earth-ai-satellite-images-2026` | `agent-verified` | Carries Google's own post as a second source |
| `tucker-deepfake-earth-defense-one-2019` | `agent-verified` | A reported remark; no instance shown |
| `ding-satellite-image-forgery-forensics-survey-air-2024` | `agent-verified` | Also cited in an earlier movement |
| `bellingcat-mh17-mod-satellite-images-2015` | `agent-verified` |  |
| `fema-preliminary-damage-assessment-guide-2025` | `agent-verified` | The file is marked as not a final draft (also cited in an earlier movement) |
| `la-fires-2025-generated-and-misdated-imagery-fact-checks` | `agent-verified` |  |
| `west-redd-offsets-synthetic-control-science-2023` | `agent-verified` |  |
| `west-redd-brazilian-amazon-pnas-2020` | `agent-verified` |  |
| `mitchard-rebuttal-west-redd-2023` | `agent-verified` | Authors' interests declared in the node |
| `badgley-california-forest-offsets-overcrediting-gcb-2022` | `agent-verified` |  |
| `jorc-code-2012-mineral-reporting` | `agent-verified` | Also cited in an earlier movement |
| `ni-43-101-mineral-project-disclosure-standards` | `agent-verified` | Also cited in an earlier movement |
| `sec-regulation-s-k-1300-mining-disclosure` | `agent-verified` | Also cited in an earlier movement |
| `global-industry-standard-tailings-management-2020` | `agent-verified` | Also cited in an earlier movement |

This document cites 96 nodes.
