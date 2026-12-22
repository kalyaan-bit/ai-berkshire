# Powerica — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹454.95); latest filed results Q2 FY27 (quarter to 30 Sep 2026, filed 5 Nov 2026); latest audited year FY26 (to 31 Mar 2026). All amounts ₹ Cr, consolidated, unless stated. For study only, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❌ Fail** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return 1.3%/yr · flat-multiple return 3.3%/yr · price ceiling FAIL
- base-case return 1.3%/yr < 8%
- Veto: none
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹454.95 | 0.0% | 21.2x (reported) | ₹336 (price-only) | ₹209 (-54%) | ₹473 (+4%) | ₹679 (+49%) |

Exit PE 20x × base-case EPS ₹23.63 = base target; cap IPO PE 24.45x / listed-peer median 43.8x (recent listing; peers with PE 0-150x)

Base-case EPS growth 13.0%/yr; cap none (facts.eps_history lacks six positive-ended years)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: No promoter pledge per Arthneeti (latest SHP) and PL Research note (16 Jun 2026); promoter trust Reg 31(4) declarations of no encumbrance for FY26. Sep-26 SHP filing not opened. |
| Receivables vs revenue | not outgrowing revenue (full year receivables -11.2% vs revenue +13.5%; half-year n/a; 3 years +29.6% vs +26.6%); 5-yr OCF/PAT 1.81x: Trade receivables (stockanalysis, incl. non-current) Rs425.7 Cr Mar-25 -> Rs378.0 Cr Mar-26 -> Rs371.1 Cr Sep-26 (filing); revenue FY26 +13.5%, H1 FY27 +12.5% (filing). Sep-25 balance sheet not filed (listed Apr 2026). FY22-26 OCF Rs1,456 Cr (Screener) vs PAT incl. NCI Rs806 Cr (RHP/filing; FY22 Screener). |
| Auditor | clean: Kapoor & Parekh Associates (FRN 104803W): FY26 audited standalone and consolidated opinions unmodified (company filing, 28 May 2026, via secondary reports); Q2 FY27 limited review conclusion unmodified (filing read). |
<!-- /render -->

<!-- render:stars -->
Competence ★★★★☆ · Business ★★☆☆☆ · Moat ★★☆☆☆ · Management ★★★☆☆ · Safety ★★☆☆☆
<!-- /render -->

## Information richness: Grade B

Listed on 2 Apr 2026 (IPO at ₹395, ₹1,100 Cr: ₹700 Cr fresh issue and ₹400 Cr offer for sale). There are 6 years of restated and audited financials, but only 179 trading sessions and no annual report as a listed company has been read. Three items are estimates: the scope of the deferred-tax credit, the scope of receivables and the pledge status, which comes from aggregators.

## Core data (two sources, cross-checked)

| Item (₹ Cr) | Source 1: Yahoo sheet | Source 2: Screener | Filing / RHP | Gap |
|---|---|---|---|---|
| Revenue FY26 | 3,002 | 3,012 | 3,011.52 | <1% |
| Revenue FY25 | 2,643 | 2,653 | — | <1% |
| Net profit FY26 (attrib.) | 267 | 267 | 267.27 (277.31 incl. NCI) | 0% |
| Net profit FY24 | 226 | 226 | 226.11 (RHP) | 0% |
| Shares (Cr) | 12.66 | 12.67 (implied from ₹5,649 Cr / ₹446) | 12.655 post-issue (Chittorgarh); paid-up ₹63.28 Cr ÷ ₹5 face value | <0.1% |
| Market cap at ₹454.95 | 5,757 | — | 5,757 (calc) | — |

- **Annual history** (Screener): sales went from 890 (FY21) to 1,488, 2,378, 2,210, 2,653 and 3,012 (FY26). Net profit went from −16 to 20, 106, 226, 163 and 267. EPS on today's 12.655 Cr shares: −1.26, 1.58, 8.38, 17.86, 12.88, 21.12. Screener's own EPS uses the pre-IPO share count; for example, FY24 shows ₹20.79.
- **H1 FY27 vs H1 FY26** (filing): revenue 1,627.7 vs 1,447.4 (+12.5%). PBT was 181.2 vs 181.6 (flat), depreciation 78.3 vs 53.9 (+45%) and attributable PAT 132.9 vs 128.9.
- **The FY26 tax line is the main data trap.** Total tax was ₹9.80 Cr on PBT of ₹287.11 Cr (3.4%). That figure includes a deferred-tax credit of ₹51.03 Cr, of which ₹46.04 Cr falls in H2 FY26. Both H1 FY26 and H1 FY27 ran at about 25% tax. At H1 FY27's 25.3% rate, underlying TTM EPS is **₹16.38 (est.)**, against the reported ₹21.43. The reason for the credit was not verified.
- **Balance sheet at Sep-26** (filing): equity attributable to owners was 2,125. Borrowings were 27.4, down from 558 at Mar-26 after IPO proceeds repaid debt. Cash plus other bank balances were 208 and current investments 331. The company states net cash of ₹181 Cr; the broader measure including current investments is ₹512 Cr (calc).

## Gate 1 — Circle of competence ★★★★☆

- **How it makes money:** Powerica packages Cummins engines and alternators, which are 60–65% of the bill of materials, into diesel generator sets from 7.5 kVA to 3,750 kVA. DG sets are about 83% of revenue, and Cummins-powered sets alone are 70–73% (PL Research, 16 Jun 2026). Gross margin on gensets is about 18%.
- **Second engine:** about 280 MW of owned wind farms in Gujarat (279.55 MW at Mar-25, per the RHP via Chittorgarh), plus wind EPC work. Wind is about 17% of revenue, and management targets about 500 MW by FY28.
- **Key variables:** the Cummins relationship, data-centre backup demand (17–18% of revenue), emission norms (CPCB IV+), wind capacity factor and project execution.
- **But on the other hand:** the company is a system integrator, not an engine maker. Its fate over 10 years depends on a supplier's channel strategy, which no outsider can underwrite. In the long run, diesel backup competes with batteries and gas.

## Gate 2 — Is it a good business? ★★☆☆☆

| Metric | Value | Benchmark | Result |
|---|---|---|---|
| ROE (5-yr average) | ~17% (Yahoo stage 1); 17.4% FY26 on average equity (calc) | >15% | Pass, but FY24 was helped by ₹147 Cr other income |
| Gross margin | ~18% gensets (PL); OPM 12–16% | >40% | Fail |
| FCF (OCF − capex) | FY24 +30, FY25 −84, FY26 −123 | positive, ≈ PAT | Fail, because wind capex is rising |
| Capex intensity | capex 253 / 333 / 576 against OCF 283 / 249 / 453 | asset-light | Fail (wind IPP) |
| Debt | borrowings ₹27 Cr at Sep-26; net cash | <3x PAT | Pass |

OCF/PAT over FY22–26 is 1.81x (₹1,456 Cr against ₹806 Cr; Screener OCF, PAT including NCI), so cash conversion is real. **But on the other hand:** the cash is going into wind assets with utility-like returns, and ROE on the ₹2,125 Cr equity base after the IPO is about 12.8% TTM reported (tool), and lower on an underlying basis.

## Gate 3 — Moat ★★☆☆☆

| Moat type | Present? | Evidence | Trend |
|---|---|---|---|
| Brand / pricing power | Weak | 18% genset gross margin; the engine is Cummins's brand | Flat |
| Switching costs | Low–medium | Data-centre and industrial projects; the PL note mentions Amazon and Microsoft via the Cummins ecosystem | Not verified |
| Network effects | None | — | — |
| Cost / scale | Medium | One of Cummins's leading OEM partners; three plants (Bengaluru, Silvassa, Khopoli) | Not verified |
| Technology / patents | None | Integrator | — |

**₹100 Cr test:** a well-funded rival could not easily buy a 40-year Cummins OEM franchise, but the barrier is the licence and not the company itself. The wind IPP business is a commodity: power sold under PPAs.

## Gate 4 — Management ★★★☆☆

- The Oberoi family promoters (Naresh Chander Oberoi, Bharat Oberoi and family trusts) hold 77.18%, down from 99.99% before the IPO through the offer for sale. Holding was stable from Jun-26 to Sep-26 (Screener).
- **Capital allocation:** ₹525 Cr of IPO proceeds repaid debt as stated in the objects of the issue (Sep-26 borrowings ₹27 Cr). No dividend has been paid since listing. Capex is rising for the 500 MW wind target.
- **Delivery:** in the first year after listing, PAT fell 15.6% year on year in Q2 FY27 even though revenue was a record. FY26 reported growth (+61–64%) rests partly on a tax credit.
- **Auditor:** Kapoor & Parekh Associates. The FY26 opinion is unmodified (per secondary reports of the 28 May 2026 filing), and the Q2 FY27 limited review is unmodified (filing read). Five small subsidiaries were not reviewed (₹13 Cr of assets). The auditor's tenure and size relative to the group were not verified.
- **Not verified (annual report not read):** related-party transactions, contingent liabilities, CARO remarks. An income-tax show-cause notice under Sec 270A (AY 2021-22) was reported (ScanX); this is a tax matter, not enforcement.

## Gate 5 — Margin of safety ★★☆☆☆

| Metric | Value | History | Comment |
|---|---|---|---|
| PE (TTM, reported) | 21.2x | own band median 24.8x (179 sessions only) | Too short for a percentile |
| PE (TTM, underlying, est.) | 27.7x | — | Tax credit removed |
| PB | 2.71x (BVPS ₹167.9) | — | — |
| Dividend yield | 0% | — | — |
| FCF yield | negative (FY26) | — | Wind capex |

- **Exit-multiple anchors:** IPO PE was 24.45x (FY25 EPS basis, Chittorgarh). Peer median is 43.8x (Cummins 49.9x, Kirloskar Oil 43.8x, Greaves 90.9x, Inox Wind 26.9x, Suzlon 18.6x; Screener, 22 Dec 2026). The base case uses **20x (est.)**, below both. The reasons are an 18% gross-margin integrator plus a commodity IPP; Powerica does not own an engine franchise like Cummins or Kirloskar.
- **Three scenarios** (tool, from underlying EPS ₹16.38): Bull is 20%/yr growth at 24x, giving ₹679 (+49%). Base is 13%/yr, in line with management's "early teens" genset growth plus wind additions, at 20x, giving ₹473 (+3.9%, about 1.3%/yr). Bear is −3%/yr at 14x, giving ₹209 (−54%).
- **Bear anchor:** underlying EPS ~₹15 is close to the FY24–FY25 average on today's shares (17.86 and 12.88). 14x is below the IPO's 18.6x annualised figure.
- **TAM check:** the bull case implies revenue of about ₹5,200 Cr by FY29 (est.), well inside India's DG-set market plus 500 MW of wind; no cap is binding.
- **If wrong:** the bear case loses about half. At −50%, adding would make sense only if underlying EPS holds above ₹16.
- The price for a 12%/yr base return is about ₹336 (est.).

## Gate 6 — Discipline

- The stock is down 33% from its 52-week high of ₹676.95 (from the sheet). There is no FOMO signal, but there is also no long record to lean on.
- A 5-year trading halt is tolerable for the genset core, and less so given dependence on Cummins.
- The thesis fits in 200 words, but it rests on wind capex returns that have not yet been shown.

## India red-flag checks

- **Pledge:** none, per Arthneeti and the PL note, and the promoter trusts' Reg 31(4) declarations show no encumbrance in FY26. The Sep-26 shareholding-pattern filing itself was not opened.
- **Auditor:** clean annual opinion and clean limited review (see Gate 4).
- **Cash conversion:** OCF/PAT is 1.81x. Trade receivables went from ₹425.7 Cr to ₹378.0 Cr (−11.2%; stockanalysis, including non-current) while revenue grew 13.5%. Over 3 years, receivables grew 29.6% against revenue growth of 26.6%. Sep-26 receivables are ₹371.1 Cr; no Sep-25 balance sheet was filed under Reg 33 because the company listed in Apr 2026.
- **Related parties and contingent liabilities:** Grey, not verified. The associate Platino Automotive (retrofit emission-control devices) is a related party to check.
- **Dilution:** shares rose from 10.88 Cr to 12.66 Cr (+16%) through the IPO's fresh issue, which funded debt repayment. There are no preferential allotments to insiders.
- **GSM / ASM:** not verified. Liquidity: average daily turnover is ₹5.8 Cr over 20 sessions, and free float is about 23%.

## Key risks

1. **Cummins dependence:** 70–73% of revenue comes from DG sets powered by Cummins engines. A change in Cummins's OEM policy hits the core business.
2. **Earnings quality:** TTM EPS includes a ~₹46 Cr deferred-tax credit, and FY24 included ₹147 Cr of other income. Underlying growth is slower than the headline 36% CAGR.
3. **Capital intensity:** FCF has been negative for 2 years as wind capex scales toward 500 MW, which pulls ROE toward utility levels.
4. **Short record:** listed only since Apr 2026, with the first post-IPO year showing a profit decline (Q2 FY27 PAT −15.6%).
5. **Technology:** battery and gas backup could erode diesel backup over 10 years.

## Mirror test

> "I buy Powerica at ₹454.95 because:
> 1. the business is packaging Cummins engines into gensets plus owning wind farms, and I understand it;
> 2. its moat is a long-standing Cummins OEM franchise, which is narrow and on licence from a supplier;
> 3. management repaid debt with IPO money as promised but has not yet shown earnings growth since listing: trust is not yet earned;
> 4. the price is about 96% of my base-case value 3 years out (₹473), so there is no margin of safety;
> 5. if I am wrong, the downside is about −54% in the bear case: not well controlled."

**Fails.** Sentences 4 and 5 cannot be completed honestly.

## Summary

Powerica is a solid, now debt-free DG-set integrator with real cash conversion (OCF/PAT 1.8x). However, earnings are flattered by a tax credit, wind capex makes FCF negative, and at 27.7x underlying TTM earnings the base case returns about 1%/yr. Munger: "A great business at a fair price is superior to a fair business at a great price." This is a fair business at a full price. Re-examine near ₹336 or after a full year of listed results and a read of the FY26 annual report.

## Sources

- Numbers sheet (NSE price store + Yahoo annual statements), via `tools/stage2.py prompt`, 22 Dec 2026.
- [Screener.in consolidated](https://www.screener.in/company/POWERICA/consolidated/), plus Screener pages for the peers CUMMINSIND, KIRLOSENG, GREAVESCOT, INOXWIND and SUZLON (22 Dec 2026).
- [Q2 FY27 results filing (BSE), Kapoor & Parekh limited review](https://www.bseindia.com/xml-data/corpfiling/AttachLive/4554243a-99b6-4295-bd05-83d23a0c6fce.pdf)
- [Chittorgarh IPO page](https://www.chittorgarh.com/ipo/powerica-ipo/2570/) (issue structure, IPO PE, RHP restated financials)
- [PL Research management-meet note, 16 Jun 2026](https://plindia.com/ResReport/PWRL-16-6-26-PL.pdf)
- [stockanalysis.com balance sheet](https://stockanalysis.com/quote/nse/POWERICA/financials/balance-sheet/) (receivables)
- [Investywise Q2 FY27 summary](https://www.investywise.com/powerica-limited-board-meeting-outcome-financial-results/), [Equitybulls Q2 FY27](https://www.equitybulls.com/news/378604/powerica-reports-record-q2-revenue-of-847-6-crore-while-pat-declines-15-6-year-o)
- [ScanX: promoter no-encumbrance declaration](https://scanx.trade/stock-market-news/companies/powerica-promoter-confirms-no-encumbrance-on-shares-in-fy26/43111846), [Arthneeti shareholding](https://www.arthneeti.com/stocks/powerica-ltd/shareholding), [ScanX: Sec 270A notice](https://scanx.trade/stock-market-news/companies/powerica-receives-show-cause-notice-for-ay-2021-22/45670514)
- [Whalesbook: FY26 results, unmodified audit opinion](https://www.whalesbook.com/corporate-news/English/industrial-goodsservices/Powerica-Ltd-Posts-indian-rupee27731-Cr-Profit-Approves-New-Subsidiaries/6a185e700c0232fe81aa6040)
