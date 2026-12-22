# Blue Jet Healthcare — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹486.15). Latest filings: audited FY26 (25 May 2026), unaudited Q2/H1 FY27 (5 Nov 2026). Standalone figures throughout: the company has no subsidiaries (Screener's consolidated series stops at FY21). For study only, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❌ Fail** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return 8.6%/yr · flat-multiple return 11.2%/yr · price ceiling GREY
- base-case return 8.6%/yr: 8% to <12% caps at GREY
- fired veto: Receivables outgrowing revenue => FAIL
- Veto (fired): Receivables outgrowing revenue: 5-yr OCF/PAT 0.86x; full year receivables -3.0% vs revenue -8.0%; latest half-year +42.6% vs +28.6%; 3 years +41.6% vs +31.4%: Standalone (company has no subsidiaries). Trade receivables ₹339.05 Cr Mar-26 vs ₹349.53 Cr Mar-25 (audited, NSE Reg 33 iXBRL 25 May 2026 / 14 May 2025); revenue ₹947.32 Cr vs ₹1,029.99 Cr. H1: ₹444.65 Cr Sep-26 vs ₹311.83 Cr Sep-25 (half-year statements of assets and liabilities, NSE iXBRL 5 Nov 2026 / 4 Nov 2025); H1 revenue ₹668.86 Cr vs ₹520.24 Cr. 3-yr: Mar-23 ₹239.4 Cr (stockanalysis) vs revenue FY23 ₹721.0 Cr. FY22-26 OCF ₹909 Cr vs PAT ₹1,059 Cr (Screener). H1 FY27 OCF -₹25.6 Cr vs PAT ₹180.8 Cr.
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹486.15 | 0.2% | 32.3x (reported) | ₹440 (price-only) | ₹284 (-42%) | ₹618 (+27%) | ₹990 (+104%) |

Exit PE 30x × base-case EPS ₹20.61 = base target; cap PE-band median 40.5x (screener-10y, 3 yrs)

Base-case EPS growth 11.0%/yr; cap 11.9% (lower of 5-yr EPS CAGR 11.9% and 20%)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: 0.0% pledged or encumbered in every quarter Dec-23 to Sep-26 (Trendlyne SHP); 'Locked' rows were the ICDR post-IPO lock-in, expired by Sep-25 |
| Receivables vs revenue | outgrowing revenue (full year receivables -3.0% vs revenue -8.0%; latest half-year +42.6% vs +28.6%; 3 years +41.6% vs +31.4%); 5-yr OCF/PAT 0.86x: Standalone (company has no subsidiaries). Trade receivables ₹339.05 Cr Mar-26 vs ₹349.53 Cr Mar-25 (audited, NSE Reg 33 iXBRL 25 May 2026 / 14 May 2025); revenue ₹947.32 Cr vs ₹1,029.99 Cr. H1: ₹444.65 Cr Sep-26 vs ₹311.83 Cr Sep-25 (half-year statements of assets and liabilities, NSE iXBRL 5 Nov 2026 / 4 Nov 2025); H1 revenue ₹668.86 Cr vs ₹520.24 Cr. 3-yr: Mar-23 ₹239.4 Cr (stockanalysis) vs revenue FY23 ₹721.0 Cr. FY22-26 OCF ₹909 Cr vs PAT ₹1,059 Cr (Screener). H1 FY27 OCF -₹25.6 Cr vs PAT ₹180.8 Cr. |
| Auditor | clean: KKC & Associates LLP (formerly Khimji Kunverji & Co); FY26 and FY25 audited results carry a declaration of unmodified opinion (NSE Reg 33 filings 25 May 2026, 14 May 2025); annual-report text not read |
<!-- /render -->

<!-- render:stars -->
Competence ★★★☆☆ · Business ★★★☆☆ · Moat ★★★☆☆ · Management ★★★☆☆ · Safety ★★☆☆☆
<!-- /render -->

## Information richness: Grade B

Listed Nov 2023 (about 3 years of prices), 7 years of Screener financials, quarterly iXBRL filings on NSE. Customer-level data (contrast-media buyers, the cardiovascular PI molecule) is not disclosed, so business-quality calls carry medium confidence.

## Core data (two sources, cross-checked)

| ₹ Cr (standalone) | FY23 | FY24 | FY25 | FY26 | TTM Sep-26 |
|---|---|---|---|---|---|
| Revenue — Yahoo sheet | 721 | 710 | 1,026 | 944 | — |
| Revenue — Screener / NSE | 721 | 712 | 1,030 | 947.3 | 1,096 |
| PAT — Yahoo sheet | 160 | 164 | 305 | 248 | — |
| PAT — Screener / NSE | 160 | 164 | 305.2 | 247.8 | 285.3 |
| OCF (Screener) | 142 | 241 | 46 | 334 | H1 FY27: -25.6 |
| EPS ₹ (Screener, 17.35 Cr shares) | 9.23 | 9.44 | 17.59 | 14.29 | 15.07 on 18.93 Cr |

- Revenue and PAT agree within 1% between the two sources; no third source needed for them.
- **Share count does not agree.** The numbers sheet uses 17.35 Cr shares (Yahoo). A QIP in July 2026 allotted 1,58,10,276 shares at ₹506 (₹800 Cr), taking paid-up capital to 18,92,75,701 shares (NSE allotment notice; Screener market cap ₹9,115 Cr at ₹482 implies the same count). Market cap = ₹486.15 × 18.9276 Cr = **₹9,202 Cr**, not ₹8,433 Cr.
- TTM EPS on the post-issue count: (H1 FY27 PAT ₹180.8 Cr + H2 FY26 PAT ₹104.5 Cr) / 18.93 Cr = **₹15.07** → PE 32.3x (`financial_rigor.py verify-valuation`). PB 4.0x on Sep-26 book ₹2,299 Cr (₹121.4/share, inflated by QIP cash).
- Screener 5-yr ROE 26%, 3-yr 24%, last year 20%; post-QIP equity pushes TTM ROE to ~12% (est.).

## Gate 1 — Circle of competence ★★★☆☆

One sentence: Blue Jet makes chemical intermediates for iodinated and gadolinium contrast media (sold to a handful of global imaging majors), high-intensity sweeteners (saccharin) and pharma intermediates/APIs. FY26 mix: contrast media ₹495 Cr (+23%), PI/API ₹298 Cr (-35% on destocking of a cardiovascular-drug intermediate) (ScanX / Whalesbook summaries of the Q4 call).
Key variables: contrast-media volume with a few customers, whether the PI molecule comes back, and the capex (CWIP ₹358 Cr at Sep-26) turning into new contracts. But on the other side: quarterly revenue swung from ₹355 Cr (Jun-25) to ₹165 Cr (Sep-25) and back to ₹376 Cr (Sep-26), which shows how hard single-molecule demand is to forecast from outside.

## Gate 2 — Is it a good business? ★★★☆☆

| Metric | Value | Benchmark | Call |
|---|---|---|---|
| ROE (5-yr avg, Screener) | 26% | >20% outstanding | Pass, but falling (20% FY26, ~12% post-QIP est.) |
| Operating margin | 30–41% (FY20–26), 31% TTM | high margin = pricing power | Pass |
| FCF | FY22–26 cumulative ~₹357 Cr vs PAT ₹1,059 Cr; FY25 -₹34 Cr | ≈ PAT | Fail |
| Capex intensity | capex ₹219 Cr in FY26 (23% of revenue) | asset-light preferred | Weak |
| Debt | borrowings ₹39 Cr vs ₹1,000+ Cr cash/investments | debt/PAT < 3 | Pass |

Working capital is the problem: debtor days 121–131 (FY22–FY26 bar FY24), inventory days 133–253. 5-yr OCF/PAT is 0.86x, and H1 FY27 OCF was **negative ₹25.6 Cr** on PAT of ₹180.8 Cr as receivables rose ₹96 Cr in six months (NSE Q2 filing). But on the other side: FY24 and FY26 converted well (OCF/PAT 1.47x and 1.35x); the swings track lumpy customer shipments rather than a one-way drift.

## Gate 3 — Moat ★★★☆☆

| Moat type | Present? | Evidence | Trend |
|---|---|---|---|
| Brand / pricing | No | B2B intermediates | — |
| Switching costs | Yes | Regulatory-filed intermediates for contrast-media majors; long qualification cycles | Stable (contrast media +23% in FY26) |
| Network effects | No | — | — |
| Cost / scale | Partial | Backward-integrated in saccharin, one of few large producers (est., not verified) | Unclear |
| Tech / IP | Partial | Process chemistry, not patents | Unclear |

$1bn test: a competitor with capital still needs years of customer qualification, which is the real barrier. But on the other side: customer concentration cuts both ways — the PI/API collapse in FY26 shows one customer's inventory decision can remove a third of a segment in a year.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Honesty (promise vs delivery) | FY26 revenue -8% after a +45% FY25; Q3 FY26 fall caused a 19% two-day drop (Angel One). Not verified against guidance |
| Capital allocation | ₹800 Cr QIP in Jul 2026 priced at ₹506, below the ₹531.70 floor (max permitted discount); the company already held ~₹1,000 Cr cash/investments. Dilution 9.1% |
| Ownership | Arora family promoters 73.15%; pledged 0% in every quarter Dec-23 to Sep-26 (Trendlyne SHP) |
| Promoter holding change | 86.00% → 79.81% (Sep-25 OFS of 6.19% at ~₹675 floor, stated purpose minimum public shareholding) → 73.15% (Jul-26 QIP dilution, no promoter sale) |
| Governance | Auditor KKC & Associates LLP; FY25 and FY26 audited results declared unmodified. Related-party loans and contingent liabilities: Grey: not verified |
| Key-person | Founder-family run (Executive Chairman Akshay Arora, MD Shiven Arora) |

The promoter sold at ~₹675 in Sep 2025; the company issued shares at ₹506 ten months later. Opinion: raising equity while cash-rich and after the promoter sold higher is not shareholder-friendly sequencing, though the capex use is disclosed.

## Gate 5 — Margin of safety ★★☆☆☆

| Metric | Value | History | Call |
|---|---|---|---|
| PE (TTM, post-issue) | 32.3x | 15th pct of own band (median 40.5x, ~3 years, Nov-23 to Dec-26) | Below own short history |
| PB | 4.0x | — | Book swollen by QIP cash |
| Dividend yield | 0.25% (₹1.20, est. from yield) | — | Negligible |
| FCF yield | 1.25% (FY26 FCF ₹115 Cr) | — | Low |

Scenarios (`financial_rigor.py three-scenario`, TTM EPS ₹15.07, 3 years):
- **Bull:** 18%/yr EPS (PI molecule returns, capex fills), exit 40x (≈ band median) → ₹990.
- **Base:** 11%/yr EPS (under the 11.9% 5-yr EPS CAGR cap; 3-yr CAGR 15.7%), exit 30x (band p10; a 3-year post-IPO band is too short to trust its median) → EPS ₹20.61, target ₹618.3, ~8.6%/yr incl. dividend.
- **Bear:** -2%/yr EPS (another destocking year; FY26-like earnings), exit 20x (near the band low of 18.6x in FY25–26) → ₹284, -42%.
Price for 12%/yr in the base case: ₹440 (est.). Upper bound check: bull revenue would be ~₹1,800 Cr (est.), within the scale of the CWIP and QIP-funded capex; not a TAM constraint.

## Gate 6 — Discipline

- FOMO: the stock is -8.5% over 1 year and +10.7%/yr over 3 years; no momentum pull.
- Could you hold through a 5-year suspension? Only with conviction that contrast-media customers stay; that data is not public.
- 200-word thesis: possible, but it depends on a customer-concentrated pipeline that cannot be verified from filings.

## India red-flag checks

- **Pledge / encumbrance:** 0% in all 12 quarters shown (Trendlyne SHP). "Locked" rows were the ICDR IPO lock-in, now expired.
- **Auditor:** KKC & Associates LLP; unmodified-opinion declarations for FY25 (14 May 2025) and FY26 (25 May 2026). Annual-report CARO / emphasis-of-matter text not read.
- **Cash conversion:** FY22–26 OCF ₹909 Cr / PAT ₹1,059 Cr = 0.86x (above the 0.5x line, below 1.0x).
- **Receivables:** FY26 trade receivables ₹339.05 Cr vs ₹349.53 Cr (-3.00%) against revenue ₹947.32 Cr vs ₹1,029.99 Cr (-8.03%): a 5.03-point outgrowth. H1: ₹444.65 Cr vs ₹311.83 Cr (+42.6%) against H1 revenue +28.6%. Three years: +41.6% vs +31.4%. With OCF/PAT under 1.0x the computed ruling fires; see the generated block. On the other side: in FY26 both lines fell, and the gap clears the 5-point margin by 0.03 points.
- **Related parties, contingent liabilities:** Grey: not verified.
- **Enforcement (SEBI/ED/SFIO/CBI):** none found in searches; Grey: not verified against SEBI orders.
- **GSM/ASM:** Grey: not verified. Turnover ₹22.7 Cr/day (20-session avg).
- **Dilution:** share count +9.1% in 3 years (QIP), under the 25% line.
- ⚠️ **Promoter holding -12.85 points in 3 years:** reasons stated (MPS OFS; QIP dilution), so no downgrade beyond Gate 4 comments.

## Key risks

1. Customer concentration in contrast media and PI: one molecule's destocking cut FY26 PI/API revenue 35%.
2. Working capital: receivables +₹96 Cr in H1 FY27, OCF negative; 5-yr cash conversion 0.86x.
3. ₹650+ Cr of CWIP and QIP-funded capex must earn returns; ROE already down to ~12% post-QIP (est.).
4. Short price history: the PE band covers only ~3 years from the IPO, so "cheap vs history" is weak evidence.

## Mirror test

> "I buy Blue Jet Healthcare at ₹486 because:
> 1. the business is making qualified intermediates for contrast-media majors, sweeteners and pharma intermediates; I understand it, but not its customer pipeline;
> 2. its moat is customer qualification and switching costs, stable in contrast media and shown to be fragile in PI;
> 3. management is founder-led, unpledged, but sold at ₹675 and then diluted at ₹506;
> 4. the price is ~32x TTM, about the base-case value discounted at ~9%/yr — no real margin of safety;
> 5. if wrong, the downside is ~42% (bear case), and receivables are already outgrowing revenue."

**Fails.** Points 4 and 5 do not support a purchase.

## Summary

Blue Jet has high margins, net cash and a real qualification-based niche in contrast-media intermediates. But the base case returns ~8.6%/yr, cash conversion is 0.86x over 5 years, H1 FY27 operating cash flow was negative, and receivables outgrew revenue in the latest full year, half-year and 3 years. As Munger put it, "show me the incentive and I'll show you the outcome": the promoter sold at ₹675 and the company issued at ₹506. The receivables veto decides the verdict.

## Sources

1. Numbers sheet (NSE price store + Yahoo annual statements), `tools/stage2.py prompt`, 22 Dec 2026.
2. Screener.in, standalone and consolidated pages, BLUEJET, fetched 22 Dec 2026.
3. NSE iXBRL Reg 33 filings: [Q2 FY27, 5 Nov 2026](https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_210347_05112026173819_iXBRL_WEB.html); [Q4 FY26, 25 May 2026](https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_160779_25052026155920_iXBRL_WEB.html); [Q2 FY26, 4 Nov 2025](https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_124301_04112025160437_iXBRL_WEB.html); [Q4 FY25, 14 May 2025](https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_90726_14052025171206_iXBRL_WEB.html).
4. stockanalysis.com, BLUEJET income statement and quarterly balance sheet (Mar-23 receivables).
5. Trendlyne shareholding pattern, BLUEJET (pledge, lock-in).
6. QIP: [Angel One](https://www.angelone.in/news/stocks/bluejet-healthcare-share-price-gains-over-7-after-800-crore-qip-allotment-icici-prudential-funds-among-key-allottees), [Bajaj Broking](https://www.bajajbroking.in/share-market-news/blue-jet-healthcare-raises-rs-800-crore-via-qip).
7. Promoter OFS Sep 2025: [Business Today](https://www.businesstoday.in/markets/stocks/story/blue-jet-healthcare-ofs-by-akshay-bansarilal-arora-at-76-discount-kicks-off-today-493305-2025-09-10), [ScanX](https://scanx.trade/stock-market-news/corporate-actions/blue-jet-healthcare-promoter-offloads-6-19-stake-to-meet-public-shareholding-norms/19235832).
8. FY26 segment mix: [ScanX](https://scanx.trade/stock-market-news/companies/blue-jet-healthcare-fy26-revenue-falls-8-9-473-crore/48588987), [Whalesbook](https://www.whalesbook.com/corporate-news/English/healthcarebiotech/Blue-Jet-Healthcare-FY26-Revenue-indian-rupee947-Cr-PIAPI-Segment-Faces-Headwinds/6a1979696ec823f1f291bef6), [Angel One Q3 FY26](https://www.angelone.in/news/stocks/blue-jet-healthcare-share-price-falls-19-percent-in-2-days-after-weak-q3-fy26-earnings).
9. PE band: `python3 tools/india_data.py pe-band BLUEJET` with Screener EPS FY20–FY26.
