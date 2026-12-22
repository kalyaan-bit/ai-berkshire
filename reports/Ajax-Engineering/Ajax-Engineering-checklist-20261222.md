# Ajax Engineering — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹652.05). Latest filed results: Q2 FY27 (quarter to 30 Sep 2026, filed 6 Nov 2026); latest audited year: FY26 (Mar 2026). For study only, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❌ Fail** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return 0.4%/yr · flat-multiple return 8.0%/yr · price ceiling FAIL
- base-case return 0.4%/yr < 8%
- contested veto: Receivables outgrowing revenue => GREY at most
- Veto (contested): Receivables outgrowing revenue: 5-yr OCF/PAT 0.98x; full year receivables +8.5% vs revenue +1.4%; latest half-year -1.6% vs +5.5%; 3 years +138.0% vs +83.0%: Trade receivables ₹164.7 Cr (Mar-25) -> ₹178.7 Cr (Mar-26), ₹196.3 Cr (Sep-25) -> ₹193.1 Cr (Sep-26), ₹75.0 Cr (Mar-23), stockanalysis 'Accounts receivable' row, consistent with Screener debtor days 29 (FY25) and 31 (FY26); revenue Screener. FY22-26 standalone OCF ₹897 Cr vs PAT ₹912 Cr
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹652.05 | 0.0% | 31.1x (reported) | ₹470 (price-only) | ₹303 (-54%) | ₹660 (+1%) | ₹931 (+43%) |

Exit PE 25x × base-case EPS ₹26.39 = base target; cap IPO PE 31.96x / listed-peer median n/ax (recent listing; peers with PE 0-150x)

Base-case EPS growth 8.0%/yr; cap 18.3% (lower of 5-yr EPS CAGR 18.3% and 20%)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: 0.0% pledged/encumbered in every quarter Feb-2025 to Sep-2026 (Trendlyne SHP); 25% lock-in to Jun-2026 is the SEBI ICDR post-IPO lock-in, excluded |
| Receivables vs revenue | full year outgrowing, half-year reverses revenue (full year receivables +8.5% vs revenue +1.4%; latest half-year -1.6% vs +5.5%; 3 years +138.0% vs +83.0%); 5-yr OCF/PAT 0.98x: Trade receivables ₹164.7 Cr (Mar-25) -> ₹178.7 Cr (Mar-26), ₹196.3 Cr (Sep-25) -> ₹193.1 Cr (Sep-26), ₹75.0 Cr (Mar-23), stockanalysis 'Accounts receivable' row, consistent with Screener debtor days 29 (FY25) and 31 (FY26); revenue Screener. FY22-26 standalone OCF ₹897 Cr vs PAT ₹912 Cr |
| Auditor | clean: FY26 audited results (board 18 May 2026) reported with an unmodified opinion (trade reports); quarterly limited reviews by S. R. Batliboi & Associates LLP unmodified; annual report text not read |
<!-- /render -->

<!-- render:stars -->
Competence ★★★★☆ · Business ★★★★☆ · Moat ★★★☆☆ · Management ★★★☆☆ · Safety ★☆☆☆☆
<!-- /render -->

## Information richness: Grade B

Listed 17 Feb 2025 (IPO at ₹629, pure offer for sale), so there are under two years of trading and a ~455-session PE band. Screener shows only standalone figures (there were no subsidiaries until the Dec 2026 Veerya deal). The NSE Q2 FY27 filing timed out twice, so the half-year balance sheet comes from stockanalysis. The FY26 auditor's report text was not read.

## Core data (two sources, cross-checked)

| ₹ Cr (standalone) | FY23 | FY24 | FY25 | FY26 | TTM Sep-26 |
|---|---|---|---|---|---|
| Revenue, Yahoo sheet | 1,150 | 1,740 | 2,072 | 2,100 | — |
| Revenue, Screener | 1,151 | 1,741 | 2,074 | 2,103 | ~2,154 |
| Net profit, Yahoo / Screener | 136 / 136 | 225 / 225 | 260 / 260 | 225 / 225 | 240 |
| OPM (Screener) | 15% | 16% | 15% | 13% | — |
| CFO (Screener = Yahoo) | 185 | 207 | 43 | 377 | — |
| EPS ₹ (11.44 Cr shares) | 11.89* | 19.68 | 22.73 | 19.68 | 20.95 |

*FY20–23 EPS = Screener net profit ÷ 11.44 Cr shares, because Screener shows no EPS for those years. FY20 8.74, FY21 8.48, FY22 5.77.
- Gaps between sources on revenue and profit are all under 1%. Shares: Yahoo 11.44 Cr, stockanalysis 114.41 M, and Trendlyne's promoter count of 91,523,651 = 80.00% also implies 11.44 Cr, so the counts agree. Market cap = ₹652.05 × 11.44 Cr = ₹7,460 Cr, against Screener's ₹7,489 Cr at ₹655.
- Balance sheet Mar-26: equity ₹1,392 Cr, debt ₹2 Cr, cash and short-term investments ₹1,051 Cr (stockanalysis). Book value ₹131/share; P/B 4.96x (`verify-valuation`).
- Screener 5-yr / 3-yr: sales CAGR 23% / 22%, profit CAGR 19% / 19%, ROE 21% / 23%, last-year ROE 18%. TTM sales −3% and profit −4% (Screener's box). By quarter, H1 FY27 revenue was +5.5% YoY.
- **Scope change:** on 16 Dec 2026 the board approved buying 85% of Veerya Attachments for ₹913 Cr in cash, with the other 15% to follow by Q2 FY28 at a price set on FY27 results. Veerya's FY26 numbers were revenue ₹292 Cr and PAT ₹72 Cr, about 95% from exports. That implies ~₹1,074 Cr for 100%, ~14.9x PAT (est.). The price equals ~61% of net worth. Sources differ on whether the deal has closed.

## Gate 1 — Circle of competence ★★★★☆

Ajax makes and sells self-loading concrete mixers (SLCMs, its core product with dominant domestic share per IPO materials), plus transit mixers, batching plants, boom pumps and 3D concrete printing. The customers are contractors in Indian construction and infrastructure. The model is simple: assemble equipment, sell it through dealers, and earn from spares and service. The key variables are the infrastructure capex cycle, steel prices (management cited ₹58 → ₹70/kg in Q2 FY27), dealer reach and now the integration of Veerya. In ten years it will most likely still sell concrete equipment. Against that, demand is cyclical: FY21–22 profit fell from ₹100 Cr to ₹66 Cr.

## Gate 2 — Is it a good business? ★★★★☆

| Metric | Value | Standard | Result |
|---|---|---|---|
| ROE (5-yr avg, Screener) | 21% (FY26 18%) | >15% | Pass, but falling |
| Gross margin | not fetched; OPM 13–16% | >40% | Grey: not verified (an assembler, so gross margin is likely well below 40%) |
| FCF | FY22–26 CFO ₹897 Cr minus capex; Yahoo capex only ₹17–28 Cr/yr | ≈ PAT | Pass on 5-yr total; FY25 CFO only ₹43 Cr |
| Capex intensity | ~1% of sales (Yahoo) | light | Pass |
| Debt | ₹2 Cr vs PAT ₹225 Cr | <3 yrs | Pass, net cash ~₹1,050 Cr before Veerya |

The data shows high returns on a light, debt-free asset base. But ROCE fell from 37% (FY24) to 24% (FY26). Part of that is idle cash, and part is margin compression: OPM went from 16% to 13%.

## Gate 3 — Moat ★★★☆☆

| Moat | Present? | Evidence | Trend |
|---|---|---|---|
| Brand / pricing power | Partly | Leading SLCM share (IPO materials, not re-verified here); OPM fell when steel rose | Flat to narrowing |
| Switching costs | Weak | Contractors can buy from other OEMs; spares and service give some lock-in | Flat |
| Network effects | No | — | — |
| Cost / scale | Yes, in the SLCM niche | Largest installed base and dealer network (company claim) | Not verified |
| Tech / patents | Limited | 3D concrete printing and Veerya attachments are adjacencies | Unclear |

With ₹10,000 Cr, a global OEM could probably replicate the product but would struggle with the installed base and dealer network quickly. This is a niche-leader moat, not a deep one. FY26's flat revenue alongside a −3-point margin fall suggests limited pricing power.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Honesty (promise vs delivery) | No public misses found. Management expected H2 FY27 to improve after a soft Q2. |
| Capital allocation | Hoarded cash (~₹1,050 Cr, zero dividend since listing) and then a ₹913 Cr acquisition of an export attachments maker at ~15x PAT (est.). The price looks reasonable, but the deal is a large departure from the core business. |
| Shareholder alignment | Founding families (Vijay, John) hold 80% through trusts and individuals. Interests are aligned, but public float is thin. |
| Owner mindset | Founder families with a professional CEO (per IPO materials). |
| Governance | Auditor S. R. Batliboi & Associates (EY network) on the quarterly reviews. Veerya's sellers and related-party status: **Grey, not verified**. |
| Without the CEO? | Likely fine. It is an established 30+-year company. |

Docked to ★3 because a deal worth 61% of net worth, struck within 22 months of the IPO, had sellers and closing terms this session could not verify.

## Gate 5 — Margin of safety ★☆☆☆☆

| Metric | Value | History | Result |
|---|---|---|---|
| PE (TTM) | 31.1x (₹20.95 EPS) | 95th pct of 455-session band (median 28.6x, low 17.8x) | Expensive |
| PE on FY26 EPS | 33.1x | 99th pct | Expensive |
| IPO PE | 31.96x (FY24 EPS) | — | Today ≈ IPO multiple |
| Peer | Action Construction Equipment 32.3x (Screener) | — | In line |
| PB | 4.96x | — | — |
| Dividend yield | 0% (FY24 payout was pre-IPO, so it is a special) | — | — |
| Earnings yield | 3.2% | — | Below the risk-free rate |

Three scenarios (`three-scenario`, 3 years, ex-dividends):
- **Bull:** 14%/yr EPS growth to ₹31.04 at 30x gives ₹931. Revenue would need ~₹3,100 Cr (est.) including Veerya's ~₹290 Cr. That is plausible but needs an infrastructure upcycle. A TAM ceiling was not verified.
- **Base:** 8%/yr to ₹26.39 at 25x gives ₹660 (+0.4%/yr). The 8% is ~6% standalone recovery plus ~₹1.16/share (est.) from Veerya, net of interest lost on the ₹913 Cr cash. The case for more: 3- and 5-yr EPS CAGR is 18%. The case against: FY26 EPS fell 13%, TTM sales are −3% and H1 revenue was only +5.5%. Even at the 28.6x band median, 8% growth gives ₹755 (+5.0%/yr, `calc`), still under 8%.
- **Bear:** EPS falls to ₹16.85 (an FY22-style down-cycle with OPM back to ~12%) at 18x, about the band's 17.8x absolute low. That gives ₹303 (−53%).

Entry price for 12%/yr in the base case: ~₹470 (est.). The data shows the price already assumes the old 18% growth rate, while recent earnings are flat.

## Gate 6 — Discipline

The 1-year price return is +9.7%, and the stock is near its 52-week high of ₹718 after the Veerya news. That is a FOMO setup. With a 20% free float and ₹8.7 Cr daily turnover, exit liquidity is limited. A five-year trading halt would be tolerable for the business (net cash, no debt), but not at a price that already discounts a growth recovery.

## India red-flag checks

| Check | Input | Source | Result |
|---|---|---|---|
| Pledge / encumbrance | 0.0% every quarter Feb-25 to Sep-26; the 25% lock-in is the ICDR post-IPO lock-in | Trendlyne SHP | Pass |
| Auditor | FY26 results with an unmodified opinion; quarterly reviews unmodified (S. R. Batliboi) | trade reports, NSE declaration | Pass, but report text not read |
| Cash conversion | FY22–26 OCF ₹897 Cr / PAT ₹912 Cr = 0.98x | Screener | Above 50% line |
| Receivables | FY26 +8.5% vs revenue +1.4%; H1 −1.6% vs +5.5%; 3-yr +138% vs +83% | stockanalysis, Screener | Contested (half-year reverses) |
| Related parties | Veerya sellers not identified | — | Grey: not verified |
| SEBI / ED / SFIO | None found in search | web search | Pass (search-based) |
| GSM / ASM | Not found on lists in search | web search | Pass (search-based) |
| Dilution | Shares flat at 11.44 Cr; the IPO was pure OFS | Yahoo, stockanalysis | Pass |
| Promoter holding | 80.00% unchanged since listing | Trendlyne | Pass |
| Free float | ~20% public; ₹8.7 Cr/day turnover | Trendlyne, NSE store | ⚠️ thin |

## Key risks

1. **Cycle:** construction-equipment demand follows government infrastructure spending. FY22 showed that profit can fall a third in a single year.
2. **Margin squeeze:** steel inflation, with OPM down from 16% to 13% in two years.
3. **Veerya:** an export-led (95%) attachments business brings currency, customer-concentration and integration risk. Seller and related-party details are not verified.
4. **Valuation:** a 31x TTM PE on flat earnings leaves no room for error. The bear case is −53%.
5. **Liquidity:** a 20% float and a small daily traded value.

## Mirror test

"I buy Ajax Engineering at ₹652 because: (1) it sells concrete equipment to contractors, which I understand; (2) its moat is SLCM niche leadership and dealer reach, stable to narrowing; (3) the founder families are aligned, but a ₹913 Cr deal is unverified on related parties; (4) the price is about 1.4x the ₹470 base-case entry (est.), with no margin of safety; (5) if wrong, the downside is ~50% in a down-cycle." Sentence 4 fails. **Mirror test: Fail.**

## Summary

> Buffett: "Price is what you pay; value is what you get."

The data shows a debt-free, cash-rich niche leader with a 21% 5-yr ROE and acceptable cash conversion (0.98x). Against that, FY26 earnings fell 13%, margins are compressing, and the stock trades near the top of its short band at 31x TTM. The base case returns about 0%/yr. The Veerya deal could add growth, but it also changes the scope at a price whose counterparties were not verified. Revisit near ₹470 (est.) or after two quarters of consolidated results that include Veerya.

## Sources

- Numbers sheet (NSE price store + Yahoo annual statements), task prompt, 22 Dec 2026
- [Screener consolidated page (standalone data)](https://www.screener.in/company/AJAXENGG/consolidated/) and [Screener standalone page](https://www.screener.in/company/AJAXENGG/)
- [stockanalysis balance sheet, annual](https://stockanalysis.com/quote/nse/AJAXENGG/financials/balance-sheet/) and [quarterly](https://stockanalysis.com/quote/nse/AJAXENGG/financials/balance-sheet/?p=quarterly)
- [Trendlyne shareholding, Sep 2026](https://trendlyne.com/equity/share-holding/2972769/AJAXENGG/latest/ajax-engineering-ltd/)
- [Autocar Pro on Veerya](https://autocarpro.in/news/ajax-engineering-acquires-85-percent-stake-in-veerya-for-rs-913-crore-136595), [Arthneeti Reg 30 summary](https://www.arthneeti.com/announcements/ajax-engineering-ltd-announcement-under-regulation-30-lodr-press-release-media-release-16-dec-2026)
- [Multibagg Q2 FY27](https://www.multibagg.ai/market-pulse/articles/ajax-engineering-q2-profit-growth-cmwg3j20r000n2rp4jydabeqa), [Whalesbook FY26 results](https://www.whalesbook.com/corporate-news/English/industrial-goodsservices/AJAX-Engineering-Q4-Profit-Surges-FY26-Profit-Declines-Board-Changes-Made/6a0b3dd3cfe07c0307e9d2a6)
- [Chittorgarh IPO details (IPO PE)](https://www.chittorgarh.com/ipo/ajax-engineering-ipo/1983/)
- `tools/india_data.py pe-band`, `tools/financial_rigor.py` (verify-valuation, three-scenario, calc)
