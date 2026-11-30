---
node: fincen-cvc-guidance-fin-2019-g001
cluster: consent-and-contribution
themes: [regulatory, key-custody]
status: analyzed
title: "FinCEN's 2019 guidance on convertible virtual currency (FIN-2019-G001): who is a money transmitter, judged by facts and not labels, with the rules for wallets, multisignature providers, payment processors and decentralized applications"
author: "Financial Crimes Enforcement Network (US Treasury)"
url: https://www.fincen.gov/system/files/2019-05/FinCEN%20Guidance%20CVC%20FINAL%20508.pdf
source_type: guidance
date_published: 2019-05-09
date_captured: 2026-11-28
epistemic_status: "**Primary: FinCEN Guidance FIN-2019-G001, 9 May 2019, 30 pages, fetched from fincen.gov (sha256 prefix 7f4ffebd7d86d940; the older /sites/default/ path returned 404).** **Read in full: the introduction, sections 1 (key concepts), 2 (general application, the exemptions and the obligations of money transmitters), 3 (application to convertible virtual currency), 4.2 (wallets, including multisignature providers), 4.4 (decentralized applications), 4.6 (payment processors), 5.2.2 and 5.2.3 (the status of an application's developer and users) and 5.3 (creators of a currency).** Skimmed or not read: 4.1, 4.3, 4.5, 4.7, 5.1, 5.2.1, 5.4 and 6, which cover business models CoBuild does not plan (peer-to-peer exchangers, kiosks, anonymity-enhanced currencies, casinos, trading platforms, fundraising, mining pools). **Whether FinCEN has revised or superseded this guidance since 2019 was not checked; the GENIUS Act of 2025 ([[genius-act-payment-stablecoins-2025]]) changes the law for stablecoin issuers after it.** **This is R1's reading of regulatory guidance, not legal advice; the three applications at the end are questions for counsel.** Quotations machine-checked against the extracted text."
relevance: "PC-65 question 1 (payments without a percentage to a third party): how FIN-2019-G001 applies to an organization paying from its own stablecoin holdings, a Hub that instructs members' own providers, and a contract that splits a licensee's payment."
parents: [money-transmission-montana-federal-2026]
children: []
cite_authors: "Financial Crimes Enforcement Network"
cite_year: 2019
cite_date: "2019, May 9"
cite_title: "Application of FinCEN's regulations to certain business models involving convertible virtual currencies (FIN-2019-G001)"
cite_publisher: "U.S. Department of the Treasury"
cite_identifier: "FIN-2019-G001"
cite_url: "https://www.fincen.gov/system/files/2019-05/FinCEN%20Guidance%20CVC%20FINAL%20508.pdf"
cite_type: report
cite_archived: "unavailable: the Wayback Machine is unusable for readers (Steward, 4 October 2026)"
cite_status: agent-verified
cite_provenance: external
---

# FinCEN's 2019 guidance: a money transmitter is whoever accepts value and moves it on, whatever the technology, the label or the profit motive

## Summary

**FIN-2019-G001 adds no new rules; it applies the existing money transmitter definition to virtual currency business models.** Its test is facts, not labels: whoever accepts value from one person and transmits it to another is a money transmitter, **whether a nonprofit or not, and whether it acts through software or a person**. **Users who spend their own currency on goods and services are not transmitters, and neither are owners of unhosted wallets.** **A wallet provider's status turns on four criteria, of which the decisive one is whether it has "total independent control over the value"**: a provider that only adds a second key to an owner's wallet is not a transmitter; one that holds the value is. **Payment processors working in virtual currency do not qualify for the payment-processor exemption**, and **decentralized applications that accept and transmit value bring their owners and operators into the definition.** Transmitters must register within 180 days, run an anti-money-laundering program, and follow the travel rule from $3,000.

## Key claims (with quotes)

**1. Nothing new, only consolidated.** *"This guidance does not establish any new regulatory expectations or requirements."*

**2. Facts, not labels.** *"Whether a person is a money transmitter under FinCEN’s regulations is a matter of facts and circumstances."* *"The label, however, will not determine the regulatory application."*

**3. Nonprofit status and software do not matter.** *"whether a person is an MSB will not depend on whether the person: (a) is a natural person or legal entity; (b) is licensed as a business by any state; (c) has employees or other natural persons acting as agents; (d) operates at a brick-and-mortar branch, or through mechanical or software agents or agencies; or (e) is a for profit or nonprofit service."*

**3a. Value that substitutes for currency has no fixed scope.** *"FinCEN’s regulation does not limit or qualify the scope of the term “value that substitutes for currency.”"* It covers *"something that the parties to a transaction recognize has value that is equivalent to or can substitute for currency."*

**4. Conditional transmission is still transmission.** *"a person will qualify as a money transmitter if that person accepts value with the intent of transmitting it only under certain conditions."*

**5. The exemptions, read strictly.** A person is not a money transmitter if it only *"provides the delivery, communication, or network access services used by a money transmitter to support money transmission services"*, or only *"accepts and transmits funds only integral to the sale of goods or the provision of services, other than money transmission services, by the person who is accepting and transmitting the funds."* *"FinCEN interprets these exemptions strictly."*

**6. Users are not transmitters.** Under the 2013 guidance it restates, *"exchangers and administrators generally qualify as money transmitters under the BSA, while users do not."*

**7. The four criteria for anyone between an owner and the value.** *"(a) who owns the value; (b) where the value is stored; (c) whether the owner interacts directly with the payment system where the CVC runs; and, (d) whether the person acting as intermediary has total independent control over the value."*

**8. Unhosted wallets.** *"In so far as the person conducting a transaction through the unhosted wallet is doing so to purchase goods or services on the user’s own behalf, they are not a money transmitter."*

**9. Multisignature providers.** A provider that only adds a second key *"is not a money transmitter because it does not accept and transmit value."* Combining that service with a hosted wallet, or holding *"total independent control of the value"*, makes the provider a money transmitter *"regardless of the label the person applies to itself or its activities."*

**10. Virtual currency payment processors are not exempt.** *"CVC payment processors fall within the definition of a money transmitter and are not eligible for the payment processor exemption because they do not satisfy all the required conditions for the exemption."* The exemption requires operating *"through clearance and settlement systems that admit only BSA-regulated financial institutions"*.

**11. Decentralized applications.** The rule for kiosks *"applies to DApps that accept and transmit value, regardless of whether they operate for profit. Accordingly, when DApps perform money transmission, the definition of money transmitter will apply to the DApp, the owners/operators of the DApp, or both."* A developer *"is not a money transmitter for the mere act of creating the application"*, but is one if it *"uses or deploys it to engage in money transmission"*.

**12. What a transmitter must do.** *"any non-exempt person engaged in money transmission must register with FinCEN within 180 days of starting to engage in money transmission."* Under the travel rule, *"a transmittal of funds of $3,000 or more (or its equivalent in CVC) may trigger certain requirements"*.

## Relevance to indelible

**R1's reading of CoBuild's three cases** (each is a question for counsel, and none is advice):

- **An organization paying from its own stablecoin holdings.** Paying its own funds for work or goods is a user's act (claims 6 and 8): no value is accepted from one person to be moved to another. **The risk enters if the holdings are other people's money held for them**, which is the account basis the guidance treats as transmission, or if the organization exchanges currency for members. Payments that are neither for goods nor services (returns, gifts) are not addressed by the guidance; the definition still turns on acceptance and transmission (claim 2).
- **A Hub that instructs members' own providers.** Measured by claim 7, a Hub that never holds the value, never keeps it in its own accounts and never has total independent control is closer to the multisignature provider that is not a transmitter (claim 9), or to the communications exemption (claim 5), than to a hosted wallet. **Open Payments' design fits this shape** ([[interledger-open-payments-rafiki-2026]]): the member's regulated provider executes the payment. **The exemption is read strictly** (claim 5), so a Hub that holds keys able to move members' funds alone would lose it.
- **A contract that splits a licensee's payment between contributors and named organizations.** If a contract or the Hub accepts the licensee's payment and routes shares onward, that is acceptance and transmission, and claim 11 puts the operator inside the definition whether or not it is a smart contract or for profit. **Two shapes appear to stay outside it:** the licensor of record receives the payment as its own revenue for its own license and pays contributors from its own funds (claims 5 and 6); or the licensee pays each named recipient directly from its own provider, with the Hub only computing the split. Which one fits a cooperative's patent commons is for counsel.

## Open questions

- Whether FinCEN has issued later guidance, rulings or rules that change these interpretations (including the 2020 proposal on unhosted wallet transactions), unread.
- How the GENIUS Act's regime for stablecoin issuers and digital asset service providers interacts with this guidance.
- State money transmitter laws where members live (Montana licenses none: [[money-transmission-montana-federal-2026]]).

## Child links to follow

- FinCEN, FIN-2013-G001, *Application of FinCEN's Regulations to Persons Administering, Exchanging, or Using Virtual Currencies* (18 March 2013).
- FinCEN, FIN-2014-R012, the ruling on a virtual currency payment system (27 October 2014), behind claim 10.
