---
node: nist-first-pqc-standards-release-2024
cluster: post-quantum-transition
themes: [post-quantum, standards-bodies]
status: analyzed
title: "NIST news release, 13 August 2024 (updated 29 August 2025): the first three post-quantum standards are final and ready for immediate use; administrators should begin transitioning as soon as possible; SLH-DSA is the backup to ML-DSA; FN-DSA (Falcon) is to follow as draft FIPS 206"
author: "National Institute of Standards and Technology"
url: https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards
source_type: org-site
date_published: 2024-08-13
date_captured: 2026-11-25
epistemic_status: "**Primary, NIST's own news page, fetched 25 November 2026 (sha256 prefix bf016870cfe8d27b), read in full.** The page states 'Released August 13, 2024, Updated August 29, 2025'; what the update changed is not stated and was not determined. Text extracted from the HTML with a standard-library parser; quotations machine-checked. **A news release states NIST's intent and plans as of its date; the later state of those plans (FN-DSA, the backup KEM, the additional signatures) is walked in batch 3 from NIST's own later pages.**"
relevance: "Proposal G: NIST's own instruction on when to start, in its own words, and the role it gives each standard."
parents: [post-quantum-transition-anchor-durability]
children: []
cite_authors: "National Institute of Standards and Technology"
cite_year: 2024
cite_date: "2024, August 13"
cite_title: "NIST releases first 3 finalized post-quantum encryption standards"
cite_container: "NIST News"
cite_url: "https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# NIST's release of the first three post-quantum standards

## Summary

**On 13 August 2024 NIST released FIPS 203, 204 and 205 as final, and told system administrators to begin the transition at once.**
- **Ready for immediate use**, with no need to wait for later standards.
- **Roles:** FIPS 203 (ML-KEM) is the primary standard for general encryption; FIPS 204 (ML-DSA) the primary standard for signatures; **FIPS 205 (SLH-DSA) a signature backup on different mathematics, in case ML-DSA proves vulnerable.**
- **To follow:** draft FIPS 206, FN-DSA, built on FALCON; a backup KEM from a second set of candidates; a further round of signature candidates.
- **Any later standards are to be backups** to these three.

## Key claims (with quotes)

**1. Start now.** *"NIST is encouraging computer system administrators to begin transitioning to the new standards as soon as possible."* Moody: *"We encourage system administrators to start integrating them into their systems immediately, because full integration will take time."* And: *"There is no need to wait for future standards,"* and *"Go ahead and start using these three."*

**2. The horizon NIST cites.** *"Quantum computing technology is developing rapidly, and some experts predict that a device with the capability to break current encryption methods could appear within a decade, threatening the security and privacy of individuals, organizations and entire nations."* (An attribution to unnamed experts, not a NIST estimate.)

**3. The roles.** FIPS 204 is *"intended as the primary standard for protecting digital signatures."* FIPS 205 *"is based on a different math approach than ML-DSA, and it is intended as a backup method in case ML-DSA proves vulnerable."* FIPS 203 is *"intended as the primary standard for general encryption."*

**4. No substantive change from the drafts.** *"While there have been no substantive changes made to the standards since the draft versions, NIST has changed the algorithms’ names to specify the versions that appear in the three finalized standards"*. (FIPS 203's own Appendix C.2 lists two changes from its draft, domain separation and a corrected matrix index; [[nist-fips-203-ml-kem-2024]].)

**5. What comes next, as planned in August 2024.** *"The fourth draft standard based on FALCON is planned for late 2024."* It *"will be dubbed FN-DSA"*. For the backup KEM: *"NIST plans to announce its selection of one or two of these algorithms by the end of 2024."* And: *"any subsequent PQC standards will function as backups to the three that NIST announced today."*

## Relevance to indelible

- **The instruction to begin is two years old.** NIST's own position since August 2024 is that the standards are ready and the transition should begin (claim 1). **R1's reading:** any new seal designed today on a classical signature alone starts already behind NIST's guidance.
- **SLH-DSA is NIST's hedge against lattice mathematics failing** (claim 3). For a record meant to last decades, that hedge is the reason to consider a hash-based seal on the anchor, alongside the size cost recorded in [[nist-fips-205-slh-dsa-2024]].
- **"Within a decade" is attributed to unnamed experts** (claim 2). It is not a NIST forecast and must not be cited as one. The dates that bind are the deprecation and disallowance dates in IR 8547 final (batch 2).

## Open questions

- What the 29 August 2025 update to this page changed.
- Whether FN-DSA (draft FIPS 206) was released, and when; HQC's selection as the backup KEM (batch 3, from NIST's own pages).
