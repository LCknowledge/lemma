---
node: verisk-published-strategy-no-provenance
cluster: competitive-landscape
themes: [insurance-economics, market-demand, indelible-positioning, anchor-vs-reach, threat-models]
status: analyzed
title: "Verisk's published strategy on digital media fraud, and the absence of capture-side provenance in it"
author: "Verisk: Emily Law (6 Aug 2025) and Kaye Sydenham (11 Nov 2024)"
url: https://www.verisk.com/blog/breaking-down-digital-media-fraud-for-claims-in-the-ai-era/
source_type: org-site
date_published: 2025-08-06
date_captured: 2026-09-07
epistemic_status: primary vendor material, two blog posts read in full via a rendering browser. **The negative finding, that capture-side provenance appears nowhere, is an argument from absence across four Verisk publications rather than a Verisk denial.** That is meaningfully stronger than a single silence and meaningfully weaker than asking them. The gated white papers remain unread; S4 did not submit the download forms, because that means entering the C.I.C.'s details into a competitor's lead-capture system and that is not S4's to do.
relevance: answers the largest open competitive risk in the corpus as well as public sources allow. The incumbent's own published strategy is detection, data sharing and training. Provenance is not in it.
parents: [verisk-digital-media-forensics]
children: []
cite_authors: Law, E., & Sydenham, K.
cite_year: 2025
cite_date: 2025, August 6
cite_title: Breaking down digital media fraud for claims in the AI era
cite_publisher: Verisk Analytics
cite_type: webpage
cite_status: agent-verified
cite_provenance: composite
---

# What Verisk says it will do, and what it never mentions

## Summary

**Across four Verisk publications on exactly this problem, capture-time provenance is never mentioned.** Not C2PA, not content credentials, not establishing authenticity before submission. Their published answer is **detection, cross-carrier data sharing, staff training and industry collaboration.** That is the closest a public source can get to answering whether the incumbent is coming for our position.

## Key claims (with quotes)

### Their four-part recommended defense (Sydenham, November 2024)

**Build awareness internally.** Training, policies, and "internal simulations to create 'deepfakes' and test your response plans." Verisk has "created an 'AI sandbox' for experimenting with deepfake tech."

**Data sharing.** Internally, and "beyond internal measures, insurers must actively engage in industry-wide initiatives."

**Deploying AI technology.** "Verisk Claims UK are already developing technology to detect deepfakes."

**And an admission worth keeping:** deepfake fraud "already costs insurers billions every year," but **"The true scale of the problem isn't fully understood."**

**⚠ One figure here is tertiary and must not be reused:** "the number of deepfake videos doubling every six months since 2018," sourced to a cybernews article, not to a study.

### The threat model (Law, August 2025)

**Fraud is not only claimants.** "Some third-party suppliers such as independent adjusters, repair contractors, or auto body shops might re-use images to inflate bills or cut corners on providing estimates."

**A real, attributable case with a dollar figure:**

> "Verisk helped a carrier investigate an appraiser's claims and discovered he submitted 170 duplicate photos over two years, impacting claims with over $1 million in indemnity paid out."

**Their own database's hole, stated by them.** On reusing prior-loss images:

> "This scheme is likely to go undetected, especially if the claimant switches carriers, which means there is no record of the prior-loss images."

**And their method for internet-sourced photos:**

> "By extracting the rich metadata embedded within digital media, carriers can identify potential modifications and corroborate location and date of capture with claim information to detect potential misuse."

**On tooling and workflow**, from the 2026 study coverage: "Detection tools that aren't fully integrated into claims workflows can create blind spots."

## Relevance to indelible

**This is the answer to the largest open competitive risk in the corpus, to the degree public sources can give one.** `verisk-digital-media-forensics` asked whether Verisk has a capture-side roadmap. **Across a product page, two strategy blogs and a press release, there is no mention of provenance, content credentials, C2PA, or establishing authenticity at capture.** Their stated direction is **more detection, better integrated, over a bigger shared database.**

**Three of their own statements are stronger arguments for us than anything we would write ourselves.**

**One, the cross-carrier database has a hole they name.** Duplicate detection only works if the image was seen before, inside their network. **"Especially if the claimant switches carriers, which means there is no record of the prior-loss images."** A capture-anchored proof does not care whether the carrier has seen the image before, because the proof travels with the claim rather than with the vendor's history.

**Two, their defense against internet-sourced photos rests on metadata.** "Corroborate location and date of capture" from **"the rich metadata embedded within digital media."** That is the same metadata OpenAI says is routinely stripped and that any editor can rewrite. **The incumbent's stated method for one of its named fraud schemes depends on the most forgeable artifact in the file.**

**Three, the appraiser case is the best single story in the landscape and it is theirs.** 170 duplicate photos, two years, **over $1 million in indemnity**, one appraiser. **It is attributable, concrete, and it makes the case for anchoring at capture better than any statistic**: every one of those photographs would have failed against a record made at the moment of capture, and it took two years and a Verisk investigation to catch it after the money went out.

**The threat-model expansion matters for our positioning.** Fraud here includes **adjusters, contractors and body shops**, not only claimants. **That is the carrier's own supply chain**, and it means the buyer wants proof about images they themselves commissioned. **Capture-side anchoring serves that case better than detection does**, because the carrier controls the capture app it hands its own vendors.

**One candidate for a capture-side product was checked and ruled out, 8 September.** Verisk's **RISK:check Point of Sale** was flagged as the nearest thing to capture-side in their portfolio. **It is not. "Point of sale" means point of policy sale, not point of image capture.** It is an underwriting product: a fraud model run on new policy records against the Coverage Verifier database, using "more than 65 fraud-detection triggers" on a green/yellow/red stoplight to fast-track truthful applications and flag rate evasion. **It never touches a photograph.**

**That eliminates the last plausible candidate and strengthens the finding rather than weakening it.** Across the product range, four publications, and now a specific check of the one product whose name suggested otherwise, **Verisk has nothing that acts before a file is submitted.**

**The honest limit on this finding.** Absence in marketing is not absence in engineering. Verisk could be building capture-side and not saying so, and it has every incentive to keep a roadmap quiet. **This lowers the probability; it does not close the question.** The only closing move is asking, and that is a business-development conversation rather than research.

## Open questions

- ~~The six gated white papers remain unread.~~ **Closed 8 September. The C.I.C. retrieved them and supplied the PDFs.** Four were directly fetchable at `/siteassets/` URLs without a form; the rest came from the C.I.C. **Nothing in any of them contradicts this node's finding; the deepfakes white paper reinforces it.** See [[verisk-deepfakes-white-paper-2026]], [[verisk-identity-fraud-2025]], [[verisk-escooter-fraud-network-case]].
- Would Verisk confirm or deny a capture-side roadmap if asked directly? **A conversation, not a search.**
- Does Verisk's UK "Anti-Fraud One" suite differ from the US Digital Media Forensics engine in capability, or only in packaging?
- The appraiser case: is there a published case study with more detail, and is it citable in a deck with attribution?

## Child links to follow

- The gated Verisk white papers, if a person downloads them
- Verisk Claims UK "Anti-Fraud One" product materials
- [[verisk-digital-media-forensics]]
- [[verisk-state-of-insurance-fraud-2026]]
