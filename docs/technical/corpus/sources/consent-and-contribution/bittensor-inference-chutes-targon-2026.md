---
node: bittensor-inference-chutes-targon-2026
cluster: consent-and-contribution
themes: [decentralized-substrate, hardware-tee, privacy]
status: analyzed
title: "Running a model on Bittensor: Chutes (SN64) and Targon (SN4), from their own READMEs"
author: "Chutes (Rayon Labs); Manifold Labs"
url: https://github.com/chutesai/chutes
source_type: org-site
date_published: 2026
date_captured: 2026-11-23
epistemic_status: "**Primary: the READMEs of `chutesai/chutes` (sha256 prefix 9e625bc9be2ae23b), `chutesai/chutes-api` and `manifold-inc/targon` (3d27a420f8f1eb8b), fetched from GitHub's main branches 23 November 2026, read in full.** **No code was read**, and the attestation flows were not traced: Targon's security features are its own claims. The subnets' places on the network come from the PC-62 register (`corpus/syntheses/PC62_BITTENSOR_SUBNET_REGISTER.md`). Quotations machine-checked against the extracted texts."
relevance: "PC-64 area K and deliverable 9, at the Steward's question (23 November 2026): whether a Bittensor subnet could run the Hub's assistant, and what that means for members' consent."
parents: [bittensor-top-emission-subnets-2026]
children: []
cite_authors: "Chutes"
cite_year: 2026
cite_title: "chutes [README]"
cite_container: "GitHub"
cite_url: "https://github.com/chutesai/chutes"
cite_type: webpage
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Running a model on Bittensor: Chutes and Targon

## Summary

**Two of the network's largest subnets sell AI compute.**
- **Chutes (SN64, second by emission on the register)** runs deployed models serverlessly **on miners' hardware**, and checks that miners' GPUs are what they claim. **Its README makes no claim that a miner cannot see the data it processes.**
- **Targon (SN4)** describes itself as a confidential AI cloud: **GPU trusted execution environments, memory encryption and remote attestation**, so that an attested enclave, not the miner, sees the data. **That is Targon's claim, not a tested property.**

## Key claims (with quotes)

**1. Chutes runs code on miners' machines.** A function decorated as a cord *"becomes a function that runs within the chute, i.e. not locally - it's executed on the miners' hardware."*

**2. Chutes checks hardware, not confidentiality.** *"GraVal is the graphics card validation library used to help ensure the GPUs that miners claim to be running are authentic/correct."* It *"runs as middleware within the chute to decrypt traffic from the validator"*.

**3. Chutes' deployments are private by default, in the sense of access.** *"For any user-deployed chutes, the chutes are private, but they can be shared."*

**4. Targon claims confidential compute.** *"Targon: The Confidential Decentralized AI Cloud"*. Features: *"Hardware-enforced memory encryption and protection"*, *"GPU TEE (Trusted Execution Environment) for isolated execution"*, *"Remote attestation for verifiable computation"*; implementation through *"NVIDIA Confidential Compute integration OR"* PPCIE.

**5. Targon's terms bind users.** *"By downloading and running this software, you implicitly agree to these terms and conditions."*

## Relevance to indelible

- **Yes, a Bittensor subnet could run the Hub's assistant**, and it would make the frontier open models usable without buying data-center hardware ([[open-weights-models-survey-2026]]). **The question is who sees members' data.**
- **On Chutes as its README describes it, a miner runs the model and so can see each request** (claims 1 and 2). That is a third party processing members' personal data. **Under deliverable 1, it is a use each member must consent to, naming who will process it**, as the GDPR's guidance asks (all relying parties named, [[edpb-guidelines-consent-gdpr-2020]]). Miners are anonymous and changing, which makes that consent hard to make informed. R1's reading.
- **Targon's confidential compute, if it holds, is the form that fits**: an attested enclave processes the request and the miner cannot read it. **Before relying on it, the attestation flow must be read and tested** (the register's own follow-up), and CoBuild would still name Targon as a processor. **Attestation proves which code ran in which hardware; it does not make the operator's terms or the enclave vendor trustworthy by itself** (the same limit as SCITT's trusted issuer, [[ietf-scitt-rfc9943]]).
- **Verified-inference subnets prove a different thing.** SN53, SN92 and SN96 check which model produced an answer (PC-62 trust test). **That is integrity, not confidentiality**; it does not keep data private.
- **R1's reading for the Hub:** keep members' personal data on a purpose-sized model the organization runs itself; **use a subnet only for work with no personal data in it**, or, after the attestation flow is verified, through a confidential subnet named in members' consent. **That also keeps the Hub's guarantees independent of any one network**, as the model-agnostic design intends.
- **This joins PC-62's finding from the other side**: no subnet authenticates its inputs from the world; here the question is whether a subnet can be trusted with the inputs it is given.

## Open questions

- Targon's attestation flow and docs (validator, miner, CLI), and whether its enclaves exclude the miner in practice.
- Chutes' own terms on data retention, and whether it offers TEE-backed deployments (not stated in the READMEs read).
- Pricing on both, against running locally.
