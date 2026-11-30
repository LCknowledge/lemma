---
node: security-frameworks-small-organization-2026
cluster: security-architecture
themes: [standards-bodies, threat-models, model-supply-chain]
status: analyzed
title: "Security standards and frameworks, and which fit a small organization: NIST CSF 2.0 and its Small Business Quick-Start Guide, the SSDF (SP 800-218), SP 800-53 Rev. 5, CIS Controls Implementation Group 1, OWASP ASVS 5.0 and SAMM, and SLSA 1.2"
author: "NIST; Center for Internet Security; OWASP; OpenSSF (SLSA)"
url: https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf
source_type: standard
date_published: "CSF 2.0 26 February 2024; SP 1300; SP 800-218 (SSDF 1.1); SP 800-53 Rev. 5 Update 1; CIS Controls IG1 page, ASVS 5.0, SAMM and SLSA 1.2 current at capture"
date_captured: 2026-11-28
epistemic_status: "**Primary, each read at its abstract or scope, not end to end:** NIST CSWP 29, CSF 2.0 (sha256 prefix 3c31f46fee98cac0; abstract and Functions); NIST SP 1300, the CSF 2.0 Small Business Quick-Start Guide (1e77c1bd63d1e15c; purpose); NIST SP 800-218, the SSDF (617746e553a9e2da; abstract); SP 800-53 Rev. 5's publication page (0e48f8f106ba4032; abstract); CIS's Implementation Group 1 page (d58fbabc823dca10; read in full as text); OWASP ASVS 5.0, *What is the ASVS* from its repository (dd1fc99f48b5cf19; levels); OWASP SAMM's About page (d75ff49434813f81); SLSA's specification index and Tracks page, v1.2, *Status: Approved* (b95114963bf3ed81, 94c4e26356c26372), **with the Build-track level summaries quoted from the v1.0 levels page, marked Retired** (fetched for comparison). **ISO/IEC 27001 not read: iso.org returned HTTP 403, and the standard is sold.** Whether a revision of SP 800-218 is in draft was not checked. Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 6: which standards and frameworks are worth following at CoBuild's size, and which are for large institutions."
parents: []
children: []
cite_authors: "National Institute of Standards and Technology"
cite_year: 2024
cite_date: "2024, February 26"
cite_title: "The NIST Cybersecurity Framework (CSF) 2.0 (NIST CSWP 29)"
cite_publisher: "National Institute of Standards and Technology"
cite_identifier: "NIST CSWP 29"
cite_url: "https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf"
cite_type: standard
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Security frameworks by size: outcomes to organize by, a short list of safeguards, and depth only where the risk is

## Summary

**The frameworks read sort into three layers.** **Organizing frameworks** say what outcomes to reach, not how: NIST CSF 2.0, for any organization *regardless of its size*, with a Small Business Quick-Start Guide for organizations with modest or no plans. **Starter safeguards**: CIS Controls Implementation Group 1, 56 safeguards defined as essential cyber hygiene for small organizations with limited expertise. **Depth for software**: the SSDF (practices to fold into any development life cycle), OWASP ASVS (application requirements in three levels; an early-stage organization with limited sensitive data may start at Level 1), OWASP SAMM (a maturity model, risk-driven), and SLSA (supply-chain levels for builds, now with a source track). **SP 800-53 is a control catalog for organization-wide risk processes** (federal systems in practice), and **ISO 27001 is a certifiable management system**, not read. **On R1's reading, CoBuild's size points to CSF 2.0 via SP 1300 as the frame, CIS IG1 as the checklist, ASVS Level 1 to 2 and the SSDF for the Hub's own code, and SLSA Build L1 to L2 through a hosted build platform**; 800-53 and 27001 are for later, if a partner or funder requires them.

## Key claims (with quotes)

**1. CSF 2.0: outcomes, any size.** It *"offers a taxonomy of high- level cybersecurity outcomes that can be used by any organization — regardless of its size, sector, or maturity — to better understand, assess, prioritize, and communicate its cybersecurity efforts. The CSF does not prescribe how outcomes should be achieved."* Its new first Function: *"GOVERN (GV) — The organization’s cybersecurity risk management strategy, expectations, and policy are established, communicated, and monitored."* (Em dashes are the source's.)

**2. A guide for small organizations.** SP 1300 *"provides small-to-medium sized businesses (SMB), specifically those who have modest or no cybersecurity plans in place, with considerations to kick-start their cybersecurity risk management strategy"*.

**3. CIS IG1.** IG1 is *"essential cyber hygiene and represents an emerging minimum standard of information security for all enterprises."* It *"consists of a foundational set of 56 cyber defense Safeguards."* *"In most cases, an IG1 enterprise is typically small to medium-sized with limited IT and cybersecurity expertise"*; its safeguards are *"aimed to thwart general, non-targeted attacks."*

**4. The SSDF.** *"a core set of high-level secure software development practices that can be integrated into each SDLC implementation."*

**5. SP 800-53.** *"a catalog of security and privacy controls for information systems and organizations"*, *"implemented as part of an organization-wide process to manage risk."*

**6. ASVS levels.** *"an early-stage startup that is only collecting limited sensitive data may decide to focus on Level 1 for its initial security goals, but a bank may have difficulty justifying anything less than Level 3"*. *"Forking should start with ASVS Level 1 as a baseline, advancing to Levels 2 or 3 based on the application’s risk."*

**7. SAMM.** *"SAMM stands for Software Assurance Maturity Model."* *"We built SAMM to be evolutive and risk-driven in nature, as there is no single recipe that works for all organizations."*

**8. SLSA.** Version 1.2: *"SLSA is a specification for describing and incrementally improving supply chain security, established by industry consensus."* *"SLSA is composed of multiple tracks which are each composed of multiple levels."* The source track *"provides producers and consumers with increasing levels of trust in the source code they produce and consume."* From the retired v1.0 levels page: Build L1, *"Provenance showing how the package was built"*; Build L2, *"Signed provenance, generated by a hosted build platform"*; Build L3, *"Hardened build platform"*.

## Relevance to indelible

- **What to follow at CoBuild's size (R1's reading):** CSF 2.0's six Functions as the security document's structure, entered through SP 1300; CIS IG1 as the operating checklist; for the Hub's code, the SSDF's practices, ASVS Level 1 rising to Level 2 for consent and payment features, SLSA's hosted-build provenance. **For large institutions or later:** SP 800-53 (federal control baselines), ISO 27001 certification, SAMM maturity scoring and SLSA Build L3.
- **CSF's Govern function matches the Steward's first direction**: who decides security, and how it is checked, comes before any control.
- The corpus already holds SLSA for models and Sigstore ([[slsa-for-models]], [[sigstore-transparency-log]]).
