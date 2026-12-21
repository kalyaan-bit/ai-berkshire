# Pfizer Limited — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹3,704.80). Latest filed results: Q2 FY27 (quarter to 30 Sep 2026, filed 3 Nov 2026); latest audited year FY26 (to 31 Mar 2026). For study only, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❓ Grey** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return 13.7%/yr · flat-multiple return 3.8%/yr · price ceiling GREY
- base-case return 13.7%/yr >= 12%
- flat-multiple return 3.8%/yr < 12%: PASS capped at GREY
- Veto: none
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹3,704.80 | 2.0% | 19.7x (reported) | ₹3,669 (price-only) | ₹3,140 (-15%) | ₹5,155 (+39%) | ₹6,899 (+86%) |

Exit PE 26x × base-case EPS ₹198.27 = base target; cap PE-band median 32.2x (screener-10y, 11 yrs)

Base-case EPS growth 6.0%/yr; cap 7.7% (lower of 5-yr EPS CAGR 7.7% and 20%)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: Promoter 63.92% unchanged Dec-23 to Sep-26 (Screener); no pledge shown; SHP not opened |
| Receivables vs revenue | not outgrowing revenue (full year receivables -7.3% vs revenue +10.5%; half-year n/a); 5-yr OCF/PAT 0.89x: debtor days 31 (FY25) to 26 (FY26) on sales +10.5% (est. from Screener); FY22-26 OCF ₹2,908 Cr vs PAT ₹3,278 Cr |
| Auditor | clean: B S R & Co. LLP, FY26 opinion unmodified, signed 12 May 2026; KAMs revenue recognition and litigations; no EoM |
<!-- /render -->

<!-- render:stars -->
Competence ★★★★☆ · Business ★★★★☆ · Moat ★★★☆☆ · Management ★★★☆☆ · Safety ★★★☆☆
<!-- /render -->

## Information richness: Grade A

Listed for decades, 11+ years of Screener history, audited annual reports. Trap: Screener's `/consolidated/` page is stale (data stops at Nov 2008, shows PE 111x); the company reports standalone only in recent years, so the standalone page is used throughout. Consensus trap: clean-looking numbers hide a near-flat top line.

## Core data (two sources, cross-checked)

Source 1 = numbers sheet (NSE price store + Yahoo annual). Source 2 = Screener standalone page. ₹ Cr unless noted.

| FY (Mar) | Revenue S1 | Revenue S2 | PAT S1 | PAT S2 | OCF S2 | EPS ₹ S2 |
|---|---|---|---|---|---|---|
| FY23 | 2,422 | 2,425 | 624 | 624 | 356 | 136.38 |
| FY24 | 2,193 | 2,193 | 551 | 551 | 257 | 120.52 |
| FY25 | 2,281 | 2,281 | 768 | 768 | 660 | 167.79 |
| FY26 | 2,519 | 2,520 | 722 | 722 | 968 | 157.92 |
| TTM (to Sep-26) | — | 2,654 | — | 859 | — | 187.85 |

- All gaps under 1%; FY26 filing figures (revenue ₹2,519.65 Cr, PAT ₹722.43 Cr, per results coverage) agree. No third source needed.
- Shares: 4.57 Cr (equity capital ₹46 Cr at ₹10 face value, Screener; Yahoo 4.57 Cr). No bonus or split in the 11-year window: EPS series needs no adjustment.
- Market cap: ₹3,704.80 × 4.57 Cr = ₹16,931 Cr (calc) vs ₹16,949 Cr on Screener and Yahoo (0.1% gap, share rounding).
- TTM EPS ₹187.85 includes a ₹132.06 Cr exceptional gain in Q2 FY27 (Minipress XL, after Pfizer Inc. stopped making it from 7 Sep 2026). Q2 EPS before exceptional ₹47.09 vs ₹68.47 reported → underlying TTM EPS ₹166.47 (est.). FY26 also carried exceptional personnel-separation and labour-code costs (amount not found), so ₹166.47 may understate the clean run-rate slightly.
- Q2 FY27: revenue ₹726.86 Cr (+13.2% YoY), PBT before exceptional ₹290.77 Cr (+13.9%); H1 FY27 revenue ₹1,380 Cr (+10.8%).

## Gate 1 — Circle of competence ★★★★☆

- One line: Pfizer Inc.'s Indian listed arm sells a branded-generic and in-licensed portfolio (e.g. Corex, Becosules, Gelusil, Dolonex, Magnex) to Indian doctors and chemists through a field force, with products and trademarks largely sourced from the parent.
- Ten years out it will very likely still sell branded medicines in India. The open question is which brands the parent leaves with it.
- Key variables: parent's portfolio decisions (Minipress XL just discontinued; earlier plant and brand transfers), DPCO/NPPA price caps on listed molecules, field-force productivity, other income on a large cash pile.
- But on the other hand: the listed company does not control its own pipeline; strategy is set in New York, which an outsider cannot model well.

## Gate 2 — Is it a good business? ★★★★☆

`verify-valuation` (price ₹3,704.80, TTM EPS ₹187.85, BVPS ₹959, DPS ₹75): PE 19.7x, PB 3.86x, ROE 19.6%, yield 2.02%.

| Metric | Value | Benchmark | Call |
|---|---|---|---|
| ROE (5-yr) | 18% (Screener 5-yr), last year 18% | >15% good | Pass |
| Operating margin | 36% FY26, 37% TTM (up from 22% FY15) | gross margin >40% | Pass (gross margin not read, est. higher) |
| FCF | FY26 OCF ₹968 Cr − capex ₹25 Cr; 5-yr OCF/PAT 0.89x | ≈ PAT | Pass, but lumpy (FY24 OCF only ₹257 Cr) |
| Capex intensity | ₹19–65 Cr/yr on ₹2,200–2,500 Cr sales | asset-light | Pass |
| Debt | Borrowings ₹70 Cr (leases) vs PAT ₹722 Cr | <3 yrs PAT | Pass |

- Against: revenue CAGR is 2% over 10 and 5 years (Screener); profit growth (10%/9%) came from margin expansion and other income (₹344 Cr in FY25, ₹254 Cr TTM). Margins at 36–37% leave less room for further expansion. Five of five criteria pass on numbers, but the growth trend keeps this at ★4.

## Gate 3 — Moat ★★★☆☆

| Moat | Present? | Evidence | Trend |
|---|---|---|---|
| Brand / pricing power | Yes, moderate | Doctor-prescribed legacy brands; OPM 22% → 36% over 10 yrs | Stable; capped by DPCO on scheduled drugs |
| Switching cost | Weak | Branded generics face many substitutes | Stable |
| Network effect | No | — | — |
| Cost / scale | No | ₹2,500 Cr sales is small next to Indian leaders | — |
| Patent / tech | Indirect | Access to Pfizer Inc. products, but parent decides what India gets | Narrowing: products discontinued or moved out |

₹10,000 Cr test: a rival could build a comparable branded-generic portfolio; it could not buy the Pfizer name. Flat sales for a decade suggests the moat protects margins, not growth.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Honesty | No integrity issue found; FY26 annual opinion unmodified (B S R & Co. LLP, signed 12 May 2026), KAMs revenue recognition and litigations |
| Capital allocation | Cash returned: ₹165/share in FY25 (₹35 regular + ₹130 specials), ₹75 FY26 final; no M&A; capex low |
| Shareholder alignment | Parent holds 63.92%, flat Dec-23 to Sep-26; no pledge shown |
| Owner mindset | Professional managers of an MNC subsidiary; parent's global decisions take priority |
| Governance | Related-party royalties and purchases from Pfizer group not read (Grey); contingent liabilities not quantified (Grey) |
| Runs without CEO? | Yes, run as a Pfizer Inc. unit |

Li Lu's question applies: whose interests come first when parent and minority diverge? The Minipress XL discontinuation (compensated by a ₹132 Cr gain) is a recent example where the parent's choice shrank the Indian portfolio.

## Gate 5 — Margin of safety ★★★☆☆

| Metric | Value | Own history | Call |
|---|---|---|---|
| PE (TTM reported) | 19.7x | below band min 22.4x | Cheap vs own history |
| PE (TTM underlying, est.) | 22.3x | ~p5 of band | Cheap vs own history |
| PE on FY26 EPS | 23.5x | 1st percentile, FY16–26 (median 32.2x, p10 26.0x) | Cheap vs own history |
| PB | 3.86x | — | — |
| Dividend yield | 2.02% (₹75 final, regular) | — | Fair |
| FCF yield | ₹943 Cr / ₹16,931 Cr ≈ 5.6% (est.) | — | Fair |

PE band: `india_data.py pe-band` with Screener EPS FY16–FY26 (2,657 sessions): min 22.4x, p25 28.5x, median 32.2x, p75 40.3x.

Scenarios (`three-scenario`, base EPS = underlying TTM ₹166.47, 3 years):

| Case | EPS growth/yr | Exit PE | EPS yr 3 | Target ₹ | vs price |
|---|---|---|---|---|---|
| Bull | 9% | 32x (band median) | 215.58 | 6,899 | +86% |
| Base | 6% | 26x (band p10) | 198.27 | 5,155 | +39% |
| Bear | −5% | 22x (band min) | 142.73 | 3,140 | −15% |

- Base growth 6% sits below the 5-yr EPS CAGR (7.7%, FY21–26) and near H1 FY27 sales growth less margin room. Bull 9% implies FY29 sales ~₹3,400 Cr (est.), small against the Indian pharma market: TAM not binding.
- Bear anchors on the FY24 trough (EPS ₹120.52) plus some growth, at the band's all-time low multiple.
- Flat-multiple test is the binding constraint: base EPS ₹198 is only 1.8%/yr above reported TTM ₹187.85 (which includes the one-off gain), so the return without re-rating is 3.8%/yr. The thesis needs the multiple to hold or rise.
- Max loss if wrong: ~15% in the bear case before dividends; a 50% fall would put it near 10x underlying earnings with net cash, a level that would justify adding only if the parent's intentions are clear.

## Gate 6 — Discipline

- FOMO: none; the stock is down 27% in a year and −5%/yr over 5 years.
- Recommendation-driven: no; it came from a numbers screen.
- Five-year suspension: acceptable for a cash-rich, debt-free business; the risk is portfolio erosion, not solvency.
- Thesis in 200 words: yes (see mirror test).
- Liquidity: 20-session average turnover ₹14.8 Cr/day; free float ~36%: fine for small positions, slow for large ones.

## India red-flag checks

- Pledge: 63.92% promoter holding (Pfizer Inc. group), unchanged 12 quarters; Screener shows no pledge; SHP filing itself not opened.
- Auditor: B S R & Co. LLP, FY26 unmodified, no emphasis of matter (IIFL copy of the audit report).
- Cash conversion: FY22–26 OCF ₹2,908 Cr / PAT ₹3,278 Cr = 0.89x (calc). Debtor days fell 31 → 26 in FY26 while sales rose 10.5%: receivables fell ~7% (est.). Half-year receivables not found.
- Related parties: royalties/purchases with Pfizer Inc. not read: Grey.
- Regulatory: no SEBI/ED/SFIO/CBI action found in searches; a ₹8.79 Cr GST ITC demand is under appeal (immaterial). NPPA overcharging exposure not quantified.
- Surveillance: no GSM/ASM listing found (not verified on the NSE list).
- Dilution: share count flat at 4.57 Cr for 11 years.
- ⚠️ Contingent liabilities: litigations are a key audit matter; amount not read: Grey, not verified.

## Key risks

1. Parent portfolio decisions: more discontinuations or brand transfers out of the listed entity; one-off gains replace recurring profit.
2. Price control: DPCO/NPPA caps and overcharging demands on scheduled molecules.
3. Growth: 2% revenue CAGR over 10 years; margin already 36–37%.
4. Other-income dependence: ₹254 Cr TTM other income is ~22% of TTM PBT (est., PBT grossed up from PAT at an assumed 25.2% tax rate); lower rates or a big special payout cut it.
5. Delisting/restructuring by the parent (speculation, no filing found) could set the exit price for minorities.

## Mirror test

> "I buy Pfizer Limited at ₹3,705 because:
> 1. The business is selling prescribed branded medicines in India under the Pfizer name; I understand it.
> 2. Its moat is brand and doctor loyalty plus parent access, and it is stable to narrowing (products leave with parent decisions).
> 3. Management is a competent MNC team, trustworthy on accounting (clean audit), but the parent's interests come first.
> 4. The price is ~22x underlying earnings vs a 10-year median of 32x, roughly a 30% discount to the base-case value if the multiple holds at 26x.
> 5. If I'm wrong, downside is limited (~15% bear) by net cash and a 2% yield, but returns without a re-rating are ~4%/yr."

Result: Pass on sentences 1–3 and 5; sentence 4 depends on a multiple that has been falling. Grey.

## Summary

High-margin, debt-free, cash-generative pharma subsidiary at the bottom of its 10-year PE band. Against that: a decade of near-flat sales, a TTM EPS flattered by a one-off gain, and a parent that decides the portfolio. Base case 13.7%/yr but only 3.8%/yr at a flat multiple, so the code caps it at GREY. Buffett: "It's far better to buy a wonderful company at a fair price than a fair company at a wonderful price." Pfizer India's price looks fair to good; whether it is a wonderful company depends on growth it has not shown.

## Sources

- Numbers sheet: NSE price store + Yahoo annual statements (task prompt, 22 Dec 2026)
- Screener standalone: https://www.screener.in/company/PFIZER/ (fetched 22 Dec 2026); stale consolidated page https://www.screener.in/company/PFIZER/consolidated/
- Q2 FY27 results: https://www.kotakneo.com/news/stocks/pfizer-india-q2-fy27-results-shares-in-focus/ ; https://univest.in/blogs/pfizer-q2-results-fy27-pat-313-crore
- FY26 dividend: https://www.businesstoday.in/markets/stocks/story/despite-heavy-q4-profit-slump-hefty-dividend-of-rs-75-per-share-declared-record-date-fixed-531222-2026-05-13
- FY26 results: https://www.investywise.com/?p=84314
- Auditor's report FY26: https://www.indiainfoline.com/company/pfizer-ltd/reports/auditors-report
- GST demand: https://medicaldialogues.in/amp/news/industry/pharma/pfizer-slapped-with-rs-879-cr-gst-demand-over-alleged-itc-irregularities-plans-appeal-161815
- Tools: `india_data.py pe-band`, `financial_rigor.py verify-valuation / three-scenario / calc`
