---
node: ntsb-har-20-01-mountain-view-tesla-2020
cluster: remote-sensing-integrity
themes: [sensor-root-of-trust, regulatory, evidentiary, capture-provenance]
status: analyzed
title: "NTSB, Collision Between a Sport Utility Vehicle Operating With Partial Driving Automation and a Crash Attenuator, Mountain View (HAR-20/01, 2020): no attacker, a worn lane line, and a Tesla's vision-only lane keeping steered into a barrier; and the federal investigator could reconstruct it only from the manufacturer's own proprietary log, which most cars do not keep and no independent tool can read"
author: "National Transportation Safety Board"
url: https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR2001.pdf
source_type: report
date_published: 2020-02-25
date_captured: 2026-10-03
epistemic_status: "**Official US federal accident investigation (NTSB/HAR-20/01, PB2020-100112; adopted 25 February 2020; reissued 20 March 2020 with a correction to page 65). Read in full: the report body, findings, probable cause, recommendations, board statement and appendices A to C**, from the 96-page PDF on ntsb.gov, extracted locally with pdfminer (34,616 words; sha256 of the PDF begins `3784e2ed8219b52b`). Appendix D (postcrash Autopilot changes) and the reference list were skimmed, not read closely. **Every quotation below was machine-checked against the extracted text.** ⚠ **This is a crash with no attacker.** It is evidence about what camera-only lane keeping does on a worn marking, and about who holds the record afterwards; it is not evidence of an attack. ⚠ Statements attributed to Tesla are as the NTSB records them."
relevance: "Two things the R-CON walk needs that no attack paper supplies. First, a federal finding that a production Tesla's lane keeping was decided by its vision system alone and failed on an ordinary faded line. Second, the investigator's own statement that the data needed to reconstruct the event is proprietary, unstandardized, and readable only with the manufacturer's cooperation."
parents: [nassi-phantom-of-the-adas-2020]
children: []
cite_authors: "National Transportation Safety Board"
cite_year: 2020
cite_date: "2020, February 25"
cite_title: "Collision between a sport utility vehicle operating with partial driving automation and a crash attenuator, Mountain View, California, March 23, 2018"
cite_container: "Highway Accident Report"
cite_publisher: "National Transportation Safety Board"
cite_identifier: "NTSB/HAR-20/01"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# NTSB HAR-20/01: Mountain View, California, March 23, 2018

## Summary

**A 2017 Tesla Model X on Autopilot steered left out of its lane into a highway gore (the triangle of pavement between a through lane and an exit) and struck a crash barrier at about 71 mph. The driver died.** The NTSB's probable cause: *"the probable cause of the Mountain View, California, crash was the Tesla Autopilot system steering the sport utility vehicle into a highway gore area due to system limitations, and the driver's lack of response due to distraction likely from a cell phone game application and overreliance on the Autopilot partial driving automation system"*. The barrier had been damaged eleven days earlier and not repaired.

## Key claims (with quotes)

**1. The lane decision was the camera's alone.** *"All actions of predicting the lane and actuating steering are determined by the vehicle's vision system."* Finding 4:

> The Tesla's Autopilot lane-keeping assist system steered the sport utility vehicle to the left into the neutral area of the gore, without providing an alert to the driver, due to limitations of the Tesla Autopilot vision system's processing software to accurately maintain the appropriate lane of travel.

**The trigger was ordinary**: a worn, faded right-hand line. *"In correspondence, Tesla engineers surmised that the Autosteer system likely momentarily lost its lane line prediction and/or identified a stronger lane line on the left side of the gore."* **It had happened before** at the same place: *"The data showed that during both incidents, Autosteer induced a steering action to the left, which appeared to be in the vicinity of the gore."* On those days the driver corrected it.

**2. Tesla's position on where Autopilot may be used**, as the NTSB records it: *"operational design domain limits are not applicable for Level 2 driver assist systems, such as Autopilot, because the driver determines the acceptable operating environment."*

**3. 🚨 The record of what happened.** The standard crash recorder did not capture what Autopilot was doing; the NTSB used Tesla's own internal log ("Carlog"):

> Further, no commercially available tools are currently able to retrieve and review any non-EDR vehicle recorded data, and other manufacturers of vehicles with driving automation systems similarly control access to the postcrash proprietary information associated with their vehicles.

Finding 22: *"Vehicle performance data associated with activation and engagement of partial driving automation systems on vehicles involved in crashes are not required nor available on most event data recorders."* Finding 23: *"A standardized set of retrievable data is needed to enable independent assessment of automated vehicle safety and to foster automation safety improvements."*

**4. The manufacturer and the investigation.** *"On April 11, 2018, the NTSB revoked Tesla's status as a party member because of the company's failure to abide by the terms of the NTSB Party Agreement."* Asked for analysis of how drivers use Autopilot, Tesla's counsel replied: *"we don't have any data analysis on user habits. We form our viewpoints based on review of engineering experience, customer complaints, feedback, social media, service visits, and incident review, but this is subjective and anecdotal and not analytical as you describe."*

**5. The regulator.** Finding 19: *"The National Highway Traffic Safety Administration's approach to the oversight of automated vehicles is misguided, because it essentially relies on waiting for problems to occur rather than addressing safety issues proactively."*

## Relevance to indelible

⭐⭐ **For PC-44, the benign baseline.** **Every attack paper in the walk manufactures an input that misleads the camera. Here the world did it unaided: a faded line.** **If a worn marking can steer a vision-only lane keeper into a barrier, the attack papers are exploiting a property that also fails by accident**, which strengthens their relevance and is the honest way to frame them.

⭐⭐⭐ **Finding 23 and the "control access" sentence belong in the corpus's evidentiary thread, not only in this walk.** **A federal investigator states that independent assessment needs a standardized, retrievable record, and that today the record of an automated vehicle's behavior is proprietary data the manufacturer controls.** **That is the corpus's recurring question, who holds the record and who can check it, asked by a safety regulator about a fatal crash.** ⚠ The NTSB asks for standardization and access; it says nothing about how such records should be made trustworthy, and this node does not add to it.

⛔ **What it is NOT evidence for.** Not an attack. Not evidence about current Tesla hardware or software: Tesla changed the vision software and alert timing after the crash (appendix D). The NTSB found the missing gore striping likely did not contribute.

**R-CON use (sources only).** *Shown:* a production vision-only lane keeper steered into a barrier on a worn marking, more than once at the same spot. *Said (NTSB):* lane prediction was decided by the vision system alone; partial-automation data is not required on most event recorders; independent assessment needs a standardized retrievable record; manufacturers control access to post-crash data. *Left open:* the data standard (recommendations H-17-37, -39, -40, classified "Open, Unacceptable Response").

## Open questions

- Have NHTSA's later crash-reporting orders closed any of the H-17-37/39/40 gap? Queued for the evidentiary thread, outside the R-CON walk.
