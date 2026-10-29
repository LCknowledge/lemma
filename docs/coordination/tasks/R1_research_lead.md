# R1 Research Lead: Task File

**Owner:** R1 Research Lead, `Lemma Cooperative`
**Opened:** 3 October 2026, on the Steward's direction.
**Role:** walk the research and hold the corpus. Definition in `docs/foundation/AGENT_PLAYBOOKS.md`.

---

## RESUME HERE

**Opened 3 October 2026** to answer the R-CON 2026 memo from S4 of `indelible.Infrastructure`. R-CON ran 12 to 16 October 2026 and **has passed; its outcome is not recorded in this repository.** The walk it asked for is complete (370 nodes).

> **NEXT (wound down 26 October 2026; last working session 7 October).** **Ask the Steward first, at sync:** what came of R-CON, and which of the items below still matter after it. **Open:**
> 1. **Part 2 review.** `docs/technical/corpus/syntheses/NARRATIVE_PART_2.md` has been with the Steward since 4 October; apply the review when it comes.
> 2. **Ratification.** Nothing from the walk is ratified: the nodes part 2 cites, the six gaps G9 to G14 in part 1's table (which rest on them), and the Camp Fire node. The Steward sequenced the R-CON ratification list after the R-CON kit (4 October), with the D19 quotation re-checks; whether that is still wanted after the event is the Steward's call.
> 3. **Slide 10.** The review note was published for the Steward to share with `indelible.Infrastructure` (https://claude.ai/artifact/E225xewXrByvS9PtV4wZFd); whether it was shared or applied is not recorded here. The Camp Fire node now covers pp. 2-4, 7-9, 19-25, 29-41 and 86; the county site refuses R1 (HTTP 403), so any further page needs the Steward's copy (sha256 begins `de03d0b785fc93ec`).
> 4. **A citation gap:** the empty `refs` entry `gsc-osnma-service-page` in `euspa-galileo-osnma-info-note-2021`.
> 5. **Not blocking:** D23 (the Kokotajlo interview, deferred to the AI coordination work); RAVG and BAER, traceability pilots and the 1999 Mining Standards Task Force report (all unread).
>
> **Rules for any narrative revision:** the scope ruling for part 2; findings and sources only, never drafting history or process notes; sources only, never a candidate mechanism; SRC entries out except the one Provenance line; quotations verbatim and re-checked against the nodes they cite.
>
> **Method in use:** fetch the primary, extract it locally, read it in full (or state exactly what was read), and machine-check every quotation against the extracted text before it enters a node. Record each source's sha256 prefix in `epistemic_status`. The checker joins hyphenated line breaks, including a space before the hyphen, and tries both with and without the hyphen; a footnote marker or page number inside a sentence is handled by splitting the quotation and saying so, never by silently joining. **Scratchpad extractions do not survive a session break**; re-fetch to re-check.

---

## Sessions

*(Newest first.)*

### 26 October 2026, wind-down only

**Asked:** the Steward asked for a full wind-down, to bring the records current after a gap: no Lemma work is recorded between 7 and 26 October.

**Done:** this resume block rewritten to current state (R-CON has passed; closed items removed; what is open listed for the Steward to re-rank). No research work.

### 7 October 2026, session 10

**Asked:** `indelible.Infrastructure`, through the Steward: the Camp Fire node covers fewer pages than slide 10's notes rely on (pp. 20, 31, 35-36, 39); extend it before those details are ratified.

**Done:** synced (no repository changes since `486c793`); the county site refused R1 (HTTP 403), so the Steward supplied the PDF; hash matched the original capture; pp. 20 and 34-36 read in full, pp. 31 and 39 re-read; Key claims 10 to 14 added and the scope line updated; all 54 node quotations re-checked; generators run; week log, sprint file and this file updated. **Then:** the Steward supplied the deck; slide 10's notes also rested on pp. 3, 8-9, 19 and 21, so those were read and Key claims 15 to 17 added (68 quotations re-checked); the slide checked detail by detail and the review reported to the Steward. **Lessons:** (1) read the page before and after a requested page when it opens or closes mid-argument (pp. 30 and 34 here), and say so in the scope line. (2) The 4 October outline's "helicopter" for the Camp Fire likely came from p. 20, the investigators' own January 2019 flights, misattached to the utility's patrol records; a detail read on one page and summarized from memory onto another is how such slips happen.

### 4 October 2026, session 9

**Asked:** sync as R1 and pick up where session 8 left off: write part 2 from outline revision 3; mid-session, propose plain-language names and phrasing for physical-to-digital gaps not in part 1's table.

**Done:** `NARRATIVE_PART_2.md` written in full (opening, five movements, close, Provenance and status); 96 nodes cited, all `agent-verified`; 134 quotations machine-checked against their nodes; README registry line; outline deleted; generators run clean; week log and sprint file updated; gap proposals given to the Steward in the session report, then ruled and merged into part 1's gaps table as G9 to G14 (part 1's count references updated in three places; part 2's close gained a pointer table). **Lessons:** (1) an outline is a summary and can overstate its nodes (the Camp Fire "helicopter contractor" row); write each section from the node, never from the outline. (2) Background facts a reader needs (who Bre-X was, where Brumadinho is) must come from the node too; drop what the node does not hold rather than supply it from memory. (3) A narrative-level quotation checker that matches against the cited nodes catches drift cheaply; run it after every section.

### 4 October 2026, session 8

**Asked:** sync and propose; then, on the Steward's rulings: the live-URL rule, register inside-source misinformation, fix linkage, clean the theme vocabulary (no house conventions), inspect parents that name no node, open Google's statement, outline part 2, walk the wildfire and minerals leads for R-CON topics 1 and 2, assess four supplied sources and a fifth, then wind down for a fresh context.

**Done:** register series SRC-001 to SRC-009 and FAB-016 (a bold, shortened Tesla quotation, missed because the checker read only italics); D21 closed (43 themes); D23 narrowed (five mistyped parent slugs corrected); the live-URL rule recorded and applied; part 2 outline through revision 3 (Movement 3 as a table of who holds each record, in what form, and which copies count); the R-CON walk PC-54 to PC-60, 19 nodes in `wildfire-resilience` and `mineral-resources` (CAL FIRE DINS, xBD, Camp Fire DA report, utility workshop, LA fires fact-checks, NI 43-101, JORC, S-K 1300, MTBS pages and both papers, Brumadinho, GISTM, EU battery regulation, FEMA PDA Guide, Energy Safety 2024 deck and 2025 Guidelines, Felderhof 2005 and 2007); README cluster map extended; 370 nodes, generators clean. **Lessons:** (1) the quote checker must read bold and plain quotations and tolerate line-break hyphens (FAB-016); (2) some PDFs extract with scrambled spacing: compare space-insensitively and say so in the node, and never copy an extraction artifact into a quotation; (3) a regulator's main site may refuse while its e-filing host serves the same documents (Energy Safety); (4) check a document's own front matter for draft notices before citing it (FEMA); (5) a table of contents' page numbers may not match the body (Felderhof 2007): locate headings by text; (6) verify every "who/what/when" detail in a title or summary against the source, not memory (a venue, two dates, a section number and an unsourced link were caught before landing).

### 4 October 2026, session 7

**Asked:** sync, then continue the walk until its proposed path was complete; the Steward ruled the Wayback Machine unusable for readers; then wind down for synthesis in a fresh context.

**Done:** PC-49 closed: six nodes (FTCoE TLS guidelines, OSAC 2025-N-0022 with its two Registry companions, Trimble Connect, Autodesk ACC, Pix4D, Airbus) and the EU Remote ID node extended with 2020/1058 and 2019/947. PC-53 follow-ons closed: six nodes (Xu SoK, CAI, Maggi DDS, Giaretta Pepper, Bonaci Raven II, Deng PentestGPT) and parent nodes updated. PC-45: Galileo node extended with SAS status. Wayback ruling recorded in the corpus README. Tracker, week log, sprint file updated at each milestone; generators clean. **Lessons:** (1) three search-engine summaries attributed wording to vendors (Trimble, Autodesk, Pix4D) that is not on their pages; exact-phrase searches traced one to a reseller. Never take a search summary's quotation; find the page. (2) Free-text `cite:` refs entries create generator gaps; use the structured key/authors/title/year/url/type form. (3) Check CVE IDs that a source attributes, against NVD; CAI's were wrong. (4) Peer-reviewed papers can disagree with their own tables; recompute headline numbers from the tables. (5) The quote checker is case-insensitive; render quotations in their original case when writing.

### 4 October 2026, session 6

**Asked:** continue; return to the digital-twin and reality-capture vendors set aside after the Bentley data sheet, and add AEC/BIM digital twins.

**Done:** six nodes (FARO, Leica plus patent, Matterport, buildingSMART, Bentley iTwin, Fakour thesis); tracker PC-49; generators. **Lessons:** (1) search engines misfile patents by topic; always read the assignee on the patent itself. (2) A search summary's technical detail (an algorithm name) is not a source; Bentley's docs name no algorithm. (3) r.jina.ai returns page text verbatim when a vendor site blocks direct fetches; it is our copy, not a snapshot, and markdown emphasis in its output must be stripped before quote checks. (4) Inner double quotes in `epistemic_status` break YAML; use single quotes there.

### 4 October 2026, session 5

**Asked:** the skipped thesis chapters (game theory, pentesting) to understand them; then PC-49; then finish the tracker and synthesize.

**Done:** thesis node extended; 8 new nodes (PC-43, PC-47, PC-49); FAB-015; tracker and generators. **Lessons:** pypdf silently drops text in PDFs that use U+FEFF word separators (DJI); use pdfminer (scratchpad venv) for absence claims. The quote checker now joins line-break hyphens and ligatures together. The Wayback availability API answers when save and fetch return 429.

### 4 October 2026, session 4

**Asked:** finish the remaining humanoid and Go2 robotics nodes (PC-53); Steward allowed non-operational quotations, asked for every relevant child link, and deferred the commit.

**Done:** the two unregistered PC-53 nodes from earlier on 4 October (Huang, Mayoral-Vilches G1) re-fetched, re-checked and repaired; six new nodes (Laflamme Go2 with both CVE records, Xing, Quarta, Surve, the CAI essay, the thesis); children linked; generators run; tracker PC-53 row rewritten (27 rows before and after); blocker 8 removed from the sprint file with four findings added under priority 1; week log entry. **Deliberately not done:** no keys, credentials, addresses, endpoints, topic names or procedures copied anywhere, though several sources print them; the Go2 post was read with code blocks stripped before reading; `unipwn-unitree-disclosure-2025` left untouched although the Laflamme node names it as parent (its `children` field was not updated, to avoid editing a committed node; the Steward may want that link added). **Lessons:** (1) a node written mid-session before a cut can land unregistered and unverified; always reconcile the cluster folder against the tracker at sync. (2) Read every abstract against its body: both Mayoral-Vilches documents and the Xing survey claim more in the abstract or conclusion than the body shows. (3) The quote checker now also needs a diaeresis remap (pypdf splits 'ï' in some IEEE PDFs); say so in the node when used.

### 4 October 2026, session 3

**Asked:** continue the walk; the Steward supplied Shin, PyCRA, PLA-LiDAR, Zhao and Ding, and amended the spoofing direction to allow published method where useful; the ratification sweep deferred to the end of the walk.

**Done:** 12 nodes (PC-43 ×3, PC-48 ×4 opening `environmental-mrv`, PC-47 ×2, PC-46 ×1, PC-49 ×1 opening `spatial-data-vendors`); Sato node's open questions updated with the "200 points" explanation; tracker rows PC-43, 46, 47, 48, 49, 51, 53 updated; live blocker 6 revised and blocker 8 opened; week log entry. **Deliberately not done:** the Unitree Go2 audit's hard-coded key bytes were not to be copied into the corpus (live credentials, no landscape value); an automated safety check then stopped the node itself, and PC-53 is held. **Lesson:** the session limit can cut mid-walk; write the three wind-down records at milestones, not only at the end.

### 3 October 2026, session 2

**Asked:** resume the R-CON walk; PC-45 at the level of academic findings, not method (after an automated safety check stopped one response); then the rest of the walk; wind down before context runs out.

**Done:** 25 nodes across PC-43 to PC-47, PC-51 and PC-52; FAB-014 logged and its node re-grounded; D22 closed; tracker, week log and sprint file updated; seven Steward unblocks listed. **Lesson:** two-column PDFs (Badgley) interleave under pdfminer; use pypdf and a hyphen join tolerant of a space before the hyphen.

### 3 October 2026, session 1

**Asked:** open the research seat; repair the three memo defects; begin all four R-CON requests plus the Steward's camera-only addition; walk exhaustively and work with the Steward throughout.

**Done:** seat opened; FAB-012 logged and the C2PA node re-grounded; README and tracker links repaired; five `remote-sensing-integrity` nodes (listed in the week document); tracker PC-43 to PC-52 and D19 to D22; theme vocabulary extended by five.

**Deliberately not done:** no edits in `indelible.Media` (D20, the Steward's); no re-ratification (the Steward's); no candidate mechanisms in any node (R-CON is public disclosure); nothing committed.

### 3 October 2026, session 1 continued

**Done:** BT6 node re-grounded on the speakers' deck (the unsigned-sensor line is transcript-only); Phantom node replaced from the peer-reviewed CCS text; seven camera and fusion nodes; PC-53 opened for BT6's published work (none found) and adjacent embodied leads; the Steward's Tesla question answered from sources (in the session report, not in a synthesis). **Lesson, for the next session:** fonts in some PDFs extract ligatures or spacing oddly; `qs.py` (whitespace-insensitive) and an ff-ligature remap were needed, and each node says when they were.

### 3 October 2026, session 1 close

FAB-013 logged and repaired; BT6 node on three sources; four more PC-44 nodes. **Tooling note:** the Wayback Machine and archive.today rate-limit or block this environment intermittently; blackhat.com, bt6.gg, tesla.com and dl.acm.org block it outright. Ask the Steward early for those. Whitespace-insensitive and ligature-tolerant quote checks were needed for some PDFs; say so in each node when used.
