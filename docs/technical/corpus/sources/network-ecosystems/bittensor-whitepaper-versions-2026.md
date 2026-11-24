---
node: bittensor-whitepaper-versions-2026
cluster: network-ecosystems
themes: [decentralized-substrate, coordination-theory, anchor-vs-reach]
status: analyzed
title: "The Bittensor whitepaper exists in four forms, not two: an arXiv v1 (March 2020) with no consensus or bonds; an arXiv v2 (March 2021) adding consensus by 'connectivity-based regularization'; a withdrawn arXiv v3 (November 2021) its own authors call 'obsolete'; and the undated sole-author edition on bittensor.com, the only one with bonds and the sigmoid consensus function"
author: "Yuma Rao (bittensor.com edition); Jacob Steeves, Ala Shaabana, Matthew McAteer (arXiv v1); Yuma Rao, Jacob Steeves, Ala Shaabana, Daniel Attevelt, Matthew McAteer (arXiv v2)"
url: https://bittensor.com/whitepaper
source_type: academic
date_published: "arXiv v1 9 March 2020; v2 10 March 2021; v3 10 November 2021 (withdrawn); bittensor.com edition undated (its linked PDF records a creation date of 18 April 2022)"
date_captured: 2026-11-17
epistemic_status: "**All four forms fetched and read on 17 November 2026; the three PDFs extracted locally with pypdf, the web page from its HTML.** sha256 prefixes: arXiv v1 PDF `44c0e821edcf6a20`; arXiv v2 PDF `a87117e6ca99d1eb`; the bittensor.com 'original version' PDF (Google Drive file `1VnsobL6lIAAqcA1_Tbm8AYIQscfJV4KU`) `b17bbe84e31b403c`; the bittensor.com/whitepaper page `9ec424a1d900ca91`. **The comparison of the web page with its PDF was by sentence matching**: the web page carries the PDF's text through section 11 and drops the appendix (sections 12.1 to 12.7) and references; no change of substance was found in the matched text, and math rendered as web markup was not compared symbol by symbol. **arXiv's PDF creation dates are recompile dates, not authoring dates**, so versions are dated from the arXiv history. v3 has no PDF on arXiv and was not read; its content is known only from the withdrawal comment. Quotations machine-checked against the extracted text."
relevance: "PC-62, step 1, primaries first. **The Steward read the bittensor.com edition aloud** (BT whitepaper part 1, at 0:02:07, 'honestly selected weights'; bonds at 0:44:31), and asked what changed between versions. The mechanism the Steward studied, bonds and sigmoid consensus, exists only in that edition. Current mainnet differs again: see [[bittensor-mainnet-rules-2026-11]]."
parents: [network-ecosystems-map-2026, decentralized-compute-integrity-by-reputation]
children: [bittensor-mainnet-rules-2026-11]
cite_authors: "Rao, Y."
cite_year: n.d.
cite_title: "Bittensor: A peer-to-peer intelligence market"
cite_container: "Bittensor"
cite_url: "https://bittensor.com/whitepaper"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026); live page cited, with the arXiv versions (arXiv:2003.03917) as fixed records"
cite_status: agent-verified
cite_provenance: external
---

# The Bittensor whitepaper: four forms, and the mechanism moved each time

## Summary

**One arXiv identifier, 2003.03917, holds three versions, and the project's website carries a fourth, sole-author edition.** The title, the author list and, most of all, **the mechanism meant to keep peers honest changed from one form to the next.** The edition the Steward read is the website's; bonds and the sigmoid consensus function appear only there.

## Key claims (with quotes)

**1. arXiv v1 (9 March 2020) is a different paper.** Title *"BitTensor: An Intermodel Intelligence Measure"*, by Steeves, Shaabana and McAteer. Its honesty mechanism is competition: *"we show how competi-"* … *"tion for connectivity in the network can be used to force honest bidding."* It claims that choosing scores by gradient descent is *"a regret-free strategy"*. It has no consensus section and no bonds.

**2. arXiv v2 (10 March 2021) becomes the market paper.** Title *"BitTensor: A Peer-to-Peer Intelligence Market"*, five authors, Yuma Rao first. Its answer to collusion: *"a connectivity-based regu-"* … *"larization which exponentially rewards trusted peers, making the system"* … *"resistant to collusion of up to 50 percent of the network weight."* It adds sections 3 *Defining Consensus* and 4 *Reaching Consensus*; it still has no bonds.

**3. arXiv v3 (10 November 2021) is withdrawn, by its own authors' account.** The arXiv comment: *"This paper is incomplete. A more complete version is being worked on at the moment. Additionally one of the authors (daniel attevelt) has been removed from the work and so this paper is now obsolete from both a content and an author perspective."*

**4. The bittensor.com edition names one author and a new mechanism.** *"Yuma Rao"* alone. Abstract: *"The solution is an incentive mechanism that maximally rewards honestly selected weights, making the system resistant to collusion of up to 50 percent of the network weight."* New sections: *Incentive* and *Bonds*. Bonds: *"is the proportion of bonds owned by peer i in peer j."* Consensus is a sigmoid over trust weighted by stake, with temperature and shift set in the text. The page links its PDF: *"Follow this link for the original version"*; that PDF adds an appendix including *"Simulating the Loss Convergence"*.

**5. The collusion bound is conditional, and the edition says so.** Its *Reaching Consensus* section, figure 5 caption, of a network with low consensus: *"The system is not resistant to a cabal with less than 50 percent of the stake."* The chain's answer is to raise the number of edges peers set until consensus is reached. **Every form rests the 50 percent bound on stake, not on any check of the work itself.**

## Relevance to indelible

**The whitepaper is not a fixed specification.** It changed its honesty mechanism three times between 2020 and 2022, and **current mainnet runs a mechanism none of the four forms describes** (a stake-weighted median with clipping, an emission gate across subnets, and a per-subnet switch that can turn consensus off: [[bittensor-mainnet-rules-2026-11]]). **A plain-language companion keyed to the Steward's reading must therefore say, at each step, what is history and what still runs.**

**The anchor-versus-reach reading holds in every version.** Each form measures intelligence by what other models judge it to be worth, and secures that judgment by a stake majority. That is a reach-tier verdict: no version ties a score to an observation of the physical world.

## Open questions

1. **What v3 contained.** arXiv shows no PDF; the withdrawal comment is the only record read.
2. **When the bittensor.com edition was written.** The page carries no date; the PDF's creation date (18 April 2022) is a file property, not a publication date.
3. **Whether the project maintains a current specification of Yuma Consensus** separate from the code. The developer documentation repository failed to clone on 17 November; read it next session.

## Sources read, with links

*Every file this node quotes or relies on, pinned to the commit or page as read, so a reader can return to it.*

*   The bittensor.com edition: https://bittensor.com/whitepaper
*   Its linked PDF: https://drive.google.com/file/d/1VnsobL6lIAAqcA1_Tbm8AYIQscfJV4KU/view
*   arXiv version history: https://arxiv.org/abs/2003.03917v1 · https://arxiv.org/abs/2003.03917v2 · https://arxiv.org/abs/2003.03917v3

```refs
- key: arxiv-2003.03917-v1
  authors: "Steeves, J., Shaabana, A., & McAteer, M."
  title: "BitTensor: An intermodel intelligence measure (Version 1) [Preprint]"
  year: 2020
  type: report
  status: agent-verified
  url: https://arxiv.org/abs/2003.03917v1
  note: "Steeves, Shaabana, McAteer, 'BitTensor: An Intermodel Intelligence Measure', 9 March 2020; PDF sha256 44c0e821edcf6a20"
- key: arxiv-2003.03917-v2
  authors: "Rao, Y., Steeves, J., Shaabana, A., Attevelt, D., & McAteer, M."
  title: "BitTensor: A peer-to-peer intelligence market (Version 2) [Preprint]"
  year: 2021
  type: report
  status: agent-verified
  url: https://arxiv.org/abs/2003.03917v2
  note: "Rao, Steeves, Shaabana, Attevelt, McAteer, 'BitTensor: A Peer-to-Peer Intelligence Market', 10 March 2021; PDF sha256 a87117e6ca99d1eb"
- key: arxiv-2003.03917-v3
  authors: "Rao, Y., Steeves, J., Shaabana, A., Attevelt, D., & McAteer, M."
  title: "BitTensor: A peer-to-peer intelligence market (Version 3, withdrawn) [Preprint]"
  year: 2021
  type: report
  status: agent-verified
  url: https://arxiv.org/abs/2003.03917v3
  note: "withdrawn 10 November 2021; no PDF"
- key: bittensor-whitepaper-original-pdf
  authors: "Rao, Y."
  title: "Bittensor: A peer-to-peer intelligence market [PDF linked as the original version]"
  year: n.d.
  type: webpage
  status: agent-verified
  url: https://drive.google.com/file/d/1VnsobL6lIAAqcA1_Tbm8AYIQscfJV4KU/view
  note: "linked from bittensor.com/whitepaper as 'the original version'; sha256 b17bbe84e31b403c"
```
