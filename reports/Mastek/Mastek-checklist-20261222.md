# Mastek — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹1,569.00); latest filed results Q2 FY27 (quarter to 30 Sep 2026, filed Oct 2026); latest audited year FY26 (to 31 Mar 2026). Learning and research only, not investment advice.

## Verdict
<!-- render:verdict -->
**Verdict: ❓ Grey** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return 17.1%/yr · flat-multiple return 9.5%/yr · price ceiling GREY
- base-case return 17.1%/yr >= 12%
- flat-multiple return 9.5%/yr < 12%: PASS capped at GREY
- Veto: none
<!-- /render -->
<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹1,569.00 | 1.5% | 11.4x (reported) | ₹1,798 (price-only) | ₹1,374 (-12%) | ₹2,424 (+54%) | ₹3,419 (+118%) |

Exit PE 14x × base-case EPS ₹173.12 = base target; cap PE-band median 19.6x (screener-10y, 10 yrs)

Base-case EPS growth 8.0%/yr; cap 9.5% (lower of 5-yr EPS CAGR 9.5% and 20%)
<!-- /render -->
<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: 0.0% pledged and 0.0% locked, Dec-24 to Sep-26 (Trendlyne); Sep-25 SHP declares no NDU or other encumbrance |
| Receivables vs revenue | not outgrowing revenue (full year receivables +4.4% vs revenue +7.0%; latest half-year -1.0% vs +8.0%); 5-yr OCF/PAT 1.00x: trade receivables + contract assets (Reg 33 balance sheets): Mar-25 ₹969.1 Cr, Mar-26 ₹1,011.6 Cr, Sep-25 ₹997.5 Cr, Sep-26 ₹987.9 Cr; revenue FY26 +7.0%, H1 FY27 +8.0%; FY22-26 OCF ₹1,739 Cr vs PAT ₹1,734 Cr (Screener, pre-minority) |
| Auditor | clean: Walker Chandiok & Co LLP: FY26 consolidated and standalone opinions unmodified; standalone EoM on common-control merger restatement; Q2 FY27 limited review unmodified. Grant Thornton UK not reappointed at subsidiary Mastek (UK) after a tender, no concerns (Sep 2025) |
<!-- /render -->
<!-- render:stars -->
Competence ★★★★☆ · Business ★★★☆☆ · Moat ★★★☆☆ · Management ★★★☆☆ · Safety ★★★★☆
<!-- /render -->

The verdict comes from the code. The base case clears 12% only if the multiple re-rates from 11.4x to 14x. With no re-rating, EPS growth plus yield gives about 9.5%/yr, below the flat-multiple line.

## Information richness: Grade A
Mastek has been listed for more than 20 years. It files quarterly Reg 33 results with balance sheets, and Screener holds 12 years of data. The main traps are scope changes: the Majesco demerger in FY16, the Evosys (Oracle cloud) acquisition in FY21 with a share swap for the minority in FY22, and a reclassification between trade receivables and contract assets. Like-for-like comparisons need care.

## Core data (two sources, cross-checked)
| ₹ Cr (consolidated) | Yahoo sheet | Screener | Gap |
|---|---|---|---|
| Revenue FY26 | 3,694 | 3,699 | 0.1% |
| Net profit FY26 | 404 | 404 | 0% |
| Revenue FY25 | 3,448 | 3,455 | 0.2% |
| OCF FY26 | 542 | 542 | 0% |
| Borrowings Mar-26 | 438 | 438 | 0% |
| Shares (Cr) | 3.10 | 3.1018 (paid-up ₹15,50,88,210 / ₹5 FV) | <0.1% |

- Market cap: ₹1,569 × 3.1018 Cr = ₹4,867 Cr (financial_rigor calc). This matches Yahoo's ₹4,867 Cr. Screener shows ₹4,764 Cr at an intraday ₹1,536 on 22 Dec.
- TTM to Q2 FY27 (Screener): revenue ₹3,848 Cr, PAT ₹426 Cr, EPS ₹137.43. Quarterly PAT has been flat at ₹106 Cr for three quarters (Q4 FY26 to Q2 FY27).
- No bonus or split affects the band. Face value has been ₹5 throughout, and the Screener EPS series is on today's basis.
- The Q2 FY27 consolidated revenue from operations in the Reg 33 filing is ₹1,018.68 Cr, which matches Screener's ₹1,019 Cr.

## Gate 1 — Circle of competence ★★★★☆
- **How it makes money:** digital engineering, application services and Oracle-cloud implementation, billed by time and materials or fixed price. The largest exposure is UK public-sector clients (UK government departments, NHS-linked work). The US and the Middle East grow through Evosys.
- **In 10 years:** IT services will still exist, but generative AI is cutting into effort-based billing. Management cites "25+ new AI deals" in Q4 FY26 (press release, 17 Apr 2026). That is a claim, not evidence that the economics will hold.
- **Key variables:** UK government spending cycles, the Oracle partner ecosystem, the GBP/INR rate, utilisation and attrition.
- On the other hand, a mid-sized vendor heavily exposed to one country and one platform (Oracle) is harder to forecast than a top-5 Indian IT firm.

## Gate 2 — Is it a good business? ★★★☆☆
`verify-valuation` at ₹1,569: PE 11.42x, PB 1.52x, P/FCF 9.46x, FCF yield 10.57%, dividend yield 1.53%.

| Metric | Value | Standard | Result |
|---|---|---|---|
| ROE (5-yr avg) | 18% (Screener 5Y); 15.3% latest | >15% | Pass, but falling |
| Gross margin | not extracted (services) | >40% | Grey: not verified |
| FCF | FY26 OCF ₹542 Cr less capex ₹28 Cr = ₹514 Cr, above PAT ₹404 Cr | ≈ PAT | Pass |
| Capex intensity | ₹20-32 Cr/yr on ₹2.5-3.7k Cr revenue (<1%) | asset-light | Pass |
| Debt | ₹438 Cr = 1.08x PAT; cash ₹938.5 Cr (press release) | <3 yrs | Pass (net cash) |

- FY22-26 OCF of ₹1,739 Cr against PAT of ₹1,734 Cr gives 1.00x, but conversion has been lumpy: FY23 OCF was only ₹108 Cr.
- On the other hand, ROE has fallen from the 20s to 15%. About ₹1,797 Cr of the ₹4,291 Cr total assets is goodwill (Sep-26 balance sheet), so return on tangible capital is far higher, but so is the impairment risk if the Evosys or US units stall.

## Gate 3 — Moat ★★★☆☆
| Moat | Present? | Evidence | Trend |
|---|---|---|---|
| Brand / pricing | Weak | Mid-tier vendor, price-taker in tenders | Flat |
| Switching costs | Moderate | Multi-year UK public-sector frameworks and embedded Oracle ERP estates | Stable |
| Network effects | No | — | — |
| Cost / scale | Moderate | Offshore delivery, but smaller than Tier-1 peers | Narrowing |
| Tech / IP | Low | Oracle partner status rather than its own IP | AI could erode it |

- Could a rival with ₹10,000 Cr copy it? Mostly yes, except for the UK government security clearances and framework positions, which take years to build.
- The 12-month order backlog was up 24.4% YoY in rupee terms (Q4 FY26 press release). That supports near-term revenue but not pricing power.

## Gate 4 — Management ★★★☆☆
- The founders (Ashank Desai and family, via the promoter group) hold 35.75%, down from 36.48% in Dec-23 (Screener). The slow decline is consistent with ESOP dilution and small sales rather than an exit.
- Professional CEO: Umang Nahata.
- Capital allocation: about an 18-20% payout. FY26 dividend was 480% of FV (₹24: ₹8 interim plus ₹16 final). Acquisitions (Evosys, MST, Metasoftech, BizAnalytica) built the goodwill.
- Governance blemishes:
  - SEBI administrative warning letter of 20 Feb 2025 to the compliance officer, for not classifying a US acquisition as UPSI (company filing).
  - BSE cautionary letter of 28 Mar 2025 on a Reg 30 disclosure.
  - In Aug 2025, SEBI penalised a broker (₹1 lakh) during an insider-trading probe into the scrip (Dec 2022–Aug 2023). The order is against the broker, and no promoter is named in the search results.
- Income-tax final assessment for FY23 with a ₹123.58 Cr addition (news, prysm.fi). This is a contingent item, about 4% of net worth.
- On the other hand, there is no pledge, the annual opinions are clean, and the audit firm is a Big-6-type firm (Walker Chandiok, Grant Thornton network).

## Gate 5 — Margin of safety ★★★★☆
- **PE band** (`india_data.py pe-band`, Screener EPS FY17-26, 2,409 sessions): median 19.6x, p25 14.6x, p10 10.5x. Today is 11.4x on TTM EPS (14th percentile) and 12.0x on FY26 EPS (16th percentile).
- **Three scenarios** (`three-scenario`, 3 years, EPS ₹137.43):

| Case | EPS growth | Exit PE | EPS FY29e | Target | vs today |
|---|---|---|---|---|---|
| Bull | 9.4% (5-yr CAGR cap) | 19x (≈ band median) | 179.94 | ₹3,419 | +117.9% |
| Base | 8% (est.) | 14x (below p25) | 173.12 | ₹2,424 | +54.5% |
| Bear | 0% (flat PAT, AI deflation) | 10x (≈ p10; FY19 median 9.7x) | 137.43 | ₹1,374 | -12.4% |

- **Base growth:** 8% sits below both the 5-yr EPS CAGR of 9.45% and the 3-yr CAGR of 10.7%, because quarterly PAT has been flat for three quarters. The 14x exit assumes a partial recovery from the current de-rating of Indian mid-cap IT (est.).
- **Bear case:** anchored on the historical low-multiple years (FY19 and FY20 troughs near 4-10x) and on no EPS growth.
- **Worst case:** a 50% fall would put the stock at about 5.7x TTM earnings with net cash. The balance sheet would survive it, so adding at that level would be a judgement on the business, not on solvency.
- **On the other hand:** the cheapness may be rational. 5-yr price CAGR is -12% while EPS rose about 9%/yr, which is pure de-rating, and it can continue if AI compresses services revenue.

## Gate 6 — Discipline
- There is no FOMO signal. The stock is down 27% over 1 year and 18%/yr over 3 years (sheet).
- A 5-year suspension is acceptable if the dividend continues and the UK franchise holds.
- **Thesis in under 200 words:** a net-cash IT services firm at 11x earnings that converts profit to cash 1:1, valued below its 10-year p25 multiple. It is a buy only if growth stays at or above 8%, and the flat-multiple test says growth alone does not reach 12%.

## India red-flag checks
- **Pledge / NDU:** 0.0% pledged and 0.0% locked, Dec-24 to Sep-26 (Trendlyne). The Sep-25 SHP declares no NDU.
- **Auditor:** Walker Chandiok & Co LLP.
  - FY26 consolidated and standalone opinions are unmodified. The standalone report carries an emphasis of matter on restating comparatives for the common-control merger of Mastek Enterprise Solutions (appointed date 1 Apr 2024). This is not a modification.
  - The Q2 FY27 limited review is unmodified.
  - Grant Thornton UK resigned as auditor of material subsidiary Mastek (UK) on 17 Sep 2025. The reason given was "not reappointed after an audit tender process", with concerns stated as "None" (NSE filing). This is not the listed entity's statutory auditor.
- **Cash conversion:** FY22-26 OCF/PAT is 1.00x. Trade receivables plus contract assets grew 4.4% in FY26 against revenue growth of 7.0%, and fell 1.0% from Sep-25 to Sep-26 against H1 revenue growth of 8.0%. Receivables are not outgrowing revenue.
  - Trade receivables alone fell 21% and 42%, because unbilled amounts moved into contract assets. Hence the combined measure.
  - Sep-25 contract assets were derived (see data issues).
- **Related parties:** no material promoter-group loans found. Grey: the FY26 annual report's related-party note was not read.
- **Enforcement:** no open SEBI, ED, SFIO or CBI fraud case against the company or its promoters found. The administrative warning and the broker penalty are noted under Gate 4.
- **Dilution:** shares were about 3.05 Cr (FY23) and 3.10 Cr (FY26). That is ESOP-level dilution, well under 25%.
- **Promoter holding:** down 0.7 pp in 3 years, so no flag.
- **Contingent liabilities:** the ₹123.58 Cr tax addition is about 4% of equity (₹2,992 Cr). Grey: the full contingent-liability note was not read.
- **GSM / ASM:** none found. Average turnover of ₹18 Cr/day is adequate for small positions.

## Key risks
1. **UK public-sector concentration:** spending reviews or framework losses would hit the core region.
2. **AI deflation:** effort-based billing shrinks before AI-led revenue replaces it. This drives the bear case.
3. **Goodwill:** about ₹1,797 Cr, about 56% of Sep-26 equity of ₹3,190 Cr. Impairment would follow if the US or Oracle units underperform.
4. **Currency:** GBP/USD versus INR swings reported growth. H1 +8% is in rupee terms.
5. **Tax disputes:** the FY23 assessment addition of ₹123.58 Cr.

## Mirror test
"I buy Mastek at ₹1,569 because:
1. The business is IT services and Oracle-cloud implementation for UK government and global enterprise clients, and I understand it.
2. The moat is framework positions and switching costs, roughly stable but threatened by AI.
3. Management is a founder-backed professional team with minor disclosure lapses, and is trustworthy enough.
4. The price is about 65% of the base-case value in 3 years (₹2,424) and below the 10-yr p25 multiple, a margin that depends on re-rating.
5. If I am wrong, the downside is about -12% in the bear case on net cash, which is controllable."

Result: **Pass with reservations.** Point 4 relies on the multiple recovering. At a flat multiple the return is about 9.5%/yr.

## Summary
- **For:** a cheap (11.4x), net-cash, 1:1 cash-converting IT services company with clean audits and no pledge.
- **Against:** growth has slowed, with PAT flat for three quarters. ROE has drifted down to 15%, goodwill dominates the balance sheet, and AI is a structural threat to the model.
- **Verdict:** the code's GREY is set by the flat-multiple cap. The base case at 17.1%/yr requires re-rating to 14x.
- Buffett: "It's far better to buy a wonderful company at a fair price than a fair company at a wonderful price." Mastek looks closer to the second.

## Sources
- Numbers sheet: NSE price store plus Yahoo annual statements (task prompt, 22 Dec 2026)
- Screener.in consolidated: https://www.screener.in/company/MASTEK/consolidated/
- Mastek Q2 FY27 Reg 33 results, consolidated balance sheet at 30 Sep 2026: https://www.mastek.com/wp-content/uploads/2026/07/Financials-Q2FY27.pdf
- Mastek Q2 FY26 Reg 33 results, balance sheet at 30 Sep 2025 / 31 Mar 2025: https://www.mastek.com/wp-content/uploads/2025/07/Financials-Q2FY26.pdf
- Mastek Q4 FY26 audited results and auditor's reports: https://www.mastek.com/wp-content/uploads/2025/07/Financials-Q4FY26.pdf
- Q4 FY26 press release (dividend, DSO, cash): https://www.mastek.com/wp-content/uploads/2025/07/Press-Release-Q4FY26.pdf
- Trendlyne shareholding (pledge): https://trendlyne.com/equity/share-holding/843/MASTEK/latest/mastek-ltd/
- NSE filing, Mastek (UK) auditor resignation: https://nsearchives.nseindia.com/corporate/MASTEK12_18092025165652_MUKaudtorresignationsigned.pdf
- SEBI adjudication order (broker, Mastek scrip): https://www.sebi.gov.in/enforcement/orders/aug-2025/adjudication-order-in-the-matter-of-insider-trading-activities-of-certain-entities-in-the-scrip-of-mastek-ltd-_96143.html
- SEBI administrative letter disclosure: https://mastek.com/wp-content/uploads/2024/04/SE-Letter-SEBI-Administrative-Letter.pdf
- Income-tax order news: https://prysm.fi/news/mastek-limited-receives-income-tax-final-assessment-order-for-fy23-with-12358-crore-addition
