# LMW Limited — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹18,433.00). Latest filings: audited FY26 (year to 31 Mar 2026, results 20 May 2026) and Q2 FY27 (quarter to 30 Sep 2026, results Oct 2026). Consolidated figures, ₹ Cr unless stated. For study only, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❌ Fail** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return -17.7%/yr · flat-multiple return 15.2%/yr · price ceiling FAIL
- base-case return -17.7%/yr < 8%
- contested veto: Receivables outgrowing revenue => GREY at most
- Veto (contested): Receivables outgrowing revenue: 5-yr OCF/PAT 1.02x; full year receivables +62.0% vs revenue +6.5%; half-year n/a: FY26 receivables ~₹281 Cr vs FY25 ~₹173 Cr (est. from Screener debtor days 32 vs 21) on sales +6.5%; FY22-26 OCF ₹1,196 Cr vs PAT ₹1,173 Cr (Screener)
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹18,433.00 | 0.2% | 96.0x (reported) | ₹7,274 (price-only) | ₹3,840 (-79%) | ₹10,220 (-45%) | ₹16,588 (-10%) |

Exit PE 35x × base-case EPS ₹291.99 = base target; cap PE-band median 38.4x (screener-10y, 9 yrs)

Base-case EPS growth 15.0%/yr; cap 20.0% (lower of 5-yr EPS CAGR 24.0% and 20%)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: 0% of promoter shares pledged per Arthneeti (Sep-26 SHP) and Trendlyne pledge history; promoter holding 31.13% -> 30.80% (Jun-25), flat since |
| Receivables vs revenue | outgrowing revenue (full year receivables +62.0% vs revenue +6.5%; half-year n/a); 5-yr OCF/PAT 1.02x: FY26 receivables ~₹281 Cr vs FY25 ~₹173 Cr (est. from Screener debtor days 32 vs 21) on sales +6.5%; FY22-26 OCF ₹1,196 Cr vs PAT ₹1,173 Cr (Screener) |
| Auditor | clean: FY26 standalone opinion unmodified, S. Krishnamoorthy & Co (report 20 May 2026); KAMs revenue recognition and investment carrying value; Brahmayya & Co proposed for 5 years from FY27 (AGM 24 Jul 2026; outcome and reason not read; no mid-term resignation reported) |
<!-- /render -->

<!-- render:stars -->
Competence ★★★★☆ · Business ★★☆☆☆ · Moat ★★★☆☆ · Management ★★★★☆ · Safety ★☆☆☆☆
<!-- /render -->

## Information richness: Grade A

LMW has a long public filing history (12 years of Screener data). The local NSE price store holds its prices under the old symbol LAXMIMACH up to 9 Oct 2024 and as LMW from 10 Oct 2024. The PE band below joins the two by symbol. Consensus trap: the stock screens as "debt-free quality" but its earnings are deeply cyclical.

## Core data (two sources, cross-checked)

| ₹ Cr | FY23 | FY24 | FY25 | FY26 | TTM (Sep-26) |
|---|---|---|---|---|---|
| Revenue: Screener | 4,719 | 4,696 | 3,012 | 3,207 | 3,684 |
| Revenue: Yahoo (sheet) | 4,639 | 4,618 | 2,909 | 3,119 | n/a |
| Net profit: Screener | 384 | 374 | 103 | 131 | 205 |
| Net profit: Yahoo (sheet) | 384 | 374 | 103 | 131 | n/a |
| OCF: Screener = sheet | 364 | 141 | 29 | 177 | n/a |
| OPM % (Screener) | 10% | 9% | 4.7% | 5% | 8% |
| Other income (Screener) | 147 | 143 | 122 | 132 | 126 |

- Revenue gap Yahoo vs Screener: 1.7%–3.4%, under the 5% threshold (Yahoo likely nets out other operating revenue). Profit and OCF match exactly.
- Shares: Screener equity capital ₹11 Cr at ₹10 face value means ~1.07 Cr shares, which matches Yahoo's 1.07 Cr. Market cap ₹18,433 × 1.07 Cr = ₹19,692 Cr, the same on Screener and Yahoo. No bonus or split in the 12-year Screener history (equity capital flat at ₹11 Cr), so per-share data needs no adjustment.
- Balance sheet (Sep-26): equity ₹3,040 Cr (book value ₹2,845/share, Screener), borrowings nil, investments ₹855 Cr.
- `verify-valuation`: PE (TTM) 96.0x; PB 6.48x; earnings yield 1.04%; dividend yield 0.19% (₹35 FY26 final dividend).
- Momentum: H1 FY27 sales ₹1,993 Cr, +31.5% YoY; H1 EPS ₹118.65 vs ₹49.04, +142% (Screener quarterly). Management cites an order book of about ₹3,400 Cr (Sovrenn Q2 FY27 concall summary; not verified against the transcript).

## Gate 1 — Circle of competence ★★★★☆

- In one sentence: LMW makes spinning machinery for the Indian textile industry (its core business) plus machine tools, foundry and aerospace components. The segment mix was not verified this session. It earns money when Indian spinning mills add capacity.
- In 10 years it will very likely still be India's dominant spinning-machinery maker.
- The variables that decide the result are the Indian textile capex cycle (drivers such as cotton prices, yarn exports and government schemes: not verified this session) and how much the non-textile segments grow.
- On the other hand, the timing of the cycle is not predictable. FY20–21 EPS fell to ₹26–42, from ~₹200 in FY16–19.

## Gate 2 — Is it a good business? ★★☆☆☆

| Metric | LMW | Benchmark | Result |
|---|---|---|---|
| ROE (5-yr avg, Screener) | 9% (latest year 4%) | >15% | Fail |
| ROCE range FY15–26 | 2%–26% | stable >15% | Fail (cyclical) |
| Gross margin / OPM | OPM 0.7%–12%, 5% in FY26 | pricing power | Fail |
| FCF | OCF − capex: FY23 +86, FY24 −10, FY25 −101, FY26 +103 (sheet capex) | ≈ PAT | Weak |
| Capex intensity | ₹74–278 Cr a year | asset-light | Moderate |
| Debt | nil | <3x PAT | Pass |

- Cash conversion: FY22–26 OCF ₹1,196 Cr vs PAT ₹1,173 Cr, which is **1.02x** (financial_rigor). Stage-1's 0.72x covered 4 years only.
- Profit quality: other income (₹132 Cr) was 101% of FY26 net profit (₹131 Cr). Core operating profit is thin at the trough.
- Negative working capital (−11 days, FY26) because customers pay advances, a structural plus.
- On the other hand, peak-cycle ROE (FY23 ≈ 16% on sheet PAT 384 / equity 2,339, est.) shows only low-to-mid teens returns even at the top. The large treasury (₹855 Cr of investments) dilutes ROE.

## Gate 3 — Moat ★★★☆☆

| Type | Present? | Evidence | Trend |
|---|---|---|---|
| Brand / pricing power | Partial | Long-standing leader in Indian ring-spinning machinery, | Stable |
| Switching costs | Partial | Installed base, spares and service | Stable |
| Network effects | No | n/a | n/a |
| Cost / scale | Yes (domestic) | Scale in Indian spinning machinery | Stable; Chinese and European rivals compete on price |
| Tech / patents | Limited | Licensed and own designs | Unclear |

The ₹10,000 Cr test: a well-funded rival could build machines, but would struggle to build the mill relationships and service network quickly. On the other hand, margins of 5% in FY25–26 show the moat does not protect profits in a down-cycle. Rated ★3 (est.). Market-share data not verified this session.

## Gate 4 — Management ★★★★☆

- Promoter group holds 30.80% (Sep-26), down only 0.33 pp since Dec-23 (Screener). Pledge 0% (Arthneeti Sep-26; Trendlyne history).
- Conservative balance sheet: zero debt for 12 years (Screener borrowings ≤₹3 Cr). FY26 final dividend ₹35; the dividend record was not verified.
- Auditor: S. Krishnamoorthy & Co. gave an unmodified FY26 standalone opinion with no emphasis of matter. The key audit matters were revenue recognition and the carrying value of investments (IndiaInfoline copy of the report). Brahmayya & Co. was proposed for 5 years from FY27 (AGM 24 Jul 2026; outcome and reason not read; no mid-term resignation reported).
- Capital allocation: cash builds up in treasury investments instead of buybacks. A US$30m investment in a UAE subsidiary (LMW Holding) is planned for overseas expansion (Whalesbook, May 2026).
- On the other hand, the low ROE comes partly from capital allocation: equity keeps compounding on low-yield investments. The consolidated auditor's report was not read.

## Gate 5 — Margin of safety ★☆☆☆☆

- PE: 96.0x TTM, 150.6x on FY26 EPS. PB 6.48x for a 4–9% ROE business.
- Own band (`india_data.py pe-band` on old symbol LAXMIMACH with Screener EPS FY16–FY24, 2,112 sessions): median **38.4x** (p25 29.2x, p75 76.6x). Medians in normal-earnings years were 19.1x (FY16), 34.1x, 32.5x, 21.1x (FY19), 37.6x (FY23) and 46.5x (FY24, partial). Trough years priced at 144–199x. Today's 96x TTM / 141.6x last-FY PE sits at the 76th–82nd percentile. The LMW-symbol band since Oct 2024 (median 145.3x) covers trough EPS only and is not used.
- Scenarios (`three-scenario`, 3 years, from TTM EPS ₹191.99):

| Case | EPS growth | Exit PE | EPS Y3 (₹) | Price Y3 (₹) | vs today |
|---|---|---|---|---|---|
| Bull | 20%/yr (capped at the 5-yr EPS CAGR ceiling) | 50x | 331.76 | 16,588 | −10.0% |
| Base | 15%/yr | 35x | 291.99 | 10,220 | −44.6% |
| Bear | 0% (TTM EPS holds) | 20x | 191.99 | 3,840 | −79.2% |

- Base rationale: EPS ₹292 (est.) is below the FY23–24 peak of ₹350–359. The 35x exit (est.) is under the 38.4x band median and in the 32–38x range of the FY17, FY18 and FY23 normal-earnings windows.
- Bull ceiling: EPS ₹332 stays below the FY23 peak of ₹359. 50x (est.) is about the top of the normal-earnings windows (FY18 max 47.2x, FY24 max 52.7x).
- Bear anchor: EPS ₹192 is about the FY16–19 level (₹170–202). 20x (est.) is the FY16/FY19 median (19.1x / 21.1x). A FY20–21-type trough (EPS ₹26–42) would be worse.
- The 5-yr EPS CAGR of 24% (FY21 ₹41.75 to FY26 ₹122.37) starts from a trough. FY26 EPS is still below FY16's ₹201.78.
- The flat-multiple return of 15.2%/yr is high only because a 96x PE holds in that test. Keeping a cyclical at 96x at the cycle top is the speculative assumption.
- Worst case at this price: −79% if the cycle turns. Would one add after the price halved? Only near ~₹7,274 (12%/yr entry, est.).

## Gate 6 — Discipline

- FOMO check: the stock is up 23% in a year on a sharp earnings recovery. Buying now means paying for the recovery after it has happened.
- Five-year suspension test: the business would survive (no debt, large treasury), but the return would depend on where the cycle stood when trading resumed.
- A 200-word buy thesis needs "the multiple stays near 100x at peak earnings". That is the greater-fool test.

## India red-flag checks

- Promoter pledge: 0% (aggregator copies of the Sep-26 SHP). Not checked against the NSE filing itself.
- Auditor: FY26 standalone opinion clean; consolidated report not read. An auditor change at the AGM, reason not verified.
- Cash conversion: 5-yr OCF/PAT 1.02x, which passes the 0.5x veto. Receivables were ~₹281 Cr in FY26 vs ~₹173 Cr in FY25 (est. from debtor days of 32 vs 21) while revenue grew 6.5%. That is outgrowth, and the H1 FY27 balance sheet was not read, so the finding is contested (computed).
- Related parties: promoter-group related-party transaction values were not verified this session. Grey: not verified.
- Regulatory: no SEBI, ED or SFIO action found (search, Dec 2026). There is a Tamil Nadu GST penalty order on invoice mismatches (Jul 2025), which the company is appealing.
- Surveillance (GSM/ASM): not verified. Turnover ₹11.6 Cr a day, so liquidity is thin for large positions.
- Dilution: none; share count flat.
- Contingent liabilities: not verified.

## Key risks

1. A textile-capex down-cycle: FY25 revenue fell 36% and EPS 73%, and it can happen again.
2. Valuation: a 96x TTM PE on recovering earnings leaves no room for a missed quarter.
3. Treasury-heavy profits: other income about equals FY26 net profit, so the core business earned close to zero at the trough.
4. Overseas expansion (US$30m into the UAE subsidiary) carries execution risk.
5. On the other hand: H1 FY27 EPS +142% and a ~₹3,400 Cr order book could push EPS above the FY23 peak sooner than the base case assumes.

## Mirror test

"I buy LMW at ₹18,433 because:
1. The business is spinning machinery tied to Indian textile capex. Understood.
2. Its moat is domestic scale and the installed base: stable, but it does not protect margins in a down-cycle.
3. Management is conservative and debt-free, a trustworthy family promoter that allocates capital lazily.
4. The price is about 180% of the base-case value (₹10,220), so there is no margin of safety.
5. If wrong, the downside is −45% to −79% (base to bear) and not controllable, because it depends on the cycle."

Result: **Fail**. Sentence 4 cannot be completed in favour of buying.

## Summary

A clean, debt-free, family-run cyclical priced as if it were a compounder. Data shows a 5-yr ROE of ~9%, an FY26 EPS still below FY16's, and a PE of 96x TTM. The base case (15% EPS growth, 35x exit, under the 38.4x 9-year median, est.) gives −17.7%/yr. Even the bull case loses 10% over 3 years. Buffett: "Price is what you pay; value is what you get." Munger's warning about paying a cycle-top multiple for cycle-top earnings applies here. Revisit near ₹7,274 (est.) or after the next down-cycle.

## Sources

- Numbers sheet (source 1): NSE price store + Yahoo annual statements, from `tools/stage2.py prompt`, 22 Dec 2026.
- Screener.in consolidated, LMW (source 2): https://www.screener.in/company/LMW/consolidated/ (fetched 22 Dec 2026).
- `python3 tools/india_data.py pe-band LAXMIMACH` and `pe-band LMW` with Screener EPS FY16–FY26; `tools/financial_rigor.py` calc / verify-valuation / three-scenario.
- Arthneeti shareholding (Sep-26): https://www.arthneeti.com/stocks/lmw-ltd/shareholding; Trendlyne SHP: https://trendlyne.com/equity/share-holding/785/LMW/latest/lmw-ltd
- FY26 auditor's report (IndiaInfoline): https://www.indiainfoline.com/company/lmw-ltd/reports/auditors-report
- FY26 results, dividend and auditor change (Whalesbook): https://www.whalesbook.com/corporate-news/English/industrial-goodsservices/LMW-Ltd-Recommends-indian-rupee35-Dividend-Approves-FY26-Results-Proposes-Auditor-Change/6a0daaca81d22035d81d7b6f
- Q2 FY27 concall summary (Sovrenn): https://www.sovrenn.com/knowledge/lmw-q2-fy27-concall-rs-3400-cr-order-book-outlook
- GST penalty (StudyCafe): https://studycafe.in/lmw-limited-faces-tax-penalty-over-invoice-discrepancy-plans-to-appeal-order-385168.html
