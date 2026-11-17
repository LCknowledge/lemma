---
node: inria-3d-gaussian-splatting-license-2023
cluster: reconstruction-methods
themes: [software-licensing, reconstruction-provenance]
status: analyzed
title: "Inria and MPII's 3D Gaussian Splatting reference code (gaussian-splatting, diff-gaussian-rasterization, simple-knn): research and evaluation use only; commercial use needs Inria's prior consent; the same license binds 'any additions to or derivative works'"
author: "Inria GRAPHDECO research group and the Max Planck Institute for Informatics (MPII)"
url: https://github.com/graphdeco-inria/gaussian-splatting
source_type: org-site
date_published: 2024-10-30
date_captured: 2026-11-17
epistemic_status: "**Primary: the licensor's own license files, read in full.** Fetched through the GitHub API and raw file URLs on 17 November 2026: (1) `gaussian-splatting` LICENSE.md at commit `54c035f` (last commit 30 October 2024; sha256 begins `c5ba70a2194af2ae`), 91 lines, read in full; (2) `diff-gaussian-rasterization` LICENSE.md at `59f5f77` (`cd5c95b3cfff3acc`), identical to (1) except that it lacks section 6; (3) `simple-knn` LICENSE.md on gitlab.inria.fr (`c5ba70a2194af2ae`, byte-identical to (1)); (4) the header of `simple_knn.cu`. GitHub reports the license as NOASSERTION (not a recognized open-source license). **Every quotation was machine-checked against the fetched files.** ⚠ **This is a reading of a license text, not legal advice and not a freedom-to-operate opinion**: whether Inria holds patents on the method was not searched, and section 4.2's reference to a 'Section 2' use limitation and 'Section 3.1' do not match the document's own numbering, which a lawyer would need to construe. ⚠ No third-party snapshot (Steward, 4 October 2026); the repository is cited live."
relevance: "Proposal I, thread 1 (PC-61): which reconstruction code `indelible.` may ship. This is the reference implementation most Gaussian splatting research code is built on, so its license travels into every derivative that keeps its files."
parents: []
children: [convex-splatting-codebase-license-2025, inria-derived-splatting-variants-licenses-2026, gsplat-nerfstudio-license-2026]
cite_authors: "Inria GRAPHDECO research group, & Max Planck Institute for Informatics"
cite_year: 2024
cite_title: "gaussian-splatting [Computer software]"
cite_container: "GitHub"
cite_url: "https://github.com/graphdeco-inria/gaussian-splatting"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live repository cited"
cite_status: agent-verified
cite_provenance: external
---

# Inria 3D Gaussian Splatting: the reference code's license

## Summary

**3D Gaussian Splatting (3DGS) represents a scene as millions of small, soft, colored ellipsoids fitted to a set of photographs**, and renders new views of it in real time. Inria's GRAPHDECO group and MPII published the reference code in 2023 in three parts: the training code (`gaussian-splatting`), the CUDA rasterizer that draws the ellipsoids (`diff-gaussian-rasterization`), and a nearest-neighbour helper (`simple-knn`). All three carry the same custom license. Read for one question: may a company ship this code in a product?

## Key claims (with quotes)

**1. Research and evaluation only.** *"Licensors grant non-exclusive rights to use the *Software* for research purposes to research users (both academic and industrial), free of charge, without right to sublicense.."* *(Double period as published.)* And: *"The *Software* may be used "non-commercially", i.e., for research and/or evaluation purposes only."*

**2. Commercial use needs prior consent.** *"THE USER CANNOT USE, EXPLOIT OR DISTRIBUTE THE *SOFTWARE* FOR COMMERCIAL PURPOSES WITHOUT PRIOR AND EXPLICIT CONSENT OF LICENSORS."* The contact given is Inria's technology-transfer office. The clause continues: *"ANY SUCH ACTION WILL CONSTITUTE A FORGERY."*

**3. The license reaches derivative works.** *"*Work* means the *Software* and any additions to or derivative works of the *Software* that are made available under this License."* A derivative may add its own terms *"only if (a) Your Terms provide that the use limitation in Section 2 applies to your derivative works"*, and *"Notwithstanding Your Terms, this License (including the redistribution requirements in Section 3.1) will continue to apply to the *Work* itself."*

**4. Everything else needs consent.** *"Any other use without of prior consent of Licensors is prohibited."* *(Wording as published.)*

**5. The helpers carry the same terms.** The `simple-knn` source opens: *"This software is free for non-commercial, research and evaluation use"*. Its LICENSE.md is byte-identical to the training code's. `diff-gaussian-rasterization`'s differs only in lacking section 6, which marks one file as MIT-derived: *"The contents of the file ```utils/loss_utils.py``` are based on publicly available code authored by Evan Su, which falls under the permissive MIT license."*

## Relevance to indelible

**This settles the first half of the proposal's premise from the source itself:** nothing in Inria's code, its rasterizer or its helper may go into a commercial product without Inria's written consent. **The license follows the files, not the repository name**: a project that keeps Inria's files keeps Inria's terms for those files, whatever license sits at its own root (see `convex-splatting-codebase-license-2025`). **Two routes remain open on this evidence:** a license from Inria, or an implementation that shares none of Inria's code. Whether the method itself is patented is a separate question this node does not answer.

## Open questions

- **Patents.** Does Inria or MPII hold or claim a patent on 3D Gaussian Splatting as a method? A clean reimplementation avoids the copyright license, not a patent. **For counsel.**
- **Section numbering.** Section 4.2 points to a use limitation in "Section 2" and requirements in "Section 3.1"; the text's section 2 is "Purpose" and there is no 3.1. How a court would read that is for counsel.
- **What Inria's commercial terms are**, if `indelible.` were to ask.

## Child links to follow

- `convex-splatting-codebase-license-2025`, `inria-derived-splatting-variants-licenses-2026`: projects built on these files.
- `gsplat-nerfstudio-license-2026`, `brush-gaussian-splatting-engine-license-2026`: independent implementations.

```refs
- key: inria-diff-gaussian-rasterization
  authors: "Inria GRAPHDECO research group, & Max Planck Institute for Informatics"
  title: "diff-gaussian-rasterization [Computer software]"
  year: 2023
  url: https://github.com/graphdeco-inria/diff-gaussian-rasterization
  type: webpage
- key: inria-simple-knn
  authors: "Kerbl, B."
  title: "simple-knn [Computer software]"
  year: 2023
  url: https://gitlab.inria.fr/bkerbl/simple-knn
  type: webpage
```
