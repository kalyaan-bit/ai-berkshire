# Ganesh Housing — Buffett Pre-Purchase Checklist

Data as of 22 Dec 2026. Price: NSE close 21 Dec 2026, ₹601.40. Latest filed results: Q2 FY27 (quarter to 30 Sep 2026, filed 30 Oct 2026). Latest audited year: FY26 (results filed 29 May 2026). All figures are consolidated, ₹ Cr, unless stated otherwise. This is a learning exercise, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❌ Fail** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return -12.3%/yr · flat-multiple return 9.4%/yr · price ceiling FAIL
- base-case return -12.3%/yr < 8%
- contested veto: Receivables outgrowing revenue => GREY at most
- contested veto: Related parties and group money => GREY at most
- Veto (contested): Receivables outgrowing revenue: 5-yr OCF/PAT 0.86x; full year receivables -15.1% vs revenue -46.7%; latest half-year -19.5% vs +23.4%; 3 years +224.4% vs -17.0%: Consolidated trade receivables ₹344 Cr (Mar-25) -> ₹292 Cr (Mar-26, NSE iXBRL ₹29,182 lakh) on revenue ₹959 -> ₹511 Cr; ₹90 Cr (Mar-23) -> ₹292 Cr over 3 yrs on revenue ₹616 -> ₹511 Cr; Sep-25 ₹546.9 Cr -> Sep-26 ₹440.1 Cr (stockanalysis quarterly; Screener ₹440 Cr) on H1 revenue ₹325 -> ₹401 Cr. FY22-26 OCF ₹1,333 Cr vs PAT ₹1,548 Cr (Screener). ₹387 Cr of loans given in FY26 sit in investing cash flow.
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹601.40 | 0.2% | 22.4x (reported) | ₹288 (price-only) | ₹136 (-77%) | ₹402 (-33%) | ₹899 (+50%) |

Exit PE 11.5x × base-case EPS ₹34.96 = base target; cap IPO PE n/ax / listed-peer median 23.8x (recent listing; peers with PE 0-150x)

Base-case EPS growth 9.2%/yr; cap none (facts.eps_history lacks six positive-ended years)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: Promoters' FY26 Reg 31(4) declaration: no encumbrance created during FY26 (scanx, Apr 2026); promoter holding flat at 73.06% Dec-23 to Sep-26 (Screener). Sep-26 SHP pledge column not read directly. |
| Receivables vs revenue | full year outgrowing, half-year reverses revenue (full year receivables -15.1% vs revenue -46.7%; latest half-year -19.5% vs +23.4%; 3 years +224.4% vs -17.0%); 5-yr OCF/PAT 0.86x: Consolidated trade receivables ₹344 Cr (Mar-25) -> ₹292 Cr (Mar-26, NSE iXBRL ₹29,182 lakh) on revenue ₹959 -> ₹511 Cr; ₹90 Cr (Mar-23) -> ₹292 Cr over 3 yrs on revenue ₹616 -> ₹511 Cr; Sep-25 ₹546.9 Cr -> Sep-26 ₹440.1 Cr (stockanalysis quarterly; Screener ₹440 Cr) on H1 revenue ₹325 -> ₹401 Cr. FY22-26 OCF ₹1,333 Cr vs PAT ₹1,548 Cr (Screener). ₹387 Cr of loans given in FY26 sit in investing cash flow. |
| Auditor | clean: FY26 standalone opinion unmodified, J M Parikh & Associates (Ahmedabad), no emphasis of matter; KAM on recoverability of advances to subsidiaries; consolidated opinion not read |
| Related parties and group money | contested: Consolidated current loans ₹957 Cr at Mar-26 (41% of net worth; NSE iXBRL ₹95,702 lakh), ₹1,484 Cr at Sep-26 (Screener), funded as borrowings rose ₹248 -> ₹732 Cr and cash fell to ₹7 Cr; counterparties outside the consolidated group not identified (not verified). Standalone CARO: 51% of loans to related parties, unsecured; ₹825 Cr security given to one company. SEBI warning letter (29 Apr 2025) on approval/disclosure of FY22-23 related-party transactions (Whalesbook). |
<!-- /render -->

<!-- render:stars -->
Competence ★★★☆☆ · Business ★★☆☆☆ · Moat ★★☆☆☆ · Management ★★☆☆☆ · Safety ★★☆☆☆
<!-- /render -->

## Information richness: Grade B

The company has been listed on BSE for decades and has 12 years of Screener history. NSE price history runs from Jan 2016 under the old symbol GANESHHOUC (2,404 sessions) and from Sep 2025 under GANESHHOU, after Ganesh Housing Corporation Ltd became Ganesh Housing Ltd. The tool's recent-listing test does not join the two symbols, so the generated price block calls this a "recent listing". That label is an artefact of the rename: the peer PEs are recorded only so the result passes validation (see data_issues). The FY23–FY26 annual reports could not be reached, so the loan counterparties, the consolidated auditor's report and the related-party note are not verified. Profit comes mostly from lumpy land sales, so any single year says little.

## Core data (two sources, cross-checked)

| Item (₹ Cr) | Source 1: Yahoo sheet | Source 2: Screener | Gap |
|---|---|---|---|
| Revenue FY26 | 506 | 511 | 1.0% |
| Net profit FY26 | 316 | 316 | 0% |
| Revenue FY25 | 958 | 959 | 0.1% |
| Net profit FY25 | 598 | 598 | 0% |
| Shares (Cr) | 8.34 | 8.34 (₹83.4 Cr equity at ₹10 face value; mcap ₹4,933 Cr / ₹592) | 0% |
| Market cap | ₹5,015 Cr (₹601.40 × 8.34 Cr) | ₹4,933 Cr at ₹592 intraday 22 Dec | price move only |

The two sources agree within 5%, so no third source was needed. The Mar-26 balance sheet comes from the NSE integrated iXBRL filing (29 May 2026): trade receivables ₹291.8 Cr, current loans ₹957.0 Cr, goodwill ₹223.9 Cr, CWIP ₹539.5 Cr, borrowings ₹304.9 Cr (₹155.8 Cr non-current plus ₹149.1 Cr current), equity ₹2,331 Cr.

| FY (Mar) | Sales | PAT | EPS ₹ | OCF | Debtor days |
|---|---|---|---|---|---|
| FY21 | 168 | -105 | -21.38 | 132 | 0 |
| FY22 | 383 | 71 | 8.47 | 41 | 111 |
| FY23 | 616 | 102 | 12.25 | 31 | 53 |
| FY24 | 891 | 461 | 55.25 | 638 | 50 |
| FY25 | 959 | 598 | 71.72 | 410 | 131 |
| FY26 | 511 | 316 | 37.93 | 213 | 209 |
| TTM Sep-26 | 588 | 224 | 26.85 | n/a | n/a |

## Gate 1 — Circle of competence ★★★☆☆

- **How it makes money.** It develops real estate in Ahmedabad, but profits come mainly from selling project land. In Q2 FY27, revenue was entirely project land sales (Univest / Multibagg reports of the results). Its main assets are the Million Minds Techspace IT/SEZ park and the Malabar projects.
- **Key variables.** The timing and price of land deals, plus Ahmedabad land values. Revenue swung from ₹959 Cr to ₹511 Cr in one year, and quarterly sales ranged from ₹91 Cr to ₹280 Cr.
- **Counter-point.** The business is easy to describe, but a land-sale P&L cannot be forecast from its own history. Management guides ₹1,000–1,200 Cr revenue for FY27 (Sovrenn, Q2 FY27 concall). H1 FY27 delivered ₹401 Cr, so the guidance needs about ₹600–800 Cr in H2 (est.).

## Gate 2 — Is it a good business? ★★☆☆☆

| Metric | Value | Benchmark | Result |
|---|---|---|---|
| ROE | 3-yr avg 29% (Screener). Last year 16%. TTM 9.5% on book ₹291 | >15% | Peak-cycle; falling |
| Margins | EBITDA margin 80.7% in Q2 FY27, 39.3% in Q1 (Multibagg) | >40% | Swings with the land mix |
| OCF / PAT, FY22–26 | 0.86x (₹1,333 / ₹1,548 Cr) | ≈1x | Below 1x; FY22–23 only 0.4x / 0.3x |
| Capex | ₹155–217 Cr a year in FY24–26 (Yahoo); CWIP ₹540 Cr | Light | Rising |
| Debt | ₹248 Cr (Mar-25) → ₹526 Cr (Mar-26) → ₹732 Cr (Sep-26) (Screener, incl. preference capital to Mar-26). Cash ₹7 Cr at Sep-26 | <3× PAT | 3.3× TTM PAT (est.) |

- **Money leaving through the loan book.** Current loans grew from ₹286 Cr (Mar-24) to ₹589 Cr, ₹988 Cr and then ₹1,484 Cr at Sep-26 (Screener). The FY26 cash-flow statement shows ₹387 Cr of loans given (NSE iXBRL), and that sits in investing, so OCF does not capture it.
  - Over the same period the company borrowed ₹277 Cr.
  - At Sep-26, loans equal about 61% of book equity (est.). They earn interest income (₹27 Cr received in FY26), but the counterparties are not verified.
- **Counter-point.** Debt is modest against ₹2,427 Cr of equity (Sep-26), and FY24–25 converted well: OCF of ₹638 Cr and ₹410 Cr.

## Gate 3 — Moat ★★☆☆☆

| Moat type | Present? | Evidence | Trend |
|---|---|---|---|
| Brand / pricing power | Weak | Regional Ahmedabad developer | Not verified |
| Switching costs | No | Land buyers are one-off | n/a |
| Network effects | No | n/a | n/a |
| Cost / scale | Partial | Low-cost legacy land bank (est.) | It shrinks as the land is sold |
| Regulatory / licences | Partial | SEZ/IT park approvals (not verified) | Not verified |

A competitor with ₹100 Cr could not easily buy the same land at historical cost. That is a land-cost advantage rather than a moat: it is used up as the land is sold.

## Gate 4 — Management ★★☆☆☆

| Check | Assessment |
|---|---|
| Promise vs delivery | Revenue fell 47% in FY26 after the FY25 peak. FY27 guidance of ₹1,000–1,200 Cr is untested |
| Capital allocation | Borrowed to grow an unsecured loan book. Dividend of ₹1.5 per share (about 4% payout on FY26 EPS, est.) |
| Ownership | Promoter (Patel family) holding 73.06%, flat from Dec-23 to Sep-26 (Screener). It rose from 54.4% before FY22, when equity capital went from ₹49 Cr to ₹83 Cr (reason not verified) |
| Governance | Standalone CARO: unsecured business advances to related parties are 51% of loans granted, plus ₹825 Cr of security given to "Others" with no explanation. The FY25 auditor made related-party disclosure a key audit matter. A 2025 AGM resolution covered a material RPT with Madhukamal Real Estate Investment Pvt Ltd (a group company) |
| Auditor | J M Parikh & Associates, Ahmedabad. FY26 standalone opinion unmodified, no emphasis of matter |
| Key-person risk | Founder-family run. Not verified |

## Gate 5 — Margin of safety ★★☆☆☆

| Metric | Value | Context |
|---|---|---|
| PE (TTM) | 22.4x (₹601.40 / ₹26.85) | Above the long-band median of 11.7x; 15.9x on FY26 EPS |
| PE band, FY16–FY25 (GANESHHOUC) | median 11.7x, p25 6.7x, p75 29.0x, 1,846 sessions | Wide range: 6–7x pre-FY20, 34–39x in FY23–24 |
| PE band, Sep-25 to Dec-26 (GANESHHOU) | median 16.7x, 314 sessions | Kept separate from the long band |
| Listed peers (Screener, 22 Dec) | median 23.8x across 8 developers (Arvind SmartSpaces 15.5x, Sunteck 22.6x, Godrej 39.5x and others) | Mostly residential developers with recurring sales |
| PB | 2.07x (book ₹291, Sep-26) | |
| Dividend yield | 0.25% (₹1.5 regular) | |
| FCF yield | FY26 OCF ₹213 Cr minus capex ₹183 Cr = ₹30 Cr, about 0.6% (est.) | |

Scenarios, from `financial_rigor.py three-scenario` with a 3-year horizon from TTM EPS ₹26.85:

| Case | EPS growth/yr | Exit PE | EPS in 3 yrs | Target |
|---|---|---|---|---|
| Bull | 23% (the FY27 guidance is met and sustained) | 18x | 49.96 | ₹899 |
| Base | 9.2% | 11.5x | 34.96 | ₹402 |
| Bear | -9% (the land bank runs down) | 6.7x | 20.23 | ₹136 |

- **Exit multiples.** The base case uses 11.5x, just below the 10-year own-band median of 11.7x. Peers trade higher (median 23.8x), but their earnings are recurring sales, not land deals.
- **Bear anchor.** It uses FY26-scale earnings falling toward the ₹20 range seen in TTM quarters (₹5–8 a quarter), at the band's p25 of 6.7x. That is the multiple the stock traded at in FY16–FY20.
- **Band caveat.** EPS before FY22 is on Screener's old 4.9 Cr share basis. If the FY22 rise in share capital was a bonus, those PEs are overstated (not verified).
- **Bull check.** Bull-case EPS of ₹50 is below the ₹72 earned in FY25, so it does not assume more than the company has already earned.
- **If wrong.** The bear case is -77%.

## Gate 6 — Discipline

- The stock is down 25% over the year, and a land-sale FY27 guidance could tempt a "recovery" buy. That is a forecast, not evidence.
- Holding through a 5-year trading suspension depends on knowing where ₹1,484 Cr of loans sits. That is not known.
- The buy case cannot be written in 200 words without the phrase "assuming the loans are recoverable".
- Liquidity: average daily turnover is ₹2.4 Cr (20 sessions), so even small positions are hard to exit.

## India red-flag checks

| Check | Input | Source | Result |
|---|---|---|---|
| Promoter pledge | 0%: the FY26 declaration says no encumbrance | scanx, Apr 2026 | Pass (the Sep-26 SHP was not read directly) |
| Auditor | J M Parikh & Associates; FY26 standalone opinion unmodified | indiainfoline | Clean, but the consolidated opinion was not read |
| Cash conversion | 0.86x OCF/PAT FY22–26; receivables -15% vs revenue -47% in FY26; +224% vs -17% over 3 years; H1 -19.5% (₹547 → ₹440 Cr) vs revenue +23% | Screener, NSE iXBRL, stockanalysis | Contested: the half-year reverses the outgrowth |
| Related-party money | ₹957 Cr current loans (Mar-26); standalone 51% to related parties; ₹825 Cr security | NSE iXBRL, CARO | Contested: counterparties not verified |
| Enforcement | One search found no SEBI/ED/SFIO order against the company or promoters; only a SEBI warning letter (29 Apr 2025) on the approval and disclosure of FY22–23 related-party transactions | Whalesbook; web search | No order found; the warning letter is counted under related parties |
| Surveillance (GSM/ASM) | Not checked | n/a | Grey: not verified |
| Dilution | 8.34 Cr shares flat since FY22 | Screener | Pass |
| Promoter holding change | +18.7 percentage points in FY22 (up, not down) | Screener | n/a |
| Contingent liabilities | Not read | n/a | Grey: not verified |
| Free float / liquidity | 27% float; ₹2.4 Cr a day | sheet | ⚠️ thin |

## Key risks

1. **Unidentified loan book.** It is ₹1,484 Cr at Sep-26, more than half of equity, unsecured in part, and funded partly by new short-term debt (₹4 Cr → ₹528 Cr in 18 months).
2. **Lumpy earnings.** TTM PAT is down 58%. Each quarter depends on one or two land deals.
3. **Receivables stretch.** Debtor days rose from 50 to 209 (FY24 → FY26), and receivables reached ₹440 Cr at Sep-26 on ₹401 Cr of H1 revenue.
4. **Possible interest capitalisation.** Screener flags it, and CWIP is ₹540 Cr. Not verified.
5. **Counter-point.** If the FY27 guidance of ₹1,000–1,200 Cr is met, TTM PE falls quickly. The bull case of ₹899 reflects that.

## Mirror test

> "I buy Ganesh Housing at ₹601.40 because:
> 1. The business is selling Ahmedabad land, which I understand, but its earnings cannot be forecast;
> 2. Its edge is low-cost legacy land, which narrows as the land is sold;
> 3. Management has lent ₹1,484 Cr to parties I cannot identify, so trust is not established;
> 4. The price is about 1.5× the base-case value of ₹402, so there is no margin of safety;
> 5. If I am wrong, the downside of -77% in the bear case is not controlled."

**Fail.** Sentences 3–5 cannot be completed in favour.

## Summary

Ganesh Housing earned a land-sale windfall in FY24–FY25 that is now fading: TTM EPS is ₹26.85 against ₹71.72 at the peak. At 22x TTM, against a 10-year own-band median of 11.7x, the base case (9%/yr EPS growth, 11.5x exit) values it at ₹402, about -12%/yr.

The receivables check is contested because the latest half-year reverses the outgrowth. The bigger question is a fast-growing unsecured loan book funded with fresh debt, whose counterparties are not verified. Price alone decides the Fail.

Munger: "Show me the incentive and I will show you the outcome." Here the incentive is invisible, because where the money goes is not disclosed in anything read.

## Sources

1. Numbers sheet: NSE price store and Yahoo annual statements (`tools/stage2.py prompt`, 22 Dec 2026).
2. Screener.in consolidated page, plus its balance-sheet and cash-flow schedules API (company id 1091), fetched 22 Dec 2026.
3. NSE integrated filing, FY26 consolidated results (iXBRL, 29 May 2026): https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_164069_29052026202125_iXBRL_WEB.html
4. FY26 standalone auditor's report and CARO, J M Parikh & Associates: https://www.indiainfoline.com/company/ganesh-housing-ltd/reports/auditors-report
5. Q2 FY27 results coverage: https://www.multibagg.ai/market-pulse/articles/ganesh-housing-q2-profit-falls-cmvv337ik00am2klzgmd1okt5 ; https://univest.in/blogs/ganesh-housing-corporation-q2-results-fy27-pat-67-crore
6. Q2 FY27 concall guidance: https://www.sovrenn.com/knowledge/ganesh-housing-q2-fy27-concall-rs-1-000-1-200-cr-revenue-guidance-outlook
7. Promoter no-encumbrance declaration for FY26: https://scanx.trade/stock-market-news/companies/ganesh-housing-promoters-declare-no-encumbrance-in-fy26/43095592
8. stockanalysis quarterly balance sheet (Sep-25 receivables ₹5,469 mn): https://stockanalysis.com/quote/bom/526367/financials/balance-sheet/?p=quarterly
9. SEBI warning letter coverage: https://www.whalesbook.com/corporate-news/English/sebiexchange/Ganesh-Housing-Gets-SEBI-Warning-Letter-Over-Related-Party-Transactions/6a1d5df08133c0299541bf24
10. Peer PEs: Screener pages for ARVSMART and SUNTECK, including the ARVSMART peer table (22 Dec 2026).
11. Q2 FY26 results (Sep-25 quarter sales ₹174 Cr, PAT ₹108 Cr): https://www.business-standard.com/markets/capital-market-news/ganesh-housing-consolidated-net-profit-declines-31-80-in-the-september-2025-quarter-125110601565_1.html
