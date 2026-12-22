# NRB Bearings — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹514.60). Latest filed results: Q2 FY27 (quarter to 30 Sep 2026, filed 4 Nov 2026); latest audited year FY26 (to 31 Mar 2026, filed 7 May 2026). Consolidated figures unless stated. For learning and research only, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❌ Fail** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return -2.6%/yr · flat-multiple return 13.5%/yr · price ceiling FAIL
- base-case return -2.6%/yr < 8%
- Veto: none
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹514.60 | 1.5% | 35.1x (reported) | ₹323 (price-only) | ₹248 (-52%) | ₹454 (-12%) | ₹675 (+31%) |

Exit PE 22x × base-case EPS ₹20.62 = base target; cap PE-band median 22.7x (screener-10y, 11 yrs)

Base-case EPS growth 12.0%/yr; cap 20.0% (lower of 5-yr EPS CAGR 21.4% and 20%)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 3.29% of promoter shares, secures promoter_borrowing: 3.29% of promoter shares pledged, Sep-26 SHP (Trendlyne); was 57.8% Sep/Dec-25 and 77.7% Mar-26 (pledges by Harshbeena Zaveri / Sahney trust to Tata Capital and others for promoter loans); cut via releases and a 4.51% stake sale by Trilochan Singh Sahney Trust 1 (Jun-26); further releases Sep-26 and 12-Nov-26 |
| Receivables vs revenue | not outgrowing revenue (full year receivables +13.0% vs revenue +11.3%; half-year n/a; 3 years +8.9% vs +26.3%); 5-yr OCF/PAT 0.81x: Consolidated trade receivables Rs 216 Cr (Mar-25) -> 244 (Mar-26) -> 276 (Sep-26), Screener balance-sheet schedule; revenue 1,199 -> 1,335 Cr. FY22-26 consolidated OCF Rs 517 Cr vs PAT 642 Cr = 0.81x. Standalone: receivables 245.4 -> 292.6 Cr (+19.2%) vs revenue +10.0% (NSE filings); standalone H1 Sep-26 vs Sep-25 receivables +13.4% vs revenue +16.3%. Rs 21.8-23.0 Cr export receivables overdue beyond FEMA timelines (company note, regularisation pending). |
| Auditor | clean: FY26 standalone opinion unmodified (IIFL auditor's report extract); KAM inventory; audit-trail exception under Rule 11(g); firm name not verified |
<!-- /render -->

<!-- render:stars -->
Competence ★★★★☆ · Business ★★★☆☆ · Moat ★★★☆☆ · Management ★★☆☆☆ · Safety ★☆☆☆☆
<!-- /render -->

The price decides this one. The stock trades at 35x trailing EPS, the 95th percentile of its own 11-year band, whose median is 22.7x. Even with EPS compounding at 20%/yr (the cap), a 22.7x exit gives only about ₹576, or 3.8%/yr before the dividend (financial_rigor).

## Information richness: Grade A

Listed for decades, with 12 years of Screener history and quarterly NSE iXBRL filings. The gaps are the consolidated half-year balance sheet (the NSE API was blocked) and the auditor firm name.

## Core data (two sources, cross-checked)

| ₹ Cr (consolidated) | Yahoo (sheet) | Screener | Gap |
|---|---|---|---|
| Revenue FY26 | 1,313 | 1,335 | 1.7% |
| Net profit FY26 | 143 | 146 (pre-minority; EPS 14.73) | 2.1% |
| Revenue FY25 | 1,177 | 1,199 | 1.9% |
| Net profit FY24 | 239 | 242 | 1.3% |
| Shares | 9.69 Cr | ₹19.38 Cr equity / ₹2 FV = 9.69 Cr | 0% |

- All gaps are under 5%, so no third source was needed. The press reports FY26 revenue of ₹1,369.5 Cr including other income, which explains the difference.
- **Market cap:** ₹514.60 × 9.69 Cr = ₹4,986 Cr (financial_rigor), against ₹4,988 Cr on Yahoo.
- **Bonus/split check:** equity capital has been flat at ₹19 Cr since FY15, and EPS × 9.69 Cr matches attributable profit (e.g. FY26 ₹14.73 × 9.69 ≈ ₹143 Cr on the Yahoo sheet). There is no bonus or split distortion in the band.
- **TTM (to Sep-26):** revenue ₹1,456 Cr, PAT ₹145 Cr, EPS ₹14.68.
- **Latest two quarters:** H1 FY27 revenue was ₹756 Cr, up 19.1% YoY. PAT was flat at ₹74 Cr (Screener quarters; ₹38 Cr + ₹36 Cr against ₹33 Cr + ₹41 Cr).

| FY | Sales | OPM | Other inc. (incl. exceptional) | PAT | EPS (₹) | CFO |
|---|---|---|---|---|---|---|
| FY22 | 943 | 16% | 10 | 76 | 7.56 | 16 |
| FY23 | 1,057 | 17% | 12 | 96 | 9.70 | 61 |
| FY24 | 1,094 | 16% | 205 | 242 | 24.71 | 115 |
| FY25 | 1,199 | 17% | -27 | 82 | 8.20 | 84 |
| FY26 | 1,335 | 17% | 27 | 146 | 14.73 | 241 |

**One-offs:**
- **FY24:** included an exceptional gain of about ₹188 Cr (Screener; standalone ₹210 Cr), mostly from the sale of land and buildings at Thane, plus a ₹23 Cr gain on an intra-group transfer of NRB Thailand (FY25 standalone filing, note 4/5).
- **FY25:** included a ₹48.5 Cr exceptional loss, mainly ₹55.1 Cr compensation paid to NRB Industrial Bearings (NIBL, a related party) under a 20 Jan 2025 inter-company agreement on use of the "NRB" mark, plus fire losses at Waluj offset by insurance.
- **Underlying trend:** underlying EPS runs roughly ₹9.7 (FY23), ₹10–11 (FY24, est.), ₹12–13 (FY25, est.) and ₹14.7 (FY26).

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** NRB makes needle-roller, cylindrical and ball bearings and related components. It sells mainly to two-wheeler, passenger-vehicle, tractor and commercial-vehicle OEMs in India, and exports through subsidiaries in Thailand, Europe and the USA.
- **Growth plans:** industrial and aerospace, via the Mahant Tool Room acquisition and a planned cylindrical-roller-bearing JV with Unitec.
- **Key variables:** auto volumes, the EV mix (powertrain bearings drop out but wheel and chassis needs remain), steel costs, export pricing and capacity utilisation.
- **10-year view:** auto bearings will very likely still be needed in 10 years. The engine-specific product share is the uncertainty.

## Gate 2 — Is it a good business? ★★★☆☆

| Metric | Value | Benchmark | Result |
|---|---|---|---|
| ROE (5-yr avg) | ~15.6% current, 13.8% 3-yr (Screener) | >15% | Borderline |
| Operating margin | 16–18% | Gross margin not shown; OPM steady | Fair |
| FCF | FY26 ₹136 Cr (CFO 241 − capex 105); FY22–25 thin | ≈ PAT | Weak until FY26 |
| Capex intensity | ₹82–105 Cr/yr on ~₹1,300 Cr sales (6–8%) | Asset-light | Moderate |
| Debt | ₹154 Cr (Mar-26), ₹206 Cr (Sep-26); debt/PAT ~1.1x | <3 yrs | Pass |

- **Cash conversion:** FY22–26 cumulative OCF of ₹517 Cr against PAT of ₹642 Cr gives 0.81x (financial_rigor). The FY24 land gain inflates PAT; excluding it, conversion is close to 1x (est.).
- **Working capital:** inventory has risen from ₹289 Cr (FY22) to ₹459 Cr (Sep-26). The inventory obsolescence allowance of ₹81 Cr standalone is a key audit matter.
- **Valuation metrics:** P/B is 5.2x on BVPS of ₹99.4 and the FCF yield is 2.7% (financial_rigor verify-valuation).

## Gate 3 — Moat ★★★☆☆

| Moat type | Present? | Evidence | Trend |
|---|---|---|---|
| Brand / pricing power | Partial | Margins have held at 16–18% for five years, but OEM customers set prices | Stable |
| Switching costs | Yes | Bearings are designed into OEM platforms; requalifying a supplier is slow | Stable |
| Network effects | No | — | — |
| Cost / scale | Moderate | A leading Indian needle-roller maker; global giants (SKF, Schaeffler, Timken) are larger | Unclear |
| Technology | Moderate | In-house design; the aerospace and industrial push is still unproven | Unclear |

Given ₹10,000 Cr, a global major could replicate the business. The design-in position with Indian two-wheeler OEMs is the moat, and the EV shift could erode the engine-bearing portion.

## Gate 4 — Management ★★☆☆☆

**Strengths:**
- The company is run by the founder family. Harshbeena Sahney Zaveri is VC & MD.
- The payout is steady at about 46% (Screener), with three interims a year.
- The FY26 standalone audit opinion is unmodified (IIFL extract of the auditor's report).

**Concerns:**
- **Promoter pledge:**
  - 57.8% of promoter shares were pledged in Sep-25. It rose to 77.7% in Mar-26 (Dec-25 was unchanged at 57.8%, so the rise came in Jan–Mar 2026; cause not verified). In Nov-25 Ms Zaveri pledged 22.6% of capital to Tata Capital while the Sahney trust released the same 2.19 Cr shares (a swap).
  - The pledges secure promoter loans. The unwind coincided with a 4.51% stake sale by the Trilochan Singh Sahney Trust 1 in Jun-26.
  - Promoter holding fell from 51.2% to 43.9%, and the pledge to 3.29% of promoter shares by Sep-26 (Trendlyne). More releases followed on 12 Nov 2026.
- **Related-party payment:** FY25 included ₹55 Cr of compensation to NIBL, a related party (FY25 results note), over use of the NRB mark. That is about 6% of net worth, below the 10% line, but it is a cash outflow to a related party.
- **Compliance lapses:**
  - Export receivables of ₹21.8–23.0 Cr are overdue beyond FEMA timelines, and the company is regularising them with the authority.
  - A ₹4.35 Cr loan from subsidiary NRB Holdings was repaid 76 days late.
  - Provident fund dues were outstanding for more than six months.
  - The audit trail was not enabled at database level (auditor's report, other legal matters).

Duan Yongping's test, whether you would be comfortable with these people as partners, gets a mixed answer here.

## Gate 5 — Margin of safety ★☆☆☆☆

| Metric | Value | Band position |
|---|---|---|
| PE (TTM) | 35.1x (₹514.60 / ₹14.68) | 95th pct of FY16–26 band (median 22.7x, p75 28.5x) |
| PB | 5.2x | — |
| Dividend yield | 1.54% (regular; ₹3.20 + ₹2.25 + ₹2.50 declared Feb, May, Nov 2026) | — |
| FCF yield | 2.7% (FY26) | — |

**Three scenarios (financial_rigor three-scenario, TTM EPS ₹14.68, 3 years):**

| Case | EPS growth | Exit PE | EPS FY29 (est.) | Target | vs ₹514.60 |
|---|---|---|---|---|---|
| Bull | 18% | 28x (band p75) | 24.12 | ₹675 | +31% |
| Base | 12% (≈ sales CAGR; below the 3-yr EPS CAGR of 14.9%) | 22x (≈ 10-yr median) | 20.62 | ₹454 | −12% |
| Bear | 4% | 15x (FY22–23 lows) | 16.51 | ₹248 | −52% |

**Base-case inputs:**
- The growth cap is min(5-yr EPS CAGR 21.4%, 20%), but FY21 was a COVID trough, so 12% is the honest base (est.).
- The exit multiple sits just under the 22.7x median. The FY24 land gain depresses that year's band at 12x, and FY25's one-off loss inflates the next year's.
- **Entry price:** about ₹323 for 12%/yr price-only (est.).
- **Flat multiple:** at today's 35x, the code's flat-multiple test gives 13.5%/yr. It assumes the 95th-percentile multiple holds.

**Discipline questions:**
- **Maximum loss if wrong:** the bear case is −52%.
- **Would you add if it halved?** At ₹257 it would trade at 17.5x TTM, inside the historical band. That is the zone where the numbers start to work.

## Gate 6 — Discipline

- **FOMO:** the stock is up 83.8% in a year and sits near its 52-week high of ₹559.90. Buying now would be a momentum purchase.
- **Five-year suspension test:** acceptable for the business, but not at this price.
- **200-word thesis:** possible ("Indian bearing franchise, re-rated"). The re-rating, however, is the risk.
- **Munger:** "A great business at a fair price is superior to a fair business at a great price." This looks like a fair business at a full price.

## India red-flag checks

| Check | Input | Source / date | Finding |
|---|---|---|---|
| Promoter pledge | 3.29% of promoter shares, falling from 77.7% (Mar-26); secures promoter loans | Trendlyne SHP Sep-26; SAST news Jun–Nov 2026 | Under 25% and not rising: no veto. Shows the promoter's financial stress |
| Auditor | FY26 standalone opinion unmodified; KAM on inventory; Rule 11(g) audit-trail exception | IIFL auditor's report extract | Clean. Firm name and consolidated opinion not verified |
| Cash conversion | OCF/PAT FY22–26 0.81x | Screener | Above 0.5x: no veto |
| Receivables | Consolidated +13.0% vs revenue +11.3% (FY26); 3-yr +8.9% vs +26.3% | Screener schedule | No outgrowth. Standalone shows +19.2% vs +10.0%, likely intercompany, since the standalone balance (₹293 Cr) exceeds the consolidated one (₹244 Cr) (est.); ₹21.8 Cr of FEMA-overdue exports |
| Related parties | ₹55 Cr to NIBL (FY25), about 6% of net worth, stated as a trademark settlement | FY25 results note | ⚠️ below threshold |
| Enforcement | One 2012 SEBI order against an individual trader in NRB shares; nothing against the company or promoters found | SEBI search | None |
| Surveillance | Not checked on the NSE GSM/ASM list | — | Grey: not verified |
| Dilution | Share count flat at 9.69 Cr | Screener | Pass |
| Promoter holding | Down 6.79 points from Dec-23 (50.67% → 43.88%; 7.32 from the 51.2% peak); reason not stated, coincides with pledge releases (4.51 points traced to the trust sale) | Screener SHP | Under 10 points: noted |
| Contingent liabilities | Not read | — | Grey: not verified |

## Key risks

1. **De-rating:** the stock trades at 35x against a 22.7x 10-yr median PE. If the multiple returns to its median, the stock loses about a third even with earnings growth.
2. **EV transition:** engine and transmission needle bearings lose content per vehicle.
3. **Promoter finances:** the pledge was cut from 77.7% to 3.3% of promoter shares, alongside promoter stake sales. If the promoters' debt resurfaces, further sales are possible.
4. **Working capital:** inventory is rising and there are overdue export receivables under FEMA. A penalty is "not ascertainable", and management calls it not material.
5. **Execution on new bets:** aerospace (Mahant), the Unitec JV and a ₹40 Cr land purchase for 17–25% more capacity.

The other side: H1 FY27 revenue grew 19%, FY26 OCF was a record ₹241 Cr, and debt is low. If 15–18% EPS growth persists, the business could grow into part of the multiple.

## Mirror test

> "I buy NRB Bearings at ₹514.60 because:
> 1. The business is design-in bearings for Indian vehicle OEMs. I understand it.
> 2. Its moat is OEM qualification and switching costs, stable but narrow-to-moderate.
> 3. Management is a founder family with a recent heavy pledge, stake sales and compliance lapses. Trust is mixed.
> 4. The price is about 113% of base-case value (₹454 target). There is no margin of safety.
> 5. If I am wrong, the downside is about −52% in the bear case. That is not controlled."

**Result: Fail.** Sentences 4 and 5 cannot be completed in favour of buying.

## Summary

- **Business:** a decent, low-debt auto-component maker with about 15% ROE, steady 16–18% margins and improving FY26 cash flow.
- **Price:** it prices in a sustained premium multiple. The base-case return is −2.6%/yr, against a FAIL line of 8%.
- **Management:** the promoter-pledge saga is resolved for now, but it cost 7 points of promoter holding.
- **Re-check level:** about ₹320–340, around 22x TTM, or a sharp acceleration in EPS.
- **Buffett:** "Price is what you pay; value is what you get."

## Sources

- Numbers sheet (NSE price store + Yahoo annual statements), task prompt, 22 Dec 2026
- Screener consolidated: https://www.screener.in/company/NRBBEARING/consolidated/ and balance-sheet/other-income schedules (company id 2300)
- NSE iXBRL (standalone) results: INTEGRATED_FILING_INDAS_91113 (FY25), _125719 (Q2 FY26), _156178 (FY26), _209941 (Q2 FY27), nsearchives.nseindia.com/corporate/ixbrl/
- Trendlyne shareholding: https://trendlyne.com/equity/share-holding/956/NRBBEARING/latest/nrb-bearings-ltd/
- Pledge news: https://tradebrains.in/auto-ancillary-stock-in-focus-after-promoter-pledges-22-61-stake-to-tata-capital/ ; https://www.sahi.com/news/nrb-bearing-co-promoter-releases-pledge-of-3-lakh-shares
- Auditor's report extract: https://www.indiainfoline.com/company/nrb-bearings-ltd/reports/auditors-report
- FY26 dividend and plans: https://www.whalesbook.com/corporate-news/English/industrial-goodsservices/NRB-Bearings-FY26-Profit-indian-rupee145-Cr-Dividend-Declared-Expansion-Underway/69fcc792fba933f42cc9ae31
- SEBI: https://www.sebi.gov.in/enforcement/orders/sep-2012/adjudication-order-against-shri-pankaj-gupta-in-the-matter-of-videocon-industries-limited-and-nrb-bearings-limited_23479.html
- PE band: `python3 tools/india_data.py pe-band NRBBEARING` with Screener EPS FY16–FY26
