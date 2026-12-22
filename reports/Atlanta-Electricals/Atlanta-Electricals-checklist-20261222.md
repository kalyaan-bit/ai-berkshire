# Atlanta Electricals — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹1,324.20). Latest filed results: Q2 FY27 (quarter to 30 Sep 2026, declared ~31 Oct / 3 Nov 2026); latest audited year FY26 (results filed 9 May 2026). For study only, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❌ Fail** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return 1.1%/yr · flat-multiple return 18.0%/yr · price ceiling FAIL
- base-case return 1.1%/yr < 8%
- contested veto: Receivables outgrowing revenue => GREY at most
- Veto (contested): Receivables outgrowing revenue: 5-yr OCF/PAT 0.83x; full year receivables +20.6% vs revenue +48.9%; latest half-year +76.6% vs +35.4%: FY22-26 consolidated CFO ₹408 Cr vs PAT ₹489 Cr (Screener). Trade receivables Mar-26 ₹424.0 Cr (NSE iXBRL audited FY26) vs Mar-25 ₹351.7 Cr (stockanalysis); FY26 includes Atlanta Trafo acquired Aug 2025. H1: Sep-26 ₹372 Cr vs Sep-25 ₹211 Cr (stockanalysis), revenue H1 FY27 ₹856 Cr vs ₹632 Cr (Screener quarters)
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹1,324.20 | 0.0% | 45.5x (reported) | ₹974 (price-only) | ₹674 (-49%) | ₹1,369 (+3%) | ₹2,014 (+52%) |

Exit PE 28.6x × base-case EPS ₹47.86 = base target; cap IPO PE 48.8x / listed-peer median 28.6x (recent listing; peers with PE 0-150x)

Base-case EPS growth 18.0%/yr; cap 20.0% (lower of 5-yr EPS CAGR 95.9% and 20%)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: 0% of promoter shares pledged per Arthneeti (Sep-26 SHP) and Trendlyne (Sep-25); promoter holding 87.28% flat since listing (Screener); ICDR post-IPO lock-in excluded |
| Receivables vs revenue | half-year outgrowing (full year under the margin) revenue (full year receivables +20.6% vs revenue +48.9%; latest half-year +76.6% vs +35.4%); 5-yr OCF/PAT 0.83x: FY22-26 consolidated CFO ₹408 Cr vs PAT ₹489 Cr (Screener). Trade receivables Mar-26 ₹424.0 Cr (NSE iXBRL audited FY26) vs Mar-25 ₹351.7 Cr (stockanalysis); FY26 includes Atlanta Trafo acquired Aug 2025. H1: Sep-26 ₹372 Cr vs Sep-25 ₹211 Cr (stockanalysis), revenue H1 FY27 ₹856 Cr vs ₹632 Cr (Screener quarters) |
| Auditor | clean: Parikh Shah Chotalia & Associates; FY26 audited results (9 May 2026) carry the Reg 33(3)(d) declaration of unmodified opinion; full auditor's report not read |
<!-- /render -->

<!-- render:stars -->
Competence ★★★★☆ · Business ★★★☆☆ · Moat ★★☆☆☆ · Management ★★★☆☆ · Safety ★☆☆☆☆
<!-- /render -->

## Information richness: Grade B

Listed 29 Sep 2025 (IPO ₹754, listed ₹858.10). Seven years of consolidated financials exist on Screener, but trading history is about 15 months, there is no own-PE history, and the first annual report as a listed company was not read. The data says a lot about growth and little about how the business behaves in a downturn.

## Core data (two sources, cross-checked)

| ₹ Cr, consolidated | FY23 | FY24 | FY25 | FY26 | TTM (Sep-26) |
|---|---|---|---|---|---|
| Revenue: Yahoo sheet | 869 | 854 | 1,225 | 1,826 | – |
| Revenue: Screener | 874 | 868 | 1,244 | 1,852 | 2,076 |
| Net profit: Yahoo / Screener | 87 / 87 | 64 / 64 | 119 / 119 | 202 / 202 | 224 |
| OPM (Screener) | 16% | 14% | 16% | 19% | 18% |
| CFO (Screener) | 52 | 88 | 84 | 184 | – |
| Borrowings (Screener) | 74 | 49 | 146 | 51 | 73 |

- Revenue differs by at most 1.6% (FY24), and profit matches, so both are within 5%. The NSE iXBRL FY26 filing gives revenue from operations of ₹1,851.5 Cr, which matches Screener.
- Shares: equity capital is ₹1,537.93 lakh at ₹2 face value (NSE iXBRL, FY26), which gives 7.69 Cr shares. Yahoo also shows 7.69 Cr. Market cap is ₹1,324.20 × 7.69 Cr = ₹10,183 Cr. Screener shows ₹9,958 Cr at ₹1,295 on 22 Dec, which is consistent.
- Screener's per-share history uses the pre-IPO count (about 7.12 Cr shares). The EPS history in the result is net profit ÷ 7.69 Cr: FY21 ₹0.91, FY22 ₹2.21, FY23 ₹11.31, FY24 ₹8.32, FY25 ₹15.47 and FY26 ₹26.27. There has been no bonus or split since listing.
- TTM EPS is ₹224 Cr ÷ 7.69 Cr = ₹29.13, which gives a PE of 45.5x. Book value per share is ₹130.95 (Sep-26), so P/B is 10.1x. FCF in FY26 was ₹184 Cr minus ₹116 Cr = ₹68 Cr, or ₹8.84 a share, a 0.67% FCF yield (`financial_rigor.py verify-valuation`).
- Order book was ₹3,197 Cr at Sep-26, about 1.5x TTM revenue (Sovrenn concall summary).

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** it designs and builds power, distribution, inverter-duty and furnace transformers, mainly for state utilities (GETCO, RVPN), PGCIL-linked transmission and renewable developers. It earns on cost-plus-margin tenders and private orders.
- **Expansion:** the Atlanta Trafo plant at Jambusar, bought from China's BTW for ₹164 Cr equity (about ₹260 Cr EV, per T&D India), takes it into the 400–765 kV class.
- **Key variables:** utility and transmission capex cycles, copper and CRGO steel prices (the escalation clauses in contracts were not verified), tender pricing discipline, and execution of high-voltage orders.
- **Ten years out:** it will very likely still be making transformers. But demand is cyclical: OPM was 8% in FY20–22 and 16–19% in FY23–26, and the business is easy to understand but not predictable.

## Gate 2 — Is it a good business? ★★★☆☆

| Metric | Value | Benchmark | Result |
|---|---|---|---|
| ROE | 3-yr 34.2% (Screener); TTM 22.3% on post-IPO equity | >20% | Pass, but diluted by the IPO cash |
| Gross margin | Not verified (OPM 18% TTM) | >40% | Fail: material-heavy business |
| FCF | FY26 ₹68 Cr vs PAT ₹202 Cr; 5-yr CFO/PAT 0.83x | ≈ PAT | Weak |
| Capex intensity | Capex ₹113–116 Cr a year in FY25–26, plus the ₹181 Cr acquisition outflow | Light | Moderate to heavy |
| Debt | ₹73 Cr (Sep-26) vs TTM PAT ₹224 Cr | <3 years of PAT | Pass |

- Working capital is the real issue. Working-capital days rose from 21 (FY20) to 55 (FY26). Inventory at Sep-26 was ₹633 Cr against ₹385 Cr a year earlier (stockanalysis), and H1 receivables rose 77% against revenue up 35%.
- But on the other side, FY26 receivables rose only 21% against revenue up 49%. CFO more than doubled to ₹184 Cr. The H1 build matches the shape of an order book that ships in Q4: Q4 FY26 sales were ₹748 Cr, against ₹315–472 Cr in the other quarters.

## Gate 3 — Moat ★★☆☆☆

| Moat type | Present? | Evidence | Trend |
|---|---|---|---|
| Brand / pricing power | Weak | Utility tenders go to the lowest bidder (L1) | Flat |
| Switching costs | Low | Supplier approvals (e.g. PGCIL) are a hurdle, not a lock-in | – |
| Network effects | None | – | – |
| Cost / scale | Modest | Revenue ₹2,076 Cr TTM vs TARIL market cap ₹8,168 Cr and Voltamp ₹9,550 Cr: peers of similar size | – |
| Technology | Some | 400/765 kV capability through Atlanta Trafo; few Indian makers have it | Widening (est.) |

- **₹10,000 Cr test:** the moat would not survive a well-funded rival. CG Power and TARIL bid for the same BTW plant (T&D India), and new entrants such as Saatvik Green are adding transformer capacity (pv magazine, Apr 2026).
- **Margins:** today's 18–19% OPM reflects a shortage of transformer capacity, which is a cycle, not a moat (view).

## Gate 4 — Management ★★★☆☆

- **Owners:** founder-promoter Patel family, holding 87.28% with no change since listing (Screener SHP). Their interests are aligned with shareholders, but the free float is only about 12.7%.
- **Capital allocation:**
  - The BTW plant was bought in a contested bid from the unrelated Chinese majority owner. Only the 10% held by promoter-group Atlanta UHV Transformers LLP was a related-party purchase (T&D India, Solarquarter).
  - No dividend in any year shown on Screener.
  - IPO fresh issue of ₹400 Cr, part of it used to repay debt; borrowings fell from ₹146 Cr to ₹51 Cr.
- **Auditor:** Parikh Shah Chotalia & Associates; the FY26 audited results declare an unmodified opinion (NSE iXBRL, 9 May 2026).
- **Track record as a listed company:** under 2 years, so promises cannot yet be tested against delivery.
- **One quarter to watch:** in Q2 FY27, revenue fell 16% from the previous quarter and EBITDA margin fell to 15.3%; management blamed weather delays (Multibagg).

## Gate 5 — Margin of safety ★☆☆☆☆

| Metric | Value | History | Read |
|---|---|---|---|
| PE (TTM) | 45.5x | Band from Sep 2025 only (median 61.8x, about 15 months) | Too short for a percentile |
| IPO PE | 48.8x FY25 EPS at ₹754 (broker IPO notes) | – | – |
| Listed peers' PE | TARIL 26.9x, Voltamp 29.6x, Shilchar 28.6x (Screener, 22 Dec 2026); median 28.6x | – | Atlanta trades at about 1.6x the peer median |
| P/B | 10.1x | – | Expensive |
| Dividend / FCF yield | 0% / 0.67% | – | – |

Scenarios (`financial_rigor.py three-scenario`, EPS ₹29.13, 3 years):

- **Base (18% EPS growth, 28.6x exit):** EPS ₹47.86, target ₹1,369, about 1.1%/yr.
  - Growth sits below the 20% cap; H1 FY27 PAT was ₹79 Cr against ₹56 Cr.
  - The exit PE is the listing rule's cap: the lower of the IPO PE and the peer median.
- **Bull (20% growth, 40x):** EPS ₹50.34, target ₹2,014.
  - Revenue would reach about ₹3,590 Cr (est.). That needs the ₹3,197 Cr order book refilled at a faster pace and Jambusar fully ramped.
  - 40x assumes that a premium near the IPO multiple holds, against peers at 27–30x (view).
- **Bear (5% growth, 20x):** EPS ₹33.72, target ₹674, which is −49%.
  - The anchor is OPM falling from 18% towards 12–14% as the cycle turns. That is still above the 8% of FY20–22.
  - 20x (est.) is below Voltamp's ~23x at the IPO date.
- **Downside:** if the cycle turns, a buyer at ₹1,324 could lose about half. Doubling the position after a 50% fall would depend on margin evidence that is not available yet.
- **Entry price:** a 12%/yr base case needs about ₹974 (est.).

## Gate 6 — Discipline

- **Why buy now?** The stock is up 39% in a year (NSE store) and the theme is popular (transformer shortage, grid capex). That is a FOMO setting.
- **Suspension test:** a 5-year suspension is not acceptable at 45x for a cyclical with ten quarters of high margins.
- **200-word thesis:** it can be written ("capacity-constrained HV transformer maker with order cover"), but it does not survive the price test.

## India red-flag checks

| Check | Input | Source / date | Status |
|---|---|---|---|
| Pledge / encumbrance | 0% pledged; promoter holding 87.28% | Arthneeti Sep-26; Trendlyne Sep-25 | Pass (aggregator data only) |
| Auditor | Unmodified FY26 opinion; Parikh Shah Chotalia & Associates | NSE iXBRL 9 May 2026 | Pass; EoM / CARO not read |
| Cash conversion | 5-yr CFO/PAT 0.83x (₹408 / ₹489 Cr) | Screener | Above the 50% line, below 1.0x |
| Receivables | FY26 +20.6% vs revenue +48.9%; H1 +76.6% vs +35.4% | NSE iXBRL, stockanalysis, Screener | Full year does not outgrow |
| Related parties | 10% of Atlanta Trafo bought from a promoter-group LLP; rest from unrelated BTW | T&D India, Solarquarter | Not material; RPT note not read |
| Enforcement | No SEBI / ED action found against the company or its promoters | Web search, 22 Dec 2026 | Grey: search only |
| GSM / ASM | Not checked | – | Grey: not verified |
| Dilution | One IPO (₹400 Cr fresh issue); no preferential issues found | IPO notes | Pass |
| Contingent liabilities | Not read | – | Grey: not verified |
| ⚠️ Free float | About 12.7% float; ₹13.2 Cr daily turnover (20 sessions) | NSE store | Thin |

- **Minimum public shareholding:** the promoters must bring their holding down to 75% within the SEBI timeline for newly listed companies (est. 3–5 years, depending on market-cap tier; the exact rule was not verified). That means an OFS or QIP of about 12% of the equity is coming, a supply overhang.

## Key risks

1. **Cycle:** transformer margins doubled in three years. If utility capex slows or capacity catches up (CG, TARIL, new entrants), OPM reverts and the PE de-rates at the same time.
2. **Working capital:** at Sep-26, inventory was up 64% and receivables up 77% year on year. If Q4 FY27 shipments slip, CFO turns weak again.
3. **Execution of 400/765 kV orders** at a newly acquired, formerly Chinese-run plant.
4. **Float and overhang:** 87% promoter holding, MPS selling ahead, and a thin daily traded value.
5. **Data gaps:** the annual report (RPTs, contingent liabilities, CARO) and the primary shareholding filing were not read.

## Mirror test

> "I buy Atlanta Electricals at ₹1,324 because:
> 1. The business builds transformers for utilities and renewables; I understand it.
> 2. Its moat is approvals and high-voltage capability, narrow and untested over a downcycle.
> 3. Management is a founder family with 87% ownership; the record as a listed company is too short to judge.
> 4. The price is about 1.4x the base-case value implied by a peer multiple (₹974 needed for 12%/yr), so there is no margin of safety.
> 5. If wrong, the downside is about 50% (bear ₹674), which is not controlled."

**Fail:** sentences 4 and 5 cannot be completed in favour of buying.

## Summary

- **Business:** a real one. The FY23–26 numbers are strong: revenue rose from ₹874 Cr to ₹1,852 Cr and PAT from ₹87 Cr to ₹202 Cr, with debt nearly gone. The red-flag checks found nothing disqualifying.
- **Price:** the price assumes the cycle lasts. At 45.5x TTM against peers at 27–30x, even 18% EPS growth for three years gives about 1%/yr if the stock settles at the peer multiple.
- **Watch for:**
  - FY27 CFO;
  - H2 conversion of inventory and receivables;
  - the MPS sell-down;
  - a price nearer ₹974 (est.).

Munger: "A great business at a fair price is superior to a fair business at a great price." This is a fair business at a great-business price.

## Sources

- Numbers sheet: NSE price store and Yahoo annual statements (task prompt, 22 Dec 2026)
- [Screener: Atlanta Electricals consolidated](https://www.screener.in/company/ATLANTAELE/consolidated/), [TARIL](https://www.screener.in/company/TARIL/consolidated/), [Voltamp](https://www.screener.in/company/VOLTAMP/), [Shilchar](https://www.screener.in/company/SHILCTECH/) (22 Dec 2026)
- [NSE iXBRL integrated filing, FY26 audited consolidated results, 9 May 2026](https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_156545_09052026181555_iXBRL_WEB.html)
- [stockanalysis.com quarterly balance sheet](https://stockanalysis.com/quote/nse/ATLANTAELE/financials/balance-sheet/?p=quarterly)
- [Chittorgarh IPO review](https://www.chittorgarh.com/ipo_review/atlanta-electricals-ipo/4732/), [DSIJ listing report](https://insights.dsij.in/dsijarticledetail/fresh-issue-of-rs-400-crore-ofs-of-rs-28734-crore-transformers-company-powers-up-on-bse-nse-lists-at-1455-premium-id001-52880)
- [Sovrenn Q2 FY27 concall summary](https://www.sovrenn.com/knowledge/atlanta-electricals-q2-fy27-concall-3196-97-cr-order-book-outlook), [Multibagg Q2 FY27](https://www.multibagg.ai/market-pulse/articles/atlanta-electricals-q2-fy27-results-cmw4yjsee004t2bmv203pb6bz)
- [T&D India on the BTW acquisition](https://www.tndindia.com/cgs-plan-to-acquire-btw-india-faces-setback/), [Solarquarter, Oct 2025](https://solarquarter.com/2025/10/17/atlanta-electricals-strengthens-leadership-in-power-equipment-sector-with-25-3-pat-growth-and-acquisition-of-btw-atlanta-transformers-india-pvt-ltd/)
- [Arthneeti shareholding](https://www.arthneeti.com/stocks/atlanta-electricals-ltd/shareholding), [Trendlyne shareholding](https://trendlyne.com/equity/share-holding/3264361/ATLANTAELE/latest/atlanta-electricals-ltd)
