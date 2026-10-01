---
node: verisk-escooter-fraud-network-case
cluster: competitive-landscape
themes: [insurance-economics, market-demand, threat-models, indelible-positioning, anchor-vs-reach]
status: analyzed
title: "Beyond the Image: Uncovering Coordinated Claims Fraud (Verisk case study)"
author: Verisk Analytics
url: https://www.verisk.com/resources/campaigns/catching-a-fake-photo-is-just-the-start/
source_type: paper
date_published: 2026-05-01
date_captured: 2026-09-08
epistemic_status: "primary, READ IN FULL. Document code 2512800 (5/26), 3 pages of text. Retrieved by the C.I.C. through the lead-capture form and supplied to S4. Vendor case study, so it is selected to flatter the product and the numbers are unaudited. The narrative detail is specific enough to be checkable in principle and is the most concrete fraud account in the corpus."
relevance: the best documented example of what our buyer is actually fighting, and the clearest demonstration that the winning detection in a real case was duplicate matching rather than manipulation analysis.
parents: [verisk-deepfakes-white-paper-2026]
children: []
cite_authors: Verisk Analytics
cite_year: 2026
cite_date: 2026, May
cite_title: "Beyond the image: Uncovering coordinated claims fraud"
cite_publisher: Verisk Analytics
cite_type: report
cite_status: ratified
cite_provenance: external
---

# Beyond the Image: the e-scooter fraud network (May 2026)

## Summary

One e-scooter claim unravelled into a **coordinated network spanning 13 states over 10 months**, built on **stolen policyholder identities plus synthetic claimant identities** and photographs taken from the open web. **What caught it was cross-carrier image duplication, not deepfake detection.**

## Key claims (with quotes)

**The scheme's shape:**

> "**Fraudsters take over an active, longstanding policy and submit a claim on behalf of that policyholder, banking on the insurer's trust in an established customer.** To complete the scenario, they create a synthetic identity to serve as the 'victim' in the claim, typically the alleged owner of damaged property such as an e-scooter, bicycle, mailbox, or fence."

**Why it worked, and this is the operational insight:**

> "the fraudster posed as the policyholder and **admitted fault**... Because the policyholder appeared cooperative and at fault, and because the claimed damage was relatively low value, the submission **fit a familiar, low-friction pattern that often results in fast payment with minimal scrutiny.**"

**The scale:**

- Claims submitted to **6 different carriers within 1 month**
- The scheme spanned **13 states over 10 months**
- **19 reused images**
- Referrals generated to **nine departments of insurance**
- The same narrative in **5 states over 5 months**, with the same person claiming scooter damage in **3 alleged incidents, occurring as little as two weeks apart**
- Sample claim dates given: 11/18/25 Massachusetts, 01/29/26 Florida, 01/31/26 Illinois, 05/26/26 New Jersey

**How it was caught, in order:**

> "Digital Media Forensics revealed a different story. In this case, **it matched the photos with online images the claimant downloaded.** Upon being alerted to the re-used pictures, the claim was referred to SIU where investigators took a closer look and detected alterations to those photos, including **subtle differences in the font and brightness of lettering where the fraudster doctored the serial number to change the date of manufacture.**"

**What the evidence package looked like:** "photos of a damaged scooter, complete with a barcode label, serial number, and purchase receipt to support authenticity and value."

## Relevance to indelible

### 1. Duplicate matching caught it; manipulation analysis only confirmed it

**Read the sequence carefully.** The trigger was **internet image duplication**. Only after that flag did an SIU investigator find the doctored serial number. **The forensic manipulation analysis was corroboration, not detection.**

That matters for how we position. **The incumbent's most effective real-world capability is a lookup against 600 million images, not AI forensics**, and a lookup only works on material that has been seen before. **A generated image is duplicate of nothing.** Verisk says this themselves in the deepfakes paper: as reverse image search improves, "fraudsters will rely on deepfakes more frequently."

**Capture anchoring inverts the test.** It does not ask whether this image has been seen before. It asks whether this image has a record of having been made. **Stolen internet photographs have no record, and neither do generated ones.**

### 2. The economics of the scheme are the argument for anchoring low-value claims

The fraud worked because **low-value, low-friction, at-fault claims get paid quickly with minimal scrutiny.** That is a deliberate carrier policy: scrutiny costs more than the claim.

**This is where per-capture proof is economically strongest and detection is economically weakest.** Running forensic analysis on every low-value claim is exactly the cost the straight-through-processing model exists to avoid. **Checking whether a submitted photograph has an anchor is a lookup with no analysis at all.** It scales down to claims too small to investigate, which is precisely where this network lived.

**That is a sharper wedge than the catastrophic-claim story we have been telling.**

### 3. It expands the threat model in a way our materials do not yet reflect

**The policyholder was a victim, not the fraudster.** The claim came through a stolen, longstanding, trusted policy, with a synthetic identity as the counterparty. Our copy generally imagines a claimant exaggerating their own loss.

**Anchoring at capture does not solve identity fraud and we must not imply it does.** What it does is decouple the two questions: **it establishes that a photograph was made by a real device at a real moment, leaving identity to be resolved separately** instead of both being inferred from the same unverified file.

### 4. Nine departments of insurance is a regulatory-exposure fact worth holding

A single scheme generating referrals to **nine state regulators** is the kind of number that makes documentation standards likelier. **It connects directly to the 48 percent of insurers expecting "more regulation or consistency in media documentation"** in [[verisk-state-of-insurance-fraud-2026]].

## Open questions

- Is this the same network referenced in the deepfakes white paper, where "several deepfake images" were found mixed in? **The details match but the case study never mentions deepfakes.** If it is the same network, the case study omits the most newsworthy element, which is worth understanding.
- 19 reused images across 13 states over 10 months. **What was the total indemnity exposure?** Not stated.
- How many of the six carriers were ClaimSearch contributors? **The catch depends entirely on contribution**, which is the moat and the limitation in one.

## Child links to follow

- [[verisk-deepfakes-white-paper-2026]], which references the same network
- [[verisk-digital-media-forensics]], the product
- Whether any of the nine departments of insurance published enforcement action
