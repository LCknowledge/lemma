---
node: secure-hardware-apple-android-aws-nitro-2026
cluster: security-architecture
themes: [hardware-tee, key-custody, threat-models]
status: analyzed
title: "What device and cloud secure hardware protects, in the makers' words: Apple's Secure Enclave (Platform Security guide, August 2026), Android's hardware-backed Keystore and StrongBox, AWS Nitro Enclaves; and checkm8, the unpatchable Boot ROM exploit for older iPhones"
author: "Apple; Android Open Source Project; Amazon Web Services; axi0mX (checkm8)"
url: https://help.apple.com/pdf/security/en_US/apple-platform-security-guide.pdf
source_type: report
date_published: "Apple Platform Security guide August 2026; Android and AWS pages current at capture; checkm8 announced September 2019"
date_captured: 2026-11-30
epistemic_status: "**Primary, each read at its defining passages:** Apple, *Apple Platform Security*, August 2026, 266 pages (sha256 prefix b52f68820c1ea891; the Secure Enclave overview, its Boot ROM and Boot Monitor); Android Open Source Project, *Hardware-backed Keystore* (cdfda94fdac8caa1; overview and version history); AWS, *What is Nitro Enclaves?* (e8fe471895975195; overview); and the ipwndfu README describing checkm8 (8197a9ae7424f551). **Known breaks of current Secure Enclaves, Android TEEs (for example Qualcomm's) or Nitro were not searched; checkm8 is the one documented break read, and it affects older devices.** The Platform Security guide was not read beyond these passages. Quotations machine-checked against the extracted texts."
relevance: "PC-65 question 3: what phone and laptop secure hardware protects, its known breaks, and the cloud enclave CoBuild named (AWS Nitro)."
parents: [qualcomm-snapdragon-c2pa-strongbox]
children: []
cite_authors: "Apple Inc."
cite_year: 2026
cite_date: "2026, August"
cite_title: "Apple platform security"
cite_publisher: "Apple Inc."
cite_url: "https://help.apple.com/pdf/security/en_US/apple-platform-security-guide.pdf"
cite_type: report
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# Device secure hardware protects keys from a compromised operating system, not data from the person using it

## Summary

**Phone and laptop secure hardware exists to keep keys safe when the main operating system is compromised.** Apple's Secure Enclave is a separate subsystem with its own immutable Boot ROM; Android's Keystore keeps key material out of user and kernel space, in a TEE or a separate secure chip (StrongBox); AWS Nitro Enclaves are isolated virtual machines with no storage, no network and no login. **None of them keeps data unreadable once it is shown to the user**, and their protection is of keys and of the code that uses them. **Breaks exist**: checkm8 is a permanent, unpatchable exploit in the Boot ROM of hundreds of millions of older iPhones; Apple designs its boot so that even a flaw in the Secure Enclave's Boot ROM does not expose operating-system-bound keys.

## Key claims (with quotes)

**1. Apple's Secure Enclave.** *"The Secure Enclave is isolated from the main processor to provide an extra layer of security and is designed to keep sensitive user data secure even when the Application Processor kernel becomes compromised."* *"the Secure Enclave Boot ROM is immutable code that establishes the hardware root of trust for the Secure Enclave."*

**2. Apple plans for a flawed Boot ROM.** The Boot Monitor's running hash *"is designed to avoid bypassing operating system keybinding even with a vulnerability in the Secure Enclave Boot ROM."*

**3. Android's Keystore.** A TEE *"offers an opportunity for Android devices to provide hardware-backed, strong security services"*. *"To keep private key material secure, HAL implementations don't perform any sensitive operations in user space, or even in kernel space."* Later versions add *"Support for embedded Secure Elements"* and *"Support for keys that are only usable when the device is unlocked"*.

**4. AWS Nitro Enclaves.** *"They have no persistent storage, interactive access, or external networking. Users cannot SSH into an enclave, and the data and applications inside the enclave cannot be accessed by the processes, applications, or users (root or admin) of the parent instance."*

**5. checkm8.** *"permanent unpatchable bootrom exploit for hundreds of millions of iOS devices"*; it *"allows dumping SecureROM, decrypting keybags for iOS firmware, and demoting device for JTAG"*.

## Relevance to indelible

- **On a member's phone, secure hardware is the right home for the member's own keys** (passkeys, signing keys: [[sui-key-schemes-multisig-zklogin-passkeys-2026]]). It does not stop the member, or malware running as the member, from reading data the app displays.
- **Older devices carry unpatchable flaws** (claim 5); a design that relies on device attestation must decide which devices it accepts.
- **Nitro removes the operator's login and network paths** (claim 4), but whether it shares the memory-bus weakness of Intel and AMD TEEs ([[tee-memory-interposer-attacks-2025-2026]]) was not established; Nitro's protection is AWS's own hardware and hypervisor, so AWS remains trusted.

## Open questions

- Documented breaks of current Secure Enclaves and of Android TEEs and StrongBox chips.
- Nitro's protection against physical attack.
