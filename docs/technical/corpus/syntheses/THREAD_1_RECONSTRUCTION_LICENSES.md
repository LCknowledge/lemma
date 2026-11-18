# Thread 1: Which Reconstruction Code and Weights May Lawfully Ship

**Proposal I, thread 1 (tracker PC-61), for `indelible.Infrastructure`.** Seventeen nodes in `sources/reconstruction-methods/`, each read from repository license files, source headers, submodules and dependency declarations, and, for learned models, the weights' model cards. **Every row below resolves to a node; read the node before relying on a row.** All rows are `agent-verified`, none ratified, so **none may appear in an external artifact yet.**

⚠ **What this table is not.** It is a reading of license text. **It is not legal advice and not freedom to operate**: no patent was searched, and whether a restricted file can be replaced, whether an import binds the importer, and how a use policy applies to a use are **counsel's questions**. Each "absence" of restricted code rests on a text search of one commit, stated in the node.

**Design scope (Steward, 17 November 2026).** The walk designs toward a whole system that builds authenticity, reliability and accuracy into how it functions, down into the sensors. Thread 1 answers only which code may be built on; threads 2 to 6 ask what that code can be trusted to show.

---

## The findings that cut across the table

1. **A repository's license badge is not its license.** Restricted files were found inside permissively badged trees in ten repositories: Inria's research-only files (Convex Splatting, 4D Gaussians, 4D-Rotor, SpacetimeGaussians, Deformable 3D Gaussians, MoSca, AnySplat), Naver's non-commercial CroCo files (UniCeption, π³, AnySplat) and UniDepth's non-commercial files (MegaSaM).
2. **The restriction can sit one dependency away.** MapAnything is Apache-2.0 with an Apache-2.0 checkpoint, and its model imports a CroCo-derived file from UniCeption, a BSD-badged library (`mapanything-uniception-license-2026`).
3. **Weights carry their own licenses, set by training data.** VGGT, MapAnything, Depth Anything 3 and π³ each publish permissive code beside non-commercial weights; the first three also publish a permissively licensed checkpoint beside a non-commercial one.
4. **A publisher's two statements can disagree.** Depth Anything 3's LARGE-1.1 checkpoint is non-commercial in the repository and Apache-2.0 on its card; π³'s weights are "Strictly Non-Commercial" in the repository and BSD "For academic use" on the card. **Read both every time.**
5. **Recurring components to watch:** Inria's `diff-gaussian-rasterization` and `simple-knn`; Naver's CroCo; UNC's SiftGPU (COLMAP, OpenMVS, default on); UniDepth (CC BY-NC 4.0); GPL-3.0 `evo` imported by Depth Anything 3's API.

---

## The table

**Commercial use** below means: may the code or weights, as published, go into a commercial product on the terms read? **Yes** with conditions; **Copyleft** (yes, with source-sharing obligations); **No**.

### Static reconstruction: Gaussian splatting and photogrammetry

| Method | Code license (as found) | Weights | Commercial use | Patent grant in license | Conditions and cautions | Node |
|---|---|---|---|---|---|---|
| 3D Gaussian Splatting (Inria) | Inria research-only | n/a | **No**, without Inria's consent | not read | Binds derivative works | `inria-3d-gaussian-splatting-license-2023` |
| Convex Splatting | Apache-2.0 root over Inria files | n/a | **No** | not read | Badge over Inria code | `convex-splatting-codebase-license-2025` |
| 2DGS | Inria | n/a | **No** | not read | | `inria-derived-splatting-variants-licenses-2026` |
| **gsplat** (nerfstudio) | Apache-2.0, own 3D and 2D rasterizers | n/a | **Yes** | Apache-2.0 §3, contributors' patents only | Never install the optional Inria wrappers; CUDA | `gsplat-nerfstudio-license-2026` |
| **Brush** | Apache-2.0, WebGPU | n/a | **Yes** | Apache-2.0 §3 | Platform claims (Android, browser) untested | `brush-gaussian-splatting-engine-license-2026` |
| OpenSplat | AGPL-3.0 | n/a | **Copyleft** | not read | Network clause | `opensplat-license-2026` |
| COLMAP | BSD core | n/a | **Yes, only in a non-default build** | not read | Default build adds AGPL LSD and SiftGPU | `colmap-license-2026` |
| OpenMVG | MPL-2.0 | n/a | **Yes**, file-level copyleft | not read | | `openmvg-license-2026` |
| AliceVision, Meshroom | MPL-2.0 | n/a | **Yes**, file-level copyleft | not read | Depth maps need CUDA; CMPMVS relicensing not stated | `alicevision-meshroom-license-2026` |
| OpenMVS, OpenDroneMap | AGPL-3.0 | n/a | **Copyleft** | not read | OpenMVS defaults SiftGPU on | `openmvs-opendronemap-license-2026` |

### Feed-forward reconstruction (images in, geometry out)

| Method | Code license (as found) | Weights | Commercial use | Patent grant in license | Conditions and cautions | Node |
|---|---|---|---|---|---|---|
| DUSt3R, MASt3R | CC BY-NC-SA 4.0 | same | **No** | not read | ShareAlike | `naver-dust3r-line-licenses-2026` |
| MUSt3R | Naver non-commercial | same | **No** | not read | | `naver-dust3r-line-licenses-2026` |
| CUT3R, StreamVGGT | CC BY-NC-SA 4.0 | same | **No** | not read | | `naver-dust3r-line-licenses-2026` |
| **VGGT** | VGGT License (commercial, with a use policy) | VGGT-1B: CC BY-NC 4.0; **VGGT-1B-Commercial: gated, card unread** | **Yes, conditionally** | not read | Use policy bars "Operation of critical infrastructure, transportation technologies, or heavy machinery" and military uses; Meta may modify the terms | `meta-vggt-family-licenses-2026` |
| VGGT-Omega, Fast3R | FAIR Noncommercial | same | **No** | not read | | `meta-vggt-family-licenses-2026` |
| **MapAnything** | Apache-2.0 | `map-anything-apache`: Apache-2.0; `map-anything`: CC BY-NC 4.0 | **Yes, subject to one dependency** | Apache-2.0 §3 | Model imports a CroCo-derived file (CC BY-NC-SA) through UniCeption | `mapanything-uniception-license-2026` |
| **Depth Anything 3** | Apache-2.0 | BASE, SMALL, METRIC-LARGE, MONO-LARGE: Apache-2.0; GIANT and NESTED: CC BY-NC 4.0; **LARGE-1.1: disputed** | **Yes, for the Apache checkpoints, subject to one dependency** | Apache-2.0 §3 | API imports GPL-3.0 `evo` at load | `depth-anything-3-license-2026` |
| π³, Pi3X | BSD, with one Naver CC BY-NC-SA file | Non-commercial (repository); academic BSD, commercial by contact (Pi3 card) | **No**, for the weights | not read | Statements disagree | `pi3-license-2026` |
| AnySplat | MIT, with Naver and Inria files | not read | **No, as published** | not read | Renders with gsplat; restricted files small | `feed-forward-splatting-licenses-2026` |
| MVSplat, DepthSplat | MIT | not read | **No, as published** | not read | Render through an Inria-licensed rasterizer fork | `feed-forward-splatting-licenses-2026` |

### Dynamic (4D) reconstruction

| Method | Code license (as found) | Weights | Commercial use | Patent grant in license | Conditions and cautions | Node |
|---|---|---|---|---|---|---|
| 4D Gaussians (hustvl) | Apache-2.0 root over Inria files | n/a | **No** | not read | | `inria-derived-splatting-variants-licenses-2026` |
| MonST3R | CC BY-NC-SA 4.0 | same | **No** | not read | | `naver-dust3r-line-licenses-2026` |
| 4DGT (Meta) | CC BY-NC 4.0 | same | **No** | not read | | `meta-vggt-family-licenses-2026` |
| **Shape of Motion** | MIT, renders with gsplat | n/a (preprocessing models) | **Yes for its own code; pipeline not yet cleared** | none in MIT | Default metric depth is UniDepth (CC BY-NC 4.0); Depth Anything v1 and DROID-SLAM unread | `dynamic-4d-reconstruction-licenses-2026` |
| MegaSaM | Apache-2.0 root with UniDepth vendored | not read | **No, as published** | not read | | `dynamic-4d-reconstruction-licenses-2026` |
| 4D-Rotor, SpacetimeGaussians, Deformable 3DGS, Dynamic 3DGS, MoSca | Apache-2.0 or MIT roots | n/a | **No** | not read | Each renders through Inria's rasterizer | `dynamic-4d-reconstruction-licenses-2026` |

---

## What the table leaves for `indelible.Infrastructure`

**On the files as read, the shippable bases are gsplat and Brush for splatting; a non-default COLMAP build, OpenMVG and AliceVision for photogrammetry; and, for feed-forward geometry, Depth Anything 3's Apache checkpoints, MapAnything's Apache checkpoint and VGGT-1B-Commercial, each with an unresolved condition.** **For 4D, Shape of Motion's own code is the one candidate found**, and its preprocessing is not yet cleared. **Every one of these awaits counsel on patents.**

**The questions this hands to counsel and to the Steward:** whether replacing the small restricted files (CroCo-derived heads and embeddings, a COLMAP reader) is sufficient; whether importing a GPL library from Apache code carries GPL obligations on distribution; whether VGGT's use policy reaches reconstruction of critical infrastructure for a record; which of Depth Anything 3's two statements governs LARGE-1.1; and **whether to apply for VGGT-1B-Commercial**, which discloses the applicant.

## Sources

Every row cites its node; the node carries the citation, the commit read and the hash of each license file. Citations are generated in [`../CITATIONS.md`](../CITATIONS.md).
