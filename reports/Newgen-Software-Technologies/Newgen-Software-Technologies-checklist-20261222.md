# Newgen Software Technologies — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹383.90). Latest filed results: Q2 FY27 (quarter and half-year to 30 Sep 2026, board approval 23 Oct 2026). Latest audited year: FY26 (to 31 Mar 2026, results 30 Apr 2026). All amounts ₹ Cr, consolidated, unless stated otherwise. For study only, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❌ Fail** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return 15.2%/yr · flat-multiple return 6.1%/yr · price ceiling GREY
- flat-multiple on underlying EPS 6.1%/yr is lower than on reported 9.6%/yr: the lower is used (one-offs can only make the test harder)
- base-case return 15.2%/yr >= 12%
- flat-multiple return 6.1%/yr < 12%: PASS capped at GREY
- fired veto: Receivables outgrowing revenue => FAIL
- Veto (fired): Receivables outgrowing revenue: 5-yr OCF/PAT 0.83x; full year receivables +27.2% vs revenue +5.9%; latest half-year +23.4% vs +8.0%; 3 years +79.5% vs +61.6%: Consolidated trade receivables Rs556.7 Cr (Mar-25) -> Rs708.2 Cr (Mar-26), revenue Rs1,486.9 -> Rs1,574.4 Cr (NSE FY26 results, IR Q2 FY26 PDF); Sep-25 Rs514.7 Cr -> Sep-26 Rs635.0 Cr, H1 revenue Rs721.4 -> Rs778.9 Cr (IR Q2 FY26 PDF, NSE Q2 FY27 iXBRL); 3y Mar-23 to Mar-26 incl. contract assets (stockanalysis); FY22-26 OCF Rs1,007 Cr vs PAT Rs1,209 Cr (Screener)
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹383.90 | 1.6% | 17.1x (reported) | ₹402 (price-only) | ₹291 (-24%) | ₹564 (+47%) | ₹929 (+142%) |

Exit PE 20x × base-case EPS ₹28.20 = base target; cap PE-band median 25.0x (screener-10y, 9 yrs)

Base-case EPS growth 4.5%/yr; cap 18.5% (lower of 5-yr EPS CAGR 18.5% and 20%)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: 0% pledged Sep-25 to Sep-26 (Finology); company Dec-25 SHP: no pledge/NDU; promoter no-encumbrance declarations April 2026 |
| Receivables vs revenue | outgrowing revenue (full year receivables +27.2% vs revenue +5.9%; latest half-year +23.4% vs +8.0%; 3 years +79.5% vs +61.6%); 5-yr OCF/PAT 0.83x: Consolidated trade receivables Rs556.7 Cr (Mar-25) -> Rs708.2 Cr (Mar-26), revenue Rs1,486.9 -> Rs1,574.4 Cr (NSE FY26 results, IR Q2 FY26 PDF); Sep-25 Rs514.7 Cr -> Sep-26 Rs635.0 Cr, H1 revenue Rs721.4 -> Rs778.9 Cr (IR Q2 FY26 PDF, NSE Q2 FY27 iXBRL); 3y Mar-23 to Mar-26 incl. contract assets (stockanalysis); FY22-26 OCF Rs1,007 Cr vs PAT Rs1,209 Cr (Screener) |
| Auditor | clean: Walker Chandiok & Co LLP; FY26 results filed with declaration of unmodified opinion (NSE, 30 Apr 2026); Q2 FY27 limited review without qualification |
<!-- /render -->

<!-- render:stars -->
Competence ★★★★☆ · Business ★★★★☆ · Moat ★★★☆☆ · Management ★★★☆☆ · Safety ★★★★☆
<!-- /render -->

## Information richness: Grade A

The company has been listed since Jan 2018 and files clean iXBRL results with NSE. Screener shows 12 years of statements. The period-end balance sheets resolve the main question here, receivables, so this grade comes with a consensus-trap warning: the headline ratios (ROE about 20%, almost no debt, PE 17x) look clean, but the balance sheet points the other way.

## Core data (two sources, cross-checked)

| Item (₹ Cr) | Sheet (Yahoo/NSE) | Screener | Gap | Primary filing |
|---|---|---|---|---|
| Revenue FY26 | 1,574 | 1,574 | 0% | 1,574.40 (NSE FY26 results) |
| Net profit FY26 | 301 | 301 | 0% | EPS ₹21.38 basic (NSE) |
| Revenue FY25 | 1,487 | 1,487 | 0% | 1,486.88 (IR Q2 FY26 PDF) |
| Shares (Cr) | 14.12 | n/a (equity capital ₹141 Cr, FV ₹10) | — | 14.151 (paid-up ₹14,151.29 lakh, Sep-26) |
| Market cap | 5,419 | 5,327 at ₹374 intraday on 22 Dec | — | ₹383.90 × 14.151 = **₹5,432.6 Cr** (financial_rigor calc) |
| TTM revenue / PAT | — | 1,632 / 319 | — | Q2 FY27 rev 422.2, H1 778.9 (NSE iXBRL) |

- Sources 1 and 2 agree within 1%, so no third source was needed for P&L items. The share count comes from the Sep-26 filing. A 1:1 bonus in Jan 2024 (sheet factor ×0.5) is already reflected in Screener's EPS: FY23 ₹12.64 = 177 / 14.0 Cr.
- TTM EPS is ₹22.39, so PE is 17.15x. PB is 2.93x on Sep-26 equity of ₹1,852.7 Cr (BVPS ₹130.93). FCF yield is 4.09% on FY26 FCF of ₹222 Cr. Dividend: ₹6.00 final for FY26, a 1.56% yield. All figures from `financial_rigor.py verify-valuation`.
- One-offs: FY26 unallocated costs include a labour-code charge of ₹30.06 Cr and a legal-claim provision of ₹13.37 Cr (Q2 FY27 filing note). They fall inside the TTM window. Underlying TTM EPS is about ₹24.7 (est., 25% tax assumed), or about 15.5x.

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** Newgen licenses and subscribes out its low-code platform NewgenONE (BPM, content services, customer communications) to banks, insurers, governments and healthcare. It then earns annuity revenue from AMC/ATS, SaaS and implementation services. Revenue by region in Q2 FY27: EMEA, USA, APAC and India (segment table, NSE iXBRL).
- **Ten years out:** the likely business is still workflow and document automation for regulated enterprises. The open question is whether AI agents (it has launched Agent Studio and AI Studio) strengthen the platform or commoditise it.
- **Key variables:** large-deal conversion (Q2 FY27 license revenue −19.2%, India −12.6%, APAC −6.4%, per the InvestyWise call summary), annuity mix, collections, and generative-AI substitution of low-code BPM.
- But on the other side, project-based revenue from government and Indian banks is lumpy, so the quarterly pattern is hard to forecast from outside.

## Gate 2 — Is it a good business? ★★★★☆

| Metric | Value | Benchmark | Judgement |
|---|---|---|---|
| ROE (5-yr avg) | 21% (Screener 5-yr); 19.6% current | >15% | Pass |
| Operating margin | 25–26% (FY25–TTM); gross margin not disclosed | >40% gross | Grey: not verified (software; likely high) |
| FCF | FY22–26 OCF ₹1,007 Cr vs PAT ₹1,209 Cr = **0.83x** | ≈ net profit | Weak |
| Capex intensity | ₹10–23 Cr a year (sheet) | asset-light | Pass |
| Debt | Borrowings ₹39 Cr (leases) vs PAT ₹301 Cr; cash and investments about ₹1,180 Cr (Sep-26 iXBRL) | <3 years of profit | Pass |

- Revenue grew at a 19% 5-yr CAGR and profit at 21% (Screener). Growth has stalled: FY26 revenue +5.9%, PAT −4%, TTM +6%.
- But on the other side, cash conversion is the weak spot. Trade receivables rose 27.2% in FY26 against revenue up 5.9%, and debtor days went from 137 to 164 (Screener). The FY26 balance sheet also carries about ₹127 Cr of contract assets (unbilled). Rising working capital is why OCF has trailed PAT for five years.

## Gate 3 — Moat ★★★☆☆

| Moat type | Present? | Evidence | Wider or narrower? |
|---|---|---|---|
| Brand / pricing power | Partial | Recognised by analysts in BPM/CCM; operating margin held at 25–26% | Stable |
| Switching costs | Yes | Core banking-adjacent workflows (loan origination, trade finance) are deeply embedded; annuity base | Stable |
| Network effects | No | — | — |
| Cost / scale | Partial | India delivery cost vs Pega/Appian | Stable |
| Tech / IP | Partial | Own platform; AI agent layer launched in 2026 | Uncertain (AI) |

With ₹10,000 Cr a competitor could build the product, but winning regulated-bank references would take years. But on the other side, the stock's 54% fall in one year shows that the market prices a real risk that AI erodes low-code BPM. The evidence on this point is not yet conclusive either way.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Honesty (promise vs delivery) | Double-digit FY27 growth target restated; H1 came in at +8.0% (filing). Delivery lags guidance |
| Capital allocation | Debt-free, 24% payout (Screener), cash builds up; no large M&A |
| Shareholder alignment | Founder promoters (Nigam family) hold 53.45%; down 1.6 pts in 3 years (Screener) |
| Owner mindset | Founder-led board |
| Governance | Auditor Walker Chandiok & Co LLP; FY26 unmodified opinion declared. Lost a Qatar contract case (Court of Cassation, 7 Apr 2026; about US$1.37 m per press). Related parties not verified |
| Without the CEO? | CEO Virender Jeet resigned effective 31 Aug 2026 (NSE filing, 9 Jun 2026); successor not verified |

A one-star discount reflects CEO turnover during a growth slowdown and the deteriorating working capital.

## Gate 5 — Margin of safety ★★★★☆

PE band (Screener EPS FY18–FY26, `india_data.py pe-band`, 2,163 sessions): min 6.7x, p10 15.3x, p25 19.6x, **median 25.0x**, p75 38.3x. Today is 17.1x TTM, the 17th percentile.

| Scenario | EPS growth/yr | Exit PE | EPS FY29E | Target | Change |
|---|---|---|---|---|---|
| Bull | 14% | 28x | 33.17 | ₹928.8 | +141.9% |
| Base | 8% (from reported 22.39; about 4.5%/yr from underlying 24.7, est.) | 20x | 28.20 | ₹564.1 | +46.9% |
| Bear | 0% | 13x | 22.39 | ₹291.1 | −24.2% |

- Base: 8% sits below the 5-yr EPS CAGR of 18.5% and the 3-yr CAGR of 18.7%. It is in line with H1 FY27 revenue growth of 8.0%. The 20x exit sits below the band median of 25x.
- Bear anchor: no growth and a 13x exit. That is below the band's p10 of 15.3x and the FY22 low of 14.0x, and above the Mar-2020 low of 6.7x.
- Bull TAM check: 14%/yr takes revenue to about ₹2,330 Cr (est.), well under 1% of global BPM, content-services and CCM spend. Not binding.
- Maximum loss if wrong: about −24% in the bear case. A further halving to ₹190 would be about 8x TTM, near the Covid-era low.

## Gate 6 — Discipline

- FOMO: none. The stock is near its 52-week low of ₹382.55.
- Recommendations: none relied on.
- Five-year suspension: acceptable for the business. Not acceptable while collections are unexplained.
- 200-word thesis: possible, but it depends on receivables normalising, and the filings do not yet show that.

## India red-flag checks

| Check | Input | Source | Finding |
|---|---|---|---|
| Promoter pledge | 0% pledged/NDU, Sep-25 to Sep-26 | Finology; company Dec-25 SHP; April 2026 promoter declarations | Pass (Sep-26 exchange SHP not read) |
| Auditor | Walker Chandiok & Co LLP; FY26 unmodified; Q2 FY27 review clean | NSE results filings | Pass (AR text, CARO not read) |
| Cash conversion (5-yr) | OCF/PAT 0.83x | Screener | Above the 0.5x line |
| Receivables vs revenue | FY26 +27.2% vs +5.9%; H1 Sep-26 +23.4% vs +8.0%; 3y +79.5% vs +61.6% | NSE FY26 and Q2 FY27 iXBRL; IR Q2 FY26 PDF; stockanalysis (3y, incl. contract assets) | **Veto fired** (OCF/PAT below 1.0x) |
| Related parties | Not read | — | Grey: not verified |
| Enforcement | No SEBI/ED/SFIO/CBI action found (search) | Web search | None found |
| GSM/ASM | Not checked | — | Grey: not verified |
| Dilution | Shares 13.99 → 14.15 Cr in 3 years (ESOPs, +1.1%) | Sheet, NSE | Pass |
| Promoter holding | 55.07% → 53.45% (Dec-23 to Sep-26) | Screener | Pass (<10 pts) |
| Contingent liabilities | Not read; Qatar liability about US$1.37 m | Press | Grey: not verified |

## Key risks

1. **Collections:** receivables grew four to five times faster than revenue in both FY26 and H1 FY27. If these are slow-paying government or bank projects, profit is running ahead of cash. The cause is not verified.
2. **AI substitution:** generative-AI agents could compress low-code BPM pricing. This is a core reason for the de-rating, but the impact is not quantifiable from the filings.
3. **Growth stall and CEO change:** guidance is for double-digit growth, H1 delivered +8%, license revenue fell 19%, and the new CEO is not verified.
4. **Lumpy India/APAC deals:** India fell 12.6% in Q2 FY27.
5. But on the other side, the balance sheet holds about ₹1,180 Cr of cash and investments with no debt, and the dividend is ₹6. Insolvency risk is negligible.

## Mirror test

> "I buy Newgen at ₹383.90 because:
> 1. the business is licensed and subscription workflow software for regulated enterprises, and I understand it;
> 2. its moat is switching costs in embedded banking workflows, but whether that moat is widening or narrowing under AI is unclear;
> 3. founder management is aligned, but the CEO just left and delivery is behind guidance;
> 4. the price is about 0.7x the base target (₹564), a reasonable margin on paper;
> 5. downside is cushioned by cash, but receivables up 27% on 6% revenue growth mean reported profit may overstate cash earnings."

Sentence 5 cannot be completed with confidence. **Fail.**

## Summary

On the numbers this is a quality software franchise (ROE about 20%, debt-free, 17x TTM, 17th percentile of a 9-year band), and the base case clears 12%/yr. Two things stand against it. First, the flat-multiple return on underlying EPS is only 6.1%/yr. Second, the receivables veto fires: consolidated trade receivables are growing far faster than revenue in the audited year, the latest half-year and the three-year span, while 5-yr OCF/PAT is 0.83x. Buffett: "Accounting numbers are the beginning, not the end." What would reopen the case: two half-years in which receivables grow no faster than revenue, with OCF at or above PAT.

## Sources

1. Numbers sheet: NSE price store and Yahoo annual statements (`tools/stage2.py prompt`, 22 Dec 2026).
2. Screener.in consolidated: https://www.screener.in/company/NEWGEN/consolidated/ (fetched 22 Dec 2026).
3. NSE Q2 FY27 consolidated and standalone iXBRL (23 Oct 2026): https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_203475_23102026154900_iXBRL_WEB.html and https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_203471_23102026154826_iXBRL_WEB.html
4. NSE FY26 consolidated results iXBRL (30 Apr 2026): https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_154703_30042026152614_iXBRL_WEB.html
5. Newgen IR, Quarterly Results FY2025-26 Q2 (Sep-25 and Mar-25 balance sheets): https://landing.newgensoft.com/hubfs/_2020%20Website%20files/IR/Quarterly%20Results%20FY%202025-26%20Q2.pdf
6. stockanalysis.com balance sheet (receivables incl. contract assets): https://stockanalysis.com/quote/nse/NEWGEN/financials/balance-sheet/
7. InvestyWise, Q2 FY27 call summary: https://www.investywise.com/newgen-software-technologies-limited-q2-fy27-earnings-conference-call-transcript/
8. Finology shareholding (pledge): https://ticker.finology.in/company/NEWGEN ; CEO resignation (NSE): https://nsearchives.nseindia.com/corporate/NEWGEN2_09062026175955_Resignation_Newgen.pdf ; Qatar court order (NSE): https://nsearchives.nseindia.com/corporate/NEWGEN2_07042026200034_StockExchangeMaterialdisclosureCourtOrder07042026.pdf
