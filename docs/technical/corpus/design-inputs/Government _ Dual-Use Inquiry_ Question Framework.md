# Government / Dual-Use Inquiry: Question Framework

**Document Type:** Preparatory Analysis — Phase 1 (Questions Only)
**Date:** April 26, 2026
**Prepared by:** Coordination Hub (Manus)
**Status:** Draft — for C.I.C. review, addition, and approval before analysis begins
**Purpose:** Establish the complete question set that will structure the deep analysis and meeting preparation for the government/dual-use inquiry received from a private capital firm.

---

## The Inquiry (Verbatim)

> "We'd be interested to learn about your go to market strategy and whether selling to the government would be of interest, i.e. a creating 'dual-use' product that would be relevant to government/military entities in addition to commercial customers. We've done extensive technology assessment work for federal entities, including identity verification tools from TSA and others. We think your technology may be relevant to law enforcement and agencies like DHS. You can use this calendar link to schedule time with our team to discuss further and for us to learn more about your technology."

---

## How to Use This Document

This document is the foundation for the analysis phase, which begins only after the C.I.C. has reviewed, added to, and approved this question set. The questions are organized into nine domains. Each domain addresses a different dimension of the inquiry — from understanding who these people are, to examining what the technology could be used for, to protecting the organization's values and the C.I.C.'s personal position in the room.

**Add questions. Remove questions. Reorder them. This is your question set, not mine.**

---

## Domain 1: Understanding the Counterparty

These questions are about understanding who sent the inquiry, what they actually do, and what their interests and values are — before any meeting occurs.

**On their identity and work:**

1. What is the full name, background, and track record of this private capital firm?

2. What specific federal entities have they done "technology assessment work" for, and in what capacity?

3. What does "technology assessment work" mean in practice — are they evaluators, brokers, integrators, or investors?

4. What is their relationship to TSA, DHS, and law enforcement — are they contractors, advisors, or something else?

5. Do they have a financial stake in the outcome of the technologies they assess, or are they purely advisory?

6. Who are the specific individuals who would attend the meeting, and what are their professional backgrounds?

7. What is their investment thesis — what kinds of companies do they fund, and what do those companies become?

8. Have any of their portfolio companies been involved in civil liberties controversies, surveillance technology, or government overreach cases?

9. What is the firm's ownership structure — are they independently held, or do they have institutional backers with their own interests in government technology markets?

10. Have they worked with any companies that were later acquired by defense contractors, intelligence agencies, or government-adjacent entities? What happened to those companies' original missions?

**On their values and motivations:**

11. What does "impact" mean to them specifically — how do they define and measure it?

12. What is their stated position on privacy, civil liberties, and the ethical use of surveillance technology?

13. Have they ever declined to work with a government agency or military entity on ethical grounds? If so, why?

14. What is their personal motivation for reaching out — is this a financial opportunity, a genuine belief in the mission, or something else?

15. Why did they reach out now, at this specific moment in indelible.Blob's development — what triggered the inquiry?

16. Are they acting as a principal (investing their own capital) or as an agent (connecting indelible.Blob to a third party who is the actual buyer or funder)?

---

## Domain 2: Understanding the Use Case They Are Envisioning

These questions are about understanding what they actually want to do with indelible.Blob — not what they say they want to do, but what the technology would enable in practice.

**On the specific applications:**

17. When they say "law enforcement," what specific use cases are they imagining — evidence documentation, surveillance, identity verification, something else?

18. When they say "DHS," what specific functions are they imagining — border security, immigration enforcement, counterterrorism, something else?

19. What does "dual-use" mean to them in practice — the same product sold to two different customer types, or a modified version of the product for government use?

20. Are they envisioning indelible.Blob as a tool for the government to use to document its own actions, or as a tool for the government to use to document the actions of others?

21. What would the data flow look like in their envisioned use case — who captures, who stores, who has access, who can revoke access?

22. In their vision, does the subject of a capture have any rights over that capture — the right to know it was taken, the right to contest it, the right to have it deleted?

23. Are they imagining a deployment where government agents are the capture operators, or where the government is the consumer of captures made by civilians?

24. What is the end state they are imagining — a procurement contract, a pilot program, a technology licensing agreement, or an investment with a government go-to-market component?

25. Have they already had conversations with specific agencies about indelible.Blob, or is this inquiry happening before any agency engagement?

**On the technology specifically:**

26. Do they understand that TEEPIN attestation proves device authenticity and capture integrity, but does not prove the identity of the subject of a capture?

27. Do they understand that Walrus storage is decentralized and censorship-resistant — meaning no single party, including a government, can delete a stored capture?

28. Do they understand that Seal encryption gives the creator control over who can decrypt a capture — meaning a government could not access encrypted captures without the creator's key?

29. Are they operating on a surface-level understanding of what the technology does, or have they done genuine technical due diligence?

30. Do they understand that the on-chain metadata record is immutable and public — meaning any capture recorded on-chain is permanently visible to anyone, including future administrations, oversight bodies, or adversarial parties?

---

## Domain 3: Constitutional Alignment Analysis

These questions are about whether any government use case is compatible with indelible.Blob's Constitution and values — and where the hard lines are.

**On the five values:**

31. Does the proposed use case serve the simple representation of reality, or does it serve a particular party's version of reality?

32. Does the proposed use case strengthen decentralization and censorship resistance, or does it create a centralized point of control over verified media?

33. Does the proposed use case build community and genuine relationships, or does it extract value from people who have no say in how their data is used?

34. Does the proposed use case protect privacy and refuse surveillance, or does it enable surveillance of individuals without their knowledge or consent?

35. Does the proposed use case operate with transparency and accountability, or does it operate in secrecy with no public oversight?

**On the specific constitutional risks:**

36. Could indelible.Blob be used to build a database of verified captures of individuals without their consent?

37. Could indelible.Blob be used to track the movements of individuals over time by correlating GPS metadata across captures?

38. Could indelible.Blob be used to identify individuals in captures using facial recognition or other biometric analysis applied to the verified media?

39. Could indelible.Blob be used to suppress or discredit legitimate verified captures — for example, by a government agency claiming that a verified capture of police misconduct was tampered with?

40. Could indelible.Blob be used to create a chilling effect on journalism, protest, or whistleblowing by making it easier for governments to identify and prosecute individuals who document government actions?

41. Could indelible.Blob be used to create a two-tiered verification system — where government-captured media is treated as authoritative and civilian-captured media is treated as suspect?

42. Could the existence of a government-grade version of indelible.Blob undermine the credibility of the civilian version, by creating public confusion about which captures are "official" and which are not?

---

## Domain 4: Technical Abuse Resistance Analysis

These questions are about whether the system's design itself prevents the most dangerous misuse scenarios — and where the design may need to be strengthened.

**On what the system can and cannot do:**

43. Does the current architecture allow any party to access a capture without the creator's explicit permission?

44. Does the current architecture allow any party to delete a capture from Walrus storage?

45. Does the current architecture allow any party to modify the on-chain metadata record of a capture?

46. Does the current architecture allow any party to identify the creator of a capture without the creator's consent?

47. Does the current architecture allow any party to correlate captures across creators to build surveillance profiles?

48. Does Seal encryption, when active, prevent any party — including the indelible.Blob organization itself — from accessing the content of a capture?

49. Does the current architecture expose any metadata — device ID, wallet address, GPS coordinates, timestamp — that could be used to identify or locate a creator even if the capture content itself is encrypted?

50. Is the zkLogin identity layer truly unlinkable across sessions, or is there a correlation vector that a sophisticated state actor could exploit?

**On what could be built on top of the system:**

51. Could a government agency build a secondary system that ingests indelible.Blob verification data and uses it for surveillance purposes that the protocol itself does not enable?

52. Could a government agency use the public verification portal to build a searchable database of verified captures by location, time, or device?

53. Could a government agency use the Enterprise API to automate bulk verification queries in ways that enable surveillance at scale?

54. What technical controls, if any, would prevent a government customer from using the API in ways that violate the Constitution?

55. If a government agency subpoenaed the indelible.Blob organization for data about a specific creator or capture, what data could the organization actually produce — and what would be technically impossible to produce even under legal compulsion?

56. Could a government agency use the on-chain provenance record to retroactively build a timeline of a specific creator's activity, even without accessing the capture content?

**On the design changes that may be needed:**

57. Are there architectural decisions that should be made now — before any government engagement — to make the system more resistant to the abuse scenarios identified above?

58. Should the Seal encryption layer be mandatory (not optional) for certain capture types or user segments?

59. Should the Enterprise API include rate limiting, use-case restrictions, or audit logging that would make surveillance-scale use detectable and preventable?

60. Should the on-chain metadata schema be redesigned to minimize the amount of correlatable data exposed in the public record?

61. Is there a technical mechanism by which indelible.Blob could enforce its values at the protocol level — making certain uses architecturally impossible rather than merely prohibited by policy?

---

## Domain 5: Business and Legal Risk Analysis

These questions are about the organizational, financial, and legal risks of engaging with government customers.

**On the business risks:**

62. What happens to indelible.Blob's reputation with its core user base (journalists, creators, independent professionals) if it becomes known as a government contractor?

63. What happens to the grant funding pipeline (Knight Foundation, MacArthur, Mozilla) if indelible.Blob is perceived as a surveillance tool?

64. What happens to the C2PA partnership and the broader content authenticity ecosystem if indelible.Blob is associated with government surveillance?

65. What happens to the Solana Mobile relationship and the dApp Store listing if indelible.Blob is perceived as a government tool?

66. What is the reputational risk if a government customer misuses the technology and the misuse becomes public?

67. What is the reputational risk in the inverse scenario — if indelible.Blob declines government engagement and that decision becomes public? Is there a community of users for whom that refusal would be a positive signal?

**On the legal risks:**

68. What legal obligations would indelible.Blob take on by entering a government contract — ITAR, FISMA, FedRAMP, export controls?

69. What happens to the decentralized architecture if a government contract requires data to be stored on government-controlled infrastructure?

70. What happens to the open-source components of the stack if a government contract requires proprietary modifications or security restrictions?

71. What happens to the Creator-Directed Allocation research instrument if government use creates data that cannot be included in academic publications?

72. What is the legal exposure if a government customer uses indelible.Blob to document an action that is later found to violate civil rights?

73. Under what legal theory could indelible.Blob be held liable for how a government customer uses the technology — and what contractual protections would be required to limit that exposure?

74. What are the implications of the Stored Communications Act, the Electronic Communications Privacy Act, or other federal statutes for the organization's obligations if it receives a government subpoena for capture data?

75. If indelible.Blob operates across multiple jurisdictions (Sui, Walrus, Solana — all global infrastructure), which country's laws govern a government data request, and what happens when those laws conflict?

**On the financial risks:**

76. Government contracts are typically slow to close and require significant compliance overhead. What is the opportunity cost of pursuing government customers versus commercial customers?

77. Government contracts can be cancelled, modified, or weaponized by changes in administration. What is the dependency risk of government revenue?

78. If government revenue becomes a significant percentage of total revenue, does it create a financial incentive that could compromise the organization's values over time?

79. What is the cost of achieving the compliance certifications (FedRAMP, FISMA, etc.) that a serious government contract would require — and is that cost recoverable within a realistic contract value?

---

## Domain 6: The Regulatory and Policy Landscape

These questions are about the external environment that shapes what government engagement means in practice — the laws, regulations, and political dynamics that determine what is possible and what is dangerous.

**On the current regulatory environment:**

80. What is the current state of federal law and regulation governing the use of AI-generated and AI-verified media by law enforcement and intelligence agencies?

81. What is the current state of federal procurement policy for blockchain-based technologies — is there a pathway for a Sui/Walrus-based system to be procured by a federal agency, or are there structural barriers?

82. What is DHS's current posture on decentralized storage and blockchain-based provenance — are they actively exploring these technologies, or is this firm operating ahead of the agencies they claim to advise?

83. What is the current state of litigation and legislative activity around government use of facial recognition, location tracking, and other surveillance technologies that could be combined with indelible.Blob?

84. How does the current political environment — specifically the administration's posture on immigration enforcement, civil liberties, and government surveillance — affect the risk calculus of engaging with DHS-adjacent capital?

**On the policy opportunity:**

85. Is there a version of government engagement that is purely defensive — for example, working with oversight bodies, inspectors general, or civil liberties organizations within government to use indelible.Blob to document government actions rather than citizen actions?

86. Is there a legislative or regulatory pathway through which indelible.Blob could influence how verified media is treated as evidence in federal proceedings — without becoming a government contractor?

87. What is the relationship between indelible.Blob's C2PA positioning and any federal standards bodies that are developing standards for content authenticity — and is there a policy engagement pathway there that is distinct from the procurement pathway?

---

## Domain 7: The Ecosystem and Stakeholder Impact

These questions are about how this decision affects the people and organizations that indelible.Blob has relationships with — and the people it is ultimately built to serve.

**On the communities indelible.Blob serves:**

88. How would the journalists, activists, and whistleblowers who are indelible.Blob's most important potential users respond to the knowledge that the same tool they use to document government misconduct is also used by the government?

89. How would the independent insurance adjusters, legal professionals, and creators on the waitlist respond to the knowledge that indelible.Blob has a government contract?

90. Are there specific communities — undocumented immigrants, political dissidents, activists in high-surveillance environments — for whom the existence of a government version of indelible.Blob would make the civilian version feel unsafe to use?

91. What is the obligation to those communities, and how does it weigh against the potential benefits of government engagement?

**On the broader ecosystem:**

92. How would the Solana and Sui ecosystems respond to indelible.Blob becoming a government contractor — would it strengthen or weaken the project's standing in those communities?

93. How would the content authenticity ecosystem (C2PA, Adobe, major platforms) respond — would government engagement strengthen indelible.Blob's credibility as a standards body participant, or undermine it?

94. Are there other decentralized media authenticity projects that have navigated this question — and what can be learned from how they handled it?

---

## Domain 8: Personal Preparation for the C.I.C.

These questions are about preparing the C.I.C. personally for the meeting — emotionally, intellectually, and strategically.

**On emotional regulation:**

95. What are the specific scenarios in this meeting that are most likely to create pressure, discomfort, or the urge to defer or agree prematurely?

96. What does it feel like in your body when you are being steamrolled, and what is your plan for recognizing and responding to that feeling in real time?

97. What is your personal relationship to authority, institutional power, and the kind of credentialed confidence that government-adjacent capital firms often project?

98. What does it mean to you to "think the best of people" in a context where the stakes of being wrong are high?

99. What is the difference between genuine curiosity about their perspective and the kind of open-endedness that leaves you vulnerable to being moved off your ground?

**On driving the conversation:**

100. What are the three things you most want to learn about this firm by the end of the first meeting?

101. What are the three things you most want them to understand about indelible.Blob by the end of the first meeting?

102. What questions can you ask that redirect their pointed questions about technology or financial arrangements into revealing answers about their values and purposes?

103. What is your response if they ask you to sign an NDA before the meeting?

104. What is your response if they ask for a technical deep-dive on the architecture before you have completed the abuse resistance analysis?

105. What is your response if they make a financial offer in the first meeting?

106. What is your exit condition — what would cause you to end the meeting early or decline a second meeting?

107. What is your response if they invoke urgency — "we have a window with this agency right now" — to pressure a faster decision?

108. What is your response if they reframe the mission in a way that sounds aligned but subtly shifts the values — for example, "you want to fight misinformation, and so does DHS"?

**On knowing your ground:**

109. What are the three things about indelible.Blob's design that you are most confident cannot be weaponized against the people it is meant to serve?

110. What are the three things about indelible.Blob's design that you are least certain about — where you need more technical clarity before you can speak confidently?

111. What is the one-sentence answer to the question "How do you ensure your technology cannot be used for surveillance?"

112. What is the one-sentence answer to the question "Would you be willing to modify the architecture to meet government security requirements?"

113. What is the one-sentence answer to the question "What would it take for you to walk away from a government contract?"

114. What is the one-sentence answer to the question "Why wouldn't you want to help law enforcement catch criminals?"

---

## Domain 9: The Broader Strategic Question

These questions are about the larger implications of this inquiry for the organization's identity and direction.

**On what kind of organization indelible.Blob is:**

115. Is indelible.Blob a protocol (neutral infrastructure that anyone can use) or a product (a tool designed for specific users with specific values)?

116. If it is a protocol, does that mean the organization has no responsibility for how it is used?

117. If it is a product, does that mean the organization has the right — and the obligation — to refuse certain customers?

118. What is the difference between indelible.Blob being used by a government to document its own actions (accountability) versus being used by a government to document the actions of its citizens (surveillance)?

119. Is there a version of government engagement that strengthens the mission — for example, partnering with government agencies that are themselves trying to hold other government actors accountable?

120. What is the relationship between "serving all people regardless of geography" (a stated value) and refusing to serve a government that claims to act on behalf of its people?

**On the precedent this sets:**

121. If indelible.Blob takes a government contract, what precedent does that set for future decisions about who the organization will and will not serve?

122. If indelible.Blob declines all government engagement, what does that mean for the organization's ability to influence policy and shape how the technology is regulated?

123. What would the organization's core users (journalists, independent adjusters, creators) think if they knew indelible.Blob was also serving DHS?

124. What would the organization's grant funders (Knight Foundation, MacArthur) think if indelible.Blob was also serving DHS?

125. What is the version of this story that, ten years from now, you would be proud to tell?

126. What is the version of this story that, ten years from now, you would be ashamed of — and how do you ensure you are not currently on that path?

127. If the technology is eventually used in a way that causes demonstrable harm to a vulnerable person or community, what is the organization's responsibility — and what would you want to have done differently at this decision point?

---

## Next Steps

This question framework is a draft. The C.I.C. should:

1. **Review and add questions** — particularly in Domain 8 (personal preparation), where only the C.I.C. knows what emotional and interpersonal dynamics are most relevant.
2. **Remove or deprioritize questions** that are not relevant or that can be addressed in a later phase.
3. **Approve the final question set** before the analysis phase begins.

Once the question set is approved, the analysis phase will work through each domain systematically — researching the counterparty, analyzing the technical abuse scenarios, assessing constitutional alignment, and preparing specific language for the meeting.

**The meeting should not be scheduled until the analysis is complete.**

---

*This document was prepared by the Coordination Hub. All questions are grounded in the actual inquiry text and the verified facts about indelible.Blob's architecture and values. No assumptions about the counterparty's intentions have been made.*

*Last updated: April 26, 2026*
