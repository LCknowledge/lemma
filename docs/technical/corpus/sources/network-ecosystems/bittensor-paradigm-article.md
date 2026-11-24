---
node: bittensor-paradigm-article
cluster: network-ecosystems
themes: [decentralized-substrate, anchor-vs-reach, coordination-theory, public-goods-governance]
status: analyzed
title: "'The Bittensor Paradigm' by Const: Yuma Consensus is 'agnostic to what is being measured' and allows 'fuzzy consensus around probabilistic truths', miners are 'forced to act in the way defined by the people who write the consensus mechanisms', and 'permeability to contribution is its permeability to control'"
author: "Const, core dev @ Rao Foundation (as signed on the page)"
url: https://bittensor.com/about
source_type: org-site
date_published: "undated on the page"
date_captured: 2026-11-17
epistemic_status: "**Primary, read in full on 17 November 2026** from the page's HTML (sha256 prefix `42a74c254b42adef`), text extracted locally. The page carries no date. **The author is named only as 'Const'**; R1 has not established the person behind the name and does not. Quotations machine-checked against the extracted text."
relevance: "PC-62, step 1. **The Steward read this article aloud** (BTparadigm recording, from 0:00:01) and drew from it their idea that `indelible.` sits as the epistemic stack's first layer. The article's own claim, that the consensus mechanism does not care what is measured, is the hinge of the anchor-versus-reach question for Bittensor."
parents: [bittensor-whitepaper-versions-2026]
children: [bittensor-mainnet-rules-2026-11]
cite_authors: "Const"
cite_year: n.d.
cite_title: "The Bittensor paradigm"
cite_container: "Bittensor"
cite_url: "https://bittensor.com/about"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live page cited"
cite_status: agent-verified
cite_provenance: external
---

# The Bittensor paradigm: a market for anything, and a consensus that does not ask what

## Summary

**A plain-language argument for why Bittensor matters**, written by a core developer. Bittensor is presented as *"a language for writing numerous decentralized commodity markets, or 'subnets', situated under a unified token system"*, and Yuma Consensus as the mechanism that turns each subnet's own scoring into rewards.

## Key claims (with quotes)

**1. The chain defines the market, never the product.** *"Bittensor simply defines the market which will reward those commodities for becoming available to the network."*

**2. Validation runs off the chain.** *"all of the tools required for validating the subnet mechanisms remain off-chain , allowing them to be potentially extremely data heavy and compute intensive."* (The extracted text carries a space before the comma.)

**3. Yuma Consensus enforces agreement among validators, and miners follow the subnet's author.** *"Yuma Consensus is the mechanism Bittensor runs on its chain, to enforce that there is agreement between the validators of the individual sub mechanisms in Bittensor's network."* It turns incentive mechanisms into a landscape *"whereby agreement is reached and miners are forced to act in the way defined by the people who write the consensus mechanisms for the individual subnets"*.

**4. The consensus is indifferent to its object.** *"The unique innovation of YC is that it is agnostic to what is being measured , and allows for fuzzy consensus around probabilistic truths - truths like intelligence."*

**5. Ownership is offered as the safeguard.** *"In essence, Bittensor's permeability to contribution is its permeability to control."* *"The excessive centralization of control, especially around AI, poses the greatest risk to the human race."*

**6. Unstoppability is offered as a virtue.** Of digital commodity markets: *"when aligned, they are unstoppable and unequivocally powerful."* Of Bitcoin's: *"It is unclosable."*

## Relevance to indelible

**Claim 4 is the anchor-versus-reach question stated by the project itself.** A consensus that is agnostic to what is measured can carry a measurement anchored in the physical world, but it does not supply the anchor: **agreement among validators is a reach-tier verdict, however strong the agreement.** Whether any subnet ties its scoring to an anchor is PC-62's step 2, read subnet by subnet.

**Claim 3 places authority with the subnet's author**, and current mainnet goes further: a subnet's owner can switch Yuma off and pay on a single top-stake validator's weights ([[bittensor-mainnet-rules-2026-11]]).

**Claims 5 and 6 are the article's case, not findings.** The Steward named the risk on the other side: a network that cannot be shut down could shelter a misaligned system as readily as it spreads ownership. Christiano's argument at the 2026 Hinton Lectures, that markets will not make AI safe on their own, is the counter-case to test (PC-63).

## Open questions

1. **Who "Const" is, and when the article was written.** Neither is on the page.
2. **Whether "agnostic to what is being measured" holds for subnets that switch consensus off**, where there is no agreement among validators to enforce.

## Sources read, with links

*Every file this node quotes or relies on, pinned to the commit or page as read, so a reader can return to it.*

*   The article: https://bittensor.com/about

```refs
- key: bittensor-about-page
  authors: "Const"
  title: "The Bittensor paradigm"
  year: n.d.
  type: webpage
  status: agent-verified
  url: https://bittensor.com/about
  note: "page HTML sha256 42a74c254b42adef, fetched 17 November 2026"
```
