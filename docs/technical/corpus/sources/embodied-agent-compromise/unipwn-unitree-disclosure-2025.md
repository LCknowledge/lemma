---
node: unipwn-unitree-disclosure-2025
cluster: embodied-agent-compromise
themes: [embodied-agents, threat-models, sensor-root-of-trust]
status: analyzed
title: "UniPwn (Makris and Finisterre, 20 September 2025): a hardcoded key, the literal string unitree as the handshake secret, root command injection and a wormable fleet, with the researchers abandoning private disclosure to the vendor"
author: "Andreas Makris (Bin4ry) and Kevin Finisterre (h0stile)"
url: https://github.com/Bin4ry/UniPwn/blob/main/README.md
source_type: org-site
date_published: 2025-09-20
date_captured: 2026-09-15
epistemic_status: "**Read from the researchers' own disclosure repository, which is the primary source for this finding.** ⚠ **Read through a fetcher rather than extracted locally, because it is a web-rendered Markdown file rather than a PDF.** **Given that a fetching summarizer fabricated three quotations earlier in this same session, the quotations below are treated as ATTRIBUTED TO THE README AS READ rather than as independently verified, and the technical specifics (key material, the handshake string, CVE numbers) are internally consistent with the independent survey read in the same batch.** ⛔ **The exploit code itself was NOT read, run, or copied, and nothing from it is in this repository.** ⚠ **The cluster proposal named this as prior art it had been unable to locate. It is located.**"
relevance: "Proposal D named UniPwn as unlocated prior art behind the manufacturer-backdoor claim in the Black Hat talk. It is the documented primary for the fleet-level compromise thread, and it supplies the fact that matters most to this cluster's argument: the failure is not exotic, it is an authentication design that never existed."
parents: [bt6-kinetic-prompt-injection-2026]
children: [laflamme-unitree-go2-rce-cves-2026]
cite_authors: "Makris, A., & Finisterre, K."
cite_year: 2025
cite_title: "UniPwn"
cite_publisher: "GitHub"
cite_type: webpage
cite_status: agent-verified
cite_provenance: external
---

# UniPwn

## Summary

**Disclosed 20 September 2025 by Andreas Makris and Kevin Finisterre.** **Affected, in the disclosure's words: *"Go2, G1, H1 and B2 series robots up to the latest firmware from today"*, which spans quadrupeds and humanoids.**

---

## 1. The mechanism, and its poverty is the point

**A hardcoded AES key and IV are published in the disclosure.** **Authentication is the string itself:** *"the robot checks if the decrypted packet includes the string 'unitree' as the handshake secret"*.

**From there, unsanitised input reaches a system call and executes *"with root privileges"*.**

⭐⭐ **There is no cryptographic failure here to analyse.** **A shared secret compiled into every unit, a constant string as the proof of authorisation, and command injection into a configuration field.** ⛔ **This is what "unsigned inputs" looks like in a shipping product**, and it is the practical floor beneath every sophisticated question the sensor-roots cluster asks.

---

## 2. Wormable, which changes the shape of the risk

**Verbatim:**

> An infected robot can simply scan for other Unitree robots in BLE range and automatically compromise them, creating a robot botnet that spreads without user intervention

⭐ **Compromise propagates by proximity with no operator involved.** ⚠ **Read against the survey's adversary tiers, where proximity is exactly the line between the opportunistic and the sophisticated attacker: a wormable proximity exploit promotes every infected unit into a sophisticated attacker on behalf of whoever wrote it.**

---

## 3. The prior backdoor, and the vendor relationship

**The disclosure records that Go1 series robots contained *"a backdoor"* (CVE-2025-2894), which the manufacturer characterised as *"leftover code."***

**And the researchers' stated position, verbatim:**

> Any additional security issues discovered will be disclosed publicly without prior notification to the vendor.

🚨 **That is a coordinated-disclosure relationship that has broken down, stated in public by the researchers.** ⚠ **1G has NOT read the vendor's side and this node does not adjudicate it.** ⭐ **What it records is the state of the relationship, which is itself a finding about the security posture of a fleet deployed, per the Black Hat speakers, in policing and military contexts.**

---

## 4. What this is for, and what it is not for

⭐⭐ **For `indelible.Systems` and Lemma-wide research, this is the concrete anchor under the abstract claim.** **When this corpus says machines act on bytes nothing vouches for, this is what it looks like at the bottom of the stack.**

⛔ **It says nothing about our own product's security and no artifact may imply otherwise.** ⛔ **No artifact may imply `indelible.Imagery` addresses robots.**

⚠ **And the honest limit: our anchor would not have prevented any of this.** **A content hash anchored publicly answers whether a record existed and is unchanged. It does not authenticate a BLE handshake, sanitise a config field, or stop a worm.** ⭐ **The overlap is conceptual, that both are failures of knowing where bytes came from, and conceptual overlap is not product overlap.**

## Connections

- **[[bt6-kinetic-prompt-injection-2026]]**, which cites this as prior art and demonstrates the consequences.
- **[[quadruped-robot-security-survey-2026]]**, which aggregates this alongside CVE-2025-41109 and the unauthenticated control channel.
- **[[fg-eai-terms-of-reference-2026]]**, the standards body whose mandate for these devices does not contain the word security.
- **[[laflamme-unitree-go2-rce-cves-2026]]**, a later and separate disclosure against the same vendor's Go2 (researched October 2025; CVE-2026-27509 and CVE-2026-27510): two root code-execution paths, one through the robot's unauthenticated internal message bus and one through unverified program data from the phone app. *(Link added 4 October 2026 by R1, at the Steward's direction: the Laflamme node named this one as parent and the reverse link was missing.)*
