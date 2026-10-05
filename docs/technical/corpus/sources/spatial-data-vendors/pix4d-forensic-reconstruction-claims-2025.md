---
node: pix4d-forensic-reconstruction-claims-2025
cluster: spatial-data-vendors
themes: [capture-provenance, anchor-vs-reach]
status: analyzed
title: "Pix4D's own forensic material (2025): a Maryland State Police crash team merged phone and drone captures made on two different days into one model, used in a vehicular-manslaughter prosecution and described as representing the scene 'as if it were on the date of the crash'; a vendor-published study by CTU Prague; 'court-ready documentation'; and a cloud retention policy that deletes projects 60 days after licenses lapse. No hash, signature or chain-of-custody mechanism is described"
author: "Pix4D"
url: https://www.pix4d.com/blog/forensic-accident-reconstruction-pix4d
source_type: org-site
date_published: 2025-08-12
date_captured: 2026-10-04
epistemic_status: "**A vendor's own marketing and support pages: an interested party describing its own product, with customer testimony it selected.** Read in full, each fetched with curl and extracted locally: (1) Pix4D blog, 'Interview: forensic accident reconstruction with PIX4D' (displayed date 12 August 2025; 1,500 words; sha256 of the HTML begins `4d7448502ddb3d4b`), an interview with Corporal James Lantz, Maryland State Police Crash Team; (2) Pix4D blog, 'Crash scene analysis: testing PIX4D's solution for forensics' (displayed date 12 March 2025; 1,625 words; `c4538b51b636b960`), a vendor account of a CTU Prague study; the study itself was not read; (3) the 'Forensics and public safety' industry page (`14a737a929398d39`); (4) Pix4D Support, 'PIX4Dcloud Retention and Storage Policy' (undated; 846 words; `4706bb9d6e5ec02e`). Pix4D's 'Data and privacy' page was read and not quoted. **Every quotation was machine-checked.** ⚠ **A search-engine summary attributed to Pix4D the line 'The agency remains responsible for its evidence policy, chain-of-custody process, retention schedule, validation and disclosure requirements'; an exact-phrase search places it on a reseller's page (MAXSUR), which returned HTTP 429 and was not read. It is not Pix4D's and is not used.** ⚠ Absence of hash, signature, checksum, tamper and chain-of-custody terms rests on full-text search of the four pages above only; Pix4D's product manuals and EULA were not read. ⚠ **No third-party snapshot**: the Wayback Machine is unusable for readers (Steward, 4 October 2026); the pages are cited live."
relevance: "PC-49, reality capture and photogrammetry vendors (Steward, 4 October; Pix4D primaries owed since session 5). Pix4D sells phone and drone photogrammetry to police crash teams, the cheapest route by which a 3D reconstruction reaches a courtroom."
parents: [ftcoe-terrestrial-lidar-criminal-justice-guidelines-2022, forensic-photogrammetry-admissibility]
children: []
cite_authors: "Pix4D"
cite_year: 2025
cite_date: "2025, August 12"
cite_title: "Interview: Forensic accident reconstruction with PIX4D"
cite_container: "PIX4D Blog"
cite_url: "https://www.pix4d.com/blog/forensic-accident-reconstruction-pix4d"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live page cited"
cite_status: agent-verified
cite_provenance: external
---

# Pix4D: forensic reconstruction claims (2025)

## Summary

**Pix4D makes photogrammetry software that turns photos from a drone or a phone into measurable 3D models**: PIX4Dcatch captures with a phone, PIX4Dmatic processes on a desktop, PIX4Dcloud stores and shares online. It markets these to police for crash and crime scenes. Read for one question: what does Pix4D, or the police it showcases, say makes such a model trustworthy as evidence?

## Key claims (with quotes)

**1. A composite model from two days, used to convict.** The Maryland State Police crash team (*"We have mapped over 700 crash and crime scenes since our drone mapping program began."*) describes a case: *"Yes, we recently used this method in a case that resulted in the successful prosecution for vehicular manslaughter."* The impact area was captured by phone, without positioning correction: *"The area of impact and vehicle resting places were documented using an Apple iPhone 13 Pro, utilizing the PIX4Dcatch application (no RTK device)."* The drone flight came later, when weather allowed, and the two were merged on common points. The claim: *"Despite data collection occurring over two separate days, the resulting model accurately represented the scene as if it were on the date of the crash."* And the selling point: *"This flexibility was crucial for creating a complete and accurate accident scene reconstruction, no matter how or when the individual pieces of evidence were gathered."* The team's own framing of the requirement: *"Faced with pressure to clear scenes efficiently without compromising the integrity of evidence, we sought a solution that could"* reduce documentation time. **Nothing in the interview says how the model records which parts were captured when, or how the merged result was checked against the scene.**

**2. "Court-ready".** The industry page: *"Advanced and precise 3D scene reconstruction, rapid on-side data capture (drone and terrestrial) with court-ready documentation."* *(Spelling as published.)* No page read defines what makes it court-ready.

**3. A vendor-reported validation.** Pix4D reports a CTU Prague comparison against total stations, laser scanners, GNSS and drone photogrammetry, and concludes: *"This study validates that PIX4D's forensic solution is a reliable alternative"*. **The study was not read; this is Pix4D's account of it.** Two details from the account: privacy was handled by keeping data local (*"To ensure security, desktop processing with PIX4Dmatic was chosen over PIX4D's popular cloud solution,"*), and the software changed during the study: *"They also appreciated its rapid development pace, with one to two updates being released monthly throughout the project duration."*

**4. Cloud retention is tied to the license.** *"When all licenses associated with a PIX4D Organization expire, projects stored in PIX4Dcloud follow a defined deletion schedule. Once deleted, datasets cannot be recovered."* Paid licenses: datasets deleted 60 days after expiry; trials, 30 days. *"Deleted projects cannot be restored."*

## Relevance to indelible

⭐⭐ **The clearest case in the corpus of a reconstruction whose parts have different provenance, presented as one moment.** A phone capture without RTK and a later drone flight were merged into one model that "accurately represented the scene as if it were on the date of the crash" (Key claim 1), in a case that ended in a manslaughter conviction. **Whether that was right is not the point; the point is that nothing described lets a defendant see which surfaces came from which day and which device** (our reading). This is the reconstruction-provenance problem of [[simon-exploring-authenticity-nerf-3dgs-2025]] and [[forensic-photogrammetry-admissibility]], in police practice.

⭐ **Software that changes monthly is hard to reproduce.** One to two updates a month during a validation study (Key claim 3) means the version that produced an exhibit may differ from the one that was validated; the FTCoE guide asks for each processing step to be documented ([[ftcoe-terrestrial-lidar-criminal-justice-guidelines-2022]]), and **none of the Pix4D pages read mentions recording the software version** (our reading).

⭐ **Vendor storage is not evidence storage.** The FTCoE guide notes TLS data are often kept 99 years; PIX4Dcloud deletes data 60 days after a license lapses (Key claim 4). **An agency that relies on the vendor's cloud has a retention schedule set by its subscription** (our reading; the reseller line in `epistemic_status` says the same, and is not Pix4D's).

⛔ **What it is NOT evidence for.** Not evidence that the Maryland reconstruction was inaccurate, or that the court lacked other evidence. Not the CTU Prague study, which was not read. Not evidence about Pix4D's file formats or project logs, which may record capture dates and versions; the manuals were not read.

**R-CON use (sources only, attributed).** *Said, by a Maryland State Police crash investigator, on Pix4D's blog (2025):* a model merged from captures on two separate days "accurately represented the scene as if it were on the date of the crash", in a case ending in a vehicular-manslaughter conviction. *Said, by Pix4D:* PIX4Dcloud datasets are deleted 60 days after license expiry and "cannot be recovered".

## Open questions

- **The CTU Prague study** (Svatý et al., Faculty of Transportation Sciences). Not read; is it published?
- **Do PIX4Dmatic project files record capture dates, devices and software versions per input?** Manuals not read.
- **The Maryland case**: which case, and was the model challenged? Not identified.

## Child links to follow

- CTU Prague, Faculty of Transportation Sciences, study of PIX4Dcatch for crash-scene documentation.
- PIX4Dmatic documentation on project metadata and processing reports.

```refs
- key: pix4d-crash-scene-analysis-ctu-2025
  authors: Pix4D
  title: Crash scene analysis: Testing PIX4D's solution for forensics
  container: PIX4D Blog
  year: 2025
  url: https://www.pix4d.com/blog/crash-scene-analysis-pix4d-forensic
  type: webpage
  status: agent-verified
- key: pix4d-forensics-public-safety-page
  year: n.d.
  authors: Pix4D
  title: Aerial and terrestrial mapping for forensic and emergency management
  container: PIX4D
  url: https://www.pix4d.com/industry/forensics-public-safety
  type: webpage
  status: agent-verified
- key: pix4dcloud-retention-storage-policy
  year: n.d.
  authors: Pix4D
  title: PIX4Dcloud retention and storage policy
  container: PIX4D Support
  url: https://support.pix4d.com/hc/en-us/articles/360000719843
  type: webpage
  status: agent-verified
```
