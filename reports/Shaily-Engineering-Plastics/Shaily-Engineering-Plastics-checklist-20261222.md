# Shaily Engineering Plastics — Buffett Pre-Purchase Checklist

Data cut-off: 22 Dec 2026 (NSE close 21 Dec 2026). Latest filings: FY26 audited annual report (filed 9 Sep 2026) and Q2 FY27 results (board 29 Oct 2026). Consolidated figures, ₹ Cr unless noted. For study only, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❌ Fail** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return -7.9%/yr · flat-multiple return 18.1%/yr · price ceiling FAIL
- base-case return -7.9%/yr < 8%
- Veto: none
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹3,851.20 | 0.1% | 94.8x (reported) | ₹2,138 (price-only) | ₹1,219 (-68%) | ₹3,004 (-22%) | ₹4,761 (+24%) |

Exit PE 45x × base-case EPS ₹66.76 = base target; cap PE-band median 69.2x (screener-10y, 5 yrs)

Base-case EPS growth 18.0%/yr; cap 20.0% (lower of 5-yr EPS CAGR 47.5% and 20%)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: Promoters' annual disclosure (NSE, Apr 2026): nil shares pledged or encumbered at 31 Mar 2026 and none created in FY26 |
| Receivables vs revenue | not outgrowing revenue (full year receivables +25.1% vs revenue +25.9%; half-year n/a); 5-yr OCF/PAT 1.47x: FY26 AR consolidated: trade receivables ₹214.81 Cr vs ₹171.72 Cr (+25.1%) on revenue ₹990.67 Cr vs ₹786.80 Cr (+25.9%); FY22-26 OCF ₹573 Cr vs PAT ₹390 Cr (Screener) |
| Auditor | clean: B S R and Co (FRN 128510W), appointed at 43rd AGM Sep 2023; FY26 standalone and consolidated opinions unmodified; KAM revenue recognition; audit-trail enabled in phases in earlier years |
<!-- /render -->

<!-- render:stars -->
Competence ★★★★☆ · Business ★★★☆☆ · Moat ★★★☆☆ · Management ★★★☆☆ · Safety ★☆☆☆☆
<!-- /render -->

## Information richness: Grade B

The company has been listed for decades, and the FY26 annual report was read in full for the auditor, related parties, receivables and contingent liabilities. Two things lower the grade. The local NSE price history starts in Apr 2022, so the PE band covers about 5 years, not 10. Screener has standalone figures only before FY22. The current growth story (GLP-1 pen injectors) is about 18 months old, and management gives no revenue split by customer or molecule.

## Core data (two sources, cross-checked)

| Item (₹ Cr) | Source 1: Yahoo sheet | Source 2: Screener (consol.) | Filing (FY26 AR) | Gap |
|---|---|---|---|---|
| Revenue FY26 | 981 | 991 | 990.67 | -1.0% (OK) |
| Revenue FY25 | 782 | 787 | 786.80 | -0.6% (OK) |
| Net profit FY26 | 170 | 170 | 169.91 | 0% |
| Net profit FY25 | 93 | 93 | 93.12 | 0% |
| Shares (Cr) | 4.60 | 4.60 (mcap ÷ price) | 4.5995 (4,59,95,248 sh. of ₹2) | 0% |
| Market cap | 17,714 | 17,714 | 3,851.20 × 4.5995 ≈ 17,714 | 0% |

- Split: 5-for-1 on 23 Nov 2023 (FV ₹10 to ₹2). Screener's EPS history is on the post-split basis: FY23 PAT ₹35 Cr ÷ 4.59 Cr = ₹7.6, against Screener's ₹7.66.
- TTM (to Sep 2026): revenue ₹1,088 Cr, PAT ₹187 Cr, EPS ₹40.63, giving a PE of 94.8x (`financial_rigor verify-valuation`). P/B is 24.7x on FY26 book of ₹155.8 per share; Screener shows ₹181 at Sep 2026, which gives 21.2x.
- Dividend: final ₹3/share for FY26 (AR), a yield of 0.078%. No specials were found.
- Q2 FY27: revenue ₹319.5 Cr (+24% YoY), EBITDA ₹101.8 Cr (31.9% margin), PAT ₹61.3 Cr (+20%). Healthcare is 55% of revenue and grew 78%; consumer revenue fell. H1 FY27 PAT is ₹109.3 Cr (+18%).

## Gate 1 — Circle of competence ★★★★☆

- **One sentence:** Shaily designs and injection-moulds precision plastic parts for export customers. These are home-furnishing parts (historically one large Swedish furniture retailer), and increasingly pen injectors and drug-delivery devices for generic GLP-1 (semaglutide) launches in India, Canada and Brazil.
- **Key variables:** how many generic GLP-1 launches use Shaily pens, and the price per pen once rival device makers arrive; the recovery of consumer/home-furnishing demand; and execution of the capex.
- **Ten years out:** contract moulding will still exist. Whether the healthcare-device business keeps its current margins is not certain.

## Gate 2 — Is it a good business? ★★★☆☆

| Metric | Value | Benchmark | Result |
|---|---|---|---|
| ROE (5-yr avg) | 17% (Screener); FY26 27% | >15% | Pass, but sharply rising: FY23 about 9% |
| Gross margin | 58.4% H1 FY27 | >40% | Pass |
| FCF | FY26 ₹40 Cr (OCF 226 − capex 186); FY23–25 about ₹-22 to +38 Cr | ≈ net profit | Fail: FCF is well below PAT |
| Capex intensity | FY26 capex is 19% of revenue | asset-light | Fail |
| Debt | ₹177 Cr ≈ 1.0 × FY26 PAT | <3 years | Pass |

Three of five pass. OCF/PAT is 1.47x over FY22–26 (₹573 Cr vs ₹390 Cr), so profits are backed by cash, but heavy reinvestment takes most of it. On the other hand, margins went from 15% OPM (FY23) to 28–29% (TTM) within three years. That is the GLP-1 mix shift. It could be durable, or it could be a launch-phase peak; the data cannot tell yet.

## Gate 3 — Moat ★★★☆☆

| Type | Present? | Evidence | Trend |
|---|---|---|---|
| Brand/pricing | Weak | B2B contract maker | — |
| Switching cost | Yes, moderate | Pen devices are part of each generic's regulatory filing, so switching a supplier needs re-validation | Widening while launches ramp |
| Network effect | No | — | — |
| Cost/scale | Moderate | India cost base, in-house tooling | Stable |
| Tech/IP | Some | Own pen-platform designs (per company) | Not verified |

If a competitor had ₹10,000 Cr, could it copy this? It could build the moulding capacity. Displacing pens already locked into approved generic filings would take years. On the other hand, the generic GLP-1 market is opening to many device makers, Indian and global, and pen pricing is likely to fall (est.).

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Delivery | EPS rose from ₹7.66 (FY23) to ₹36.97 (FY26). Delivery has been strong. |
| Capital allocation | Reinvests heavily, pays a token dividend (₹3), and a ₹500 Cr fund raise was approved in FY26 (execution not verified). |
| Alignment | Promoters hold 41.09% (Sep 2026), down from 43.72%. Vanita Nagda sold her entire 2.27% in bulk deals in Jun 2026. |
| Governance | ⚠️ The company gave an advance of ₹7.64 Cr to MD Amit Sanghvi, described only as "for business purpose" (AR Note 33/39). Since FY26 the MD has been paid AED 3.25 mn by the Dubai subsidiary (Shaily Innovations FZCO) rather than by the listed parent. FZCO was a KMP-influenced entity that became a wholly owned subsidiary in Jun 2025. KMP short-term pay rose from ₹11.1 Cr to ₹25.0 Cr. |
| Succession | A family-run board (four Sanghvi executive directors). |

The advance is about 1.1% of net worth (₹717 Cr), well below the 10% materiality line, so it is not a veto. It still costs a star: paying the MD offshore and making an unexplained advance to him are not clean governance.

## Gate 5 — Margin of safety ★☆☆☆☆

| Metric | Value | Own history |
|---|---|---|
| PE (TTM) | 94.8x | 80th percentile of the FY22–26 band |
| PE (FY26 EPS) | 104.2x | 83rd percentile; band median 69.2x, p25 46.4x, min 25.2x |
| P/B | 21–25x | — |
| Dividend yield | 0.08% | — |
| FCF yield | 0.23% | — |

Scenarios (3 years, `financial_rigor three-scenario`, base EPS ₹40.63):

| Case | EPS growth | Exit PE | EPS FY29E | Target | vs ₹3,851 |
|---|---|---|---|---|---|
| Bull | 25% | 60x | 79.36 | ₹4,761 | +23.6% |
| Base | 18% | 45x | 66.76 | ₹3,004 | -22.0% |
| Bear | 0% | 30x | 40.63 | ₹1,219 | -68.4% |

- **Base:** 18% EPS growth matches H1 FY27 PAT growth (+18%) and is under the 20% cap (5-yr EPS CAGR 47.5%). The exit PE of 45x sits at the band's p25 (46.4x), the multiple the market paid in FY22–23 (median 47.4x and 43.7x). The 69–99x of FY24–26 priced a margin re-rating that has already happened.
- **Bear:** GLP-1 pen pricing compresses and consumer stays weak, so EPS is flat at the FY26/TTM level. Exit 30x, against a band trough of 25.2x.
- **Bull (TAM check):** 25% growth takes revenue to about ₹2,100 Cr (est.). That is plausible against a global pen-injector market several times larger. Shaily's share ceiling is not verified.
- **Flat multiple:** EPS growing 18% at today's 95x would give 18.1%/yr. The bet is therefore entirely on the multiple holding at about 95x.
- **Entry:** a 12%/yr base-case return needs about ₹2,138 (est.). If this goes wrong, the bear case loses about 68%.

## Gate 6 — Discipline

- The stock is up 62.7% in 1 year and 124.7% CAGR over 3 years, and FII holding rose from 5.4% to 19.4% in 8 quarters. These are crowding and FOMO signals.
- Could you hold through a 5-year suspension? Only if GLP-1 pen economics hold. That cannot be verified today.
- The buy case fits in 200 words, but it rests on one product cycle.

## India red-flag checks

- **Pledge:** nil at 31 Mar 2026, with none created in FY26 (promoters' annual disclosure, NSE, Apr 2026).
- **Auditor:** B S R and Co (KPMG network), appointed Sep 2023 for five years. The FY26 standalone and consolidated opinions are unmodified; the key audit matter is revenue recognition. The audit trail was enabled in phases in earlier years. FY24 and FY25 opinions were not read.
- **Cash conversion:** 5-yr OCF/PAT is 1.47x. Receivables grew 25.1% against revenue growth of 25.9% in FY26, so they did not outgrow sales. Debtor days are 79.
- **Related parties:** no material loans to promoter entities. A ₹9.77 Cr loan to the wholly owned FZCO is eliminated on consolidation. The ⚠️ MD advance is covered under Gate 4.
- **Enforcement:** no SEBI order found in a search; the company reports SEBI penalty disclosures as "not applicable" (Apr 2026).
- **Surveillance:** not on GSM; exited short-term ASM on 2 Jun 2026 (Trendlyne).
- **Dilution:** share count flat (ESOP only). The ₹500 Cr raise would be about 2.8% at today's price (est.).
- **Promoter holding:** down 2.63 points over the 8 quarters to Sep 2026 (43.72% to 41.09%), well under 10.
- **Contingent liabilities:** ₹12.4 Cr, about 1.7% of net worth. Standalone FY26 PAT of ₹161.3 Cr against consolidated ₹169.9 Cr is consistent.

## Key risks

1. **Concentration in GLP-1:** healthcare is now 55% of revenue and rests on a handful of generic semaglutide launches. A slower uptake or a competing device collapses the growth rate.
2. **Pen price erosion:** as more device suppliers qualify, today's 30%+ EBITDA margin is a launch-phase number (est.).
3. **Valuation:** 95x TTM leaves no room. Even 18% growth at a 45x exit loses about 8%/yr.
4. **Governance:** an offshore MD salary, an advance to the MD, and promoter selling.
5. **Consumer segment:** a weak home-furnishing cycle, and historic dependence on one large customer.

## Mirror test

> "I buy Shaily at ₹3,851 because:
> 1. the business is precision moulding and drug-delivery pens; I understand it;
> 2. its moat is switching cost through regulatory filings, widening for now but untested against price competition;
> 3. management delivers but has governance blemishes (MD advance, offshore pay);
> 4. the price is about 1.3x the base-case value (₹3,004), so there is **no** margin of safety;
> 5. if I am wrong, the downside is about 68% (bear case), which is not controllable."

**Fail**: sentence 4 cannot be written honestly.

## Summary

The business transformation is real: margins doubled, ROE went from about 9% to 27%, and cash conversion is above 1x. The stock price has already discounted more than that. As Buffett put it, "Price is what you pay; value is what you get." The base case needs about a 45% fall to ₹2,138 to offer 12%/yr. Re-check after two more quarters of GLP-1 volumes and pen pricing.

## Sources

1. Numbers sheet (NSE price store + Yahoo annual statements), task prompt, 22 Dec 2026.
2. Screener.in consolidated: https://www.screener.in/company/SHAILY/consolidated/ (fetched 22 Dec 2026).
3. FY26 Annual Report (NSE): https://nsearchives.nseindia.com/annual_reports/AR_32008_SHAILY_2025_2026_U_7424335_09092026165004.pdf (auditor's reports, Notes 9, 33, 34, 39; Board's report).
4. Promoter nil-encumbrance disclosure: https://scanx.trade/stock-market-news/companies/shaily-engineering-promoters-hold-nil-encumbrance-on-shares/40874141
5. Promoter bulk-deal sale: https://www.angelone.in/news/stocks/shaily-engineering-promoter-sells-rs-105-crore-stake-through-bulk-deals-stock-up-58-percent-in-1-year
6. Q2 FY27 results summary: https://www.multibagg.ai/market-pulse/articles/shaily-q2-revenue-healthcare-growth-cmw4n9idm000v2gqqb53g2sg2
7. ASM/GSM status: https://trendlyne.com/equity/asm-status/2105/SHAILY/shaily-engineering-plastics-ltd/
8. PE band: `python3 tools/india_data.py pe-band SHAILY` with Screener EPS FY17–FY26.
