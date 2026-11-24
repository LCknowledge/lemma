---
node: dji-payload-sdk-third-party-onboard-2026
cluster: spatial-data-vendors
themes: [capture-provenance, sensor-root-of-trust, key-custody]
status: analyzed
title: "DJI Payload SDK (PSDK, v3.18.0, MIT-licensed, November 2026), read from its README and public headers: third-party payloads on DJI drones can carry their own sensors, receive DJI's live view, and download or delete files from DJI's cameras after capture, under a DJI-registered developer identity"
author: "DJI (SZ DJI Technology Co., Ltd.)"
url: https://github.com/dji-sdk/Payload-SDK
source_type: code
date_published: "2026 (master as fetched)"
date_captured: 2026-11-24
epistemic_status: "**Primary: the SDK's own repository, `dji-sdk/Payload-SDK` (HEAD f3938d881e, pushed 5 November 2026), fetched 24 November 2026**: `README.md` (sha256 prefix fc6b3962a0586cc2), and the headers `psdk_lib/include/dji_core.h` (47a787a4a2573450), `dji_camera_manager.h` (dec7e49f845acf8d), `dji_liveview.h` (0dddb3a55ce1fe55) and `dji_time_sync.h` (55f5a7b19aad37d2), **read in the passages quoted; the full header list read as names only.** **DJI's developer documentation (developer.dji.com) was not read**, so which aircraft and ports support which functions, and any approval process beyond registration, are not established here. Nothing was built or run. Quotations machine-checked against the fetched files."
relevance: "Strand (e), thread 6 of Proposal I (a signer on a drone): on DJI's closed platform, where third-party code can run and what it can reach, which decides how close to the sensor a third-party signer can sit."
parents: [dji-drone-security-white-paper-v3-1-2025]
children: []
cite_authors: "DJI"
cite_year: 2026
cite_title: "DJI Payload SDK (PSDK) v3.18.0 (source code, commit f3938d881e)"
cite_container: "GitHub"
cite_url: "https://github.com/dji-sdk/Payload-SDK"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# DJI Payload SDK: where third-party code sits on a DJI drone

## Summary

**DJI's Payload SDK lets developers build hardware payloads that mount on DJI drones through DJI's adapters and talk to the aircraft.** From its public headers, a payload can:
- **be its own camera or sensor** (a payload camera interface exists), so a third party can control the sensor and everything after it;
- **receive DJI's live video stream** from DJI cameras;
- **list, download and delete media files on DJI's own cameras**, after obtaining "downloader rights";
- **synchronize time to the aircraft** using a pulse-per-second signal.

**Every payload initializes with an app name, ID, key, license and developer account registered with DJI.** The SDK code is MIT-licensed.

## Key claims (with quotes)

**1. What it is.** *"The DJI Payload SDK(PSDK), is a development kit provided by DJI to support developers to develop payload that can be mounted on DJI drones."* Examples given include *"Mapping Camera"*.

**2. Registered identity.** The initialization structure holds *"Specifies DJI SDK app key. This info can be obtained by logging in to the"* developer website, and *"Specifies DJI SDK developer account email."* (Quoted from the header's field comments.)

**3. DJI's camera files are reachable after capture.** *"@brief Downloads a list of media files from the selected camera."*; *"@brief Obtains the rights to download media files before downloading media files"*; and *"@brief Delete selected camera media file by file index."*

**4. Live view.** The header defines a *"@brief Liveview camera stream source."* enumeration, with DJI cameras such as *"DJI_LIVEVIEW_CAMERA_SOURCE_H20_WIDE"*.

**5. Time.** *"@brief Prototype of callback function used to get the newest PPS triggered timestamp."*

**6. License.** *"Payload SDK codebase is MIT-licensed."*

## Relevance to indelible

- ⭐ **On a DJI drone, a third-party signer sits closest to the sensor only when the sensor is the third party's own.** A payload that carries its own camera can seal at capture as a phone does. **A payload that takes DJI's camera output reaches it only after DJI's pipeline**, as a live stream or as files downloaded after the fact (claims 3 and 4). R1's reading: anything DJI's camera, firmware or storage did before the download is outside the third party's seal. That is the gap the design scope aims to close at the sensor.
- **A payload can delete files on DJI's cameras** (claim 3). R1's reading: on such an aircraft the camera's storage is not a record held beyond the reach of software on the vehicle, the property the OpenAI incident showed matters ([[openai-metr-hugging-face-incident-reports-2026]]).
- **Time comes from the aircraft by pulse per second** (claim 5), and the aircraft's time from GNSS. A sealed timestamp inherits that chain and its spoofability (Casey; the GNSS spoofing nodes in `remote-sensing-integrity`).
- **The developer identity is DJI-issued** (claim 2). R1's reading: a third-party payload runs on DJI's terms, with DJI's registration; a regulatory change affecting DJI reaches it too. Whether DJI can revoke an app was not read.
- **Compare the other paths.** DJI signs what it sends to the drone, not the capture ([[dji-drone-security-white-paper-v3-1-2025]]); Skydio claims hashing at capture in its own system ([[skydio-evidence-integrity-claims-2025]]); open autopilots authenticate links but log no signatures ([[mavlink-2-message-signing-2026]]). **For the ventures' choice between sideloading and their own airframes** (Proposal I, thread 6), the sources read say: on DJI, own-sensor payloads are the only path to sealing at the sensor; on open airframes, the signer must be added.

## Open questions

- DJI's developer documentation: supported aircraft and ports, payload certification or approval, revocation; not read.
- Whether a payload can read DJI camera data before it is written to storage (raw sensor access); not found in the headers read.
- The Mobile SDK (on the remote controller) as a further path; not read.
