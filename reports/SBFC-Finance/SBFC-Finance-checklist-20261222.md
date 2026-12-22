# SBFC Finance — Buffett Pre-Purchase Checklist

Data cut-off: NSE close 21 Dec 2026 (₹78.87). Latest filed results: Q2 FY27 (quarter to 30 Sep 2026, filed Nov 2026); latest audited year FY26 (to 31 Mar 2026). Track: financial (lender, NBFC). For study only, not investment advice.

## Verdict

<!-- render:verdict -->
**Verdict: ❓ Grey** (computed by `tools/checklist_result.py` from the recorded facts)

- Base-case return 17.7%/yr · flat-multiple return 18.0%/yr · price ceiling GREY
- base-case return 17.7%/yr >= 12%
- flat-multiple return 18.0%/yr >= 12%
- lender facts not verified (cet1): PASS capped at GREY
- contested veto: Low provision coverage => GREY at most
- Veto (contested): Low provision coverage: provision coverage 42.24% with gross bad loans 2.64%
<!-- /render -->

<!-- render:price -->
| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |
|---|---|---|---|---|---|---|
| ₹78.87 | 0.0% | 17.1x (reported) | ₹92 (price-only) | ₹53 (-32%) | ₹129 (+63%) | ₹210 (+167%) |

Exit PE 17x × base-case EPS ₹7.56 = base target; cap PE-band median 36.2x (screener-10y, 3 yrs)

Base-case EPS growth 18.0%/yr; cap 20.0% (lower of 5-yr EPS CAGR 35.5% and 20%)
<!-- /render -->

<!-- render:redflags -->
| Check | Finding |
|---|---|
| Promoter pledge / encumbrance | 0% of promoter shares, secures no_loan: 0.0% of promoter (SBFC Holdings Pte, Clermont group, 52.23%) shares pledged, Sep-26 SHP via MarketsMojo; NDUs not separately verified |
| Receivables vs revenue | n/a (financial track) |
| Auditor | clean: M M Nissim & Co LLP; FY26 audited results filed 25 Apr 2026 with Reg 33(3)(d) declaration of unmodified opinion; full report text not read |
| Financial business type | lender |
| Lender quality | core capital n/a (min n/a); gross bad loans 2.77% -> 2.64%, net 1.54%; coverage 42.24%; write-offs + sales 12m n/a; 5-yr ROA 3.42%: GNPA 2.64% / PCR 42.24% Sep-26 (Q2 FY27 call summary); NNPA 1.54% and CRAR 32.84% Mar-26 (Q4 FY26 investor presentation); Tier 1 not disclosed in sources found; ROA = PAT / avg total assets FY22-26 (Screener standalone): 1.5%, 2.9%, 3.7%, 4.4%, 4.6% |
| Low provision coverage | contested: provision coverage 42.24% with gross bad loans 2.64% |
<!-- /render -->

<!-- render:stars -->
Competence ★★★★☆ · Business ★★★☆☆ · Moat ★★☆☆☆ · Management ★★★☆☆ · Safety ★★★★☆
<!-- /render -->

## Information richness: Grade B

Listed August 2023, so only ~3.3 years of market history. Fundamentals go back to FY19, but FY19–FY21 are a much smaller, differently mixed book. Investor presentations, the NSE integrated filings and ICRA's October 2026 rationale are good. Gaps: the Tier 1 split, Sep-26 NNPA, write-offs, and the full text of the auditor's report.

## Core data (two sources, cross-checked)

| ₹ Cr | FY23 | FY24 | FY25 | FY26 | TTM (Sep-26) |
|---|---|---|---|---|---|
| Revenue: Screener (standalone) | 734 | 1,019 | 1,305 | 1,679 | 1,917 |
| Revenue: Yahoo (sheet) | 637 | 937 | 1,237 | 1,638 | – |
| Net profit: Screener / Yahoo | 150 / 150 | 237 / 237 | 345 / 345 | 451 / 451 | 510 |
| Borrowings | 3,739 | 3,996 | 5,264 | 7,162 | 9,338 |
| Equity + reserves | 1,728 | 2,778 | 3,190 | 3,725 | 4,049 |
| EPS (₹, Screener reported) | 1.56 | 2.21 | 3.18 | 4.07 | 4.62 |

- Net profit matches exactly. Revenue gaps run from 2.5% (FY26) to 15% (FY23); Yahoo appears to net out some income. The NSE Q4 FY26 filing gives total income ₹1,679.5 Cr and PAT ₹450.8 Cr, which matches Screener, so Screener is used.
- Screener's consolidated page stops at Mar-25 (stale P/E 25x, BV ₹29.4). The standalone page, which runs to Sep-26, is used. SBFC reports no material subsidiaries.
- Shares: 110.57 Cr paid-up at Mar-26 (NSE filing). Equity capital of ₹1,108 Cr at ₹10 face value implies ~110.8 Cr at Sep-26 (Screener). MarketsMojo shows the promoter's 57.92 Cr shares are 52.23%, which implies ~110.9 Cr. Yahoo shows 111.15 Cr. Used here: 110.85 Cr. Market cap = ₹78.87 × 110.85 Cr = ₹8,743 Cr, against the sheet's ₹8,767 Cr (-0.3%).
- No bonus or split since listing. ESOP allotments add ~1%/yr.
- TTM EPS = ₹510 Cr / 110.85 Cr = ₹4.60, so P/E 17.1x. BV ₹36.5 (Screener, Sep-26), so P/B 2.16x (`financial_rigor.py verify-valuation`). Tangible BV is lower: ICRA gives net worth ₹3,873 Cr and tangible net worth ₹3,613 Cr at Jun-26, with ~₹260 Cr of goodwill.

## Gate 1 — Circle of competence ★★★★☆

SBFC lends small secured MSME loans (average ticket ~₹10 lakh, LTV 43%, mostly backed by self-occupied residential property) and loans against gold (LAG, ticket ~₹1.2 lakh) to self-employed borrowers in tier-2/3 India. It makes money on a ~9% spread (yield 17.8%, cost of borrowing 8.85%, FY26). Mix: 78% MSME, 22% gold (ICRA, Jun-26). The key variables are credit discipline as the book seasons, cost of funds (rated AA-), and the cost of collections. The model is simple. However, most of the book was originated in the last three years and has never been through a downturn.

## Gate 2 — Is it a good business? ★★★☆☆

| Metric | Value | Benchmark | Read |
|---|---|---|---|
| ROE (Screener, FY22→FY26) | 5% → 10% → 11% → 12% → 13%; RoATE 14.2% FY26, 15.0% Q2 FY27 | >15% | Rising; below 15% until now |
| ROA (PAT / avg total assets) | FY22-26: 1.5%, 2.9%, 3.7%, 4.4%, 4.6%; 5-yr avg 3.42% | >2% for an NBFC | Strong |
| NIM / AAUM | 10.33% FY26 (PPT); 9.0% of managed assets (ICRA) | – | High-yield niche |
| GNPA / NNPA | 2.64% Sep-26 (2.77% Sep-25, derived); NNPA 1.54% Mar-26 | <3% / <2% | Stable |
| Provision coverage (Stage 3) | 45.7% Mar-25 → 41.6% Mar-26 → 42.2% Sep-26 | >60% | Thin |
| Credit cost / AAUM | 0.97% FY25 → 1.27% FY26 → 1.37% Q2 FY27 | – | Rising |
| CRAR | 32.84% Mar-26; 32.0% Jun-26 (ICRA); ~31% Sep-26 | 15% min | Ample; Tier 1 not verified |
| Leverage | managed gearing 2.6x (ICRA, Jun-26) | <4x guided | Low |

ROA of ~4.5% with gearing under 3x is the profile of a good small-ticket lender. ROE is held back by excess capital from the IPO, and it should rise as gearing increases (est.).

But on the other side, the asset-quality trend is moving the wrong way even though GNPA looks flat:
- 1+DPD rose from 7.09% (Mar-25) to 8.44% (Mar-26), with a peak of 8.72% in Q3.
- Coverage fell four points.
- Credit costs rose for two years in a row.
- ICRA notes "increased write-offs".

A flat GNPA ratio on a book growing ~27% a year flatters the picture, because the denominator is mostly unseasoned.

## Gate 3 — Moat ★★☆☆☆

| Moat type | Present? | Evidence | Trend |
|---|---|---|---|
| Brand / pricing power | Weak | 17.8% yields come from the segment (informal self-employed), not the brand | Flat |
| Switching costs | Low-moderate | Property-backed loans of up to 15 years; balance-transfer risk once borrowers formalise | Flat |
| Network effects | None | – | – |
| Cost / scale | Moderate | Opex/AAUM fell from 4.65% to 4.19% (FY25→FY26); 100% in-house sourcing across 251 branches | Widening |
| Underwriting / data | Unproven | Low seasoning (ICRA) | Unknown |

Given ₹10,000 Cr, a competitor could copy this. Aavas, Five Star, Aptus, Veritas, Shriram and the banks' MSME arms all target the same borrowers. Any edge lies in branch-level execution, not in structure. Munger: "The best thing a human being can do is to help another human being know more." Here the open question is whether SBFC knows its borrowers better than the next lender does, and that cannot be verified yet.

## Gate 4 — Management ★★★☆☆

| Check | Assessment |
|---|---|
| Promises vs delivery | Guided 5-7% quarterly AUM growth; delivered 27% YoY at Sep-26. PAT +27% YoY |
| Capital allocation | No dividend since listing; capital kept for growth (CRAR ~31% supports AUM up to ~₹20,000 Cr per management) |
| Alignment | Management and employees hold 7.2% of diluted capital (PPT, Mar-26); ESOP dilution ~1%/yr |
| Owner type | Private-equity sponsor (Clermont group via SBFC Holdings Pte, 52.23%), steadily selling down |
| Governance | Auditor M M Nissim & Co LLP; unmodified FY26 opinion (Reg 33 declaration); related-party transactions in the H2 FY26 filing are KMP share issues only |
| Key-person risk | ICRA flags "high attrition across some key roles in its senior management team over the past two years"; new CFO in July 2026 |

⚠️ Promoter holding fell ~11.8 points in 3 years (Screener), from 54.75% (Dec-24) to 52.23% (Sep-26), and from a higher level before that. The cause is secondary sales by a PE sponsor heading for exit, not a minimum-public-shareholding OFS. That is a stated business reason for a fund, but it is also a steady supply of stock. This is why the management score is one star lower.

## Gate 5 — Margin of safety ★★★★☆

| Metric | Value | History | Read |
|---|---|---|---|
| P/E (TTM) | 17.1x | 0th percentile of the 3.3-yr band (median 36.2x; FY-wise medians 55.6x → 38.5x → 33.3x → 22.4x) | Cheapest since listing |
| P/B | 2.16x (book), ~2.3x tangible (est.) | – | Fair for a 13-15% ROE lender |
| Dividend yield | 0% | – | None |

Three scenarios (`financial_rigor.py three-scenario`, 3 years from TTM EPS ₹4.60):

| Case | EPS growth | Exit P/E | EPS FY29E | Price | Anchor |
|---|---|---|---|---|---|
| Bull | 24% | 24x | 8.77 | 210.5 | AUM growth at ICRA's 25-30% CAGR, ROE to ~17%; 24x is below every full-year band median |
| Base | 18% | 17x | 7.56 | 128.5 | AUM ~23%, with NIM compression and rising leverage offsetting; exit at today's multiple, far below the 36.2x band median |
| Bear | 5% | 10x | 5.33 | 53.3 | Credit costs double as the book seasons; ~1.3x book for a ~12% ROE lender (est.) |

- The base growth of 18% is below the 20% cap and below the 5-yr (35.5%) and 3-yr (37.7%) EPS CAGRs. The bull case implies AUM of roughly ₹25,000 Cr in FY29 (est.). That is small against a self-employed MSME credit gap of several lakh crore, so the TAM limit does not bind.
- Maximum loss if wrong: about -32% to the bear price. Doubling up after a 50% fall would only make sense if 1+DPD stayed below ~9%.
- An exit at the 36.2x band median would be indefensible. That band covers a post-IPO multiple that has fallen every year, which is why the base exit stays at 17x.

## Gate 6 — Discipline

- FOMO: no. The stock is -24% over 1 year and -4%/yr over 3 years.
- Could you hold through 5 years of suspension? Only if asset quality holds. The thesis depends on one unseasoned variable.
- Thesis in under 200 words: yes. A ~4.5% ROA secured MSME lender at 17x earnings and 2.2x book, growing over 20%, carrying excess capital.
- Liquidity: ~₹7 Cr a day of turnover, which is thin for large positions.

## India red-flag checks

| Check | Input | Source | Result |
|---|---|---|---|
| Promoter pledge | 0.0% pledged, Sep-26; NDUs not checked separately | MarketsMojo (SHP) | Clear (NDUs not verified) |
| Auditor | M M Nissim & Co LLP, unmodified FY26 opinion | NSE integrated filing 25 Apr 2026 | Clean (full text not read) |
| Lender: capital | CRAR 32.84% (Mar-26); Tier 1 not disclosed in sources | Q4 FY26 PPT, ICRA | Grey: Tier 1 not verified |
| Lender: coverage | PCR 42.24% with GNPA 2.64% | Q2 FY27 call summary | Contested (<60% with GNPA >2%) |
| Lender: NNPA | 1.54% (Mar-26) | Q4 FY26 PPT | Under 2% |
| Lender: write-off clean-up | GNPA fell only 13 bps YoY; write-offs not quantified | – | No finding |
| Related parties | KMP share issues only (H2 FY26 RPT disclosure) | NSE filing | Clear |
| Enforcement | No SEBI/ED/SFIO/CBI action found | Web search | Clear (search only) |
| Surveillance GSM/ASM | Not checked | – | Grey: not verified |
| Dilution | Shares 105.95 Cr → 110.85 Cr in 3 years (+4.6%), against EPS 2.6x | Sheet, Screener | Clear |
| ⚠️ Promoter holding down >10 points in 3 years | -11.8 points; PE sponsor sell-down | Screener | Flag, -1 star on management |
| ⚠️ Contingent liabilities | Not checked | – | Grey: not verified |

## Key risks

1. **Seasoning:** most of the book is less than 3 years old against tenures of up to 15 years. 1+DPD of 8.4% and rising credit costs are the early signal.
2. **Thin coverage:** at 42% PCR, a jump in Stage 3 would flow straight into P&L. Collateral (self-occupied homes) may be slow to enforce in small towns (opinion).
3. **Gold-loan concentration (22%):** gold prices and RBI's 2025-26 gold-lending rules drive LTV and growth.
4. **Sponsor overhang:** Clermont still holds 52%, and further block sales cap rallies.
5. **Management churn** (ICRA) in a business where execution is the moat.
6. **Margin compression:** ICRA expects margins to decline gradually as leverage rises and competition reaches the segment.

## Mirror test

> "I buy SBFC Finance at ₹78.87 because:
> 1. The business is lending small, property-backed and gold-backed loans to self-employed Indians at ~18% yields. I understand it.
> 2. Its moat is branch-level underwriting and in-house sourcing. That moat is unproven, not yet widening.
> 3. Management delivers on growth, but there has been senior attrition and the sponsor is an exiting PE fund. Trustworthy with caveats.
> 4. The price is ~17x earnings and ~0.6x of the base-case value in 3 years (est.). The margin of safety is adequate on paper.
> 5. If I am wrong, the downside is about -32% to the bear case. That is controllable only if credit costs stay under ~2%, which the rising 1+DPD has not yet disproven."

Result: **Not passed (Grey)**. Point 5 rests on an unseasoned book, and coverage is thin.

## Summary

The price works: 17x TTM, the bottom of its post-IPO range, and a base case near 18%/yr. The business is a high-ROA small-ticket lender whose ROE should climb as it uses its IPO capital. Against that, provision coverage of 42% (a contested lender red flag), rising early delinquencies and credit costs, an unverified Tier 1 split, management churn and a selling sponsor keep it out of PASS. Buffett: "Only when the tide goes out do you discover who's been swimming naked." This book has not yet seen a tide go out. To resolve: Q3 FY27 1+DPD and PCR, Tier 1 from the FY26 annual report, and write-offs.

## Sources

1. Numbers sheet (NSE price store + Yahoo annual statements), `tools/stage2.py prompt`, 22 Dec 2026.
2. Screener.in, SBFC standalone page (FY19–FY26, TTM to Sep-26, quarterly and shareholding) and consolidated page (stale at Mar-25): https://www.screener.in/company/SBFC/
3. NSE integrated filing, FY26 audited results (25 Apr 2026): https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_NBFC_INDAS_152935_25042026182811_iXBRL_WEB.html
4. SBFC Q4 FY26 investor presentation (25 Apr 2026): https://nsearchives.nseindia.com/corporate/SBFC_25042026152413_SBFCInvestorPPT.pdf
5. ICRA rating rationale, 6 Oct 2026: https://www.icra.in/Rating/ShowRationalReportFilePdfViewer/146153
6. Q2 FY27 earnings call summary (Investywise): https://www.investywise.com/sbfc-finance-limited-q2-fy27-earnings-conference-call-transcript/
7. MarketsMojo shareholding (Sep-26 SHP): https://marketsmojo.motilaloswal.com/stocks-analysis/financial-shareholding/sbfc-finance-10038972-0
8. Promoter stake sale coverage (Outlook Business): https://www.outlookbusiness.com/corporate/sbfc-finances-promoter-sells-13-stake-for-rs-112-crore
9. `python3 tools/india_data.py pe-band SBFC` with Screener EPS FY21–FY26; `financial_rigor.py` verify-valuation, three-scenario, calc.
