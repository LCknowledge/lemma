---
node: sensor-fabrication-industrial-reality
cluster: sensor-roots
themes: [sensor-roots, lemma, design-inputs, organizational-form, patent-commons]
status: partial
title: "Who can actually make a modified image sensor: three concentrated incumbents hold roughly 74 percent, Sony alone holds over 4,200 CIS patents, and the gap between a $5K prototype shuttle and a production mask set is the real constraint"
author: "Market research and industry sources (secondary); STMicroelectronics and IBM foundry offerings"
url: https://www.st.com/content/st_com/en/about/innovation-and-technology/imaging-premium-foundry.html
source_type: org-site
date_published: "figures reported for 2025; read 16 September 2026"
date_captured: 2026-09-16
epistemic_status: "🚨 **THE WEAKEST-SOURCED NODE IN THIS CORPUS AND IT SAYS SO IN ITS TITLE FIELD: status is `partial`.** **Almost everything below comes from MARKET-RESEARCH FIRMS AND INDUSTRY BLOGS surfaced in search, which is exactly the source class this corpus refuses elsewhere.** ⛔ **No market-research report was purchased or opened. No foundry was contacted. No price quotation was obtained. No figure here is verified at a primary.** ⭐ **It is recorded anyway because the C.I.C. asked specifically about the MATERIALS level and because the SHAPE of the answer is robust even if every number is wrong: the industry is concentrated, prototyping is cheap, production is not, and the incumbent patent position is deep.** ⚠ **Every number below must be treated as an order-of-magnitude orientation, not a figure, and none may enter any artifact.** **FP-11.**"
relevance: "Lemma's research reaches toward sensor-level anchoring, which the Constitution lists as Research. The corpus holds the physics in depth and held nothing at all on whether anyone could build it. The C.I.C. named the materials level explicitly as a design input for the coming sprint."
parents: []
children: []
cite_authors: "STMicroelectronics"
cite_year: 2026
cite_title: "Imaging premium foundry"
cite_publisher: "STMicroelectronics"
cite_type: webpage
cite_status: unverified
cite_provenance: external
---

# Sensor fabrication: the industrial reality

> ⭐ **BUCKET: LEMMA, whose research this is, and `indelible.Imagery` only as a roadmap item. The Constitution lists sensor-level anchoring as Research, not Roadmap.**

## 1. The industry is concentrated, and that cuts two ways

**Reported figures, all secondary: Sony at roughly 43 percent of 2025 revenue; Sony, Samsung and OmniVision together around 74 percent; the top five, adding STMicroelectronics and Onsemi, around 83 percent.** **Sony is described as a vertically integrated IDM controlling fabrication, packaging and process development in house.**

⚠ **Unfavourable reading: a change to a commercial image sensor requires the cooperation of a very small number of firms, and the largest of them makes its own silicon and has no obvious reason to help.**

⭐ **Favourable reading, and it is the one that matters for Lemma's licensing model: concentration means a small number of conversations, not a diffuse market.** **A research result licensed on identical terms needs to reach five companies, not five hundred.**

---

## 2. ⭐⭐⭐ The finding that changes the question: prototyping is cheap, production is not

**Three reported paths to silicon:**

| path | reported cost | what it gets you |
|---|---|---|
| **MPW shuttle**, sharing a mask with other designs | **$5,000 to $100,000** | ⭐ **A prototype** |
| **VCA intermediary**, turnkey through a broker | $50,000 to $500,000 | a managed path |
| **Direct foundry engagement** | **$500,000 to $15,000,000+ NRE** | production, lowest per-wafer cost at volume |

**And reported mask-set costs by node: roughly $1.5M at 28nm, $0.8M at 40nm, $0.5M at 55/65nm, and under $100K at 180nm.**

🚨 **STMicroelectronics advertises an imaging foundry with MPW shuttles explicitly for this purpose**, described as letting customers rapidly prototype and *"design and test various IP or multiple versions of a pixel before finalizing the product on a full mask set."* **IBM has also announced a CMOS image sensor foundry offering.**

⭐⭐⭐ **THE DESIGN INPUT: demonstrating a modified pixel is a five-figure problem. Shipping one is a seven-to-eight-figure problem.** **Those are different decisions with different owners and they should never again be discussed as one thing.**

⚠ **AND A NUANCE 1G IS FLAGGING RATHER THAN ASSERTING: the node matters enormously to which figure applies, and image sensor pixel arrays are not generally fabricated on leading-edge logic nodes.** ⛔ **Which node an imaging process uses was NOT established here, and the difference between the $100K and the $1.5M row is exactly that question.** **UNBLOCKER: a foundry process description, or one conversation with ST.**

---

## 3. 🚨 The patent position, which lands on Lemma directly

**Reported: Sony holds more than 4,200 CMOS image sensor patents, and Samsung filed roughly 890 new applications across 2024 and 2025.**

⚠ **Secondary figures, unverified, and 1G has no standing in patent analysis.**

🚨 **But the ORDER OF MAGNITUDE is the point and it is a Lemma question, not an engineering one.** **A venture whose premise is a licensable patent commons in sensor authentication is entering a space where one incumbent's portfolio is four thousand patents deep.**

⭐⭐ **This connects directly to [[eco-patent-commons-post-mortem-2018]]'s third failure cause:** *"the implementation of a given technology might not have been possible using only pledged patents (i.e., any of the covered technologies could require the use of additional patents not contributed to the commons)."* ⛔ **A licensee building on Lemma's commons in this space would need freedom to operate against incumbent portfolios that Lemma does not hold and cannot pledge.** **That is the single most concrete instance of the EcoPC failure mode applied to us, and it is for L1, L2 and the C.I.C.**

---

## 4. What this does NOT establish, and it is most of it

⛔ **Whether the specific modification the research points at is manufacturable at all.** **The corpus records that Cao's CMOS sensor PUF needs one bypass switch per column at 0.00026 percent of core area, which sounds trivial and was demonstrated in fabricated silicon by a research group, not by a commercial fab.**
⛔ **Whether any incumbent would entertain it, on what terms, or with what volume commitment.**
⛔ **Minimum order quantities, wafer pricing at imaging nodes, or packaging and test costs for an imaging device.**
⛔ **Anything at all about the supply chain, geography or concentration risk of imaging fabrication.**
⚠ **And the whole node rests on sources this corpus would reject in any other cluster.** ⭐ **Its value is that it converts an unknown into a shaped question, and every question above has a cheap answer available from a primary or a conversation.**

## Connections

- **[[eco-patent-commons-post-mortem-2018]]**, whose third failure cause this instantiates concretely.
- **The sensor-roots cluster's physics**, which this is the industrial counterpart to.
- **The Constitution's stack table**, which lists sensor-level anchoring as Research and is correct to.
- ⛔ **Owed and cheap: a foundry process description for an imaging node; MPW shuttle terms from ST or IBM as primaries; and an actual patent-landscape search, which is L1's and not 1G's.**
