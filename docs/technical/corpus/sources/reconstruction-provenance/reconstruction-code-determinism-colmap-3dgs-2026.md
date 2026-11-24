---
node: reconstruction-code-determinism-colmap-3dgs-2026
cluster: reconstruction-provenance
themes: [reconstruction-provenance, verifiable-computation, model-supply-chain]
status: analyzed
title: "Is reconstruction deterministic? Read from the code: COLMAP's seed options, the reference 3D Gaussian Splatting trainer and rasterizer, gsplat's backward kernel, and PyTorch's reproducibility notes (November 2026)"
author: "COLMAP contributors; GRAPHDECO, Inria (3D Gaussian Splatting); nerfstudio project (gsplat); PyTorch contributors"
url: https://github.com/colmap/colmap
source_type: code
date_published: "2023 to 2026 (each repository's main branch as fetched)"
date_captured: 2026-11-23
epistemic_status: "**Primary: source files fetched from each repository's main branch on 23 November 2026, with each repository's HEAD recorded at fetch.** (1) COLMAP (HEAD 57ded392a5): `src/colmap/sfm/global_mapper.h` (sha256 prefix 931270d90b1fff27) and `global_mapper.cc` (a13fb5d03fc0b1c9), `src/colmap/controllers/incremental_pipeline.h` (30b25d04d09933fa), `src/pycolmap/main.cc` (3f46b65b9ceac49e); the option definitions and their use read. (2) 3D Gaussian Splatting, reference trainer (HEAD 54c035f783): `utils/general_utils.py` (97553507caa4f3e6), the seed setup read. (3) Its rasterizer, `diff-gaussian-rasterization` (HEAD 59f5f77e3d): `cuda_rasterizer/backward.cu` (f37bd8192453b05b), searched for atomic operations and the passages around them read. (4) gsplat (HEAD 512d366b67): `RasterizeToPixels3DGSSerialBatchBwd.cu` (00c7ef050aed6f79), atomic operations counted; a repository code search for `use_deterministic_algorithms` returned no results. (5) PyTorch (HEAD 0d8b36742e): `docs/source/notes/randomness.md` (bdf0c3f34e40f694), read in the sections quoted. **Nothing was compiled or run**: whether any pipeline reproduces bit for bit was not tested. Files were fetched by path from main, so the recorded HEAD is the nearest commit, not a guaranteed match. Quotations machine-checked against the fetched files."
relevance: "Strand (e), thread 2 of Proposal I: whether the reconstruction code the ventures would use can be re-run to the same result, which decides whether 'built from these captures' can be checked by exact recomputation (as in srivastava-optimistic-verifiable-training-2024) or only within a tolerance (as in choi-shavit-duvenaud-proof-of-training-data-2023)."
parents: [srivastava-optimistic-verifiable-training-2024]
children: []
cite_authors: "COLMAP contributors"
cite_year: 2026
cite_title: "COLMAP: Structure-from-Motion and Multi-View Stereo (source code, main branch, commit 57ded392a5)"
cite_container: "GitHub"
cite_url: "https://github.com/colmap/colmap"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Is reconstruction deterministic? What the code says

## Summary

**Two halves of a typical splatting pipeline, read from their own code, answer differently.**
- **COLMAP**, the structure-from-motion step that turns photographs into camera poses and a sparse point cloud, has a seed option. For its global pipeline the code says that a fixed seed makes the pipeline deterministic. The default seeds from the clock.
- **3D Gaussian Splatting training**, the step that fits the model, fixes Python, NumPy and PyTorch seeds to 0 in the reference trainer. **Its gradient computation adds into shared values with floating-point atomic operations**, in the reference rasterizer and in gsplat, the most used alternative. Neither exposes a deterministic mode in the files read.
- **PyTorch's own documentation says completely reproducible results are not guaranteed** across releases, commits or platforms.

R1's reading, from the code and from the order dependence of floating-point sums ([[srivastava-optimistic-verifiable-training-2024]]): **a seed alone does not make splat training reproducible; the accumulation order of the backward pass varies between runs and between GPUs.** That was not tested by running anything.

## Key claims (with quotes)

**1. COLMAP's global pipeline: deterministic with a seed.** In `global_mapper.h`: *"// PRNG seed for all stochastic methods during reconstruction."* *"// If -1 (default), the seed is derived from the current time"* *"// (non-deterministic). If >= 0, the pipeline is deterministic with the given"* *"// seed."* (Quoted line by line.)

**2. COLMAP passes the seed to each stage, and changes one solver setting.** In `global_mapper.cc`, rotation averaging, global positioning and retriangulation take the seed (*"opts.random_seed = random_seed;"*), and global positioning also sets *"opts.use_parameter_block_ordering = false;"* when a seed is given. Bundle adjustment's options take thread and GPU settings and no seed.

**3. COLMAP's incremental pipeline has a seed, without the determinism statement.** In `incremental_pipeline.h`: *"// PRNG seed for all stochastic methods during reconstruction."* followed by *"int random_seed = -1;"*. The same file defaults *"int num_threads = -1;"*. Whether the incremental pipeline is deterministic with a seed is not stated in the file read.

**4. The reference 3DGS trainer fixes its seeds.** In `utils/general_utils.py`, `safe_state` sets *"random.seed(0)"*, *"np.random.seed(0)"* and *"torch.manual_seed(0)"*.

**5. Its rasterizer accumulates gradients atomically.** In `backward.cu`, seven `atomicAdd` calls accumulate gradients into colors, 2D means, conics and opacities, with the comment: *"// Atomic, since this pixel is just one of potentially"* *"// many that were affected by this Gaussian."* For example: *"atomicAdd(&(dL_dopacity[global_id]), G * dL_dalpha);"*

**6. gsplat does the same.** Its 3DGS backward kernel, `RasterizeToPixels3DGSSerialBatchBwd.cu`, contains nine `atomicAdd` calls; R1's count. A code search of the repository for `use_deterministic_algorithms` found none. Elsewhere gsplat marks one step as deterministic: a sort whose *"argsort (pixel_map) is deterministic"* under a no-duplicate precondition (`Intersect.cpp`).

**7. PyTorch's position.** *"Completely reproducible results are not guaranteed across PyTorch releases, individual commits, or different platforms. Furthermore, results may not be reproducible between CPU and GPU executions, even when using identical seeds."* And: *"Deterministic operations are often slower than nondeterministic operations, so single-run performance may decrease for your model."*

## Relevance to indelible

- ⭐ **The photogrammetry step can be re-run; the splatting step, as shipped, cannot be relied on to.** COLMAP's global pipeline claims determinism with a fixed seed (claim 1). **Splat training uses atomic floating-point accumulation** (claims 5 and 6), whose order, by Srivastava et al.'s account of floating-point sums, changes the result between runs and GPUs. R1's reading, not a test.
- **So the corpus's held view is half right.** [[simon-verifiable-reality-nerf-3dgs-2026]]'s node reads that a byte-exact anchor cannot survive 3DGS training. **For training as shipped, the code supports that.** For training in general it does not: [[srivastava-optimistic-verifiable-training-2024]] made GPU training exact across hardware by rounding and logging, and nothing read shows why a splatting rasterizer could not be treated the same way. **Whether it can is an engineering question, and the literature read does not answer it for splatting.**
- **For thread 2 the choice is exact or tolerant.** An exact re-run gives a hash equality anyone can check. A tolerant one, as in [[choi-shavit-duvenaud-proof-of-training-data-2023]], needs someone to choose the tolerance, which is where forgery hides. **The code read here is what currently forces the tolerant option for splats.**
- **A seed from the clock is a missing record.** COLMAP's default seeds from the current time (claim 1). **A reconstruction made with the default cannot be re-run unless the seed was logged.** R1's reading: the run's seed, thread count and solver settings are part of the record of the procedure (Duranti IV; `corpus/syntheses/TRUSTWORTHY_RECORD_FOUNDATIONS.md`, section 3), and software is part of a record's form (Duranti V).
- **Thread count matters too.** Both COLMAP pipelines default to using every thread (`num_threads = -1`), and COLMAP turns off one solver ordering option when seeded (claim 2), which suggests the authors found ordering affected results. **The file does not say why**; R1 flags it rather than infer.
- **Licenses are thread 1's**: COLMAP's and the reference 3DGS code's terms are in `corpus/syntheses/THREAD_1_RECONSTRUCTION_LICENSES.md`. This node concerns behavior only.

## Open questions

- **Run it.** Whether COLMAP's global pipeline with a seed and one thread reproduces bit for bit on one machine and across machines; whether 3DGS training with seeds fixed reproduces on one GPU; neither tested. A test needs a GPU and the Steward's direction.
- Whether any splatting implementation offers a deterministic backward pass (sorted accumulation, or per-pixel gradients reduced in a fixed order); none found in the files read.
- **COLMAP's GPU feature extraction, partly answered 23 November 2026.** `src/colmap/feature/sift.h` (main, fetched the same day; sha256 prefix 54227321eb12bb87) says that when a GPU index is set, *"the compute (CUDA/HIP) version of SiftGPU is used, which produces"* *"slightly different results than the OpenGL implementation."* (Quoted line by line.) **So the features a reconstruction starts from depend on which GPU backend extracted them**, and the backend belongs in the record of the run. Whether either backend repeats itself exactly on the same machine is not stated; matching was not read.
- The CUDA programming guide on the ordering of atomic floating-point operations, not read; the order dependence is taken here from Srivastava et al.

```refs
- key: graphdeco-gaussian-splatting-code
  authors: GRAPHDECO, Inria
  title: 3D Gaussian Splatting for real-time radiance field rendering (reference implementation, commit 54c035f783) and diff-gaussian-rasterization (commit 59f5f77e3d)
  year: 2024
  publisher: GitHub
  url: https://github.com/graphdeco-inria/gaussian-splatting
  type: webpage
  status: agent-verified
- key: gsplat-code
  authors: nerfstudio project
  title: gsplat (source code, main branch, commit 512d366b67)
  year: 2026
  publisher: GitHub
  url: https://github.com/nerfstudio-project/gsplat
  type: webpage
  status: agent-verified
- key: pytorch-reproducibility-notes
  authors: PyTorch contributors
  title: Reproducibility (docs/source/notes/randomness.md, commit 0d8b36742e)
  year: 2026
  publisher: GitHub
  url: https://github.com/pytorch/pytorch/blob/main/docs/source/notes/randomness.md
  type: webpage
  status: agent-verified
```
