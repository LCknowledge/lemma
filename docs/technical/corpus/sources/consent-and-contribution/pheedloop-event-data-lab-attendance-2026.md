---
node: pheedloop-event-data-lab-attendance-2026
cluster: consent-and-contribution
themes: [market-demand]
status: analyzed
title: "PheedLoop Event Data Lab: no-show benchmarks (Report #05), payment and registration with its September 2026 addendum (Report #06), and return across editions (Report #11)"
author: "Mitch Malinsky (PheedLoop)"
url: https://pheedloop.com/blog/event-data-lab-report-11-seven-in-ten-attendees-werent-at-the-previous-edition
source_type: org-site
date_published: "29 April 2026 (#05); #06 with addendum of 1 September 2026; 5 November 2026 (#11)"
date_captured: 2026-11-22
epistemic_status: "**Primary: the three reports as published on PheedLoop's blog, fetched 22 November 2026: #05 (sha256 prefix 9ba6b4c49c842588), #06 (c37ad0d1a0008356) and #11 (2c2986a1d1da99f5), each read in full on the page; the downloadable full reports (behind an email form) were not obtained.** **Vendor analysis of its own platform's events, not peer-reviewed and not independently verified**; the events are mostly association, corporate and academic events using paid registration software, and Report #11 covers only editions with 100+ registrations. **No peer-reviewed study of RSVP-to-attendance or first-timer return at community events was found.** Quotations machine-checked against the extracted texts."
relevance: "PC-64 area F (measuring event effectiveness: RSVP-to-attendance, first-timer return rates, engagement after an event)."
parents: [fader-hardie-shang-bgbb-2010]
children: []
cite_authors: "Malinsky, M."
cite_year: 2026
cite_date: "2026, November 5"
cite_title: "Event Data Lab report #11: Seven in ten attendees weren't at the previous edition"
cite_container: "PheedLoop Blog"
cite_url: "https://pheedloop.com/blog/event-data-lab-report-11-seven-in-ten-attendees-werent-at-the-previous-edition"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Event benchmarks from a vendor's own data: small free events lose a third, and a quarter of first-timers return

## Summary

**Across 1,070+ events, the median no-show rate was about 20%: about 28% for free events and 37% for small free events.** **Across 556 pairs of consecutive editions, a median 28% of attendees came back; 23% of first-timers returned, against 51% of those who had come twice.** The vendor first concluded that payment is what makes people attend, then **corrected itself**: within the same event, paying attendees show up only 2 to 4 points more reliably than those with free places. These are a vendor's numbers from mostly professional events.

## Key claims (with quotes)

**1. No-show benchmarks.** *"Free events experience a median no-show rate of ~28%, compared to ~17% for paid events."* *"Small free events (10-49 attendees): ~37% median no-show"*. The metric *"does not distinguish between attendees who cancelled in advance and those who simply did not appear."*

**2. The correction on payment.** *"At the median event, paying attendees show up 2 to 4 percentage points more reliably than non-paying attendees at the same event."* *"What we described as an individual commitment mechanism is substantially a property of the event."*

**3. Most of an audience is new.** *"For the median edition pair, 28% of the people at the earlier edition attended the later one (interquartile range 21% to 38%)."*

**4. The second visit is the hinge.** *"Second-time attendees: 51% returned for a third edition (IQR 44% to 59%)"*; *"First-time attendees: 23% returned (IQR 17% to 29%)"*. *"Attendance loyalty is built at the second visit, not the first."*

**5. Members and attenders return more.** *"members returned at 37% and non-members at 18%"*; attendees who checked in *"returned at 31%, against 20% for people who registered but did not check in."*

**6. How it was measured.** *"Returning attendees are matched on email address, so the return rates below are lower bounds"*.

## Relevance to indelible

- **These give CoBuild starting benchmarks for its event measures**, with a strong caveat: they come from professional events on a paid platform, not rural community gatherings. **For small free events, plan on about a third not showing (claim 1); treat a quarter of first-timers returning as ordinary, not failure (claims 3 and 4).** CoBuild's own numbers, measured the same way, will be the real benchmark.
- **Claim 2 matters for consent and access**: charging to cut no-shows works mainly by changing what kind of event it is, not each person's commitment. **CoBuild need not charge members to make events reliable**, which keeps events open to people who cannot pay. That is R1's reading.
- **Claim 4 points the Hub's effort at the first-timer's second visit**, and pairs with the BG/BB model ([[fader-hardie-shang-bgbb-2010]]) for who is likely still engaged.
- **Claim 6 is a privacy point**: measuring return requires linking a person across events. **The Hub should do that linkage inside its consent terms and publish only aggregate rates** ([[nist-sp-800-226-differential-privacy-2025]] at small numbers), never lists of who came back.

## Open questions

- Peer-reviewed evidence on attendance and return at community and nonprofit events, not found.
- The full downloadable reports and their methodology notes, not obtained.

## Child links to follow

- PheedLoop Event Data Lab Report #05: https://pheedloop.com/blog/event-data-lab-report-5
- PheedLoop Event Data Lab Report #06 (with addendum): https://pheedloop.com/blog/event-data-lab-report-06

```refs
- key: pheedloop-edl-05-no-shows
  authors: Malinsky, M.
  title: Event Data Lab report #05: One in five registered attendees won't show up
  year: 2026
  publisher: PheedLoop Blog
  url: https://pheedloop.com/blog/event-data-lab-report-5
  type: webpage
  status: agent-verified
- key: pheedloop-edl-06-registration
  authors: Malinsky, M.
  title: Event Data Lab report #06: Does easier registration lead to more no-shows?
  year: 2026
  publisher: PheedLoop Blog
  url: https://pheedloop.com/blog/event-data-lab-report-06
  type: webpage
  status: agent-verified
```
