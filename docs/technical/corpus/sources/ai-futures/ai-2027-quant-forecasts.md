---
node: ai-2027-quant-forecasts
cluster: ai-futures
themes: [paradigm-timeline]
status: analyzed
title: "AI 2027, Takeoff, Timelines & Compute Forecasts (batched)"
author: AI Futures Project
url: https://ai-2027.com/research/takeoff-forecast + /timelines-forecast + /compute-forecast
source_type: forecast
date_published: 2025 (May 2025 updates)
date_captured: 2026-07-11
epistemic_status: quantitative forecasts; authors state they "rely substantially on intuitive judgment"; wide CIs; MEDIANS LENGTHENED to ~2030 in the May 2025 update (the "2027" branding is the aggressive tail, not the median).
relevance: the quantitative spine of the scenario; the paradigm-dependence caveat (the hinge LeCun attacks); honest calibration on how contested the timeline is
parents: [ai-2027-scenario]
children: [metr-time-horizon, re-bench, epoch-hardware-trends, davidson-takeoff-model, aifuturesmodel]
cite_authors: AI Futures Project
cite_status: agent-verified
cite_year: 2025
cite_title: "AI 2027: Takeoff, timelines and compute forecasts"
cite_container: AI 2027
cite_publisher: AI Futures Project
cite_type: report
cite_provenance: composite
---

# AI 2027, Takeoff / Timelines / Compute (batched)

## Summary

The three quantitative supplements underpinning the scenario's numbers: how fast capability accelerates after the Superhuman Coder milestone (Takeoff), when that milestone arrives (Timelines), and the physical compute that enables it (Compute).

## Key claims (with numbers)

**Takeoff** (post-Superhuman-Coder acceleration, software-driven not hardware-driven):
- SC → SAR: 5x multiplier (~4 human-years compressed)
- SAR → SIAR: 25x (~19 years)
- SIAR → ASI: 250x (~95 years)
- Median SC-to-ASI: ~1 year, but **80% CI spans Jun 2027 to after 2100.** The uncertainty is enormous.

**Timelines** (when Superhuman Coder arrives), and the honesty-critical part:
- Method: METR "time-horizon" extrapolation (AIs handle ~15-min tasks now → forecast to 10-year tasks) + benchmark-gap modeling on RE-Bench.
- **The medians are NOT 2027.** Eli's all-things-considered median = **2030**; FutureSearch aggregate = **2033**; Nikola (the aggressive one) = 2027. The May 2025 update **lengthened timelines by 15–18 months.**
- So "AI 2027" is the *aggressive branch* of the authors' own distribution, chosen for concreteness/vividness, not their median. This matters for calibration.

**Compute:**
- Global AI compute 10M → 100M H100-equivalents (10x, 2024→2027); training runs 1e27 → 1e28 FLOP.
- Leading lab power 0.5 GW → 10 GW; global AI power ~5 → 60 GW; global capex $270B → $1T.
- Concentration: US 80%+ of global compute; leading lab 15–20% of world; China 8–12% despite export controls.
- Constraints: CoWoS advanced packaging and HBM memory are the binding bottlenecks, not wafers or power (through 2027).

## Relevance to indelible

**The load-bearing caveat, in the authors' own words:** the forecasts are "implicitly bound to contemporary scaling approaches (transformer-based systems, RL training environments)" and "would require recalibration if fundamentally different AI architectures dominate." That single sentence is the hinge on which the entire quantitative edifice turns, and it is precisely the assumption LeCun/world-models attack (see [[lecun-world-models]]). If the scaling paradigm stalls, the timeline stalls.

For our purposes the numbers matter less than two calibration facts: (1) even the forecasters' own *median* is ~2030, not 2027, so the vivid scenario is a tail; (2) the whole thing is paradigm-contingent. Both facts argue for holding AI 2027 as a serious-but-contested possibility, and for indelible's verification thesis being **robust across timelines**, it does not depend on winning the fast-vs-slow bet.

## Open questions

- How much does the aggressive-vs-median gap change the urgency argument for verification R&D?
- METR's time-horizon trend is the most empirical anchor in the whole edifice, worth reading directly.

## Child links to follow

- METR time-horizon report (arXiv 2503.14499) → [[metr-time-horizon]]
- RE-Bench (arXiv 2411.15114) → [[re-bench]]
- Epoch AI hardware trends → [[epoch-hardware-trends]]
- Davidson compute-centric takeoff model → [[davidson-takeoff-model]]
- aifuturesmodel.com (the live, updated model) → [[aifuturesmodel]]
