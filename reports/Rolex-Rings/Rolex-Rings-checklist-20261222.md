# Rolex Rings — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹196.57). Latest filed results: Q2 FY27 (quarter to 30 Sep 2026, filed 4 Nov 2026); latest audited year FY26 (filed 16 May 2026). All figures are standalone (the company files standalone results only). For study only, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❌ Fail** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return 5.4%/yr · flat-multiple return 7.0%/yr · price ceiling FAIL
- flat-multiple on underlying EPS 7.0%/yr is lower than on reported 11.4%/yr: the lower is used (one-offs can only make the test harder)
- base-case return 5.4%/yr < 8%
- contested veto: Receivables outgrowing revenue => GREY at most
- Veto (contested): Receivables outgrowing revenue: 5-yr OCF/PAT 1.14x; full year receivables +14.0% vs revenue -1.0%; latest half-year +42.9% vs +23.2%: Trade receivables ₹192.7 Cr (Mar-25) -> ₹219.6 Cr (Mar-26) vs revenue ₹1,154.8 -> ₹1,143.5 Cr; ₹186.7 Cr (Sep-25) -> ₹266.8 Cr (Sep-26) vs H1 revenue ₹563.0 -> ₹693.5 Cr (NSE Reg 33 statements of assets and liabilities, standalone); FY22-26 OCF ₹910 Cr vs PAT ₹801 Cr (Screener)
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹196.57 | 0.0% | 28.4x (reported) | ₹164 (price-only) | ₹104 (-47%) | ₹230 (+17%) | ₹304 (+55%) |

Exit PE 24x × base-case EPS ₹9.58 = base target; cap PE-band median 32.2x (screener-10y, 5 yrs)

Base-case EPS growth 7.0%/yr; cap 9.6% (lower of 5-yr EPS CAGR 9.6% and 20%)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 5.13% of promoter shares, secures promoter_borrowing: Promoter Manesh Madeka pledged 73 lakh shares (23 lakh Equitus Finance, 50 lakh Tata Capital; third-party pledges created 31 Dec 2025); 5.13% of 14.23 Cr promoter shares at Sep-26 (Trendlyne SHP): 0% to Sep-25, 5.02% Dec-25, 5.48% Mar-26, 5.13% Jun-26 and Sep-26; company debt nil, so it does not secure company funding |
| Receivables vs revenue | outgrowing revenue (full year receivables +14.0% vs revenue -1.0%; latest half-year +42.9% vs +23.2%); 5-yr OCF/PAT 1.14x: Trade receivables ₹192.7 Cr (Mar-25) -> ₹219.6 Cr (Mar-26) vs revenue ₹1,154.8 -> ₹1,143.5 Cr; ₹186.7 Cr (Sep-25) -> ₹266.8 Cr (Sep-26) vs H1 revenue ₹563.0 -> ₹693.5 Cr (NSE Reg 33 statements of assets and liabilities, standalone); FY22-26 OCF ₹910 Cr vs PAT ₹801 Cr (Screener) |
| Auditor | clean: S R B C & Co. LLP; company declared an unmodified audit opinion on FY26 standalone results (Reg 33(3)(d), 16 May 2026 filing); full auditor's report not read |
<!-- /render -->

<!-- render:stars -->
Competence ★★★★☆ · Business ★★★☆☆ · Moat ★★★☆☆ · Management ★★★☆☆ · Safety ★★☆☆☆
<!-- /render -->

## Information richness: Grade B

The company has been listed since Aug 2021 and has 11 years of Screener history, quarterly NSE iXBRL filings and earnings-call transcripts. Two things cut confidence. First, exceptional charges in FY25 and FY26 (the Right of Recompense settlement with former CDR lenders) make "underlying" EPS a judgement call. Second, the FY26 annual report was not read, so related parties, contingent liabilities and CARO remarks are not verified.

## Core data (two sources, cross-checked)

| ₹ Cr (FY, March) | FY23 | FY24 | FY25 | FY26 | TTM Sep-26 |
|---|---|---|---|---|---|
| Revenue: Screener / NSE filing | 1,179 | 1,222 | 1,155 | 1,143.5 | 1,274 (stockanalysis) |
| Revenue: Yahoo (sheet) | 1,094 | 1,127 | 1,061 | 1,059 | — |
| Net profit: Screener | 198 | 156 | 174 | 141.1 | 181.7 (sum of quarters) |
| Net profit: Yahoo | 198 | 156 | 174 | 141 | — |
| OCF (Screener) | 213 | 221 | 227 | 190 | — |
| Capex (Yahoo) | 42 | 55 | 52 | 36 | — |
| Borrowings | 82 | 18 | 14 | 0 | 0 |

- **Revenue gap:** Yahoo's revenue is about 7% below Screener's. The FY26 NSE filing (₹1,14,349.5 lakh) and stockanalysis (₹11,435 M) both side with Screener, so Screener and the filing are used. Profit matches across all sources.
- **Share count:** 27.233 Cr shares after the 10:1 split (Oct 2025). The ₹180/share tender buyback of 1.00 Cr shares (₹180 Cr, July 2026; Chittorgarh, ScanX) took this to **26.233 Cr**. The Q2 FY27 filing confirms it: paid-up capital ₹2,623.3 lakh at ₹1 face value. Yahoo's 26.23 Cr is therefore correct.
- **Market cap:** ₹196.57 × 26.233 Cr = ₹5,156.6 Cr, which matches the sheet's ₹5,157 Cr.
- **TTM PAT:** ₹181.7 Cr, from Q3 FY26 ₹47.75 Cr + Q4 FY26 −₹0.15 Cr + Q1 FY27 ₹60.14 Cr + Q2 FY27 ₹73.94 Cr. That gives TTM EPS of ₹6.93 and PE of 28.4x (`financial_rigor.py verify-valuation`).
- **Q4 FY26:** the quarter carried a ₹49.2 Cr exceptional charge for the Right of Recompense settlement. FY26 exceptional items totalled ₹51.6 Cr, and FY25 had ₹18.6 Cr (NSE filings).
- **Q2 FY27:** the quarter included a ~₹18 Cr customs-duty refund. EBITDA margin was ~21% without it (company, via Multibagg/Univest).
- **Underlying TTM EPS:** ₹7.82 (est.). The Q4 charge is added back and the refund removed, both at a 25.2% tax rate.

## Gate 1 — Circle of competence ★★★★☆

- **Business:** Rolex Rings forges and machines bearing rings and automotive components (transmission, engine and chassis parts) in Rajkot. About half of revenue is exports to global bearing majors and auto OEMs/Tier-1s.
- **Q2 FY27 mix:** auto components ₹177 Cr (+68%) and bearing rings ₹153 Cr (+6.2%).
- **Key variables:**
  - US/European auto and industrial demand.
  - US tariffs. Management says the tariff disruption has ended and US sales doubled (Multibagg).
  - Steel pass-through.
  - EV transition risk to engine and transmission parts.
  - The planned defence and aerospace entry, with first revenue guided in 12–18 months.
- **On the other hand:** the business is a cyclical engineering job shop. Its ten-year direction depends on drivetrain mix shifts that cannot be forecast.

## Gate 2 — Is it a good business? ★★★☆☆

| Metric | Value | Benchmark | Result |
|---|---|---|---|
| ROE, 5-yr average (FY22-26) | 21.8% (calc on Screener equity) | >15% | Pass, but falling: 29% → 31% → 19% → 18% → 12% |
| Gross margin | ~50% (est., materials cost ₹542 Cr on ₹1,143 Cr FY26) | >40% | Partial. OPM is 20–23%, which is a forging-level margin |
| FCF (OCF − capex) | ₹171 / 166 / 175 / 154 Cr, FY23-26 | positive, ≈ PAT | Pass, FCF ≥ PAT |
| Capex intensity | 3–5% of sales | asset-light | Pass for now. The defence/aerospace move may raise it |
| Debt | Nil at Mar-26 and Sep-26 (from ₹615 Cr in FY16) | <3× PAT | Pass |

- **What passes:** debt is gone and FCF is real. 5-yr OCF/PAT is 1.14x (₹910 Cr vs ₹801 Cr).
- **On the other hand:**
  - EPS fell from ₹7.27 (FY23) to ₹5.18 (FY26), a −10.7%/yr 3-yr CAGR.
  - Revenue went nowhere from FY23 to FY26 (−3%).
  - The 5-yr EPS CAGR of 9.6% is flattered by the FY21 Covid base.

## Gate 3 — Moat ★★★☆☆

| Moat type | Present? | Evidence | Trend |
|---|---|---|---|
| Brand / pricing power | Weak | Raw-material pass-through business; margins 18–23% over 10 years | Flat |
| Switching costs | Moderate | Bearing and auto parts need long PPAP/qualification cycles with global OEMs | Stable |
| Network effect | No | — | — |
| Cost / scale | Moderate | Integrated forging plus machining in a low-cost Rajkot cluster | Stable |
| Technology / patents | Low | Process know-how, not IP | Defence/aerospace could add certification barriers (not yet) |

₹10,000 Cr would let a rival build the capacity, but not the qualifications quickly. Peers include Ramkrishna Forgings and Bharat Forge.

## Gate 4 — Management ★★★☆☆

- **Founders:** the Madeka family (promoters, 54.24% at Sep-26).
- **Capital allocation:** the record is good. Debt was cut from ₹615 Cr to nil, and cash was returned through a ₹180 Cr buyback rather than dividends (no dividends paid since listing).
- **CDR legacy:** the Right of Recompense charges (₹18.6 Cr FY25, ₹51.6 Cr FY26) are costs left over from the company's past debt restructuring.
- **Pledge:** promoter Manesh Madeka pledged 73 lakh shares (5.13% of promoter holding) as third-party pledges to Equitus Finance and Tata Capital in Dec 2025. Company debt is nil, so the pledge secures promoter-side borrowing.
- **Holding change:** promoter holding fell from 53.37% to 52.24% in the next quarter, about 0.31 Cr shares. Whether that was a sale or a pledge invocation is **not verified**.
- **Governance:** auditor S R B C & Co. LLP (EY network). Related-party transactions are **Grey: not verified**.

## Gate 5 — Margin of safety ★★☆☆☆

| Metric | Value | Band position |
|---|---|---|
| PE on TTM reported EPS ₹6.93 | 28.4x | 34th percentile of the FY21-26 band (median 32.2x, min 15.7x, max 46.3x; `india_data.py pe-band`, Screener EPS, 1,332 sessions) |
| PE on FY26 EPS ₹5.18 | 37.9x | 79th percentile |
| PE on underlying ₹7.82 (est.) | 25.1x | — |
| PB | 4.43x (BVPS ₹44.4, Sep-26) | — |
| FCF yield | 2.99% (FY26 FCF ₹154 Cr) | — |
| Dividend yield | 0% | — |

Three scenarios (`financial_rigor.py three-scenario`, from underlying EPS ₹7.82, 3 years):

| Scenario | EPS growth | Exit PE | EPS (FY29e) | Target | Change |
|---|---|---|---|---|---|
| Bull | 9%/yr | 30x | 10.13 | ₹303.8 | +54.6% |
| Base | 7%/yr | 24x | 9.58 | ₹229.9 | +17.0% |
| Bear | −8%/yr | 17x | 6.09 | ₹103.5 | −47.3% |

- **Base exit at 24x:** this is below the 32.2x band median on purpose. The band is priced on reported EPS that the charges depressed, so applying it to add-back EPS would double-count.
- **Bear case:** EPS falls back to about FY24–FY26 levels if the US/auto cycle turns. The 17x exit sits near the band's trough (15.7x min, 20.9x FY25 median).
- **TAM check:** the bull case implies roughly ₹1,600 Cr revenue (est.), small against global bearing-ring and forging demand, so no TAM cap applies.
- **Return:** base return is 5.4%/yr with no dividend. A 12%/yr base return needs ₹163.6 (est.).

## Gate 6 — Discipline

- **Momentum:** the stock is up 54.5% in a year after a strong Q2. This is a momentum signal, and the Q2 jump is partly one-off (₹18 Cr refund) and partly a tariff catch-up.
- **A 5-year halt:** acceptable on the balance sheet. The earnings path is uncertain.
- **200-word thesis:** "debt-free forger re-rating on US recovery and defence optionality". It can be written, but it relies on growth the last 3 years do not show.

## India red-flag checks

| Check | Input | Source / date |
|---|---|---|
| Promoter pledge | 5.13% of promoter shares (73 lakh), flat Jun→Sep-26; third-party, for promoter-side borrowing | Trendlyne SHP Sep-26; SAST disclosure Jan 2026 |
| Auditor | S R B C & Co. LLP; unmodified FY26 opinion per the Reg 33(3)(d) declaration; full report not read | NSE filing 16 May 2026 |
| Cash conversion | 5-yr OCF/PAT 1.14x. Receivables +14.0% vs revenue −1.0% (FY26); +42.9% vs +23.2% (Sep-26 vs Sep-25) | NSE Reg 33 statements; Screener |
| Related parties | Grey: not verified | — |
| Enforcement | No SEBI/ED/SFIO/CBI action found in one search | SEBI search, Dec 2026 |
| Surveillance (GSM/ASM) | Grey: not verified | — |
| Dilution | Share count down 3.7% (buyback) | NSE filing Q2 FY27 |
| Promoter holding change | 55.25% (Dec-23) → 54.24% (Sep-26); a 1.9-pt OFS/sale in Sep-24 plus 1.1 pt in Mar-26; the buyback lifted the % | Screener SHP |
| Contingent liabilities / CARO | Grey: not verified | — |

**Receivables:** the FY26 outgrowth (debtor days 61 → 70) and the H1 jump need an explanation. One possible explanation (guess) is longer export terms, with US shipments resuming in Q2. The rule marks this as a contested finding because OCF/PAT is above 1x.

## Key risks

1. **US tariffs and the export cycle.** Q2 FY27 may be a one-time catch-up rather than a trend.
2. **EV shift** in transmission and engine parts, against diversification into defence and aerospace, which is still unproven.
3. **Recurring "exceptional" charges.** Three straight years hit by the CDR legacy and other items, so the cleanness of earnings is not proven.
4. **Working capital.** Receivables are rising faster than sales.
5. **Promoter pledge** to NBFCs, plus an unexplained fall in holding in Mar-26.

## Mirror test

> "I buy Rolex Rings at ₹196.57 because:
> 1. the business is forging bearing rings and auto parts for global OEMs, which I understand;
> 2. its moat is qualification switching costs plus low-cost integrated forging, and it is stable, not widening;
> 3. management cleared ₹615 Cr of debt and bought back stock, but carries a promoter pledge and CDR-legacy charges, so it is partly trustworthy;
> 4. the price is about 85% of the base-case value in 3 years (₹229.9), which leaves no adequate margin of safety;
> 5. if I am wrong, the downside is about −47% (bear ₹103.5), cushioned only by a debt-free balance sheet."

**Fail.** Sentence 4 does not hold.

## Summary

Rolex Rings now has a clean, debt-free balance sheet and real free cash flow, and Q2 FY27 shows a sharp recovery. Against that, earnings fell from FY23 to FY26, exceptionals recur, and receivables are outgrowing sales. At 28x TTM (25x underlying, est.) the base case returns about 5%/yr. As Buffett says, "Price is what you pay; value is what you get." The rally has already priced in most of the recovery.

## Sources

- Numbers sheet (NSE price store + Yahoo annual statements), task prompt, 22 Dec 2026
- Screener.in, Rolex Rings (standalone data): https://www.screener.in/company/ROLEXRINGS/consolidated/
- stockanalysis.com financials: https://stockanalysis.com/quote/nse/ROLEXRINGS/financials/
- NSE iXBRL FY26 results (16 May 2026): https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_158340_16052026163816_iXBRL_WEB.html
- NSE iXBRL Q2 FY27 (4 Nov 2026): https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_209322_04112026152221_iXBRL_WEB.html
- NSE iXBRL Q2 FY26 (10 Nov 2025): https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_125547_10112025164259_iXBRL_WEB.html
- NSE iXBRL FY25 (30 May 2025): https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_96861_30052025182822_iXBRL_WEB.html
- Trendlyne shareholding Sep-26: https://trendlyne.com/equity/share-holding/612873/ROLEXRINGS/30-09-2026/rolex-rings-ltd
- Buyback: https://www.chittorgarh.com/buyback/rolex-rings-buyback-2026/223/ ; https://scanx.trade/stock-market-news/companies/rolex-rings-completes-buyback-of-10-000-000-equity-shares-at-180-per-share-offer-oversubscribed-5-71-times/46521672
- Q4 FY26 exceptional: https://univest.in/blogs/rolex-rings-q4-fy26-results ; Q2 FY27: https://univest.in/blogs/rolex-rings-q2-results-fy27-pat-74-crore ; https://www.multibagg.ai/market-pulse/articles/rolex-rings-q2-fy27-results-cmw50q5pa004l2gmfovzgtkbz
- Pledge: https://scanx.trade/stock-market-news/corporate-actions/rolex-rings-promoter-pledges-73-lakh-equity-shares-to-financial-institutions/28896600 (search snippet)
