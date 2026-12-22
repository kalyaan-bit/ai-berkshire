# India Shelter Finance Corporation — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹590.45). Latest results: Q2 FY27 (quarter to 30 Sep 2026, declared 5 Nov 2026). Latest audited year: FY26 (to 31 Mar 2026). All amounts in ₹ crore (Cr) unless stated. For learning and research only; not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❓ Grey** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return 21.9%/yr · flat-multiple return 17.7%/yr · price ceiling GREY
- base-case return 21.9%/yr >= 12%
- flat-multiple return 17.7%/yr >= 12%
- lender facts not verified (cet1): PASS capped at GREY
- Veto: none
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹590.45 | 1.7% | 11.7x (reported) | ₹590 (price-only) | ₹573 (-3%) | ₹1,026 (+74%) | ₹1,573 (+166%) |

Exit PE 13x × base-case EPS ₹78.93 = base target; cap PE-band median 25.2x (screener-10y, 3 yrs)

Base-case EPS growth 16.0%/yr; cap 20.0% (lower of 5-yr EPS CAGR 36.9% and 20%)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: Promoters' annual declaration to NSE/BSE (7 Apr 2026): no encumbrance created in FY26; NSE SHP: no pledge, NDU or other encumbrance; no NHB non-disposal undertaking found |
| Receivables vs revenue | n/a (financial track) |
| Auditor | clean: S.R. Batliboi & Associates LLP; FY26 audited results (NSE filing, 2 May 2026) declare an unmodified opinion |
| Financial business type | lender |
| Lender quality | core capital n/a (min 10%); gross bad loans 1.2% -> 1.5%, net 1.2%; coverage 25%; write-offs + sales 12m n/a; 5-yr ROA 5%: Q2 FY27 presentation: gross stage 3 1.5% (Sep-25 1.2%), net stage 3 1.2%, stage-3 PCR 25%; CRAR 53.5% Sep-26 (56.4% Mar-26 per presentation, 55.8% per CARE), Tier 1 not disclosed in sources read; ROA FY22-26 avg 5.0% (PAT / avg total assets, Screener, calc); CARE RoTA FY26 5.8% |
<!-- /render -->

<!-- render:stars -->
Competence ★★★★☆ · Business ★★★★☆ · Moat ★★★☆☆ · Management ★★★☆☆ · Safety ★★★★☆
<!-- /render -->

## Information richness: Grade B

Listed Dec 2023, so the stock has 3 years of price history and a short PE band. Annual financials exist from FY19, but Screener has not yet loaded the Q1–Q2 FY27 consolidated quarters, and from Q2 FY27 the company files standalone results only. Asset-quality and capital figures come from the CARE rating rationale (Jul 2026) and summaries of the Q2 FY27 presentation, not from the filing PDF, which BSE blocked (HTTP 403). The Tier 1 ratio was not found.

## Core data (two sources, cross-checked)

| Item (₹ Cr) | Source 1: Yahoo / NSE sheet | Source 2: Screener | Third source / filing | Gap |
|---|---|---|---|---|
| FY26 revenue | 1,300 | 1,529 | NSE FY26 results: total income 1,530.2 | Yahoo -15%; filing backs Screener |
| FY26 net profit | 503 | 503 (consol.) | NSE filing: 505.1 standalone; CARE: 505.1 | <1% |
| FY25 net profit | 378 | 378 | CARE: 377.05 | <1% |
| Shares (Cr) | 10.94 | 6,418 / 587 ≈ 10.93 | Paid-up ₹54.68 Cr / ₹5 FV = 10.936 (7 Dec 2026 ESOP allotment) | <0.1% |
| Market cap | 6,457 | 6,418 (at ₹587) | ₹590.45 × 10.936 = 6,457 (calc) | matches |
| TTM PAT | n/a | 553 (standalone, Dec-25 to Sep-26) | H1 FY27 PAT 289 vs 241 (aggregators) | consistent |

- TTM EPS = 553 / 10.936 = **₹50.57** → PE **11.7x**. On FY26 EPS ₹46.26 it is 12.8x.
- Net worth ₹3,401 Cr at Sep-26 (Q2 FY27 filing summary) → BVPS ₹311.0 → **P/B 1.90x**. Implied ROE 16.2% on TTM EPS (verify-valuation).
- Regular dividend: FY26 final ₹10/share (record date 19 Jun 2026, approved at the 16 Jul 2026 AGM) → yield 1.69%. FY25 payout was 14% and FY26 22% (Screener). No specials found.
- PE band (`india_data.py pe-band`, Screener EPS): FY23 window (partial) 33.7x median, FY24 30.2x, FY25 24.9x, FY26 (partial) 14.7x. Whole-period median 25.2x, min 12.3x. Today is at the 0–1st percentile. The multiple has de-rated every year since listing.

## Gate 1 — Circle of competence ★★★★☆

- **What it does:** an affordable-housing finance company (AHFC). It lends about ₹10–11 lakh per loan for self-construction, purchase or extension of homes, plus loans against property, to low- and middle-income borrowers in Tier-II and Tier-III towns. 76% of AUM is to self-employed borrowers, many without formal income proof. Average LTV is 52% (CARE). It earns a spread of 6.6% (yield 14.8% vs cost of borrowings 8.2%, Q2 FY27 presentation) plus fee, assignment and co-lending income.
- **In 10 years:** very likely the same business. Housing demand in small-town India is a long runway (opinion).
- **Key variables:** credit losses as a young book seasons (65% of AUM disbursed in the last two years, CARE), spread versus bank and NHB funding cost, and branch-led growth into the south.
- But on the other hand, informal-income underwriting is judgement-heavy, and the loss behaviour of these books through a full downturn has not been tested.

## Gate 2 — Is it a good business? ★★★★☆

| Metric (lender track) | Value | Benchmark | Read |
|---|---|---|---|
| ROA | FY22–26 avg 5.0% (calc, PAT / avg total assets, Screener); CARE RoTA FY26 5.8%, FY25 5.6% | >1.5% is strong for an HFC | Excellent |
| ROE | 13% (FY22) → 17% (FY26) (Screener); Q2 FY27 17.3% | >15% | Good, held back by low leverage |
| Gross / net stage 3 | 1.5% / 1.2% Sep-26 (1.2% / 0.9% Sep-25) | <2% / <1% | Rising, still low |
| Stage-3 PCR | 25% | >60% for unsecured | Low, but loans are secured at 52% LTV |
| Stage 2 | 3.3% Mar-26 vs 2.7% Mar-25 (CARE) | — | Rising |
| 30+ DPD | 5.2% (Q2 FY27 call) | — | Stable per management |
| Credit cost | Q2 FY27 ₹16.3 Cr vs ₹9.5 Cr in Q2 FY26 (+72%, calc); FY27 guidance 40–50 bps | — | Rising off a low base |
| Capital | CRAR 53.5% Sep-26, 55.8% Mar-26 (CARE); gearing 2.0x | RBI HFC min 15% CRAR | Very high buffer |
| Spread / NIM | Spread 6.6%; CARE margin 9.1% of avg total assets FY26 | — | High |

- Growth: revenue CAGR 38% (3y) and profit CAGR 48% (3y) (Screener). PAT in H1 FY27 was up ~20% YoY. EPS CAGR was 36.9% over 5 years and 39.3% over 3 years (calc).
- OCF is negative every year (−₹1,185 Cr in FY26). For a growing lender that is loan growth, not a cash red flag. FCF and gross margin are not meaningful here.
- But on the other hand, ROE of 17% on a 5–6% ROA reflects deliberately low leverage after the ₹800 Cr IPO raise. Every asset-quality line is drifting the wrong way (GS3 1.2→1.5%, GS2 2.7→3.3%, credit cost up), and the book is unseasoned.

## Gate 3 — Moat ★★★☆☆

| Moat type | Present? | Evidence | Widening or narrowing? |
|---|---|---|---|
| Brand / pricing power | Partial | 14.8% yield on secured home loans: customers pay for access, not the brand | Stable |
| Switching costs | Weak | Balance-transfer-out is possible once borrowers formalise | Stable |
| Network effects | No | — | — |
| Cost / scale | Partial | 307 branches in 15 states (CARE); opex/AUM 4% | Improving with scale |
| Underwriting know-how | Yes, unproven through a cycle | Field-based assessment of informal income; GS3 ≤1.5% so far | Unclear |

- Could a rival with ₹10,000 Cr copy it? Capital alone does not: the hard part is branch staff and collections discipline in small towns. Aavas, Aptus, Home First and Aadhar are already doing the same thing, and banks are pushing into affordable housing (opinion).
- Concentration: the top three states (Rajasthan, Maharashtra, MP) are 56% of AUM, down from 59% (CARE).

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Delivery vs promise | Hit growth and profit: AUM ₹6,227 Cr (FY24) → ₹11,044 Cr (FY26) (CARE); PAT growth ~20% in H1 FY27. FY27 AUM guidance is 25–30%, but Mar→Sep 2026 AUM growth annualises to about 18% (calc). Sep-25 AUM comparatives conflict (₹9,252 Cr vs ₹9,728 Cr), apparently after a change in how disbursements are recognised: not verified. |
| Capital allocation | Retains about 78% of earnings, keeps a large capital buffer and started dividends in FY25 (₹10 in FY26) |
| Ownership | Promoter group (per CARE, Anil Mehta and others; PE sponsors were the large holders) at 45.91% (Sep-26) vs 48.30% (Dec-23): −2.4 pp over 3 years. Nexus sold 5.97% in Sep 2024 and 4.63% in Jul 2025 through bulk deals. |
| Governance | Auditor S.R. Batliboi & Associates (EY network); FY26 opinion unmodified (NSE filing). A new independent director was appointed in Dec 2026. Related-party items seen (gratuity trust, a small subsidiary) are immaterial. |
| Survives the CEO leaving? | Process-driven "phygital" origination and MIS (CARE) suggest yes, but not verified |

- But on the other hand, sponsor-heavy ownership means continued block sales (overhang). The AUM-recognition change in Q1 FY27 makes growth comparisons hard and needs a direct read of the filing.

## Gate 5 — Margin of safety ★★★★☆

| Metric | Value | Own history | Read |
|---|---|---|---|
| PE (TTM) | 11.7x | Band 12.3x–40.1x, median 25.2x | Bottom of a 3-year band |
| PE on FY26 EPS | 12.8x | 1st percentile | Cheap vs own history |
| P/B | 1.90x | — | Fair for a 16–17% ROE |
| Dividend yield | 1.69% | — | — |

Three scenarios (`financial_rigor.py three-scenario`; EPS ₹50.57; 3 years):

| Case | EPS growth/yr | Exit PE | EPS FY29E | Target | Anchor |
|---|---|---|---|---|---|
| Bull | 20% (the cap) | 18x | 87.38 | ₹1,573 | Guidance met (25–30% AUM growth), credit cost at the 50 bps guidance; still below the FY25 window median of 24.9x |
| Base | 16% (est.) | 13x | 78.93 | ₹1,026 | Below the ~20% current PAT run-rate to allow for rising credit cost and spread pressure; 13x is under the FY26 window median (14.7x) and implies about 2x book at 16–17% ROE |
| Bear | 8% (est.) | 9x | 63.70 | ₹573 | Seasoning losses lift credit cost several-fold, so growth halves; 9x on ₹63.7 EPS is about 1.3x a projected ~₹450 book (est.), a typical distressed-HFC level |

- Wrong by how much? The bear target is ₹573, −2.9% before dividends. A true credit event (GS3 at 4–5%) would cut deeper than this case.
- Would you buy more after a 50% fall? At ~₹295 the stock would trade near 0.95x book. Only if stage 3 stays under ~3% (opinion).
- TAM sanity check: 16% EPS growth needs roughly 20% AUM growth, so ~₹20,000 Cr AUM by FY29 (est.). Management targets ₹30,000 Cr by FY30, so the base case sits well inside it.

## Gate 6 — Discipline

- FOMO? No. The stock is down 29% in a year and near its 52-week low of ₹564.50.
- Suspended for 5 years? Acceptable if underwriting holds. The business compounds book value at ~13% after dividends (est.).
- Liquidity: average turnover is ₹4.0 Cr/day (20 sessions), so a large position would take weeks to build.
- Thesis in under 200 words: a 5%-plus-ROA, overcapitalised affordable-housing lender at 11.7x TTM earnings and 1.9x book. The market has de-rated it from 30x to 12x as asset quality drifts up from very low levels. The bet is that stage 3 stabilises below ~2.5% while AUM compounds near 20%.

## India red-flag checks

- **Promoter pledge / encumbrance:** 0%. Promoters' annual declaration (7 Apr 2026) says no encumbrance was created in FY26, and the NSE shareholding pattern shows no pledge or NDU. No NHB non-disposal undertaking found. The Sep-26 SHP was not read directly.
- **Auditor:** S.R. Batliboi & Associates LLP; FY26 annual opinion unmodified. Q2 FY27 limited-review text not read.
- **Cash conversion / receivables:** not applicable (lender; negative OCF is loan growth).
- **Lender checks:** Tier 1 not found (CRAR 53.5% vs the 15% minimum). NNPA 1.2% (<2%), GNPA 1.5% (<2%, so 25% PCR does not trigger). GNPA rose rather than fell, so there is no clean-up through write-offs. 5-yr ROA 5.0%.
- **Related parties:** no promoter-group loans or guarantees seen in the FY26 related-party disclosure snippet (gratuity trust and a subsidiary only). Full AR note not read.
- **Enforcement / surveillance:** no SEBI, ED, SFIO or CBI action found in searches; not on GSM/ASM per sources read (not verified on the NSE list).
- **Dilution:** equity capital ₹44 Cr (FY23) → ₹54.68 Cr (+24%, IPO fresh issue Dec 2023 + ESOPs). Earnings grew far faster (PAT 155 → 553 TTM), so not a flag.
- **Promoter holding:** −2.4 pp in 3 years (<10 pp).
- **Contingent liabilities / standalone vs consolidated gap:** consolidated and standalone PAT are within ₹2 Cr; contingent liabilities not verified.

## Key risks

1. **Seasoning:** 65% of AUM is under two years old (CARE). GS3, GS2 and credit cost are all rising together.
2. **Borrower fragility:** 76% self-employed, informal income, concentrated in three states. A local shock (e.g. a Rajasthan property slowdown) would hit hard.
3. **Spread squeeze:** bank lending into affordable housing, and rate cuts that pass through to borrowers faster than to funding cost.
4. **Data opacity:** the AUM-recognition change and conflicting Sep-25 comparatives. The Tier 1 ratio and the Q2 filing text were not read.
5. **Supply overhang:** PE sponsors and VCs have been sellers (Nexus 2024–25).

## Mirror test

> "I buy India Shelter Finance at ₹590 because:
> 1. The business is lending small, secured home loans to informal-income families in small towns at a 6–7% spread. I understand it.
> 2. Its moat is underwriting and collections know-how plus a 307-branch footprint. That moat is real but untested through a credit cycle, so it is steady at best.
> 3. Management has delivered growth with clean audits and no pledges. It deserves trust, pending clarity on the AUM-recognition change.
> 4. The price is about 0.6x the base-case value (₹1,026, est.), which gives a margin of safety on paper.
> 5. If I am wrong, the downside is controllable only if stage 3 stays low. The bear case (₹573) assumes stress, not a blow-up."

Result: **Pass, with a caveat.** All five lines can be completed, but line 5 depends on credit outcomes that are not yet visible.

## Summary

The numbers are cheap: 11.7x TTM, 1.9x book, 5% ROA, a 53% CRAR buffer and no pledges. The code caps the verdict at Grey only because the Tier 1 ratio could not be verified. The real debate is asset quality on a young book: every leading indicator ticked up over the last year. Buffett: "Only when the tide goes out do you discover who's been swimming naked." This book has not yet seen a tide go out.

## Sources

- Numbers sheet (NSE price store + Yahoo annual), task prompt, 22 Dec 2026
- Screener.in consolidated and standalone pages, INDIASHLTR (fetched 22 Dec 2026)
- NSE integrated filing, FY26 audited results, 2 May 2026: nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_NBFC_INDAS_155246_02052026140227_iXBRL_WEB.html
- CareEdge Ratings press release, Jul 2026: careratings.com/upload/CompanyFiles/PR/202607150731_India_Shelter_Finance_Corporation_Limited.pdf
- Q2 FY27 summaries: multibagg.ai (presentation, CRAR article), investywise.com (results and earnings-call articles)
- Dividend: scanx.trade and whalesbook.com reports of the ₹10 FY26 final dividend; NSE record-date intimation, 12 Jun 2026
- Pledge: prysm.fi / scanx.trade reports of the promoters' no-encumbrance declaration (Apr 2026)
- Nexus stake sales: business-standard.com, yourstory.com
- `tools/india_data.py pe-band`, `tools/financial_rigor.py` (calc, verify-valuation, three-scenario)
