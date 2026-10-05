---
node: euspa-galileo-osnma-info-note-2021
cluster: remote-sensing-integrity
themes: [gnss, sensor-root-of-trust, capture-provenance, regulatory]
status: analyzed
title: "EUSPA, Galileo OSNMA Info Note (2021), with the service declared operational on 24 July 2025: Galileo signs its open navigation message so receivers can tell it came from the system, but the operator itself states this authenticates the data, not the measured ranges, detects rather than prevents spoofing, and leaves everything after the receiver to the application; it names geotagged photographs, surveying and drones as target uses. Range authentication, renamed the Signal Authentication Service (SAS), produced the first authenticated civil position fix in a 16 September 2026 demonstration and is planned as an initial service in 2027"
author: "European Union Agency for the Space Programme (EUSPA); service status from the European GNSS Service Centre (GSC) and EUSPA"
url: https://www.gsc-europa.eu/sites/default/files/sites/all/files/Galileo_OSNMA_Info_Note.pdf
source_type: report
date_published: 2021
date_captured: 2026-10-03
epistemic_status: "**Primary, by the service operator. The Info Note was read in full from the PDF on the GSC site, 41 pages**, extracted locally with pdfminer (16,648 words; sha256 of the PDF begins `000826c52113dd47`); its many market tables extract out of order and were read for substance, not quoted. **Every quotation below was machine-checked against the extracted text.** ⚠ **The Info Note dates from 2021 and describes a service then planned for 2023.** The operational date comes from two web pages read in full on 3 October 2026: the GSC OSNMA service page and EUSPA's news item 'From Testing to Operations: Galileo OSNMA Service Now Available to Users'. **Cited live (Steward, 4 October 2026: a source whose cited URL is reachable and shows the substantiating text is kept):** the Info Note, Service Notice #21 and the GSC and EUSPA pages were re-fetched on 4 October 2026, and all 29 quotations found in their live text (line-break hyphens joined). ⚠ An operator describing its own service: its statements of limits are strong evidence; its market forecasts are its own. **Extended 4 October 2026 (session 7) with the status of range authentication**, from three operator sources read in full: Galileo Service Notice #21 (European Commission DG DEFIS, generated 26 November 2025; 1-page PDF on the GSC site; sha256 begins `88b453cb05620fae`); EUSPA news item 'Galileo Signal Authentication Service underway' (page dated 6 August 2026; its text reports testing from 3 December 2025 as begun; sha256 of the HTML begins `dbd1cb366e9dc415`); and EUSPA news item 'Galileo achieves first-ever civil authenticated GNSS position using Signal Authentication Service (SAS)' (page dated 17 September 2026; `1bc3ab86f057aa02`). Quotations machine-checked; one is split around a hyperlinked word the extraction drops. ⚠ **The demonstration is the operator's own account**; no independent report of it was read. **No third-party snapshots**: the Wayback Machine is unusable for readers (Steward, 4 October 2026); the web pages are cited live."
relevance: "The PC-45 counterweight (and, since session 7, the corpus's record of where range authentication stands) to the 2014 statement that civil GNSS is unauthenticated: since July 2025 one constellation signs its open navigation data. It also bounds that fix precisely, in the operator's words, and names geotagged photographs, cadastral surveying, drones and proof of delivery as uses, which is where GNSS authentication meets this corpus's provenance questions."
parents: [kerns-uav-capture-gps-spoofing-jfr-2014, shen-drift-with-devil-gps-msf-usenix-2020]
children: []
cite_authors: "European Union Agency for the Space Programme"
cite_year: 2021
cite_title: "Galileo Open Service Navigation Message Authentication (OSNMA): Info note"
cite_publisher: "European Union Agency for the Space Programme"
cite_doi: "10.2878/49446"
cite_identifier: "ISBN 978-92-9206-052-7"
cite_type: report
cite_status: agent-verified
cite_provenance: external
cite_archived: "unavailable: the Wayback Machine is not a usable referent (Steward, 4 October 2026); cited live, re-checked 4 October 2026"
---

# Galileo Open Service Navigation Message Authentication (OSNMA): Info Note

## Summary

**Galileo, the EU's satellite navigation system, now digitally signs part of what its satellites broadcast**, so an equipped receiver can check that the navigation message *"is coming from the system itself and has not been modified"*. The public test began *"on the 15 th of November 2021"* and, per the GSC, *"OSNMA Initial Service was declared operational on the 24 th of July 2025."* EUSPA: *"In November 2021, Galileo became the first constellation worldwide to broadcast an open authentication signal"*. **The Info Note is unusually candid about what this does not do**, and that is most of its value here. **The missing half, authenticating the ranges, was demonstrated in September 2026 and is not yet a service** (Key claim 6).

## Key claims (with quotes)

**1. 🚨 Data, not ranges.** A receiver's position depends on the data (where the satellites are) and on the measured ranges (how far away they are). OSNMA signs the first. *"It should be noted though, that if/when this PVT is computed using non-verified ranging information, it cannot be considered authenticated."* *"OSNMA enables the detection of certain spoofing attacks on the navigation message."* Range authentication is left to a separate commercial service: *"OSNMA will be complemented by the Commercial Authentication Service (CAS), which will offer range authentication in the E6 frequency band"*. On replay, only partial help: *"The OSNMA bits, which are mostly unpredictable, can be also exploited by receivers to provide some level of protection against signal replay attacks."*

**2. Detection, not prevention.** *"However, it should be kept in mind that authentication does not prevent the occurrence of such event, and does not protect against jamming."* Authentication is also delayed: *"the navigation data is authenticated with a latency that can vary between one and few minutes depending on the reception conditions."*

**3. The trust perimeter.** *"when safety and security are concerned, the trust in the PNT goes beyond GNSS and must encompass the end-to-end-application, which is only as safe or secure as its weakest component."* Everything after the receiver is excluded: *"Downstream (i.e. at the output of the receiver or the channel over which it reports the position of its antenna, known as “Impersonating the receiver”), typically include general cyber security issues fully independent of the use of GNSS and totally out the reach of the Galileo programme"*.

**4. Spoofing is under-reported, by the operator's account.** *"A possible explanation for the lower numbers is that successful (covert) spoofing attacks are not detected or not reported by their victims for security reasons."*

**5. Target uses that touch this corpus.** On EU farm subsidies: *"Use of geotagged photographs in CAP defines data security measures to be implemented within geotagging application, including the detection of fake position and future use of OSNMA."* On logistics: *"OSNMA could be used for proof of delivery, in combination with other technologies (e.g. images)."* On mapping: *"OSNMA can be useful to enable more trustable decentralised data collection."* On tolling: *"OSNMA is considered as key contributor for GNSS based tolling as this application has economic and liability implications."* Cadastral surveying and drone navigation and traffic management are listed as target segments. EUSPA (2025): *"OSNMA is now a mandatory technology for the new generation of Smart Tachographs (version 2)"*. In 2021 the market was immature: *"As authentication has not existed in the civil GNSS domain so far, there is a rather theoretical market awareness"*.

**6. Range authentication: demonstrated in 2026, a service planned for 2027.** The commercial service in Key claim 1 is now the Signal Authentication Service: *"SAS complements OSNMA by protecting the other fundamental source of information used to compute a GNSS position: the ranging measurements."* Testing began with encryption of the E6-C signal on two satellites: *"As of 03/12/2025, the E6-C signal component of the L3 satellites (GSAT-0201 and GSAT-0202) will be encrypted on a continuous basis for testing activities at Programme level."* (Service Notice #21), described as *"This test campaign is a first step towards the preparation of the Galileo Signal Authentication Service (SAS)."* EUSPA reports the first result: *"On 16 September, Galileo achieved a major milestone in satellite navigation resilience by demonstrating the first-ever civil"* [Galileo] *"position authenticated through both navigation data and ranging information."* *(Split around a linked word.)* And: *"For the first time, a civil GNSS receiver was able to process authenticated navigation data and ranging measurements from at least four satellites simultaneously and compute an authenticated position fix."* At the Jammertest spoofing trials in Norway: *"During the spoofing tests, conventional receivers were deceived and reported false positions, while the Galileo SAS receiver detected the attack and maintained a trusted position solution based on authenticated Galileo signals."* How it works without secret keys in the receiver: *"For each position fix, a SAS receiver records digital samples of the encrypted E6-C signal. A few seconds later, once the corresponding Galileo OSNMA key is disclosed through the signal-in-space, the receiver uses it together with previously retrieved authentication information to verify the recorded signal and compute a position using authenticated ranging measurements."* That retrieved information comes over the internet: re-encrypted code sequences *"to be provided to the SAS users via the internet."* Status: *"paving the way for the Galileo SAS Initial Service declaration in 2027."* Five satellites took part in the demonstration.

## Relevance to indelible

⭐⭐⭐ **This is the cleanest primary in the corpus for a principle the family relies on: signing at the source authenticates what was signed, and nothing else.** Galileo signs the navigation data; the measured ranges, the receiver, and everything after it remain outside the signature, and the operator says so. **A photograph geotagged by an OSNMA receiver would carry a position computed from authenticated data and unauthenticated ranges, then handed to an application the operator explicitly does not vouch for.** That chain is our reading of the note's own trust-perimeter figure, not a claim the note makes about photographs.

⭐⭐ **For R-CON, the 2014 line "civil GNSS is unauthenticated" ([[kerns-uav-capture-gps-spoofing-jfr-2014]]) is no longer true without qualification.** Since July 2025 Galileo's open navigation message is signed. The accurate statement is narrower: data authentication exists for one constellation; range authentication (SAS) was first demonstrated in September 2026 and is planned as a service in 2027; receivers must implement both; and they detect rather than prevent.

⭐ **An EU regulator already ties authenticated position to geotagged photographs** (the CAP subsidy use, citing JRC technical report 120223). That is direct prior art for position-authenticated imagery, and a primary worth reading. Owed under PC-45.

⭐ **Range authentication still depends on a channel outside the signal.** SAS verifies a recorded signal seconds later, using key material broadcast later and information *"retrieved"* over the internet (Key claim 6). **An authenticated position is therefore a delayed, after-the-fact verdict that depends on the receiver's connectivity and record-keeping** (our reading), which is close to the corpus's broader point that trust is established by checking a record, not at the moment of capture.

⛔ **What it is NOT evidence for.** Not a measurement of OSNMA's effectiveness against attacks; not adoption figures; the market tables are forecasts from 2021. The SAS demonstration is reported by the operator only, with five satellites, before any service declaration.

**R-CON use (sources only).** *Shown:* since 24 July 2025, Galileo's Open Service navigation message is authenticated (OSNMA), and it is mandatory in the EU's new smart tachographs. *Said, by the operator:* it authenticates navigation data, not measured ranges; it detects rather than prevents spoofing and does not address jamming; security after the receiver is out of its reach; geotagged photographs, surveying, drones and proof of delivery are intended uses. *Said, by EUSPA (17 September 2026):* the first civil position fix authenticated in both data and ranges was demonstrated on 16 September 2026, and held during spoofing tests; SAS initial service is planned for 2027. *Left open:* how widely receivers implement either.

## Open questions

- ~~Third-party snapshots~~ Not pursued: the Wayback Machine is unusable for readers (Steward, 4 October 2026).
- ~~JRC technical report 120223~~ Dropped as unreachable (Steward, 4 October 2026); the CAP use above rests on the Info Note alone.
- ~~Status of the Galileo Commercial Authentication Service~~ Answered in Key claim 6 (4 October 2026).
- **The SAS interface control document and receiver guidelines**, which EUSPA says it will publish. Not yet found.
- **An independent account of the 16 September 2026 demonstration** (e.g. from the Jammertest organisers). Not read.

```refs
- key: gsc-osnma-service-page
  cite: "European GNSS Service Centre. (n.d.). Galileo Open Service Navigation Message Authentication (OSNMA). Retrieved October 3, 2026, from https://www.gsc-europa.eu/galileo/services/galileo-open-service-navigation-message-authentication-osnma"
- key: euspa-osnma-operational-2025
  cite: "European Union Agency for the Space Programme. (2025). From testing to operations: Galileo OSNMA service now available to users. https://www.euspa.europa.eu/newsroom-events/news/testing-operations-galileo-osnma-service-now-available-users"
- key: galileo-service-notice-21-2025
  authors: European Commission, Directorate-General for Defence Industry and Space
  title: Galileo service notice #21 (SNGU 2025003, Issue 1.0)
  year: 2025
  url: https://www.gsc-europa.eu/sites/default/files/sites/all/files/Galileo-service-notice-21-v1.0.pdf
  type: report
  status: agent-verified
- key: euspa-sas-underway-2026
  authors: European Union Agency for the Space Programme
  title: Galileo Signal Authentication Service underway
  container: EUSPA
  year: 2026
  url: https://www.euspa.europa.eu/newsroom-events/news/galileo-signal-authentication-service-underway
  type: webpage
  status: agent-verified
- key: euspa-sas-first-authenticated-position-2026
  authors: European Union Agency for the Space Programme
  title: Galileo achieves first-ever civil authenticated GNSS position using Signal Authentication Service (SAS)
  container: EUSPA
  year: 2026
  url: https://www.euspa.europa.eu/newsroom-events/news/galileo-achieves-first-ever-civil-authenticated-gnss-position-using-signal
  type: webpage
  status: agent-verified
```
