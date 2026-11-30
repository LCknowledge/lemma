---
node: umbral-threshold-proxy-re-encryption-2018
cluster: security-architecture
themes: [key-custody, consent, privacy]
status: analyzed
title: "Nuñez, Umbral: a threshold proxy re-encryption scheme (NuCypher, 2018): delegating decryption of data already encrypted, through t of N semi-trusted proxies that never see the data, on elliptic curve secp256k1"
author: "Nuñez, D. (NuCypher Inc. and NICS Lab, University of Malaga)"
url: https://raw.githubusercontent.com/nucypher/umbral-doc/master/umbral-doc.pdf
source_type: paper
date_published: "PDF created 5 May 2018 (file metadata; the document itself carries no date)"
date_captured: 2026-11-30
epistemic_status: "**Primary: the Umbral technical document, 8 pages, from NuCypher's umbral-doc repository (sha256 prefix 1d60a7279767f84d); read at the abstract, introduction and the section on the choice of curve; the construction and proofs were not checked.** The year is from the PDF's creation date. **The state of NuCypher's successor (the Threshold Network and its TACo service) was not read**; the pyUmbral and umbral-pre libraries were seen in search results only. Quotations machine-checked against the extracted text."
relevance: "PC-65 question 3: proxy re-encryption as a way to share encrypted data with a new reader without decrypting it; who must be trusted and its post-quantum status."
parents: []
children: []
cite_authors: "Nuñez, D."
cite_year: 2018
cite_title: "Umbral: A threshold proxy re-encryption scheme"
cite_publisher: "NuCypher"
cite_url: "https://raw.githubusercontent.com/nucypher/umbral-doc/master/umbral-doc.pdf"
cite_type: report
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Umbral: proxies turn Alice's ciphertext into Bob's without ever reading it

## Summary

**Proxy re-encryption lets a data owner grant a new reader access to data already encrypted, without decrypting it and without handing over her key.** In Umbral, the owner gives key fragments to N proxies; **when at least t of them re-encrypt, the reader can combine their outputs and decrypt**; fewer than t learn nothing about the data. The scheme is **verifiable** (a proxy that cheats can be caught), **unidirectional** and **non-interactive**. **It runs on the elliptic curve secp256k1, so it is not post-quantum.** Trust: fewer than t proxies colluding, and the reader once access is granted.

## Key claims (with quotes)

**1. What it does.** *"With Umbral, Alice (which in the generic name for data owners in NuCypher KMS) can delegate decryption rights to Bob for any ciphertext intended to her, through a re-encryption process performed by a set of N semi-trusted proxies."* *"When at least t of these proxies (out of N ) participate by performing re-encryption, Bob is able to combine these independent re-encryptions and decrypt the original message using his private key."*

**2. The intermediaries never see the keys.** NuCypher KMS *"uses proxy re-encryption to delegate decryption rights, enabling this way the private sharing of data between arbitrary numbers of participants in public consensus networks, without revealing data keys to intermediary entities."*

**3. Its properties.** Improvements over BBS98 *"to make it non-interactive, unidirectional, and most importantly, veriﬁable with respect to re-encryption."* *"the threshold functionality of Umbral reuses ideas from Shamir’s Secret Sharing"*.

**4. The curve.** *"We provide a reference implementation in Python calledpyUmbral [5], instantiated over elliptic"* curve secp256k1 (the source's own spacing).

## Relevance to indelible

- **Proxy re-encryption fits "grant a new licensee access to a record already stored encrypted"**: the record need not be re-uploaded, and no proxy reads it. **Revocation stops future re-encryptions only**; a reader who has decrypted keeps the plaintext, the same limit Seal has ([[seal-sui-access-policy-encryption-2026]]).
- **Trust is a threshold of proxies**, like Seal's key servers; the difference is that Seal checks an onchain policy at each release, where Umbral's owner issues each grant herself.
- **Not post-quantum** (claim 4): secp256k1 falls to a quantum computer as ECDSA does ([[nist-ir-8547-final-pqc-transition-2026]]). Lattice-based proxy re-encryption exists in the research literature; none was read here.

## Open questions

- Whether the Threshold Network's TACo is in production use and on what curve.
- Any lattice-based proxy re-encryption ready for use.
