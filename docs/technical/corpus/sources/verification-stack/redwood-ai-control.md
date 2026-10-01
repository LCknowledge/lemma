---
node: redwood-ai-control
cluster: verification-stack
themes: [ai-control, attested-computation]
status: analyzed
title: "Redwood Research, AI Control (untrusted models, trusted monitoring, collusion)"
author: Redwood Research (Buck Shlegeris et al.)
url: https://www.redwoodresearch.org/research/ai-control
source_type: org-site
date_published: "ongoing (ICML paper 2024; active through 2026)"
date_captured: 2026-07-22
epistemic_status: primary org-site + peer-reviewed (ICML 2024 oral) + preprints and open evals; empirically grounded, but results are setting-specific (coding/agentic sandboxes) and do not yet cover open-ended deployment.
relevance: "'trust the function, not the reputation of the provider' made operational for AI agents, indelible's Security Axiom as Redwood's flagship agenda; the most deployment-ready node in the L5 cognition cluster."
parents: [applied-verification-stack, ai-2027-ai-goals-forecast, ai-2027-security-forecast]
children: [shlegeris-rogue-deployments, redwood-ai-futurism-readinglist, controlarena, traceguard-2604-03968, arc-mad-elk]
cite_authors: Redwood Research
cite_title: AI control
cite_publisher: Redwood Research
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# Redwood Research, AI Control

## Summary

Redwood's **AI Control** agenda asks a deliberately different question from alignment: not "is the model trustworthy?" but "can we get useful, safe work out of a model **even if it is egregiously misaligned**?" The method is protocol design, weaker *trusted* models monitoring stronger *untrusted* ones, editing and auditing their actions, red-teamed by measuring the untrusted model's *capability to subvert* the controls rather than its observed propensity to behave. This is indelible's Security Axiom (trust the function, not the provider) turned into an operational research program for AI agents.

## Key claims (with quotes)

- **Definition:** "An AI is controlled if it is unable to cause damage even if it is egregiously misaligned."
- **Method:** study "techniques that use weaker trusted models to oversee stronger untrusted models"; the discipline is "measuring a model's capability to subvert control techniques instead of its propensity to do so."
- **Why now:** "As models continue to improve at eval awareness and strategic reasoning, it will become harder to verify that models are trustworthy and more important to bound risk in the event that they aren't."
- **Untrusted monitoring + collusion** (Shlegeris' writing / project proposals): when the only capable monitor is another copy of the untrusted model, the risk is that "the policy model and the monitor model collude"; a countermeasure is to "ask your trusted model to rewrite actions before showing them to your monitor"; and "structured evaluation might constrain collusion by forcing the monitor to attend to specific criteria rather than producing holistic judgments" (the TraceGuard direction, arXiv 2604.03968).
- **Infrastructure / results:** ICML oral "AI Control: Improving Safety Despite Intentional Subversion"; open `control-arena` settings (BashBench, LinuxArena); an annual ControlConf.

## Relevance to indelible

Redwood is the applied-world proof that indelible's central axiom generalizes beyond media. *"Trust must be built into the function of the tool, not borrowed from the reputation of the organization providing it"* is, almost verbatim, the premise of AI Control: assume the model's reputation/alignment is worthless, and engineer a system whose safety property holds anyway. That is **fail-closed design at the cognition layer.**

Two things make this the most **deployment-ready** node in the L5 cluster, contrast ARC's worst-case theory ([[arc-mad-elk]]): Redwood's work is empirical, shipped as open evals, and is about *bounding risk under adversarial conditions now*, which is exactly the register indelible operates in.

The **collusion problem is a direct mirror of an indelible threat model**: untrusted-monitor collusion ≈ the "who verifies the verifier" regress that indelible answers with cryptographic anchors instead of a trusted institution. That symmetry is a concrete research bridge (see open questions). And the stance indelible should *adopt* from Redwood: "measure capability-to-subvert, not propensity" is a sharper honesty floor than "we tested it and it behaved", it is the behavioral analog of anchoring on worst-case rather than observed-case, and indelible's own security claims should be framed that way (a forger's *capability*, not a forger's observed *rate*).

## Open questions

- Can a **cryptographic anchor** (attested execution, signed action logs) *replace* a trusted-model monitor in a control protocol, collapsing the collusion regress the way indelible collapses institutional trust? This is the sharpest indelible × AI-Control research question on the map.
- `control-arena` is open and runnable, is a small "anchor-vs-reach control protocol" experiment the shippable Layer-5 artifact the researcher-development plan keeps circling? (It would be on-thesis and linkable, the kind of artifact that outweighs a CV line.)
- How does "capability to subvert" translate cleanly to a media-provenance threat model, the *capability* of a forger, not the observed *propensity*?

## Child links to follow

- Shlegeris on rogue internal deployments → [[shlegeris-rogue-deployments]]
- Redwood AI-futurism reading list → [[redwood-ai-futurism-readinglist]]
- ControlArena / control-arena (open eval framework) → [[controlarena]]
- TraceGuard, collusion-resistant structured monitoring (arXiv 2604.03968) → [[traceguard-2604-03968]]
- ARC MAD/ELK, the theory-facing cognition-layer sibling → [[arc-mad-elk]]
