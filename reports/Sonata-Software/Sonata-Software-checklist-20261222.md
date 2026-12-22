# Sonata Software — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹214.46). Latest filed results: Q2 FY27 (quarter to 30 Sep 2026, board 5 Nov 2026); latest audited year FY26 (to 31 Mar 2026). Currency: INR, ₹ Cr unless stated. For study only, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❓ Grey** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return 12.5%/yr · flat-multiple return 9.7%/yr · price ceiling GREY
- base-case return 12.5%/yr >= 12%
- flat-multiple return 9.7%/yr < 12%: PASS capped at GREY
- Veto: none
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹214.46 | 3.7% | 12.9x (reported) | ₹218 (incl-dividends) | ₹151 (-29%) | ₹276 (+29%) | ₹441 (+106%) |

Exit PE 14x × base-case EPS ₹19.75 = base target; cap PE-band median 19.5x (screener-10y, 10 yrs)

Base-case EPS growth 6.0%/yr; cap 13.7% (lower of 5-yr EPS CAGR 13.7% and 20%)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: promoters' nil-encumbrance declaration for year to 31 Mar 2026 (SAST Reg 31(4), via scanx); promoter holding 28.17% unchanged Dec-23 to Sep-26 (Screener); Sep-26 SHP pledge column not read |
| Receivables vs revenue | not outgrowing revenue (full year receivables +6.2% vs revenue +5.4%; latest half-year +12.8% vs +12.6%); 5-yr OCF/PAT 1.08x: NSE consolidated filings: trade receivables ₹1,740.9 Cr (Mar-25) -> ₹1,849.4 Cr (Mar-26); ₹1,776.8 Cr (Sep-25) -> ₹2,004.1 Cr (Sep-26); revenue FY ₹10,157->10,701 Cr, H1 ₹5,084->5,724 Cr. FY22-26 OCF ₹2,181 Cr vs PAT ₹2,025 Cr (Screener) |
| Auditor | clean: B S R & Co. LLP; FY26 standalone opinion unmodified (dated 7 May 2026), consolidated declaration of unmodified opinion in NSE Reg 33 filing; audit-trail (edit log) reporting exception only |
<!-- /render -->

<!-- render:stars -->
Competence ★★★☆☆ · Business ★★★☆☆ · Moat ★★☆☆☆ · Management ★★★☆☆ · Safety ★★★☆☆
<!-- /render -->

## Information richness: Grade A

The company has been listed for decades and files quarterly NSE iXBRL results plus a shareholder report that splits the two businesses. The trap here is the consolidated headline: about 72% of revenue is low-margin domestic resale of Microsoft and other licences, so ratios like net margin (4.3%) and gross margin say little on their own.

## Core data (two sources, cross-checked)

| Item (₹ Cr) | Source 1: Yahoo/NSE sheet | Source 2: Screener consolidated | Gap |
|---|---|---|---|
| Revenue FY26 | 10,676 | 10,701 (NSE filing 10,701.2) | 0.2% |
| Net profit FY26 | 464 | 464 | 0% |
| Revenue FY25 | 10,134 | 10,157 | 0.2% |
| OCF FY26 | 538 | 538 | 0% |
| Shares (Cr) | 27.68 | ~28.0 (implied by EPS 16.56) | 1.2% |
| Market cap | 5,936 (₹214.46 × 27.68) | 5,930 (at ₹211 intraday) | 0.1% |

- Share count: the FY26 reported basic EPS is ₹16.74 (NSE audited filing, 7 May 2026). ₹464 Cr ÷ 16.74 is about 27.7 Cr shares, which matches Yahoo (27.68 Cr). Screener's EPS series uses a slightly larger base. This report uses reported basic EPS.
- TTM basic EPS from the filings: FY26 16.74 + H1 FY27 8.11 − H1 FY26 8.27 = **₹16.58** (financial_rigor calc). Screener's TTM figure is ₹16.38.
- Bonus history: 1:3 bonus in Sep 2022 (x0.75) and 1:1 bonus in Dec 2023 (x0.5). Screener's EPS history is already on today's share basis; for example, FY22 EPS of 13.42 × ~28 Cr shares ≈ ₹376 Cr PAT.
- Segment split (company Q4 FY26 shareholder report):
  - International IT Services: FY26 revenue ₹2,948 Cr (+4.2%), USD $328.4m, PAT ₹292.7 Cr.
  - Domestic Products & Services: Q4 revenue ₹1,759 Cr with a net margin of 2.6%.
- H1 FY27 consolidated revenue was ₹5,724 Cr, up 12.6% YoY. H1 basic EPS was 8.11, against 8.27 a year earlier.

## Gate 1 — Circle of competence ★★★☆☆

- **Revenue:** most revenue comes from reselling cloud and software licences to Indian enterprises at about 2–3% net margin. Most of the profit comes from international IT services: Microsoft Dynamics, Azure and Fabric modernisation, plus data and AI engineering for travel, retail and software clients.
- **In 10 years:** the partner business probably still exists. What the services work looks like after AI-driven deflation of IT services is uncertain.
- **Key variables:**
  - Microsoft's partner economics, and Microsoft as a client.
  - International growth in USD, which was flat to +1% YoY in Q4 FY26.
  - Large-deal conversion.
- The model is understandable. The 10-year certainty is low because the industry is changing fast.

## Gate 2 — Is it a good business? ★★★☆☆

| Metric | Value | Benchmark | Judgement |
|---|---|---|---|
| ROE (5-yr avg) | ~29% (Screener 3-yr 28.5%; last year 28%) | >20% | Pass |
| Gross / net margin | Consolidated OPM 7%; services net margin ~10% | >40% gross | Fail (resale mix) |
| FCF | FY26 OCF 538 − capex 114 = 424 ≈ 0.91× PAT | ≈ net profit | Pass |
| Capex intensity | ~1% of revenue | asset-light | Pass |
| Debt | Borrowings ₹723 Cr (Mar-26), ₹654 Cr (Sep-26); 1.6× PAT | < 3 years | Pass |

- **Trend is worse than the averages:**
  - ROCE fell from 44–51% (FY18–FY22) to 29–31% (FY25–26).
  - EPS 3-yr CAGR was 0.9% (16.12 → 16.56); the 5-yr CAGR of 13.7% is flattered by FY21.
  - H1 FY27 PAT fell slightly YoY.
- **Balance sheet:** goodwill of ₹1,268 Cr plus other intangibles of ₹350 Cr (Mar-26 filing) against equity of ~₹1,905 Cr. This comes from the Quant Systems acquisition (FY23), which coincided with the FY24 EPS dip.
- **On the other side:** cash conversion is solid. FY22–26 OCF of ₹2,181 Cr against PAT of ₹2,025 Cr gives 1.08×, and the payout ratio is about 50%.

## Gate 3 — Moat ★★☆☆☆

| Moat | Present? | Evidence | Direction |
|---|---|---|---|
| Brand / pricing power | Weak | Mid-tier vendor; domestic resale margin 2–3% | Flat |
| Switching costs | Moderate | Multi-year Dynamics/Azure estates, long client tenures | Flat |
| Network effects | No | — | — |
| Cost / scale | Weak | International revenue $328m, small against tier-1 peers | Narrowing |
| Partner status | Yes | Microsoft Inner Circle (top 1% partner, per company) | Depends on Microsoft |

With ₹10,000 Cr, a competitor could copy most of this; the Microsoft credentials take years to earn, but rival partners already hold them. One counterpoint is the AI-led order book, reported up 13.5% QoQ to $24.2m in Q2 FY27 (secondary source). That figure is small.

## Gate 4 — Management ★★★☆☆

- **Founder and family control:** the promoter group (Raheja family, ~28.17%) is stable, with no change over 12 quarters.
- **Leadership change:** CEO Samir Dhir left on 8 May 2026. Rajsekhar Datta Roy (formerly Chief Delivery Officer) took over for a 3-year term (NSE Reg 30 filing, 25 Apr 2026). The internal successor gives continuity, but there is no track record yet as CEO.
- **Capital allocation:**
  - The company pays a high regular dividend: interims of ₹1.25 plus a final (FY25 ₹4.40, FY26 ₹4.15).
  - The Quant Systems acquisition added large goodwill, and EPS has been flat since.
- **Auditor:** B S R & Co. (KPMG network). The FY26 opinion is unmodified. One reporting exception covers audit-trail logs for some software; this is common in Indian audits and does not modify the opinion.
- **Not verified (Grey):** related-party transactions and contingent liabilities, because the FY26 annual report notes were not read.

## Gate 5 — Margin of safety ★★★☆☆

| Metric | Value | Context |
|---|---|---|
| PE (TTM, reported) | 12.9x | 16th percentile of FY17–26 band; band median 19.5x (min 6.2x, p25 14.6x) |
| PB | 3.0x (book ₹71.4, Screener Sep-26) | ROE ~28% |
| Dividend yield (regular) | 3.68% (₹7.90 TTM) | Breakdown below |
| FCF yield | 7.1% (FY26 FCF ₹15.32/share) | |

- **Regular dividends (TTM ₹7.90):** interims of ₹1.25 each in Feb, Aug and Nov 2026, plus the FY26 final of ₹4.15. The Aug 2026 interim is listed by aggregators only. Yahoo's 2.33% leaves out the final dividend; a final has been paid every year, so it is treated as regular.
- **Scenarios** (financial_rigor three-scenario, EPS ₹16.58, 3 years):
  - Bear: −3%/yr, 10x, giving ₹151. Anchor: FY19–FY20 band medians of 12–14x, with an AI-deflation decline in services.
  - Base: +6%/yr, 14x, giving ₹276.5. Anchor: near the p25 of the band, with modest services growth plus resale.
  - Bull: +10%/yr, 20x, giving ₹441. Anchor: roughly the band median, with a services re-rating.
- **Base growth assumption:** 6% is above the 3-yr EPS CAGR (0.9%) but below the 5-yr CAGR (13.7%).
- **Risk of being wrong:** about −29% in the bear case before dividends.
- **Counterpoint:** H1 FY27 EPS is down 2% YoY. If that continues, the flat-multiple return is only about the dividend yield.

## Gate 6 — Discipline

- No FOMO case: the stock is down 37.8% over 1 year and 34% a year over 3 years.
- A 5-year trading suspension is tolerable given the dividend, but the AI risk to services means the value could erode while you hold.
- The 200-word thesis can be written (see the mirror test). Whether it holds depends on international services growing again.

## India red-flag checks

| Check | Input | Source / date | Result |
|---|---|---|---|
| Promoter pledge | 0% encumbered; nil declaration for FY26 | SAST Reg 31(4), via scanx; Sep-26 SHP not read | Pass (partly verified) |
| Auditor | B S R & Co., FY26 unmodified | NSE filing 7 May 2026; IIFL copy of report | Pass |
| Cash conversion | OCF/PAT FY22–26 1.08× | Screener | Pass |
| Receivables | FY: +6.2% vs revenue +5.4%. H1: +12.8% vs +12.6% | NSE consolidated filings, May-25 / Nov-25 / May-26 / Nov-26 | No finding |
| Related parties | Not verified | — | Grey |
| Enforcement (SEBI/ED/SFIO/CBI) | None found in news search; SEBI database not searched | Web search Dec 2026 | Grey: not verified |
| GSM / ASM | Not checked | — | Grey: not verified |
| Dilution | Share count flat at ~27.7 Cr since FY23, apart from the bonuses | Screener / filings | Pass |
| Promoter holding change | 28.17% flat for 12 quarters | Screener | Pass |
| Contingent liabilities | Not verified | — | Grey |
| Liquidity | ₹20.4 Cr average daily turnover | NSE sheet | Adequate |

## Key risks

1. **AI deflation in IT services.** Modernisation work could be compressed, and international revenue already grew only about 1% YoY in USD.
2. **Dependence on Microsoft.** A large share of the business depends on Microsoft, as partner, client and licence channel. Changes to partner incentives would hit both segments.
3. **Domestic revenue swings.** Quarterly domestic revenue swings by ±25% depending on when licences renew. Headline revenue is noisy, and the 4.5% net margin will look the same next year.
4. **Goodwill and intangibles** are about 85% of equity. A Quant Systems impairment is possible if growth stalls.
5. **CEO transition** in May 2026, in the middle of an industry shift.

## Mirror test

> "I buy Sonata Software at ₹214, because:
> 1. The business is Microsoft-ecosystem IT services plus thin-margin licence resale, and I understand it;
> 2. Its moat is partner status and client switching costs, which are narrow and not widening;
> 3. Management is a stable promoter family with a high payout, but the CEO is new and EPS has not grown since FY23;
> 4. The price is about 13x earnings with a 3.7% yield, roughly a 30% discount to the 10-year median multiple, which is a modest margin;
> 5. If I am wrong, the downside is about −30% (10x on shrinking EPS), cushioned by dividends."

Result: **Not passed (incomplete).** Sentence 2 cannot honestly claim a widening moat, and sentence 3 rests on an unproven CEO.

## Summary

Sonata is cheap on its own history: 12.9x TTM, the 16th percentile, a 3.7% regular yield and a 7% FCF yield. The business converts cash, ROE is about 28%, and debt is low. Against that, EPS has been flat for three years, ROCE has fallen by about 15 points, goodwill is large and the CEO is new. AI is a direct threat to its core services. The base case (6% growth, 14x) clears 12% a year only with dividends; on a flat multiple it returns 9.7%. Grade A data with no red flags found, but several items are not verified. Munger: "The big money is not in the buying and selling, but in the waiting." Here the waiting depends on international services growing again.

## Sources

- NSE price store and Yahoo annual statements (numbers sheet, 21 Dec 2026)
- Screener.in consolidated, SONATSOFTW (fetched 22 Dec 2026)
- NSE iXBRL integrated filings: FY25 (7 May 2025), Q2 FY26 (13 Nov 2025), FY26 (7 May 2026), Q2 FY27 (5 Nov 2026), nsearchives.nseindia.com/corporate/ixbrl/
- Sonata shareholder report Q4 FY26: https://www.sonata-software.com/sites/default/files/quarterly-results/2026-05/sonatashareholdersreportq426.pdf
- Auditor's report FY26 (IIFL): https://www.indiainfoline.com/company/sonata-software-ltd/reports/auditors-report
- stockanalysis.com balance sheet (receivables cross-check)
- Promoter nil encumbrance (scanx): https://scanx.trade/stock-market-news/companies/sonata-software-promoters-disclose-zero-share-encumbrance-for-period-ended-31st-march-2026/40722615
- CEO transition: https://nsearchives.nseindia.com/corporate/SONATSOFTW_25042026200425_outcomeofbm250426.pdf
- Q2 FY27 dividend and results: https://cxotoday.com/media-coverage/sonata-software-q2-fy27-results-consolidated-pat-rises-7-7-qoq-to-%E2%82%B9116-4-cr-declares-125-dividend/
- FY25 final dividend ₹4.40: https://www.sonata-software.com/newsroom/press-release/sonata-software-recommends-final-dividend-440-fy25-and-delivers-qoq-ebitda
- Dividend history (aggregator): https://trendlyne.com/equity/Dividend/SONATSOFTW/1267/sonata-software-ltd-dividend/
- PE band: `python3 tools/india_data.py pe-band SONATSOFTW` with Screener FY17–26 EPS
