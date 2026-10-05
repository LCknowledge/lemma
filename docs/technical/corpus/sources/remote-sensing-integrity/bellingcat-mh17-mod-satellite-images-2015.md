---
node: bellingcat-mh17-mod-satellite-images-2015
cluster: remote-sensing-integrity
themes: [earth-observation, capture-provenance, threat-models]
status: analyzed
title: "Bellingcat (31 May and 12 June 2015) on the satellite images Russia's Ministry of Defence released after MH17, with Krawetz's critique (8 June 2015): dating by comparison with independent imagery, including a purchased DigitalGlobe image of 17 July 2014, showed the images were taken weeks earlier than claimed; the error-level analysis that claimed to show Photoshop alteration was publicly rejected by the inventor of the method's tool; the case where state-released satellite imagery was falsified, and corroboration, not pixel forensics, carried the proof"
author: "Bellingcat Investigation Team (report, 2015-05-31); Eliot Higgins (follow-up, 2015-06-12); Neal Krawetz (critique, 2015-06-08)"
url: https://www.bellingcat.com/app/uploads/2015/05/Forensic_analysis_of_satellite_images_EN.pdf
source_type: report
date_published: 2015-05-31
date_captured: 2026-10-04
epistemic_status: "**Three sources, each read in full.** (1) Bellingcat, *Forensic Analysis of Satellite Images Released by the Russian Ministry of Defense*, 45 pages, PDF from Bellingcat's site (created 30 May 2015 per its metadata; published 31 May; 7,242 words extracted with pypdf; sha256 begins `5e0280f066b5f032`). (2) Higgins, 'New July 17th Satellite Imagery Confirms Russia Produced Fake MH17 Evidence', Bellingcat, 12 June 2015 (546 words as extracted; HTML sha256 begins `888bc11adda7e48f`). (3) Krawetz, 'Continuing Education', The Hacker Factor Blog, 8 June 2015 (3,687 words; HTML sha256 begins `173514e870a28ab0`). **Every quotation below was machine-checked against the local extractions.** ⚠ **Neither Bellingcat nor Krawetz is neutral**: Bellingcat is the accuser; Krawetz runs FotoForensics, the tool Bellingcat used. ⚠ **The Russian MoD's own materials, the Der Spiegel coverage, the Kriese interview and the other critiques Krawetz mentions were not read**; Kriese is quoted here only as Krawetz quotes him. ⚠ **The images themselves were not re-analysed by R1**; nothing here is our forensic finding. ⚠ Not checked against the Dutch-led Joint Investigation Team's findings. Web snapshots for (2) and (3) not sought (Wayback 429 all session); (1) is a fixed PDF."
relevance: "PC-47, the MH17 primaries owed since 4 October. The corpus's documented case of a state releasing falsified satellite imagery as evidence, and the clearest worked example of which verification methods held up and which did not."
parents: [tucker-deepfake-earth-defense-one-2019]
children: []
cite_authors: "Bellingcat Investigation Team"
cite_year: 2015
cite_title: "Forensic analysis of satellite images released by the Russian Ministry of Defense"
cite_publisher: "Bellingcat"
cite_url: "https://www.bellingcat.com/app/uploads/2015/05/Forensic_analysis_of_satellite_images_EN.pdf"
cite_type: report
cite_status: agent-verified
cite_provenance: external
---

# Bellingcat on the Russian MoD's MH17 Satellite Images (2015), with Krawetz's Critique

## Summary

**On 21 July 2014, four days after Malaysia Airlines Flight 17 was shot down over eastern Ukraine, Russia's Ministry of Defence (MoD) released satellite images it said showed Ukrainian Buk air-defense launchers near the crash area on 17 July.** Bellingcat analysed two of them (and a higher-resolution version of one) with four methods: source, metadata, error level analysis (ELA) and reference comparison against other imagery. Two weeks later it bought commercial imagery of 17 July to check. The image-forensics specialist whose tool Bellingcat used then rejected its ELA reasoning.

## Key claims (with quotes)

**1. The headline conclusion.** *"The forensic analysis conducted by the Bellingcat investigation team clearly and undoubtedly demonstrates that the dates of the satellite photos have been falsified, and that the photographs were digitally modified using Adobe Photoshop CS5 software."* (report, p. 1). Two claims of different strength: **dates falsified**, and **content altered**.

**2. Dating, by comparison with other imagery.** Using Google Earth historical imagery, the report dates the MoD's "17 July" Picture 4 by vegetation, soil marks and a growing pool of leaked fluid beside a vehicle: *"Picture 4 was taken between 1 June 2014 and 18 June 2014"* (p. 17), and Picture 5 *"was not taken after 14 July 2014"* (p. 27). Then, from DigitalGlobe imagery bought with reader donations: *"Thanks to donations by Bellingcat readers it has now been possible to purchase satellite imagery from Digital Globe dated 17 July 2014 and collected at 11:08 a.m. local time of one of the sites shown in the Russian Ministry of Defense imagery."* (follow-up), concluding the MoD imagery *"is from before July 2014"*.

**3. Metadata.** Pictures 4 and 5 carry *"Adobe Photoshop CS5 Windows"* as the creating tool and were resaved at 75% quality (pp. 9, 20). ⚠ **Editing software in metadata shows the files were processed, not what was changed**; the MoD's images also carry obvious added labels and annotations, which the report itself attributes to the same edits (our reading).

**4. ELA, and its rejection.** The report reads differing error levels between cloud and ground (Picture 4) and around vehicles (Picture 5) as signs of alteration, e.g. *"it is highly likely that the cloud in Picture 4 is not part of the original image and was added later."* (p. 11). Krawetz, eight days later: *"They used FotoForensics to evaluate the picture, but unfortunately ended up misinterpreting the results."* His reason: different textures compress differently, so *"With ELA, you want to compare similar attributes with similar attributes."* His conclusion: *"Using ELA, we cannot determine the authenticity of this picture: we cannot tell if it is real, and we cannot tell if it is fake."* He quotes Der Spiegel's quotation of Jens Kriese, *"The method is subjective and not based entirely on science."*, and disputes it. ⚠ **Krawetz's region letters (A as clouds) do not match the report's labels for Picture 4 (A as annotations, D and E as clouds)**; which figure he annotated is not stated in the post. Recorded, not resolved.

**5. What the critique does not touch.** Krawetz addresses the ELA only. **Neither his post nor anything else read here disputes the dating by comparison with independent imagery** (Key claim 2).

## Relevance to indelible

⭐⭐ **A state falsified satellite imagery, and comparison exposed it.** The images were released by a government as evidence, carrying the authority satellite imagery has ([[npr-google-earth-ai-satellite-images-2026]]). **What exposed the false dates was not inspecting the images' pixels but comparing their content with imagery from independent sources, finally a commercial capture of the same place on the claimed day.** That is the defense the NGA official described in [[tucker-deepfake-earth-defense-one-2019]] (*"you have to have a duplicate collect"*), done by citizens with donations.

⭐⭐ **Pixel forensics was the weak link.** The ELA argument, the part that claimed to show *what* was altered, was publicly rejected by the tool's author on technical grounds. **For contested imagery, a forensic reading of a single low-quality, resaved file is weak evidence either way** (Krawetz: "we cannot tell if it is real, and we cannot tell if it is fake"). This bounds every detection-based approach in [[ding-satellite-image-forgery-forensics-survey-air-2024]] for real-world, recompressed images (our reading).

⭐ **Nothing on the images could settle it at the source.** Had the MoD's images carried a verifiable signature from a named satellite and capture time, the dating dispute would have reduced to checking it. They carried a Photoshop tag. **The case is the evidence for provenance-at-capture in this domain, by its absence** (our reading).

⛔ **What it is NOT evidence for.** Not an independent forensic finding: Bellingcat is a party. Not evidence that the MoD images' content was altered (the ELA claim is disputed); the dating claim is the stronger one. Not evidence about who shot down MH17, which this node does not address.

**R-CON use (sources only, attributed).** *Shown, per Bellingcat (2015):* by comparison with Google Earth history and a purchased DigitalGlobe image of 17 July 2014, satellite images the Russian MoD presented as taken on 17 July were taken weeks earlier. *Disputed:* Bellingcat's ELA claim of content alteration, rejected by the author of the ELA tool it used.

## Open questions

- **The Russian MoD's published materials and its responses.** Unread.
- **The Joint Investigation Team's findings on these images**, if any. Unread.
- **Which figure Krawetz annotated** (Key claim 4).

## Child links to follow

- Bellingcat, *MH17: The Open Source Evidence* (October 2015).
- Krawetz's Black Hat 2007/2008 white paper on ELA, *A Picture's Worth*.
