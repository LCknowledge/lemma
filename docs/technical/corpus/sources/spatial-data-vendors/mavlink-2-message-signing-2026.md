---
node: mavlink-2-message-signing-2026
cluster: spatial-data-vendors
themes: [capture-provenance, key-custody, sensor-root-of-trust]
status: analyzed
title: "MAVLink 2 message signing (MAVLink Developer Guide, November 2026): a shared 32-byte secret and a 48-bit truncated SHA-256 tag authenticate a link between an open autopilot and its ground station; signatures are stripped from telemetry logs"
author: "MAVLink project (Dronecode)"
url: https://mavlink.io/en/guide/message_signing.html
source_type: standard
date_published: "2026 (guide source as fetched)"
date_captured: 2026-11-24
epistemic_status: "**Primary: the guide's source in `mavlink/mavlink-devguide` (HEAD 124c9adb6f), `en/guide/message_signing.md`, fetched 24 November 2026 (sha256 prefix 95fd0a31e6a3ac54), 13,350 bytes, read in full.** MAVLink is the messaging protocol of the open autopilots (PX4, ArduPilot); **which autopilots enable signing by default, and how, was not read.** Quotations machine-checked against the fetched file."
relevance: "Strand (e), thread 6 of Proposal I (a signer on a drone): what the open drone stack already authenticates, between which parties, and what it keeps in its logs."
parents: [dji-drone-security-white-paper-v3-1-2025]
children: []
cite_authors: "MAVLink project"
cite_year: 2026
cite_title: "Message signing (authentication), MAVLink developer guide (source commit 124c9adb6f)"
cite_container: "MAVLink Developer Guide"
cite_url: "https://mavlink.io/en/guide/message_signing.html"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# MAVLink 2 message signing

## Summary

**MAVLink is the message protocol between an open-source autopilot (PX4, ArduPilot) and its ground station.** Version 2 can sign each packet.
- **Both ends hold the same 32-byte secret.** The signature is the first 48 bits of SHA-256 over the secret and the packet, plus a link ID and a monotonically increasing timestamp to stop replays.
- **Implementations may accept unsigned packets, and even incorrectly signed ones, by local rule.**
- **Keys are shared over a "secure channel" such as USB, and must never be logged.**
- **Signatures are removed before packets are written to telemetry logs.**

**It authenticates a live link. It does not leave behind a signed record of the flight.**

## Key claims (with quotes)

**1. What it is for.** MAVLink 2 *"adds support for message signing, which allows a MAVLink system to verify that messages originate from a trusted source."*

**2. The signature.** *"The 48 bit (6 byte) signature is the first 48 bits of a SHA-256 hash of the complete packet (without the signature, but including the timestamp) appended to the [secret key](#secret_key)."* *"The secret key is 32 bytes of binary data stored on both ends of a MAVLink channel (i.e. an autopilot and a ground station or MAVLink API)."*

**3. The timestamp.** *"Timestamp in 10 microsecond units since 1st January 2015 GMT time."* It *"is a loose definition, as the various update mechanisms detailed below may result in the timestamp being significantly different from actual GMT time."* Without a clock, a system *"should update its timestamp when GPS lock is achieved."*

**4. Unsigned packets may be accepted.** *"MAVLink libraries should provide a mechanism that allows a system to conditionally accept _unsigned_ packets."* Among the suggestions: *"Accept all unsigned packets based on a system-specific parameter."*

**5. Shared keys.** *"The key should be created on one system in the network (often a GCS) and shared to other trusted devices via secure channels."* *"The method of generating the secret key is implementation dependent."*, for example *"A user-entered string that is then run through SHA-256."*

**6. Logs lose the signatures.** *"signed packets should have the signature [incompatibility bit](../guide/serialization.md#incompat_flags) cleared and the signature block removed before being put into telemetry log files."* (Quoted with the source's link markup.)

## Relevance to indelible

- ⭐ **The open drone stack authenticates a link, not a record.** MAVLink signing proves to the receiver, in the moment, that a packet came from a holder of the shared key (claims 1 and 2). **The guide's own advice strips the signatures before logging** (claim 6). R1's reading: a flight log from an open autopilot carries no proof of origin afterward. **For thread 6, the open stack offers no signer for the record; one would have to be added.**
- **A shared symmetric key cannot show which end wrote a packet.** Both the autopilot and the ground station hold the same secret (claim 2). In Duranti's terms it identifies a channel, not an author (`corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`, section 2). **Compare DJI, which signs what DJI sends to the drone** ([[dji-drone-security-white-paper-v3-1-2025]]), and Skydio, which claims hashing at capture ([[skydio-evidence-integrity-claims-2025]]).
- **The timestamp is loose by design and may come from GPS** (claim 3). Casey's point applies: a sealed time is only as good as its clock ([[casey-error-uncertainty-digital-evidence-2002]]), and GPS time is spoofable (`remote-sensing-integrity`, GNSS spoofing nodes).
- **Accepting unsigned packets by local rule** (claim 4) means signing on a given vehicle is a configuration, not a property. A record would have to state whether signing was enforced.
- **Key handling is left to the implementer**, down to a passphrase hashed into a key (claim 5). That is far from the hardware-held keys of phone capture.

## Open questions

- **PX4, answered 24 November 2026** from its v1.18 release notes (`PX4/PX4-Autopilot` HEAD d090301e48, `docs/en/releases/1.18.md`, sha256 prefix 4405a787c68c4920): *"**MAVLink signing is now spec-compliant (breaking change).** Signing activates only when a valid key is present on the SD card, `SETUP_SIGNING` is accepted on any link (not just USB) but rejected while armed, and signing can be disabled with a signed all-zero key."* **So on PX4 signing is off until a key is provisioned, and the key lives on the removable SD card.** The same release adds a firmware bill of materials: *"Every firmware build now automatically generates an SPDX 2.3 SBOM describing the sources that went into it"*, a record of the software that is part of a capture's form (Duranti V). ArduPilot not read.
- Whether any open autopilot signs its onboard logs (rather than its links); not found in this source.
- The C library's signing implementation (`message_signing_c.md`); not read.
