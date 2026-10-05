---
node: celik-blockchain-bim-data-provenance-2023
cluster: spatial-data-vendors
themes: [capture-provenance, decentralized-substrate, anchor-vs-reach]
status: analyzed
title: "Celik, Petri and Barati, Computers in Industry 2023: a blockchain-based provenance model for building information models, prototyped with Ethereum smart contracts on a public test network using a highway-bridge IFC model; what it records on chain is a metadata tuple of who did which operation on which object and model version, its description of whether file hashes are stored is internally inconsistent, its front end reads provenance from a database, and its conclusion that 'any data loss can be prevented' outruns what is stored"
author: "Yasin Celik, Ioan Petri (Cardiff University); Masoud Barati (Newcastle University)"
url: https://doi.org/10.1016/j.compind.2022.103768
source_type: paper
date_published: 2022-09-01
date_captured: 2026-10-04
epistemic_status: "**Peer-reviewed** (Computers in Industry 144 (2023) 103768; received 17 May 2022, accepted 15 August 2022, available online 1 September 2022; open access, CC BY 4.0). **Read in full, 16 pages**, from the publisher's PDF **supplied by the Steward on 4 October 2026** after the Cardiff repository copy returned a Cloudflare CAPTCHA; the file's metadata carries the DOI and Elsevier as creator (10,493 words extracted with pypdf; sha256 of the PDF begins `ff47d91f17166d8e`). **Every quotation below was machine-checked against the extraction and pinpointed to the journal page.** ⚠ **The appendix (A.1 to A.5) is screenshots and was not machine-readable**, so the smart-contract code could not be checked against the text's description of what is stored. ⚠ The 'real construction case study' uses data and an IFC model from the Clouds-for-Coordination project; whether the named organisations used the prototype is not stated (our reading). `date_published` is the online date."
relevance: "PC-49, AEC and BIM digital twins (Steward, 4 October). The most-cited strand of AEC provenance research uses blockchain rather than signatures; this is a representative peer-reviewed example, read to see what such a system actually anchors."
parents: []
children: []
cite_authors: "Celik, Y., Petri, I., & Barati, M."
cite_year: 2023
cite_title: "Blockchain supported BIM data provenance for construction projects"
cite_container: "Computers in Industry"
cite_volume: "144"
cite_pages: "103768"
cite_doi: "10.1016/j.compind.2022.103768"
cite_type: journal
cite_status: agent-verified
cite_provenance: external
---

# Blockchain Supported BIM Data Provenance for Construction Projects (Celik, Petri and Barati, 2023)

## Summary

**When several firms (client, architect, structural engineer, building-services engineer) work on one building information model, each needs to know who changed what, and when.** The authors propose recording those events on a blockchain through smart contracts, so the record is shared and cannot be quietly rewritten by one party. They prototype it with Ethereum contracts, using the IFC model of a UK highway bridge, and measure the transaction costs.

## Key claims (with quotes)

**1. The aim.** *"Blockchain can be used to record metadata of BIM objects such as the issuing discipline, object version and responsibility/ liability associated with the data."* (p. 1).

**2. What is recorded.** After each discipline update, *"The resulted model metadata with corresponding BIM properties are stored in Blockchain after each discipline update in the form of a tuple"* (p. 6), and the tuple shown is operation, time, model name, version, object ID and owner. **The structure shown has no field for a hash of the model or object content.** Yet Section 6.3 says *"Because the hash code of the file will be uploaded to the Blockchain system, the file activities and provenance are recorded in a provenance database."* (p. 9). ⚠ **The paper's own descriptions of what is stored disagree; the contract code is in screenshots that could not be checked.**

**3. Where it ran, and where reads come from.** Contracts were deployed on *"The Ethereum public Kovan test network"* (p. 9), a proof-of-authority test network, while the implementation notes call Ganache, a local development chain, *"a public blockchain"* and say the front end retrieves *"data provenance from the database rather than the blockchain."* (p. 9).

**4. Costs, with a unit slip.** Verification cost grows with operations, updates and actors (Tables 2 to 4, pp. 10-11). ⚠ **Gas is reported as "Used gas (wei)"**; gas is measured in gas units, and wei is a unit of ether (our addition), so the figures are labelled in the wrong unit.

**5. The conclusion overstates.** *"by documenting all aspects of the project throughout the BIM process, any data loss can be prevented, since the whole record will be permanently registered to the Blockchain system."* (p. 12). **Per Key claim 2, what is registered is event metadata, not the model; a blockchain record of events cannot prevent loss of the data the events describe** (our reading).

## Relevance to indelible

⭐⭐ **A ledger of events is not a seal on content.** The system records who did what to which object, and when; unless a content hash is anchored with each event (which the paper asserts in one place and its data structure omits in another), the chain cannot show that a given model file is the one the events refer to (our reading). **This is the central weakness to check in any blockchain provenance claim: what exactly is on the chain.** Compare [[bentley-itwin-imodelhub-changeset-ledger]], where each changeset ID is derived from its content and parent, so content and history are bound, though in a vendor-held ledger.

⭐ **Who is behind each identity.** Participants register and get a chain identity, and the operator manages users (p. 4: *"The network operator has the ability to manage the datasets and the portfolio of users to ensure reliability"*). The trust then rests on the operator's enrolment, as in every scheme in this cluster.

⭐ **Peer review did not catch the inconsistencies** (Key claims 2 to 5): a useful caution for citing blockchain-BIM literature, which a 2026 systematic review describes as fragmented (not read; search result only).

⛔ **What it is NOT evidence for.** Not evidence of a production deployment; not evidence that blockchain provenance prevents data loss; not evidence about mainnet costs.

**R-CON use (sources only).** *Shown (peer-reviewed, 2023):* a prototype recording BIM event metadata through Ethereum smart contracts on a public test network, with verification costs that grow with project size. *Do not cite* its claim that data loss can be prevented.

## Open questions

- **Whether the contracts store a content hash.** The appendix screenshots, or the authors' code, would settle it.
- **Whether the named project organisations used the prototype.** Not stated.

## Child links to follow

- Dongmin et al. (2021), *Integrated digital twin and blockchain framework to support accountable information sharing in construction projects*, Automation in Construction 127, 103688.
- Hasan, Sion & Winslett (2009), *Preventing history forgery with secure provenance*, ACM Transactions on Storage 5.
