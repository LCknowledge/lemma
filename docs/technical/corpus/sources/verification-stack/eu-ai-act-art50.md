---
node: eu-ai-act-art50
cluster: verification-stack
themes: [regulatory, capture-provenance, market-demand]
status: analyzed
title: "EU AI Act Article 50, transparency obligations for AI-generated content"
author: European Union (Regulation 2024/1689) / European Commission
url: https://artificialintelligenceact.eu/article/50/
source_type: article
date_published: "2024 (Reg. 2024/1689); guidelines 2026-05-08; applies 2026-08-02"
date_captured: 2026-07-22
epistemic_status: primary legislation + Commission guidelines + major-law-firm analysis; well-established, though implementation detail (Code of Practice) still finalizing.
relevance: the regulatory forcing function turning provenance/marking from optional to legally required, the tailwind under the C2PA/SynthID market and Gartner's $30B; but it mandates marking the SYNTHETIC, not proving the authentic.
parents: [c2pa-content-credentials]
children: [gartner-misinformation-spend-2028, synthid-deepmind]
cite_authors: European Union
cite_year: 2024
cite_title: Regulation (EU) 2024/1689 of the European Parliament and of the Council laying down harmonised rules on artificial intelligence, Article 50
cite_publisher: Official Journal of the European Union
cite_identifier: Regulation (EU) 2024/1689
cite_type: legal
cite_status: agent-verified
cite_provenance: external
---

# EU AI Act Article 50, transparency obligations for AI-generated content

## Summary

Article 50 of the EU AI Act (Regulation 2024/1689) requires providers of generative AI to mark synthetic audio/image/video/text in a machine-readable, detectable format, and deployers to disclose deepfakes. It applies from **2 August 2026**, with penalties up to **€15M or 3% of global turnover**. It is the regulatory forcing function that turns provenance/marking from optional to legally required.

## Key claims (with quotes)

- **Art 50(2):** providers "generating synthetic audio, image, video or text content, shall ensure that the outputs … are marked in a machine-readable format and detectable as artificially generated or manipulated."
- **Deepfakes:** "Content that looks or sounds like a real person must be labeled – even if no deception was intended"; the obligation applies "even without intent to deceive."
- **Timeline:** "the transparency obligations apply from 2 August 2026"; Commission published draft implementation guidelines 8 May 2026.
- **Enforcement:** "Penalties … may reach up to EUR 15 million or 3% of total worldwide annual turnover, whichever is higher."
- A **Code of Practice** on marking/labeling is being finalized; adherence is a route to demonstrating compliance.

## Relevance to indelible

This is the regulatory tailwind under the entire capture/marking market, the reason C2PA and SynthID adoption suddenly has teeth and enterprise budgets (Gartner's $30B) are moving. Two important reads:

1. **The honest scope boundary.** Art 50 mandates marking the *synthetic* (machine-readable "this is AI-generated"), the reach/watermark tier (SynthID-shaped) plus manifest marking (C2PA-shaped). It does **not** mandate proving the *authentic*. So the law drives demand for the tier indelible *complements*, not the tier indelible *owns*. Overclaiming "the EU AI Act requires indelible" would be false, it requires marking of generated content. indelible's authentic-capture provenance is adjacent to, not directly compelled by, Art 50.
2. **The opening.** As marking becomes mandatory and machine-readable, the *verification infrastructure* (who checks the marks, how trust roots work) becomes load-bearing, and the anchor-vs-reach quality of that infrastructure starts to matter legally. indelible's honest positioning is as the **authentic-side counterpart** to a regime that only regulates the synthetic side, necessary for the half the law leaves open (proving real is real).

## Open questions

- Does any part of Art 50 (or the Code of Practice) reach *authentic-capture* provenance, or is it strictly synthetic-marking? (Determines how directly citable it is.)
- Does mandatory machine-readable marking create a verification-infrastructure market (mark-checkers, trust roots) that indelible can serve?
- US/CA analogs (e.g., CA SB 942), is the regulatory forcing function global enough to anchor a market thesis?

## Child links to follow (paused)

- Gartner $30B demand, driven partly by this regime → [[gartner-misinformation-spend-2028]]
- SynthID / C2PA, the marking standards it effectively mandates → [[synthid-deepmind]], [[c2pa-content-credentials]]
