# ESDS Software Solution — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹1,044.70). Latest filed results: Q2 FY27 (quarter to 30 Sep 2026, board-approved 2 Nov 2026). Latest audited year: FY26 (Mar 2026), the restated figures in the RHP and the FY26 annual report filed 6 Nov 2026. Listed 4 Sep 2026 at an issue price of ₹429. For study only; not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❌ Fail** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return -9.4%/yr · flat-multiple return 19.5%/yr · price ceiling FAIL
- base-case return -9.4%/yr < 8%
- Veto: none
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹1,044.70 | 0.0% | 91.8x (reported) | ₹553 (price-only) | ₹320 (-69%) | ₹777 (-26%) | ₹1,536 (+47%) |

Exit PE 40x × base-case EPS ₹19.42 = base target; cap IPO PE 41.8x / listed-peer median n/ax (recent listing; peers with PE 0-150x)

Base-case EPS growth 19.5%/yr; cap 20.0% (lower of 5-yr EPS CAGR 88.8% and 20%)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: 0.0% pledged, Sep-2026 SHP (Trendlyne); 100% of promoter shares under the SEBI ICDR post-IPO lock-in, which is not encumbrance; only one quarter of history since listing |
| Receivables vs revenue | not outgrowing revenue (full year receivables +15.3% vs revenue +30.7%; half-year n/a; 3 years +86.9% vs +127.0%); 5-yr OCF/PAT 9.99x: Receivables Rs143.5 Cr (Mar-25) -> Rs165.5 Cr (Mar-26), Rs88.5 Cr Mar-23 (stockanalysis); revenue 361.3 -> 472.2, 208 Mar-23 (Screener/ICICI). FY22-26 OCF Rs1,659 Cr vs PAT Rs166 Cr = 9.99x; ex Rs1,176.64 Cr customer advance 2.91x. H1 YoY not available (no Sep-25 balance sheet filed). |
| Auditor | not verified |
<!-- /render -->

<!-- render:stars -->
Competence ★★★☆☆ · Business ★★★☆☆ · Moat ★★☆☆☆ · Management ★★★☆☆ · Safety ★☆☆☆☆
<!-- /render -->

## Information richness: Grade B

The company has 6 years of consolidated financials (FY21–FY26) and has been listed for only about 3.5 months, so there are 73 trading sessions and one shareholding pattern. No Sep-2025 balance sheet was filed. The company's earnings outlook rests on one large contract that has not gone live. Treat every forward-looking figure as low-confidence.

## Core data (two sources, cross-checked)

| ₹ Cr (consolidated) | FY24 | FY25 | FY26 | Source 1 (Yahoo sheet) | Gap |
|---|---|---|---|---|---|
| Revenue | 287 | 361 | 472 | 287 / 361 / 472 | 0% |
| Net profit | 14 | 56 | 121 | 13 / 56 / 120 | <1% FY25-26; FY24 13 vs 14 (ICICI 12.6, Axis 13.61) |
| OCF | 57 | 163 | 1,368 | 53 / 163 / 1,368 | FY24 rounding |
| Borrowings | 259 | 127 | 96 | 259 / 127 / 96 | 0% |

Source 2 is Screener (consolidated). The RHP restated cash-flow figures (Axis Capital note) are FY26 OCF ₹1,367.71 Cr and PAT ₹120.82 Cr.

- **Share count:** 11.72 Cr post-IPO shares. ICICI Direct gives a post-issue market cap of ₹5,028 Cr at ₹429, and Screener's market cap ÷ price gives the same figure. Yahoo's 11.59 Cr is wrong.
- **Market cap:** ₹1,044.70 × 11.72 Cr = **₹12,244 Cr** (financial_rigor). That is 1.1% above the sheet's ₹12,110 Cr.
- **Trailing EPS:** ₹11.38. This is TTM PAT of ₹133.41 Cr (FY26 ₹120.82 Cr − H1 FY26 ₹47.8 Cr + H1 FY27 ₹60.39 Cr) ÷ 11.72 Cr shares. At today's price that is **PE 91.8x** and **P/B 9.46x**, on book value of ₹110.4 per share (Sep 2026).
- **Latest quarter:** Q2 FY27 revenue ₹138.3 Cr (+48% YoY) and PAT ₹31.1 Cr (+41%). EBITDA margin fell to 41.8% from 52.1% (Inc42, CompoundingAI).
- **Customer advance:** at Mar 2026 the company held **₹1,176.64 Cr** received in advance on an overseas GPUaaS contract, to be amortised after go-live (Axis Capital IPO note). Stockanalysis shows unearned revenue of ₹1,192.5 Cr. This one item inflates FY26 OCF, cash and "other liabilities", and pushes working-capital days to −806.
- **Price history:** the 52-week range is ₹756–₹1,859. The stock has fallen 44% from its peak and sits 2.4x above the issue price.

## Gate 1 — Circle of competence ★★★☆☆

ESDS rents out data-centre capacity, cloud (IaaS), managed services and now GPU capacity (GPUaaS). It runs five Tier-3 data centres (Nashik, Navi Mumbai, Bengaluru, Mohali, Noida) and its own SWARAJ cloud platform.

- **Customers:** about 2,500 in FY26. Government entities supplied 27.4% of revenue, the top client 15.9% and the top 10 clients 45.4% (abridged prospectus).
- **What decides the outcome:** whether the company delivers a 5+2-year AI cloud contract with an Australian neocloud, worth about ₹11,831 Cr in total and covering about 8,208 NVIDIA B300 GPUs. Revenue is due to start in Q3 FY27.
- **Not verified:**
  - who owns and funds the GPUs (the Axis note says the counterparty will "deploy and operate" the cluster);
  - whether the ₹1,176.64 Cr advance at the SPOCHUB subsidiary is the same contract;
  - what margin the contract carries.
- **In ten years:** colocation and cloud demand is durable. GPU rental economics are not, because hardware generations turn over every 2–3 years. The core of the model is clear; the part that drives value is not.

## Gate 2 — Is it a good business? ★★★☆☆

| Metric | Value | Benchmark | Result |
|---|---|---|---|
| ROE | 5.6% FY24, 13.3% FY25, 22.1% FY26 (ICICI); losses in FY22–23 | >15% | Fail on 5-yr average; pass on latest year |
| Operating margin | EBITDA 35.6% → 49.6% (FY24→26); Q2 FY27 41.8% | >40% gross | Pass (but falling in Q2) |
| FCF (ex-advance) | FY26 ₹191 Cr OCF − ₹126 Cr capex = ₹65 Cr, ₹5.55/share (FCF yield 0.5%) | ≈ PAT | Fail (about 0.5x PAT) |
| Capex intensity | Capex 27% of FY26 revenue; ₹576 Cr of IPO money earmarked for DC/cloud equipment | asset-light | Fail (capital-heavy) |
| Debt | Borrowings ₹96 Cr (Mar-26) vs PAT ₹121 Cr = 0.8 years; ₹48 Cr at Sep-26 | <3 years | Pass |

Two of the five benchmarks pass outright and one more passes on the latest year only.

- **For the business:** margins and ROE have improved sharply. Revenue grew at a 28.4% CAGR over FY24–26, and the balance sheet is now net cash after raising ₹720 Cr in the IPO.
- **Against it:** the business needs heavy capital, and FY26 is the first strong year after two loss years (FY22–23). The FY24–26 ROE trend is too short to call durable.

## Gate 3 — Moat ★★☆☆☆

| Moat type | Present? | Evidence | Direction |
|---|---|---|---|
| Brand / pricing power | Weak | Mid-sized Indian provider; competes with CtrlS, Nxtra (Airtel), Yotta, E2E, Sify (ICICI) | Unclear |
| Switching costs | Moderate | Hosted government and BFSI workloads, SAP HANA community cloud; existing customers were 86.7% of Q2 revenue | Stable |
| Network effects | None | — | — |
| Cost / scale | Weak | 75,266 sq ft across five data centres is small against hyperscalers and Yotta | Narrowing as rivals scale |
| Technology / IP | Some | Patented SWARAJ auto-scaling cloud; data-sovereignty positioning | Not verified |

If a rival were given ₹10,000 Cr, it could build comparable data-centre and GPU capacity. The only parts that are hard to copy are government empanelment and existing customer relationships.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Promise vs delivery | Delivery against the Q2 FY27 IPO-proceeds plan was confirmed with no deviation (statement of deviation, Nov 2026). There is too little listed history to judge more. |
| Capital allocation | No dividends. Raised ₹720 Cr, all fresh issue with no OFS, for capex. Promoters did not sell. |
| Alignment | Founder Piyush Somani and family hold 39.5% (46.1% before the IPO). Promoter pledge is 0%. |
| Governance | Statutory auditor M S K C & Associates (unmodified FY26 opinion, unmodified Q1 and Q2 FY27 reviews). Shah Khandelwal Jain audited FY24–25. Reason for the change: not verified. |
| Litigation | A former employee claims 1% of the shares or ₹18.48 Cr. Contingent liabilities are ₹2.3 Cr (0.44% of net worth). No SEBI action against promoters in the last five fiscals (abridged prospectus). |
| Key-person risk | Founder-led, with a CMD and a whole-time director from the same family. Grey. |

## Gate 5 — Margin of safety ★☆☆☆☆

| Metric | Value | History | Result |
|---|---|---|---|
| PE (TTM) | 91.8x | 73 sessions since listing: 88x–180x, median 118x (FY26 EPS) | Too short to anchor |
| IPO PE | 41.8x post-issue FY26 (ICICI Direct) | — | Today is 2.2x the IPO multiple |
| P/B | 9.46x | — | Expensive |
| Dividend yield | 0% | — | — |
| FCF yield (ex-advance) | 0.5% | — | Very low |

The scenarios below come from `financial_rigor.py three-scenario`: EPS ₹11.38, 3-year horizon. Under the recent-listing ruling, the exit PE is capped at the 41.8x IPO PE, because the only listed peer (E2E Networks) is loss-making.

| Scenario | EPS growth/yr | Exit PE | 3-yr EPS | Target | vs ₹1,044.70 |
|---|---|---|---|---|---|
| Bull | 50% (Australian contract ramps on plan) | 40x | 38.41 | ₹1,536 | +47% |
| Base | 19.5% (5-yr EPS CAGR cap of 20%) | 40x | 19.42 | ₹777 | −26% |
| Bear | 4% (contract slips, core business only) | 25x (est.) | 12.80 | ₹320 | −69% |

- **Bull cap check:** 38.4 EPS implies PAT of about ₹450 Cr (est.). The contract's ₹11,831 Cr over 7 years is about ₹1,690 Cr/yr of revenue (est.), so the bull case stays inside the contract ceiling, provided ESDS bears the economics.
- **Bear anchor:** core earnings of about ₹133 Cr TTM at 25x, a typical multiple for an Indian small-cap infrastructure IT company (est.). It is well below the 41.8x IPO PE and uses no reference to today's price.
- **Downside if wrong:** about −69%. Halving the price to about ₹520 would still leave a PE of about 46x.

## Gate 6 — Discipline

The stock rose 76% on listing day and then fell 44% from its ₹1,859 peak, so buying now would be a FOMO trade in reverse.

- **The 200-word case:** "a ₹11,831 Cr GPU contract re-rates earnings". That rests on a single counterparty, a neocloud that is not verified.
- **Suspension test:** a 5-year trading halt would be tolerable only if the contract is delivered and cash-flowing.

## India red-flag checks

| Check | Input | Source / date | Result |
|---|---|---|---|
| Promoter pledge | 0.0% pledged; 100% under the ICDR lock-in (not encumbrance); one quarter of data | Trendlyne, Sep-26 SHP | Pass (short history) |
| Auditor | No qualifications FY24–26 (abridged prospectus). M S K C unmodified reviews in Q1 and Q2 FY27. Previous auditor changed. | SEBI abridged prospectus, Aug-26; NSE filing 2 Nov 2026 | Grey: reason for change not verified |
| Cash conversion | 5-yr OCF/PAT 9.99x as reported, 2.91x ex-advance | Screener; Axis note | Pass |
| Receivables | FY26 +15.3% vs revenue +30.7%; 3-yr +87% vs +127%; H1 YoY not filed | stockanalysis, Screener | Pass (H1 n/a) |
| Related parties | Not read | — | Grey: not verified |
| Enforcement | None found against company or promoters | Abridged prospectus litigation table | Pass |
| GSM / ASM | Not checked | — | Grey: not verified |
| Dilution | Shares 9.29 → 11.72 Cr (+26%, FY23 → Sep-26) through a fresh IPO; EPS went from −1.88 to 10.32 | Stockanalysis, ICICI | Pass (earnings growth far exceeds dilution) |
| Promoter holding fall | 46.1% → 39.5% (−6.6 pts) through IPO dilution | ICICI | Pass |
| Contingent liabilities | 0.44% of net worth | Abridged prospectus | Pass |
| Liquidity | 20-session average turnover ₹58 Cr | NSE store | Pass |

## Key risks

1. **Counterparty concentration.** One overseas neocloud contract is roughly 25x FY26 revenue in total value. If that counterparty slips or defaults, earnings fall back to the core business.
2. **GPU obsolescence and capex.** B300-class hardware depreciates fast. If ESDS funds part of the cluster, the returns depend on the contract's tenure.
3. **Margin compression.** Q2 FY27 EBITDA margin fell 10.3 pts YoY. The 50% FY26 margin may have been a peak.
4. **Government exposure.** Government entities supplied 27% of revenue. Budget timing and receivables (128 debtor days in FY26) are a risk.
5. **Thin public track record.** There is one quarter of shareholding data, the auditor changed, and the lock-in will expire. The 6-month anchor and promoter lock-in releases fall from March 2027 (est.) and could add supply.

The counter-argument is that if the contract delivers on schedule, FY28 EPS could be a multiple of today's figure, and the current 92x would compress quickly. Buffett: "Rule No. 1: never lose money." This price leaves no room for the bear case.

## Mirror test

"I buy ESDS at ₹1,044.70 because:
1. the business rents data-centre, cloud and GPU capacity, which I understand, but its value hinges on one unverified contract structure;
2. the moat is switching costs on government and BFSI workloads, which are stable but shallow;
3. the founder management has no pledge and a clean audit record, though the auditor change is unexplained;
4. the price is about 1.3x the base-case value of ₹777, so there is no margin of safety;
5. if I am wrong the downside is about −69%, which I cannot control."

Sentence 4 fails. **Mirror test: Fail.**

## Summary

ESDS improved quickly from losses in FY22–23 to ₹121 Cr PAT and a 50% EBITDA margin in FY26, with no debt problem and no pledge. The price, though, already discounts a large GPU contract that has not produced revenue. On the rule-capped base case (19.5% EPS growth, 40x exit), the 3-year return is negative. At 92x trailing earnings it fails the price test; Munger: "A great business at a fair price is superior to a fair business at a great price", and this is neither yet. A price near ₹553 would give 12%/yr in the base case (est.). A reopen trigger would be two quarters of contract revenue with its margin disclosed.

## Sources

- Numbers sheet (NSE price store, Yahoo annual statements), task prompt, 22 Dec 2026
- Screener.in consolidated: https://www.screener.in/company/ESDS/consolidated/ (fetched 22 Dec 2026)
- ICICI Direct IPO review, 27 Aug 2026: https://mailcontent.icicidirect.com/mailcontent/idirect_esdssoftware_iporeview_aug26.pdf
- Axis Capital IPO note (RHP extracts, peer table, cash flow, customer advance): https://ipowatch.in/wp-content/uploads/2026/08/esds-software-solutions-ltd-axis-capital-ipo-note.pdf
- SEBI abridged prospectus (auditor qualifications, litigation, risk factors): https://www.sebi.gov.in/sebi_data/commondocs/aug-2026/ESDS%20Software%20Solution%20Limited%20-%20Abridged%20Prospectus_p.pdf
- NSE Q2 FY27 standalone integrated filing, 2 Nov 2026: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_208533_02112026212939_iXBRL_WEB.html
- Stockanalysis balance sheet: https://stockanalysis.com/quote/nse/ESDS/financials/balance-sheet/
- Groww IPO page (listing 4 Sep 2026): https://groww.in/ipo/esds-software-ipo
- Inc42 Q2 FY27: https://inc42.com/buzz/esds-q2-profit-zooms-41-yoy-to-%e2%82%b931-1-cr-revenue-up-48 ; CompoundingAI Q2 analysis: https://compoundingai.in/market-news/esds-q2-fy27-results-analysis
- Trendlyne shareholding, Sep 2026: https://trendlyne.com/equity/share-holding/758705/ESDS/latest/esds-software-solution-ltd/
