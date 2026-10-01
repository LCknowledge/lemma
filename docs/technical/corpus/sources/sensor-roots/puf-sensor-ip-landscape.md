---
node: puf-sensor-ip-landscape
cluster: sensor-roots
themes: [sensor-root-of-trust, regulatory, indelible-positioning]
status: analyzed
title: "PUF Sensor IP Landscape, US11652649B2 'Sensor secured by physical unclonable function'"
author: Inventor Bill Aronson; assignee Cera Licensing Ltd
url: https://patents.google.com/patent/US11652649B2/en
source_type: paper
date_published: 2023-05-16 (granted; priority 2019-12-24)
date_captured: 2026-07-11
epistemic_status: primary patent record via Google Patents. NOT a freedom-to-operate analysis and NOT legal advice, a single patent read for landscape awareness only.
relevance: the PUF-sensor commercial IP position; the granted claims are NARROW (resistor networks, temperature) and explicitly do not cover image sensors, so the imaging path appears unencumbered by this patent
parents: [puf-sensor-securing-physical-measurements]
children: []
cite_authors: Aronson, B.
cite_year: 2023
cite_date: 2023, May 16
cite_title: Sensor secured by physical unclonable function
cite_publisher: U.S. Patent and Trademark Office
cite_identifier: U.S. Patent No. 11,652,649 B2
cite_type: patent
cite_status: agent-verified
cite_provenance: external
---

# PUF Sensor IP Landscape (US11652649B2)

## Summary

A granted US patent covering a **temperature-sensing security device** that derives a cryptographic key from manufacturing variation in resistor pairs while simultaneously measuring temperature from the same components. Different party from the academic PUF-sensor line: inventor Bill Aronson, assignee Cera Licensing Ltd, priority December 2019, granted May 2023, expiry ~February 2040.

## Key claims (in plain terms)

- Resistors connected to a voltage source with an analog comparator; the comparator's determination of which resistor has higher resistance yields **key bits**; an ADC measures voltage drop across the same resistors to derive **temperature**.
- Multi-bit implementations (128–256 bit keys) via resistor pairs/bridges.
- Tamper-evidence: physical tampering alters the resistances, invalidating **both** the key and the temperature reading. The key can sign the temperature data.
- Applications named: cold-chain (pharmaceutical/vaccine, food), nuclear fuel transport, luxury-goods authentication, IoT device security.
- Claim scope extends to "any electrically conductive materials such as capacitors, wires, or a cluster of large, SMD, or on-chip resistors."
- **Sensor types covered: resistor networks only. NOT image sensors or cameras.**

## Relevance to indelible

**The finding that matters: the granted claims are narrow and orthogonal to imaging.** This patent covers resistor-network temperature sensing, so it does not appear to read on a camera/image-sensor PUF capture path, which is indelible's domain of interest. Combined with the existence of published academic CMOS image-sensor PUF work ([[cmos-image-sensor-puf]]), the imaging branch looks like open research territory rather than a fenced commercial position, at least as to *this* patent.

Two secondary observations:
1. **The concept is commercially validated.** Someone filed, prosecuted, and obtained a grant on measurement-bound PUF security, with cold-chain and anti-counterfeiting as the business cases. That is market evidence that "the sensor is the key" has real-world buyers, which supports the strategic seriousness of the sensor-roots direction even though the specific claims are not ours.
2. **The tamper-evidence property is exactly indelible's model in miniature:** tampering invalidates the key *and* the measurement together, so a forged reading cannot carry a valid signature. That is anchor-tier reasoning at the component level, and it is the same structure as content-bound signing.

**Hard boundary on this node:** this is landscape awareness from a single patent record, not a freedom-to-operate opinion, and I am not qualified to give one. Any actual design toward PUF-rooted capture needs a real FTO search by counsel (the L1/IP agent role), covering the international family noted here (GB1919297.0 and two PCT filings) plus the broader PUF-sensor patent space, before engineering commitments are made.

## Open questions

- What does the *academic* team's IP position look like (Adelaide/Ranasinghe), and is the 2017 work encumbered or freely usable?
- Are there patents specifically on CMOS image-sensor PUFs, and who holds them? (The real FTO question for indelible's path; requires counsel.)

## Child links to follow

- International family: GB1919297.0, PCT/US2019/012537, PCT/US2019/012556 (for counsel's search, not for us to interpret).
