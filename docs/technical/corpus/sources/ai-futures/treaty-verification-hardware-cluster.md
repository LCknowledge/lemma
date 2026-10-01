---
node: treaty-verification-hardware-cluster
cluster: ai-futures
themes: [verification-rnd, hardware-tee, attested-computation, indelible-positioning, threat-models]
status: analyzed
title: "Treaty-Verification Hardware Cluster (Scher & Thiergart; Oxford Martin AIGI / Harack; hardware-enabled mechanisms)"
author: (batched) Aaron Scher & Lisa Thiergart; Ben Harack, Robert Trager et al. (Oxford Martin AI Governance Initiative / HAIGL)
url: https://arxiv.org/abs/2506.15867 + https://aigi.ox.ac.uk/publications/verification-for-international-ai-governance/
source_type: paper
date_published: 2025/2026
date_captured: 2026-07-11
epistemic_status: survey + technical-feasibility work; the field's own verdict is "many ideal solutions are not yet technologically feasible."
relevance: THE node for the "could indelible design toward treaty-enforcement capabilities?" question, maps the hardware-enabled branch (Oxford HAIGL) that is indelible's only genuine bridge into that space
parents: [ai-2040-verification-plan, baker-six-layer-verification]
children: [fingerprinting-cluster-io-2606, hardware-governance-taxonomy-2604, hardware-enabled-mechanisms-2505]
cite_title: Treaty-verification hardware cluster
cite_status: agent-verified
cite_type: report
cite_provenance: composite
---

# Treaty-Verification Hardware Cluster

## Summary

The treaty-verification field, viewed through "what would indelible need to build to enter it." Two poles: **Scher & Thiergart** ("Mechanisms to Verify International Agreements About AI Development") conclude "many of the ideal [technical] solutions for verification are not yet technologically feasible," so near-term verification substitutes physical access/inspection (cooperative, low-tech). The **Oxford Martin AI Governance Initiative** (Ben Harack, Robert Trager et al.) runs a **Hardware AI Governance Lab (HAIGL)** pursuing the technical pole: "AI verification through the use of cryptographic tools like confidential computing," plus "Verifiable Semiconductor Manufacturing" and on-chip hardware-enabled mechanisms.

## Key claims (with quotes)

- Scher & Thiergart: ideal technical verification is "not yet technologically feasible"; "increased access (e.g., physical inspections of data centers)" is the practical near-term substitute. Cooperative (voluntary-inspection) framing.
- Oxford HAIGL / Harack: cryptographic tools "like confidential computing may enable oversight and good governance"; hardware-enabled mechanisms embed policy-relevant functionality "into the hardware used to develop and run AI systems." Focus on *verifiability*: can states determine whether others comply.
- Adjacent technical literature (from the search): "Fingerprinting All AI Cluster I/O Without Mutually Trusted Processors" (arXiv 2606.10724); "Hardware-Level Governance of AI Compute: A Feasibility Taxonomy for... Treaty Verification" (arXiv 2604.04712); "Hardware-Enabled Mechanisms for Verifying Responsible AI Development" (arXiv 2505.03742).

## Relevance to indelible, the design-objective analysis

**The honest boundary holds, but it names a real design ladder toward treaty capability.** indelible's primitive is "unforgeable provenance of an artifact, trusting the cooperating owner's hardware." Treaty enforcement needs "verify an adversary who wants to cheat, trusting no counterparty hardware." These are different capabilities, and the field agrees the adversarial one is largely unsolved. But the gap is bridgeable in stages, and the Oxford HAIGL branch is the bridge:

1. **Generalize the primitive: from "provenance of captured media" to "provenance of computation."** indelible's core skill (bind an unforgeable proof to specific content via a hardware root) applies to AI computation as much as to a photo. A model's output is an artifact; "which model produced this output, on what input, in what enclave, unaltered" is a provenance claim. This generalization is the strategic pivot that moves indelible from media-only into the AI-verification landscape at all.

2. **The near-term, in-scope capability is COOPERATIVE attested inference** (enterprise proves its AI outputs; a lab proves its incident logs, [[redwood-control-measures]]). This is control/transparency, not adversarial enforcement, and it is buildable on indelible's existing hardware-root + content-binding expertise. It is the honest first rung.

3. **The frontier capability is ADVERSARIAL treaty verification**, and it requires the unsolved breakthrough, verifying untrusted counterparty compute (confidential computing that the adversary cannot subvert; verifiable manufacturing; physics-based monitoring per [[miri-techgov-sidechannels]]). indelible is not resourced to solve this alone; the move is to **track and partner with Oxford HAIGL / MIRI-techgov**, not to claim it.

4. **The research objective indelible could genuinely OWN** sits between the rungs: **content-bound attestation of AI outputs**, binding a cryptographic proof to the actual output content (indelible's RF-1 content-binding problem, applied to computation rather than media). That is a specific, defensible contribution where indelible's distinctive skill transfers, and it is the natural bridge from cooperative attested-inference toward the harder adversarial setting.

**Net:** treaty enforcement is a *long-horizon design direction*, reachable only by first generalizing indelible's primitive (media → computation) and shipping the cooperative attested-inference rung, with the adversarial rung as a partnered research frontier. This should become a RESEARCH_FRONTIERS item (a treaty-capability ladder) when we graduate, NOT a near-term claim. It reframes the earlier "two verifications wear the same word" boundary from a wall into a *staged ladder indelible could climb*.

## Open questions

- Is "content-bound attestation of AI outputs" (point 4) genuinely indelible-distinctive, or already covered by the verification-stack's zkml/verillm proof-of-inference work? (Check against [[applied-verification-stack]] before claiming it.)
- Would Oxford HAIGL / the AI-2040 "Get Involved in Verification" call be a real collaboration entry for indelible's hardware-root expertise?

## Child links to follow

- "Fingerprinting All AI Cluster I/O Without Mutually Trusted Processors" (arXiv 2606.10724) → [[fingerprinting-cluster-io-2606]]
- "Hardware-Level Governance of AI Compute: A Feasibility Taxonomy for Treaty Verification" (arXiv 2604.04712) → [[hardware-governance-taxonomy-2604]]
- "Hardware-Enabled Mechanisms for Verifying Responsible AI Development" (arXiv 2505.03742) → [[hardware-enabled-mechanisms-2505]]
- Oxford Martin AIGI "Verification for International AI Governance"; AI-2040 "Get Involved in Verification"
