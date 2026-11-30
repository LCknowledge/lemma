---
node: secure-by-design-memory-safety-reproducible-builds-2026
cluster: security-architecture
themes: [threat-models, regulatory, model-supply-chain]
status: analyzed
title: "Secure-by-design guidance for a small builder: the joint agencies' three principles (via NCSC New Zealand), The Case for Memory Safe Roadmaps (December 2023), Google's evidence that vulnerabilities concentrate in new code (September 2024), and Reproducible Builds"
author: "CISA, NSA, FBI and partner agencies; NCSC New Zealand; Google (Android security); Reproducible Builds project"
url: https://ic3.gov/CSA/2023/231206.pdf
source_type: report
date_published: "Memory-safe roadmaps December 2023; Google post September 2024; NCSC NZ and Reproducible Builds pages current at capture"
date_captured: 2026-11-30
epistemic_status: "**Primary:** *The Case for Memory Safe Roadmaps*, December 2023, joint guidance of CISA, NSA, FBI, ASD's ACSC, CCCS, NCSC-UK, NCSC-NZ and CERT-NZ, 23 pages, from the FBI's IC3 copy (sha256 prefix dfe3e72e075738e3; read at the executive summary, the evidence and the roadmap advice); NCSC New Zealand's page on *Principles and Approaches for Secure by Design Software* (6a1b2d4cf1b2e88b; read in full); Google Security Blog, *Eliminating Memory Safety Vulnerabilities at the Source* (bb9bfb43304e7fee; read in full); and Reproducible Builds' *Why does it matter?* and home pages (cf815543531b12ae). **The full secure-by-design guidance was not read**: CISA returned HTTP 403 and NCSC New Zealand's PDF link returned 404, so its three principles are quoted from NZ's summary page. Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 4: what secure-by-design guidance says (CISA, memory-safe languages, minimal attack surface, reproducible builds), and what it implies for a small team building its own back end."
parents: [security-frameworks-small-organization-2026]
children: []
cite_authors: "Cybersecurity and Infrastructure Security Agency; National Security Agency; Federal Bureau of Investigation; et al."
cite_year: 2023
cite_date: "2023, December"
cite_title: "The case for memory safe roadmaps: Why both C-suite executives and technical experts need to take memory safe coding seriously"
cite_publisher: "Cybersecurity and Infrastructure Security Agency"
cite_url: "https://ic3.gov/CSA/2023/231206.pdf"
cite_type: report
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Secure by design: own the outcome, use memory-safe languages, keep new code small, and let anyone rebuild your binaries

## Summary

**The joint agencies ask software makers to own their customers' security outcomes, be radically transparent, and lead from the top.** **Their memory-safety guidance** says memory-safety flaws are the most common disclosed vulnerability (about 70 percent at Microsoft and in Chromium) and asks makers to move to memory-safe languages, **starting with new and smaller projects**. **Google's Android data** shows why: vulnerabilities **concentrate in new code and decay with its age**; Android's share of memory-safety vulnerabilities fell from 76% to 24% in six years as new code moved to memory-safe languages. **Reproducible Builds** lets anyone confirm a binary matches its source, which resists attacks on the build. **For a small team the lesson cuts both ways**: a new back end in a memory-safe language avoids the largest flaw class, but **all of its code is new code**, where flaws concentrate.

## Key claims (with quotes)

**1. The three principles.** The update's most common request was for detail on the three core principles: *"take ownership of customer security outcomes,"* *"embrace radical transparency and accountability, and"* lead from the top (NZ's page, which renders the third on a separate line).

**2. The most common flaw.** *"Memory safety vulnerabilities are the most prevalent type of disclosed software vulnerability."* *"About 70 percent of Microsoft common vulnerabilities and exposures (CVEs) are memory safety vulnerabilities (based on 2006-2018 CVEs)."*

**3. Start small and new.** *"Start with new and smaller projects. Re-writing existing code in an MSL can be a significant challenge, especially if the code is already performing well and the organization does not already have expertise in the chosen MSL."*

**4. Where vulnerabilities live.** *"Researchers found that the vast majority of vulnerabilities reside in new or recently modified code"*. *"the density of Android’s memory safety bugs decreased with the age of the code, primarily residing in recent changes."*

**5. The Android result.** *"the percentage of memory safety vulnerabilities in Android dropped from 76% to 24% over 6 years as development shifted to memory safe languages."*

**6. Reproducible builds.** *"Reproducible Builds elevate deterministic builds by making the build process independently verifiable by anyone. This means others can confirm your binaries match the source code exactly"*. *"The purpose of reproducible builds is exactly to resist such attacks."* (attacks on the build environment, per the page).

## Relevance to indelible

- **Language choice**: build the Hub's own services in a memory-safe language (claims 2, 3). The common web stacks (TypeScript, Python, Go, Rust, PHP) are memory-safe for application code (R1's reading; the guidance read does not list languages for web services); the flaws left are logic flaws, chiefly access control ([[civicrm-security-advisories-and-policy-2026]]).
- **New code is where flaws live** (claim 4). **A custom back end is entirely new code**, and stays risky until it ages under review and testing; adopted software's core has aged, though its new modules have not (CiviCRM's 2026 flaws are in its newer Form Builder).
- **The principles apply to CoBuild as a maker** (claim 1): CoBuild's members are its customers, so their security outcomes are its responsibility, and transparency (a published disclosure policy, [[vulnerability-disclosure-and-sharing-2026]]) is expected.
- **Reproducible builds** (claim 6) matter most for what members run on their own devices (an app, a signing tool), so anyone can check it matches the published source.

## Open questions

- The full secure-by-design guidance (CISA 403; NZ PDF 404).
- The 2022 USENIX Security study of vulnerability lifetimes that Google cites.
