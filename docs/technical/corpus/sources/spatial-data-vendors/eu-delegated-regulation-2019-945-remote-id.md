---
node: eu-delegated-regulation-2019-945-remote-id
cluster: spatial-data-vendors
themes: [regulatory, capture-provenance, gnss]
status: analyzed
title: "Commission Delegated Regulation (EU) 2019/945, direct remote identification of drones, as amended by Delegated Regulation (EU) 2020/1058 and applied by Implementing Regulation (EU) 2019/947: the broadcast must use an 'open and documented transmission protocol'; the 2019 duty that the user 'cannot modify' the serial number, position, route and pilot location was replaced in 2020 by a duty that 'reduces the ability of tampering'; nothing lets a receiver verify that a broadcast is authentic; the EU counterpart to the FAA's rule"
author: "European Commission"
url: http://publications.europa.eu/resource/celex/32019R0945
source_type: paper
date_published: 2019-03-12
date_captured: 2026-10-04
epistemic_status: "**Primary law.** The Official Journal text (OJ L 152, 11 June 2019, pp. 1-40) as originally published, from the EU Publications Office (EUR-Lex itself returned a bot challenge, HTTP 202); 40 pages, extracted with pypdf (22,376 words; sha256 of the PDF begins `00a1be1d4a4bd315`). **Scoped read, per the Steward's ruling of 4 October:** Article 1 and the definitions in Article 3; Annex Part 2 (class C1) point 12 on direct remote identification and point 13 on geo-awareness; the corresponding points for classes C2 and C3 (Parts 3 and 4) compared by search; Annex Part 6 (remote identification add-ons) in full. Full-text search for authentic, integrity, tamper, encrypt, cyber and secur: **'authentic' does not occur**; 'integrity' occurs only for geo-awareness data loading and for conformity-assessment bodies. **Every quotation was machine-checked against the extraction and is pinpointed to the OJ page.** **Two further texts read on 4 October (session 7), both fetched as PDF from EUR-Lex, which no longer returned a bot challenge:** (2) **Delegated Regulation (EU) 2020/1058** (OJ L 232, 20 July 2020, pp. 1-27; 13,913 words; sha256 begins `2d55de3c782364f0`), scoped read: recitals, Article 1 points (1) to (27), with point (26) (new Article 40) in full, Annex Part 2 (class C1) points 12, 13 and 20 in full, Part 6 in full, Parts 3 and 4 compared by search; (3) **Implementing Regulation (EU) 2019/947** (OJ L 152, 11 June 2019, pp. 45-71; 13,610 words; sha256 begins `3918c1796341d347`), **as originally published; its later amendments were not read**, scoped to recital 26, Article 3(13), Articles 14, 15, 18 and 19, and the open-category and specific-category remote-pilot duties in the Annex. Full-text search of both for authentic, encrypt, tamper, integrity, cyber and secur. **2020/1058 replaced the whole Annex of 2019/945, so the Annex quotations from the 2019 text in Key claims 2 to 4 are the law as first published, and Key claim 5 gives the replacement.** Quotations from 2020/1058 and 2019/947 are machine-checked and pinpointed by article and annex point. **Amendments after 2020/1058 to 2019/945, and all amendments to 2019/947, were not checked.** Fixed legal texts, so no web snapshot is required."
relevance: "PC-49, the EU regime the tracker owed. Read beside [[faa-remote-id-final-rule-2021]]: both jurisdictions require drones to broadcast who and where they are, and neither requires the broadcast to be authenticated, so a receiver cannot tell a true broadcast from a forged one. The EU's 2020 amendment weakened the one anti-tampering duty the 2019 text had."
parents: [faa-remote-id-final-rule-2021]
children: []
cite_authors: "European Commission"
cite_year: 2019
cite_title: "Commission Delegated Regulation (EU) 2019/945 of 12 March 2019 on unmanned aircraft systems and on third-country operators of unmanned aircraft systems"
cite_container: "Official Journal of the European Union"
cite_pages: "L 152, 1-40"
cite_identifier: "CELEX:32019R0945"
cite_type: legal
cite_status: agent-verified
cite_provenance: external
---

# Commission Delegated Regulation (EU) 2019/945: Direct Remote Identification

## Summary

**The EU's product rules for consumer and light drones**, setting technical requirements by class (C0 to C4) for drones sold in the EU. Among them is **direct remote identification**: a drone in flight broadcasts its identity and position so that anyone nearby with a phone can receive it. Read for one question: does the law require the broadcast to be verifiable? **The 2019 text was amended in 2020 by Delegated Regulation (EU) 2020/1058, which replaced its whole Annex, and the operational duties sit in Implementing Regulation (EU) 2019/947**; all three were read (see `epistemic_status`).

## Key claims (with quotes)

**1. What remote identification is.** *"'direct remote identification' means a system that ensures the local broadcast of information about a UA in operation, including the marking of the UA, so that this information can be obtained without physical access to the UA"* (Art. 3(31), OJ L 152/8). *(The definition's quotation marks are the source's, rendered as straight quotes.)*

**2. What is broadcast, and how.** A class C1 drone must have a direct remote identification that *"ensures, in real time during the whole duration of the flight, the direct periodic broadcast from the UA using an open and documented transmission protocol"* of the operator registration number, the drone's serial number, its position and height, its course and ground speed, and the pilot's position or take-off point (Annex Part 2, point 12(b), OJ L 152/25). The same requirement is repeated for classes C2 and C3 and for add-on modules (Part 6, OJ L 152/31).

**3. Tamper-resistance is against the user, not for the receiver.** The system *"ensures that the user cannot modify the data mentioned under paragraph (b) points ii, iii, iv and v"* (Part 2, point 12(c), OJ L 152/25): serial number, position, course and pilot position. **Nothing in the regulation requires the broadcast to be signed or otherwise authenticated, or gives a receiver any way to check it**; 'authentic' does not occur in the text (see `epistemic_status`).

**4. Integrity is required for geofence data loading.** The geo-awareness interface must ensure *"that the process of loading or updating such data does not degrade its integrity and validity"* (Part 2, point 13(a), OJ L 152/25). **As with DJI ([[dji-drone-security-white-paper-v3-1-2025]]), integrity protection is required for data going into the drone's controls, not for what it reports.**

**5. The 2020 amendment: "cannot modify" became "reduces the ability of tampering".** 2020/1058 states: *"The Annex to Delegated Regulation (EU) 2019/945 is replaced by the Annex to this Regulation."* (Art. 1(27)). In the replacement, class C1 point 12(c) reads that the direct remote identification *"reduces the ability of tampering the functionality of the direct remote identification system;"* (Annex Part 2, point 12(c)); the same wording appears for classes C2 and C3 and for add-ons (Part 6, point 4). **The phrase "cannot modify" no longer occurs in the Annex** (full-text search). The broadcast still uses *"an open and documented transmission protocol"*, and now also carries *"the UAS operator registration number and the verification code provided by the Member State of registration during the registration process unless the consistency check defined in point (a) is not passed;"* (point 12(b)(i)). The consistency check is local to the drone: *"the system shall perform a consistency check verifying the integrity of the full string provided to the UAS operator at the time of registration; in case of inconsistency, the UAS shall emit an error message to the UAS operator;"* (point 12(a)). **The regulation does not say what the verification code lets a receiver verify**, and nothing in it signs or authenticates the broadcast.

**6. The specific category and network Remote ID.** Recital 5: *"In order to support the remote identification as one of the necessary elements for the functioning of U-space system under development, all UAS operated in the specific category should be equipped with a remote identification system."* New Article 40(5): *"Each UA intended to be operated in the 'specific' category and at a height below 120 meters shall be equipped with a remote identification system that allows:"* the same data, and *"to reduce the ability of tampering the functionality of the direct remote identification system."* (Art. 40(5)(c), as replaced by Art. 1(26)). Network remote identification, received *"in a way that it can be received through a network"*, is optional (*"if equipped with a network remote identification system it shall:"*, Part 2, point 20), and its tamper clause names the *direct* system: *"reduce the ability of tampering the functionality of the direct remote identification system."* (point 20(b); apparently a drafting slip, our reading).

**7. The operational rules treat Remote ID as a working assumption, not a checked fact.** Implementing Regulation 2019/947, recital 26, calls remote identification one of *"three foundations of the U-space system, namely registration, geo-awareness and remote identification, which will need to be further completed."* Member States may restrict zones to drones with it: *"allow access only to UAS equipped with certain technical features, in particular remote identification systems or geo awareness systems."* (Art. 15(1)(d)). Open-category flights with class-marked drones must be *"operated with active and updated direct remote identification and geo-awareness systems."* (Annex, UAS.OPEN.020(5)(d), and likewise UAS.OPEN.030 and .040). **The only check named is the pilot's own, before flight**: *"ensure that the UAS is in a condition to safely complete the intended flight, and if applicable, check if the direct remote identification works properly;"* (UAS.OPEN.060(1)(d)). Search found no authentication, encryption or tamper provision for the broadcast in 2019/947.

## Relevance to indelible

⭐⭐ **Two regimes, the same gap.** The FAA forbids encrypting Remote ID and adopted no authenticity requirement ([[faa-remote-id-final-rule-2021]]); the EU requires an open protocol and user-proofing, and no authenticity either. **In both, a drone's self-report of who and where it is can be forged by anyone with a transmitter, and the receiver has no means to tell** (our reading of Key claims 2 and 3 with the FAA node). The broadcast is also only as true as the drone's own position fix, which GNSS spoofing can falsify ([[kerns-uav-capture-gps-spoofing-jfr-2014]]).

⭐⭐ **And the EU weakened its one anti-tampering duty within a year** (Key claim 5). In 2019 the user "cannot modify" the broadcast's key fields; since 2020 the system need only "reduce the ability of tampering". **Whatever the reason (the regulation gives none), a receiver in the EU is now told less about how hard the broadcast is to falsify, not more** (our reading).

⭐ **Both versions are product-design duties on the manufacturer, verified by conformity assessment**, not a cryptographic property a third party can check after the fact. The 2020 "verification code" is issued by the Member State and broadcast in the clear (Key claim 5); **the text gives a receiver no way to use it to tell a true sender from a copier** (our reading).

⭐ **Zones may be opened only to drones with Remote ID (Key claim 7), so a forged broadcast is not only a false report but a key to restricted airspace**, if access is enforced by listening to the broadcast (our reading; enforcement methods are not in the text).

⛔ **What it is NOT evidence for.** Not the current consolidated law: amendments after 2020/1058, and all amendments to 2019/947, were not read. Not evidence about EASA's acceptable means of compliance or the harmonised standards that implement Remote ID, which may add detail.

**R-CON use (sources only).** *Law (EU, 2019, as amended 2020):* drones in classes C1 to C3, and specific-category drones below 120 m, must broadcast identity and position over an open, documented protocol; the 2019 requirement that the user cannot modify key fields became, in 2020, a requirement that the system "reduces the ability of tampering"; no authentication of the broadcast is required.

## Open questions

- **Why the 2020 amendment replaced "cannot modify" with "reduces the ability of tampering".** EASA Opinion No 05/2019, on which 2020/1058 says it is based (recital 7), may explain; unread.
- **What the Member State "verification code" verifies, and for whom.** Not stated in the text.
- **Later amendments** to 2019/945 and to 2019/947. Not read.
- **EASA's standards for direct remote identification** (and the ASD-STAN prEN 4709-002 standard referenced in later EU texts). Unread; may be paywalled.

## Child links to follow

- EASA Opinion No 05/2019 (basis of 2020/1058).

```refs
- key: eu-delegated-regulation-2020-1058
  authors: European Commission
  title: Commission Delegated Regulation (EU) 2020/1058 of 27 April 2020 amending Delegated Regulation (EU) 2019/945 as regards the introduction of two new unmanned aircraft systems classes
  container: Official Journal of the European Union
  pages: L 232, 1-27
  year: 2020
  identifier: CELEX:32020R1058
  type: legal
  status: agent-verified
- key: eu-implementing-regulation-2019-947
  authors: European Commission
  title: Commission Implementing Regulation (EU) 2019/947 of 24 May 2019 on the rules and procedures for the operation of unmanned aircraft
  container: Official Journal of the European Union
  pages: L 152, 45-71
  year: 2019
  identifier: CELEX:32019R0947
  type: legal
  status: agent-verified
```
