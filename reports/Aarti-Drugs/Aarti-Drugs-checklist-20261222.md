# Aarti Drugs — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹527.85). Latest filed results: Q2 FY27 (quarter to 30 Sep 2026, announced early Nov 2026); latest audited year FY26 (results filed 15 May 2026, annual report filed 2 Sep 2026). Currency: INR, ₹ crore unless stated. For study only, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❌ Fail** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return 1.8%/yr · flat-multiple return 5.4%/yr · price ceiling FAIL
- base-case return 1.8%/yr < 8%
- contested veto: Promoter pledge rising => GREY at most
- Veto (contested): Promoter pledge rising: pledged share rising 3 consecutive quarters to 2.51%
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹527.85 | 0.4% | 21.0x (reported) | ₹397 (price-only) | ₹301 (-43%) | ₹552 (+4%) | ₹801 (+52%) |

Exit PE 19x × base-case EPS ₹29.03 = base target; cap PE-band median 20.0x (screener-10y, 10 yrs)

Base-case EPS growth 5.0%/yr; cap none (5-yr EPS CAGR -6.6% is not positive)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 2.51% of promoter shares, secures promoter_borrowing, rising 3 quarters: 1,239,771 promoter shares pledged since the Mar-26 quarter (nil Dec-23 to Dec-25); flat share count, so the % of promoter holding rose 2.47% -> 2.50% -> 2.51% (Mar/Jun/Sep-26) only as promoter holding fell; Sep-26 SHP via Trendlyne; purpose not verified |
| Receivables vs revenue | not outgrowing revenue (full year receivables +10.5% vs revenue +7.5%; latest half-year +25.8% vs +22.9%; 3 years -4.0% vs -5.6%); 5-yr OCF/PAT 1.17x: Consolidated trade receivables ₹829.9 Cr (Mar-26) vs ₹751.2 Cr (Mar-25), audited statement of assets and liabilities filed 15 May 2026; revenue ₹2,565 vs ₹2,387 Cr (Screener). H1: receivables ₹905 Cr (Sep-26) vs ₹720 Cr (Sep-25) per stockanalysis; H1 revenue ₹1,529 vs ₹1,244 Cr (Screener quarters). FY22-26 OCF ₹1,061 Cr vs PAT ₹906 Cr |
| Auditor | clean: Gokhale & Sathe (FRN 103264W): unmodified opinion on FY26 standalone and consolidated results, Reg 33 declaration filed 15 May 2026 |
<!-- /render -->

<!-- render:stars -->
Competence ★★★★☆ · Business ★★☆☆☆ · Moat ★★☆☆☆ · Management ★★★☆☆ · Safety ★★☆☆☆
<!-- /render -->

## Information richness: Grade A

The company has been listed for decades, Screener has 12 years of consolidated statements, and the audited FY26 filing was read. Gaps: the FY26 annual report notes (related parties, full contingent liabilities) were not read, and the NSE Q2 FY27 filing could not be fetched (NSE API blocked), so the September half-year balance sheet comes from stockanalysis.com.

## Core data (two sources, cross-checked)

| Item (₹ Cr) | Source 1: numbers sheet (Yahoo/NSE) | Source 2: Screener consolidated | Gap |
|---|---|---|---|
| Revenue FY26 | 2,521 | 2,565 | 1.7% |
| Revenue FY25 | 2,369 | 2,387 | 0.8% |
| Net profit FY26 | 195 | 195 | 0% |
| Net profit FY25 | 168 | 168 | 0% |
| OCF FY26 | 254 | 254 | 0% |
| Borrowings Mar-26 | 577 | 577 | 0% |
| Shares (Cr) | 9.13 | 9.1 (₹91 Cr capital at ₹10 FV); stockanalysis 9.127 | <1% |
| Market cap | 4,818 (₹527.85 × 9.127 Cr) | 4,811 | 0.1% |

No gap is over 5%, so a third source was not needed for the P&L. stockanalysis.com was used only for the share count and the half-year receivables. Its Mar-26 and Mar-25 receivables (₹829.9 / ₹751.2 Cr) match the audited filing (82,987 / 75,118 lakh), which supports using it for Sep-26 and Sep-25.

**Bonus/split check:** equity capital rose from ₹23 Cr (Mar-20) to ₹93 Cr (Mar-21), and Screener's FY20 EPS of ₹15.17 matches PAT of ₹141 Cr on about 9.3 Cr shares. Its per-share history is therefore already on today's share base. The bonus ratio and date were not fetched. Equity capital fell from ₹93 Cr to ₹91 Cr over FY23–25, which fits buybacks (not verified in detail).

| FY (Mar) | Sales | OPM | PAT | EPS ₹ | OCF | Capex (sheet) | FCF |
|---|---|---|---|---|---|---|---|
| FY21 | 2,155 | 20% | 280 | 30.09 | 155 | n/a | n/a |
| FY22 | 2,489 | 13% | 205 | 22.14 | 70 | n/a | n/a |
| FY23 | 2,716 | 11% | 166 | 17.96 | 133 | 165 | -32 |
| FY24 | 2,529 | 13% | 172 | 18.65 | 359 | 226 | 133 |
| FY25 | 2,387 | 12% | 168 | 18.42 | 245 | 177 | 68 |
| FY26 | 2,565 | 12% | 195 | 21.36 | 254 | 173 | 81 |
| TTM Sep-26 | 2,851 | 13% | 229 | 25.08 | — | — | — |

Q2 FY27 was a record quarter: revenue ₹826 Cr and PAT ₹83 Cr, against ₹653 Cr and ₹45 Cr a year earlier (Screener; reported by Equitybulls and Investywise).

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** it makes bulk APIs (metformin, ciprofloxacin and other antibiotics, NSAIDs, anti-fungals) at Tarapur and Sarigam, plus some formulations through its subsidiary Pinnacle Life Science. It sells to domestic formulators and exports. This is a volume and cost business.
- **Ten years out:** generic APIs will still be needed. India's China+1 push and the PLI scheme favour domestic API capacity.
- **Key variables:** Chinese intermediate and API prices, raw-material spreads, capacity use of new blocks, export regulatory approvals.
- But: profits swing with the commodity cycle. FY21 EPS was ₹30, FY23 ₹18, which makes any single year hard to read.

## Gate 2 — Is it a good business? ★★☆☆☆

| Metric | Value | Benchmark | Result |
|---|---|---|---|
| ROE (5-yr, Screener) | 15% (3-yr 13%, latest 13.4%) | >15% | Borderline / Fail |
| Margin | OPM 11–13% since FY22 (20% in FY21); gross margin not verified | >40% gross | Fail (commodity API) |
| FCF | -₹32 Cr to +₹133 Cr, FY23–26; FCF yield 1.7% | ≈ PAT | Fail (FCF well below PAT) |
| Capex intensity | ₹165–226 Cr/yr, about 90% of PAT | asset-light | Fail |
| Debt / PAT | 577 / 195 = 2.96x | <3x | Pass (just) |

Cash conversion is adequate: FY22–26 OCF of ₹1,061 Cr against PAT of ₹906 Cr gives 1.17x. Debtor days are long and drifting up: 102 in FY24, 115 in FY25, 118 in FY26. But the latest half year turned better: H1 FY27 PAT of ₹133 Cr is 51% above H1 FY26 (₹99 Cr), with OPM back to about 13% for the TTM.

## Gate 3 — Moat ★★☆☆☆

| Moat type | Present? | Evidence | Direction |
|---|---|---|---|
| Brand / pricing power | No | API buyers buy on price and spec; OPM fell from 20% to 11–13% after FY21 | — |
| Switching costs | Weak | Drug master files and regulatory filings give some stickiness with regulated-market customers | Stable |
| Network effects | No | — | — |
| Cost / scale | Moderate | Large-scale metformin and antibiotic volumes; backward integration into intermediates (company claim, not verified) | Unclear; Chinese pricing sets the ceiling |
| Tech / patents | No | Off-patent molecules | — |

A competitor with ₹10,000 Cr could build equal capacity. What it could not quickly copy is the regulatory approvals and the customer relationships. The Tarapur site was put on a USFDA import alert in 2015 after a 2013 warning letter (Whalesbook, not checked against the FDA). Current status of that alert was not verified.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Honesty (promise vs delivery) | No integrity finding. The SEBI orders that searches returned concern Arvind Remedies, not Aarti Drugs. An undated SEBI administrative warning to the company secretary under insider-trading rules appears in one search snippet; not verified. |
| Capital allocation | Steady capex and small buybacks (equity capital ₹93 Cr to ₹91 Cr). Payout is low: yield 0.37%. Returns on the capex have been weak, with ROCE falling from 21% (FY22) to 12% (FY26). |
| Alignment | The Gogri/Dedhia promoter family holds 54.07% (Sep-26), down from 57.47% (Dec-23), a fall of 3.4 points with no stated reason found. |
| Owner mindset | Family-run since 1984. Chairman Emeritus and promoter Chandrakant Vallabhaji Gogri died on 15 Nov 2026 (Screener event note). |
| Governance | Auditor Gokhale & Sathe; FY26 opinion unmodified. Related-party transactions were not read (Grey: not verified). |
| Tax disputes | The company won a GST/IGST case (₹230.7 Cr proposed demand plus penalty, FY17–22). The Supreme Court reportedly dismissed the department's appeal (Tijori Alerts; the March 2026 NSE filing cites ₹209.98 Cr). The FY26 audit report lists about ₹58 Cr of indirect-tax and ₹92 Cr of income-tax demands under appeal (IIFL copy), about 10% of net worth (est.). |

## Gate 5 — Margin of safety ★★☆☆☆

| Metric | Value | History | Result |
|---|---|---|---|
| PE (TTM) | 21.0x (₹25.08) | 59th pct of FY16–26 band (median 20.0x) | Fair to full |
| PE (FY26 EPS) | 24.7x | 74th pct | Full |
| PB | 3.11x (BVPS ₹169.7) | — | Full for a 13% ROE |
| Dividend yield | 0.37% | — | Low |
| FCF yield | 1.7% (FY26) | — | Thin |

Three scenarios (financial_rigor three-scenario; TTM EPS ₹25.08, 3 years):

| Scenario | EPS growth/yr | Exit PE | EPS FY29 (est.) | Target ₹ | Basis |
|---|---|---|---|---|---|
| Bull | 10% | 24x | 33.38 | 801 | New capacity fills and spreads hold; FY23–25 band median is about 25x |
| Base | 5% | 19x | 29.03 | 551.6 | Growth below the 3-yr EPS CAGR (5.9%); exit just below the 10-yr median of 20.0x |
| Bear | -5% | 14x | 21.50 | 301 | EPS back to the FY26 level (₹21.4) at about the FY19 median of 13.8x |

- **Ceiling check:** bull revenue (est.) of about ₹3,800 Cr in FY29 is a modest share of India's API market, so no TAM cap binds.
- **Base return:** about 1.8%/yr including the dividend. Holding today's multiple gives 5.4%/yr. Both are below the 8% line.
- **Entry price:** about ₹397 for 12%/yr in the base case (est.).
- **Downside if wrong:** -43% in the bear case.
- **Counter-case:** H1 FY27 EPS annualised is about ₹29, already the base case's FY29 figure. If the Q2 run rate holds, the base case is too low. But the record is peak-then-fade: ₹30 in FY21, ₹18 in FY23. One strong quarter (₹9.09 EPS in Q2) is not a trend.

## Gate 6 — Discipline

- **FOMO:** the price is up 38% in a year after a record quarter, while the 5-yr price CAGR is 0.4%. Buying now would be chasing the move.
- **A 5-year trading halt:** acceptable only at a price that pays for the cycle risk. ₹528 does not.
- **The 200-word thesis:** "a cyclical upswing in a commodity API maker" fits in 200 words, but it is a timing call, not a compounding thesis.

## India red-flag checks

| Check | Input | Source / date | Finding |
|---|---|---|---|
| Promoter pledge | 2.51% of promoter shares pledged (1,239,771 shares), nil until Dec-25 | Trendlyne SHP, Sep-26 | Under 25%. The % has risen three quarters in a row, but only because promoter holding fell after one new pledge in the Mar-26 quarter. The code counts this as contested. What the pledge secures is not verified. |
| Auditor | Gokhale & Sathe, unmodified FY26 opinion | NSE filing, 15 May 2026 | Clean |
| Cash conversion | OCF/PAT 1.17x (FY22–26) | Screener | Pass |
| Receivables | FY26 receivables +10.5% vs revenue +7.5%. H1 +25.8% vs +22.9%. 3-yr -4.0% vs -5.6% | NSE FY26 filing; stockanalysis; Screener | Under the 5-point margin |
| Related parties | Not read | — | Grey: not verified |
| Enforcement | None found against Aarti Drugs or its promoters | SEBI search, Dec 2026 | No finding (warning snippet not verified) |
| GSM / ASM | Not verified. Turnover ₹27.8 Cr/day | Numbers sheet | Grey: not verified |
| Dilution | Share count down (9.26 Cr to 9.13 Cr, FY23–26) | Yahoo / Screener | Pass |
| Promoter holding trend | -3.4 points in 3 years | Screener SHP | Under 10 points |
| Contingent liabilities | About ₹150 Cr of tax demands (est.), about 10% of net worth | IIFL copy of the audit report | Under 50%. Full note not read. |

## Key risks

1. Chinese API and intermediate dumping compresses spreads, as in FY22–23.
2. New capacity under-fills, so the capex earns below its cost of capital (ROCE is already 12%).
3. Rising debtor days (118) tie up working capital. Debt stays near ₹600 Cr.
4. Succession and family-holding changes after the promoter's death (Nov 2026).
5. Regulatory risk: USFDA status at Tarapur and pending tax appeals (about ₹150 Cr, est.).

## Mirror test

> "I buy Aarti Drugs at ₹528 because:
> 1. the business is making bulk generic APIs at scale; I understand it;
> 2. its moat is scale and regulatory approvals, which are shallow and not widening;
> 3. management is a long-tenured family, competent but with no standout capital-allocation record; ROCE has fallen from 21% to 12%;
> 4. the price is about 96% of my base-case value three years out (₹551.6), so there is no margin of safety;
> 5. if I am wrong, the downside is -43% to a cycle-trough multiple, and that is not well controlled."

**Fail.** Sentences 4 and 5 do not support a purchase.

## Summary

Aarti Drugs is a well-run, mid-cycle commodity API maker. It earns a 13% ROE with OCF/PAT of 1.17x, and it has no auditor or enforcement problems. But the 5-yr EPS CAGR is -6.6% (FY21 peak), FCF is about 40% of PAT, and the stock trades at 21x TTM, around its 10-year median. The base case (5% EPS growth, 19x exit) returns about 1.8%/yr. Buffett: "It's far better to buy a wonderful company at a fair price than a fair company at a wonderful price." This is a fair company at a fair price, which is neither.

## Sources

- Numbers sheet (source 1): NSE price store + Yahoo annual statements, via `tools/stage2.py prompt`, 22 Dec 2026
- Screener consolidated (source 2): https://www.screener.in/company/AARTIDRUGS/consolidated/ (fetched 22 Dec 2026)
- NSE filing, FY26 audited results, assets and liabilities, Reg 33 unmodified-opinion declaration: https://nsearchives.nseindia.com/corporate/AARTIDRUGS_15052026185251_ADL.pdf
- stockanalysis quarterly balance sheet: https://stockanalysis.com/quote/nse/AARTIDRUGS/financials/balance-sheet/?p=quarterly
- Trendlyne shareholding (pledge): https://trendlyne.com/equity/share-holding/13/AARTIDRUGS/latest/aarti-drugs-ltd
- Q2 FY27 results coverage: https://www.equitybulls.com/news/378462/aarti-drugs-limited-announces-q2-h1-fy27-results ; https://www.investywise.com/aarti-drugs-approved-unaudited-financial-results/
- GST case: https://nsearchives.nseindia.com/corporate/AARTIDRUGS_16032026202405_ADL.pdf ; https://www.tijorialerts.com/company-updates/aarti-drugs-secures-supreme-court-dismissal-of-gst-department-challenge-141270/
- Auditor report summary (tax demands): https://www.indiainfoline.com/company/aarti-drugs-share-price/auditors-report/2975
- SEBI search results (Arvind Remedies orders, not Aarti Drugs): https://www.sebi.gov.in/sebi_data/attachdocs/apr-2023/1682679608810_1.pdf ; https://www.sebi.gov.in/sebi_data/attachdocs/jun-2023/1687172407007_1.pdf
- PE band: `python3 tools/india_data.py pe-band AARTIDRUGS` with Screener FY16–26 EPS
