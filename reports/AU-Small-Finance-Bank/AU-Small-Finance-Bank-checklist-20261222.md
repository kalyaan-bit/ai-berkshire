# AU Small Finance Bank — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026. Latest filed results: Q2 FY27 (quarter to 30 Sep 2026, declared 24 Oct 2026); latest audited year FY26 (Mar 2026). Track: financial (bank). For study only, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ✅ Pass** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return 12.7%/yr · flat-multiple return 13.6%/yr · price ceiling PASS
- base-case return 12.7%/yr >= 12%
- flat-multiple return 13.6%/yr >= 12%
- Veto: none
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹953.90 | 0.1% | 24.6x (reported) | ₹970 (price-only) | ₹832 (-13%) | ₹1,362 (+43%) | ₹2,013 (+111%) |

Exit PE 24x × base-case EPS ₹56.77 = base target; cap PE-band median 33.2x (screener-10y, 9 yrs)

Base-case EPS growth 13.5%/yr; cap 13.5% (lower of 5-yr EPS CAGR 13.5% and 20%)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: 0% pledged (MarketsMojo SHP Dec-26); promoters' Reg 31(4) declaration of no encumbrance for FY26 (2 Apr 2026) |
| Receivables vs revenue | n/a (financial track) |
| Auditor | clean: FY26 joint auditors MSKA & Associates LLP and Mukund M Chitale & Co.; AGM 5 Sep 2026: no adverse remark or qualification |
| Financial business type | lender |
| Lender quality | core capital 16.8% (min 6%); gross bad loans 2.41% -> 1.99%, net 0.81%; coverage 59.66%; write-offs + sales 12m n/a; 5-yr ROA 1.68%: Q2 FY27: Tier I = CET1 16.8% (no AT1; Jun-26 Pillar 3 CET1 = Tier I 17.14%), SFB minimum CET1 6.0% per the bank's Pillar 3; GNPA 1.99% (Sep-25 2.41%), NNPA 0.81%, PCR ex-technical write-offs 59.66% (83% incl.); ROA FY22-26 1.9/1.8/1.6/1.5/1.6 = 1.68% avg (calc) (Q2 FY27 call transcript, Q2 FY26 press release, Pillar 3, Equitybulls, PSU Connect) |
<!-- /render -->

<!-- render:stars -->
Competence ★★★★☆ · Business ★★★☆☆ · Moat ★★★☆☆ · Management ★★★★☆ · Safety ★★★☆☆
<!-- /render -->

> **Back-fill note (22 Dec 2026):** under the growth-cap ruling, base-case EPS growth is capped at the 5-year EPS CAGR (13.5%, Screener FY21–FY26). The generated blocks above use 13.5%; the agent's 15% growth case in Gate 5 below is above the cap and no longer sets the target or the entry price (now ₹970, was ₹1,009).

## Information richness: Grade A

Listed since July 2017, quarterly filings, concall transcripts and an AGM transcript are all public. The consensus trap applies: the universal-bank story is well known and widely priced. Weak spots: CRAR from one secondary source, related parties and contingent liabilities not read.

## Core data (two sources, cross-checked)

Source 1 = numbers sheet (NSE price store + Yahoo). Source 2 = Screener.in standalone page (the `/consolidated/` page stops at FY17; the bank has had no subsidiaries since, so standalone = group).

| ₹ Cr | FY23 | FY24 | FY25 | FY26 | TTM (Sep-26) |
|---|---|---|---|---|---|
| Net profit — Yahoo | 1,428 | 1,535 | 2,106 | 2,641 | — |
| Net profit — Screener | 1,428 | 1,535 | 2,106 | 2,641 | 3,153 |
| Gross revenue — Screener | 8,205 | 10,555 | 16,064 | 18,636 | 20,661 |
| Net revenue — Yahoo | 5,460 | 6,856 | 10,542 | 12,097 | — |
| Shares (Cr) — Yahoo / Screener equity capital ÷ ₹10 | 66.67 / 66.7 | 66.92 / 66.9 | 74.45 / 74.5 | 74.83 / 74.8 | 81.19 post-QIP |

- **Net profit:** identical in both sources.
- **Revenue gap is definitional:** Yahoo reports net revenue. Screener FY26: 18,636 − 9,524 interest + 2,978 other income = ₹12,090 Cr, against Yahoo's ₹12,097 Cr (0.06% apart). No third site was needed.
- **Share count:** 74.83 Cr (Mar 2026) + 6.25 Cr QIP shares allotted at ₹960 in Dec 2026 (₹6,000 Cr raise, about 5x subscribed; Business Today, PSU Connect) = 81.08 Cr. Add ESOP allotments and that matches Yahoo's 81.19 Cr. Market cap: ₹953.90 × 81.19 Cr = ₹77,447 Cr (`financial_rigor calc`). Yahoo says ₹77,806 Cr and Screener ₹77,691 Cr, both within 0.5%.
- **Bonus check (1:1, June 2022):** Screener's EPS is already bonus-adjusted. FY22 profit ₹1,130 Cr over the 31.5 Cr pre-bonus shares would give ₹35.87; Screener shows ₹17.94.
- **Merger:** Fincare SFB was merged in April 2024 (share swap). That explains the FY25 jump in shares (66.9 → 74.5 Cr) and in revenue.

## Gate 1 — Circle of competence ★★★★☆

- **What it does:** it takes retail deposits (₹1,70,460 Cr, +28.6% YoY at Sep-26) and lends them mainly as secured retail and MSME loans: vehicle loans, small-business loans against property, home loans, gold loans and cards. It earns a ~5.8% NIM.
- **In 10 years:** very likely still a retail lender, and probably a universal bank. RBI gave in-principle approval on 7 Aug 2025 (RBI press release), and in March 2026 it exempted the promoters from the NOFHC holding-company requirement (NSE filing, 7 Mar 2026). The final licence is not confirmed as of today.
- **Key variables:** cost of deposits against bigger banks, credit discipline in unsecured books (cards and MFI from Fincare), and how fast the fresh ₹6,000 Cr of capital is put to work.
- **But on the other hand:** small-finance-bank books are exposed to the credit cycle. FY24–FY26 included MFI and card stress, with a quarterly financing profit of −₹32 Cr in Jun-25 (Screener).

## Gate 2 — Is it a good business? ★★★☆☆

| Metric (bank) | Value | Benchmark | Judgement |
|---|---|---|---|
| ROE, 5-yr average (FY22–26) | 14% (Screener: 16/15/13/14/14) | >15% good | Below the bar |
| ROE, Q2 FY27 annualised | 16.1% (press release via SMEStreet) | | Improving |
| ROE on post-QIP equity (est.) | 11.5% (TTM PAT ÷ ₹27,432 Cr est. equity) | | Diluted near term |
| ROA | 1.7% (Q2 FY27) | >1.5% strong for India | Pass |
| GNPA / NNPA | 1.99% / 0.81% (Sep-26, Screener and FPJ); 2.41% / 0.88% a year earlier | | Improving |
| Provision coverage | 83% incl. technical write-offs | >70% | Pass |
| Credit cost | 0.8% of average assets annualised, vs 1.2% a year earlier | | Normalising |
| NIM | ~5.8% (−9 bps QoQ, +33 bps YoY; Sovrenn) | | High, typical for SFBs |
| CASA | 29.5% (Sep-26) | Large private banks ~35–40% | Weak point |
| CRAR | 18.54% pre-QIP (single source) | Regulatory minimum 15% for SFBs | Pass; higher after the QIP (est.) |

- **Growth, 10 years (Screener):** profit CAGR 29%, 5-yr 18%, 3-yr 23%. EPS CAGR is 13.5% over 5 years and 18.1% over 3 years (`calc`).
- **Cash flow:** operating cash flow is not meaningful for a bank. The OCF/PAT veto does not apply on this track.
- **Rating:** 3 stars. ROA and asset quality are good, but ROE has sat at 13–16% for five years with repeated equity raises (FY23 capital raise, the Fincare swap, the FY27 QIP).

## Gate 3 — Moat ★★★☆☆

| Moat type | Present? | Evidence | Trend |
|---|---|---|---|
| Brand / pricing power | Weak to moderate | CASA 29.5% means it pays up for deposits | Widening slowly (CASA +70 bps QoQ) |
| Switching costs | Moderate | Secured retail and MSME borrowers in Rajasthan and the Tier 2–3 heartland; relationship lending | Stable |
| Network effects | None | | — |
| Cost / scale | Moderate | Largest SFB by deposits; universal licence would lift the SFB lending mandates | Widening if the licence comes |
| Technology / patents | None | | — |

Test: ₹10,000 Cr given to a competitor would buy branches, but not 25 years of underwriting data on informal-income borrowers. It would not buy a deposit franchise quickly either. But on the other hand, HDFC, ICICI, Bajaj Finance and Shriram all compete for the same vehicle and MSME borrowers with cheaper funding.

## Gate 4 — Management ★★★★☆

- **Founder in charge:** Sanjay Agarwal founded the business and owns about 15.7% (Q3 FY26 SHP). RBI approved his third term as MD & CEO in February 2026 (NSE filing, 12 Feb 2026).
- **Delivery:** the NBFC → SFB → universal-bank path has been executed. The deposit franchise grew from zero in 2017 to ₹1.7 lakh Cr.
- **Capital allocation:** growth has been funded by repeated equity raises (shares 66.7 → 81.2 Cr since FY23, +21.8%), not by retained earnings alone. The QIP was priced at ₹960, about the market price, not at a deep discount. Dividend is a token ₹1/share (FY26).
- **Governance:** joint auditors MSKA & Associates LLP and Mukund M Chitale & Co. The 5 Sep 2026 AGM chair stated that the statutory and secretarial audit reports contain "no adverse remark or qualification" (AGM transcript, read in full). No SEBI or RBI enforcement action was found in searches.
- **But on the other hand:** related-party transactions were not read, and key-person dependence on the founder is high.

## Gate 5 — Margin of safety ★★★☆☆

| Metric | Value | History | Judgement |
|---|---|---|---|
| PE (TTM, post-issue shares) | 24.6x (₹953.90 ÷ ₹38.83) | 10-yr band median 33.2x, p10 25.7x | Low end of own history |
| PE on last FY, post-issue shares | 29.3x (numbers sheet) | FY24–26 medians 27–28.5x | About in line with the last 3 years |
| P/B | 3.34x on Screener BV ₹286 (pre-QIP); 2.82x on post-QIP BVPS ₹337.9 (est.) | | Fair for a 1.7% ROA bank |
| Dividend yield | 0.10% | | Negligible |

- **PE band method:** daily adjusted close ÷ Screener EPS for FY18–FY26, 2,163 sessions (`india_data.py pe-band`). The band's own last-FY basis puts today at the 17th percentile. The 6th percentile on TTM EPS is not like-for-like and is not relied on.
- **The FY18–FY19 band is not a fair anchor:** those years traded at 50–60x as an early-stage SFB. The more relevant recent medians are FY24 27.1x and FY25 28.5x.

**Scenarios** (`financial_rigor three-scenario`, EPS ₹38.83, 3 years; all estimates):

| Case | EPS growth | Exit PE | 3-yr EPS | Target | Change |
|---|---|---|---|---|---|
| Bull | 20% | 30x | 67.10 | ₹2,013 | +111% |
| Base | 15% | 24x | 59.06 | ₹1,417 | +48.6% |
| Bear | 8% | 17x | 48.91 | ₹832 | −12.8% |

- **Base case:** 15% EPS growth sits between the 5-yr EPS CAGR (13.5%) and the 3-yr CAGR (18.1%). It is also roughly the sustainable rate at ROE ~15% and ~97% retention. The 24x exit is below every yearly median since FY20.
- **Bear case:** 17x is the band's absolute minimum (COVID, 2020). 8% growth assumes another unsecured-credit cycle.
- **Bull case (TAM check):** 20% growth to ~₹5,400 Cr PAT (est.) is still a low-single-digit share of Indian bank profits, so no TAM cap applies.
- **Sensitivity:** exit PE ≈ today's PE, so the base return is roughly EPS growth plus 0.1%. Below ~12% EPS growth, the verdict would drop to GREY.
- **Worst case at today's price:** −12.8% in the bear case. A halving would need both a credit event and a de-rating below the 2020 trough.

## Gate 6 — Discipline

- **No FOMO signal:** the stock is −3.2% over 1 year and fell 8% after the Q2 results (FPJ).
- **Liquidity:** turnover of ₹238 Cr/day absorbs any normal position.
- **Five-year suspension test:** acceptable if the deposit franchise keeps compounding.
- **Thesis in under 200 words:** possible (see Mirror test).

## India red-flag checks

- **Promoter pledge:** 0% pledged (MarketsMojo, Dec-26 SHP). The promoters' Reg 31(4) declaration of no encumbrance for FY26 was signed on 2 Apr 2026 (Scanx).
- **Promoter holding:** 25.45% (Mar-24) → 20.91% (Dec-26), down 4.5 pp. The fall comes entirely from dilution: the Fincare swap and the QIP. Promoter share count is unchanged (MarketsMojo).
- **Auditor:** clean (AGM transcript).
- **Dilution:** +21.8% shares since FY23, with profit up 85% (FY23→FY26). Under 25%, and earnings outgrew it.
- **Cash conversion:** not applicable (bank).
- **Not verified (Grey):** related-party transactions, contingent liabilities, GSM/ASM status. No reports of surveillance listing were found, but the lists were not checked directly.

## Key risks

1. **Unsecured books:** credit cost from cards and the Fincare MFI book. It fell to 0.8% in Q2 FY27 but could re-spike.
2. **Deposits:** CASA of 29.5% means funding costs stay above larger banks'; NIM compresses if rates fall faster on assets.
3. **ROE dilution:** the ₹6,000 Cr QIP cuts ROE to ~11.5% (est.) until deployed. EPS growth then lags profit growth.
4. **Licence timing:** the in-principle approval was granted for 18 months. A delay in the final universal-bank licence would weaken the re-rating case.
5. **Key person:** dependence on Sanjay Agarwal.

## Mirror test

> "I buy AU Small Finance Bank at ₹954 because:
> 1. the business is a secured-retail and MSME lender funded by a fast-growing retail deposit base, and I understand it;
> 2. its moat is underwriting data in Tier 2–3 India plus deposit scale, and it is widening slowly as CASA rises and the universal licence nears;
> 3. management is founder-led, has delivered every licence step, and has a clean audit record; trustworthy, though growth relies on new equity;
> 4. the price is 24.6x TTM and ~2.8x post-QIP book (est.), near the bottom of its own band; base case ~14%/yr, a modest margin of safety;
> 5. if wrong, the bear case is about −13% at a trough multiple, so the downside is controllable."

Result: **Pass**. All five sentences can be completed, though the margin of safety rests on 15% EPS growth.

## Summary

The data shows a well-run, founder-led retail bank with improving asset quality (GNPA 1.99%, ROA 1.7%), trading at the low end of its own multiple history. The case for buying depends on growing EPS ~15% a year on freshly enlarged capital. But on the other hand, five years of 13–16% ROE and repeated equity raises show that growth has needed outside capital. Below ~12% EPS growth, the price stops offering a margin of safety. As Buffett put it: "It's far better to buy a wonderful company at a fair price than a fair company at a wonderful price." AU looks like a good company at a fair price, not a wonderful one.

## Sources

- Screener.in AUBANK standalone and consolidated pages (fetched 22 Dec 2026)
- Numbers sheet: NSE price store + Yahoo annual statements (`tools/stage2.py prompt`)
- `python3 tools/india_data.py pe-band AUBANK` with Screener EPS FY18–FY26
- [Business Today: ₹6,000 Cr QIP](https://www.businesstoday.in/markets/stocks/story/au-small-finance-banks-rs-6000-crore-qip-sees-5x-subscription-check-share-allotment-price-572498-2026-12-11)
- [PSU Connect: QIP allotment of 6.25 Cr shares at ₹960](https://www.psuconnect.in/bank-news/au-small-finance-bank-raises-6000-crore-via-qip-allots-6-25-crore-shares-at-960)
- [Free Press Journal: Q2 FY27 results](https://www.freepressjournal.in/business/au-small-finance-bank-reports-53-q2-fy27-profit-rise-deposits-grow-286-as-asset-quality-improves)
- [SMEStreet: Q2 FY27](https://smestreet.in/banking/au-small-finance-banks-q2-profit-rises-to-858-crore-12756535)
- [Sovrenn: Q2 FY27 concall](https://www.sovrenn.com/knowledge/au-small-finance-bank-q2-fy27-concall-29-deposit-growth-outlook)
- [AU SFB AGM transcript, 5 Sep 2026](https://www.au.bank.in/content-fragmnets/disclosure/2026-2027/Transcript-AGM-September-5-2026.pdf)
- [MarketsMojo shareholding](https://marketsmojo.motilaloswal.com//stocks-analysis/financial-shareholding/au-small-finance-bank-1002776-0)
- [Scanx: promoters' no-encumbrance declaration FY26](https://scanx.trade/stock-market-news/companies/au-small-finance-bank-promoters-declare-no-encumbrance-on-equity-shares-for-fy-2025-26/39537504)
- [RBI: in-principle approval for universal bank](https://website.rbi.org.in/documents/d/rbi/pr861rbigrantsinprincipleapproval)
- [NSE filing: NOFHC update, 7 Mar 2026](https://nsearchives.nseindia.com/corporate/SUMIT1_07032026170504_20260307_SE_UB_NOFHC_Update.pdf)
- [NSE filing: RBI approval of MD reappointment](https://nsearchives.nseindia.com/corporate/SUMIT1_12022026202023_SE_RBI_approval_MD_reappointment.pdf)
