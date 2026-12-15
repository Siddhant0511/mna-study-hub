# generator/gen_glossary_formulas.py
# -*- coding: utf-8 -*-

def get_theory_in_practice():
    return [
        {
            "theoryModule": "Module 1 & 2: Restructuring Overview & Merger Motives",
            "concept": "Synergy Principle (2 + 2 = 5) vs Synergy-Neutral Mergers",
            "caseStudy": "Case 1: ABC – XYZ Merger & Case 8: Repsol YPF",
            "howApplied": "In ABC-XYZ, the merger is modeled with $0 Year-0 synergy to illustrate a purely defensive consolidation where share swap preserves intrinsic value. Conversely, in Repsol YPF, an astronomical $11.1 billion synergy package is quantified across 5 streams to justify paying $44.78 for a company trading at $8.39 standalone!"
        },
        {
            "theoryModule": "Module 3: Corporate Valuation Methodologies",
            "concept": "Standalone DCF vs Sum-of-the-Parts (SOTP) Valuation",
            "caseStudy": "Case 5: Excel Home Appliances",
            "howApplied": "Excel's standalone DCF yields Rs. 176.89 per share. By layering SOTP net equity values of its 51% subsidiary (compressors), 49% associate (retail), 51% JV (plastics), and 100% SPV (solar), consolidated equity value jumps to Rs. 223.74 (+26.5% uplift), demonstrating the conglomerate discount phenomenon."
        },
        {
            "theoryModule": "Module 4 & 5: Divestitures & Leveraged Buyouts",
            "concept": "Management Buyouts (MBOs) & Orphan Division Turnaround",
            "caseStudy": "Case 10: Wavell Glassware Corporation",
            "howApplied": "Conglomerate Eastern Pacific divests non-core subsidiary Wavell. Management uses multi-tier senior bank debt (13%) and subordinated mezzanine debt (16%) to buy the firm for $2M. Disciplined debt paydown enables managers to own 100% of a $3.2M business on a $100k equity check."
        },
        {
            "theoryModule": "Module 5: LBO Financial Engineering",
            "concept": "De-leveraging, Tax Shields, and Buildup Multiple Arbitrage",
            "caseStudy": "Case 2: Centex Buildup LBO & Case 6: PGM LBO",
            "howApplied": "Case 6 proves that 75% debt boosts equity IRR from 22.46% (unlevered) to 41.75% via interest tax shields and cash sweep de-leveraging. Case 2 takes it further: acquiring small add-on Centex at 3.0x EBITDA and exiting the combined entity at 6.0x EBITDA expands sponsor IRR to 44.58% without a single extra dollar of equity."
        },
        {
            "theoryModule": "Module 6: EIC Analysis & Macro Drivers",
            "concept": "Macro Tailwinds, Industry Profit Pools & Healthcare Operating KPIs",
            "caseStudy": "Healthcare Hospital Framework & Case 7: Quality Paints",
            "howApplied": "In the Hospital Framework, top-line realization is driven by ARPOB (INR 50,000/day) and ALOS (4.5 days) across specialized surgical lines. In Quality Paints, the macroeconomic upcycle was booming, but new management failed to expand core factory capacity, causing the stock to crash from 80 to 48 and rendering the firm an easy takeover target."
        },
        {
            "theoryModule": "Module 7: Financial Institutions & Capital Markets",
            "concept": "Underwriting Risk Allocation & Devolvement Mechanics",
            "caseStudy": "Case 4: Underwriters Devolvement Problem",
            "howApplied": "When public subscription achieves only 76.5% of the offer, the remaining 23,500 shares devolve on underwriters X and Y. Direct unmarked applications are credited 50:50, leaving X with 15,400 shares and Y with 8,100 shares to purchase out of pocket."
        },
        {
            "theoryModule": "Module 8: Project Financing vs Corporate Financing",
            "concept": "Non-Recourse SPV Debt, Toll Concessions & Leverage Magnification",
            "caseStudy": "Case 3: Purchase of an Existing Road Asset",
            "howApplied": "A 9-year BOT toll road concession is financed with 70% non-recourse debt at 14% over 8 years. While the un-levered Project IRR is 19.56%, positive financial leverage magnifies the Sponsor Equity IRR to 29.72%, exceeding the private equity fund hurdle of 27%."
        },
        {
            "theoryModule": "Module 9: Macroeconomics & Yield Curves",
            "concept": "Yield Curve Inversion & M&A Deal Timing",
            "caseStudy": "Case 1: ABC – XYZ Merger",
            "howApplied": "The yield curve shifting towards inversion signals macroeconomic recession and credit contraction. ABC and XYZ execute a defensive, all-stock merger without cash debt, insulating themselves against liquidity shocks."
        },
        {
            "theoryModule": "Module 10: Financial Risk & Ratio Analysis",
            "concept": "5-Factor DuPont ROE Model & Operating/Financial Risk",
            "caseStudy": "Case 7: Quality Paints Target Analysis",
            "howApplied": "DuPont ROE jumped from 13.97% to 20.12%, but the 5-factor decomposition revealed it was artificially inflated by debt gearing (Equity Multiplier 1.65) while Interest Burden collapsed (0.88 to 0.78) and cash was misallocated to non-core liquid assets."
        },
        {
            "theoryModule": "Module 11: Deal Structuring & Term Sheets",
            "concept": "VC Pre/Post-Money Valuation, Target Return Factor & Dilution Levers",
            "caseStudy": "Case 9: Futura.com Venture Capital Valuation",
            "howApplied": "VC LNG requires 50% annual IRR over 5 years (7.59x multiplier). At Year 5 equity value of $27.3M, the VC demands $15.19M terminal wealth, requiring a 55.6% equity stake today. The founder negotiates using 6 tactical levers (tranches, EBITDA upgrades, horizon extension)."
        }
    ]

def get_formula_book():
    return [
        {
            "category": "Corporate Valuation & WACC",
            "name": "Weighted Average Cost of Capital (WACC)",
            "latex": "WACC = \\left( \\frac{D}{D + E} \\times K_d \\times (1 - T) \\right) + \\left( \\frac{E}{D + E} \\times K_e \\right)",
            "variables": [
                {"name": "D", "desc": "Market or target value of interest-bearing debt."},
                {"name": "E", "desc": "Market or target value of common equity."},
                {"name": "K_d", "desc": "Pre-tax marginal cost of debt."},
                {"name": "T", "desc": "Marginal corporate income tax rate."},
                {"name": "K_e", "desc": "Cost of equity determined via CAPM."}
            ],
            "whenToUse": "Universal discount rate for discounting Free Cash Flow to Firm (FCFF) to calculate Enterprise Value.",
            "example": "Debt% = 40%, Equity% = 60%, Kd = 8%, Tax = 25%, Ke = 12% &rarr; WACC = (0.40 * 0.08 * 0.75) + (0.60 * 0.12) = 2.4% + 7.2% = 9.60%."
        },
        {
            "category": "Corporate Valuation & WACC",
            "name": "Cost of Equity (CAPM)",
            "latex": "K_e = R_f + \\beta \\times (R_m - R_f)",
            "variables": [
                {"name": "R_f", "desc": "Risk-free rate of return (e.g., 10-year government bond yield)."},
                {"name": "\\beta", "desc": "Systematic risk sensitivity of the stock relative to market."},
                {"name": "R_m - R_f", "desc": "Equity Risk Premium (ERP)."}
            ],
            "whenToUse": "Determining the hurdle rate expected by common equity investors.",
            "example": "Rf = 4.0%, Beta = 1.10, ERP = 5.0% &rarr; Ke = 4.0% + 1.10 * 5.0% = 9.50%."
        },
        {
            "category": "Corporate Valuation & WACC",
            "name": "Free Cash Flow to Firm (FCFF)",
            "latex": "\\text{FCFF} = \\text{EBIT} \\times (1 - T) + \\text{Depreciation} - \\text{CapEx} - \\Delta \\text{Working Capital}",
            "variables": [
                {"name": "EBIT*(1-T)", "desc": "Net Operating Profit After Tax (NOPAT)."},
                {"name": "Depreciation", "desc": "Non-cash depreciation & amortization added back."},
                {"name": "CapEx", "desc": "Capital expenditure on property, plant & equipment."},
                {"name": "\\Delta WC", "desc": "Incremental investment in non-cash net working capital."}
            ],
            "whenToUse": "Fundamental building block of enterprise DCF valuation.",
            "example": "EBIT = 100, Tax = 25%, Depr = 20, CapEx = 30, Delta WC = 10 &rarr; FCFF = 75 + 20 - 30 - 10 = 55."
        },
        {
            "category": "Corporate Valuation & WACC",
            "name": "Gordon Growth Terminal Value",
            "latex": "\\text{Terminal Value (TV)} = \\frac{\\text{FCFF}_{n} \\times (1 + g)}{\\text{WACC} - g}",
            "variables": [
                {"name": "FCFF_n", "desc": "Free cash flow in the final explicit forecast year."},
                {"name": "g", "desc": "Perpetual constant terminal growth rate (typically GDP growth rate)."},
                {"name": "WACC", "desc": "Weighted average cost of capital in steady state."}
            ],
            "whenToUse": "Valuing cash flows beyond the explicit forecast period into perpetuity.",
            "example": "FCFF = 72.875M, g = 3.0%, WACC = 7.996% &rarr; TV = 72.875 * 1.03 / (0.07996 - 0.03) = 75.061 / 0.04996 = $1,502.43M."
        },
        {
            "category": "Corporate Valuation & WACC",
            "name": "Enterprise Value to Equity Value Bridge",
            "latex": "\\text{Equity Value} = \\text{Enterprise Value} - \\text{Total Debt} + \\text{Cash & Equivalents} - \\text{Minority Interest}",
            "variables": [
                {"name": "Enterprise Value", "desc": "Operating value of core business."},
                {"name": "Total Debt", "desc": "All short-term and long-term interest-bearing debt."},
                {"name": "Cash", "desc": "Surplus cash and marketable liquid securities."},
                {"name": "Minority Interest", "desc": "Equity claim of third-party shareholders in consolidated subsidiaries."}
            ],
            "whenToUse": "Converting operating enterprise valuation into total shareholder equity value.",
            "example": "EV = $2,204.97M, Debt = $400M, Cash = $70M &rarr; Equity Value = 2,204.97 - 400 + 70 = $1,874.97M."
        },
        {
            "category": "M&A Mechanics & Swaps",
            "name": "Valuation-Based Share Swap Ratio",
            "latex": "\\text{Share Swap Ratio} = \\frac{\\text{Target Intrinsic Value per Share}}{\\text{Acquirer Intrinsic Value per Share}}",
            "variables": [
                {"name": "Target Value/Share", "desc": "DCF or agreed equity value per share of target company."},
                {"name": "Acquirer Value/Share", "desc": "DCF or agreed equity value per share of acquirer company."}
            ],
            "whenToUse": "Determining how many acquirer shares must be issued for each 1 share of target.",
            "example": "Target = $12.4509, Acquirer = $12.5243 &rarr; Swap Ratio = 12.4509 / 12.5243 = 0.994143 shares."
        },
        {
            "category": "M&A Mechanics & Swaps",
            "name": "Post-Merger Share Count & Ownership %",
            "latex": "\\text{New Shares Issued} = \\text{Swap Ratio} \\times \\text{Target Shares Outstanding}",
            "variables": [
                {"name": "Total Post Shares", "desc": "Acquirer Pre-Merger Shares + New Shares Issued."},
                {"name": "Target Ownership %", "desc": "New Shares Issued / Total Post-Merger Shares."}
            ],
            "whenToUse": "Calculating dilution and voting power distribution post-merger.",
            "example": "Swap Ratio = 0.994143, Target Shares = 50M &rarr; New Shares = 49.7072M. Acquirer Shares = 100M &rarr; Total = 149.7072M. Target % = 33.20%, Acquirer % = 66.80%."
        },
        {
            "category": "LBO & Debt Financing",
            "name": "Annual Loan Amortization Payment (PMT)",
            "latex": "\\text{PMT} = P \\times \\left[ \\frac{r \\times (1 + r)^n}{(1 + r)^n - 1} \\right]",
            "variables": [
                {"name": "P", "desc": "Principal amount borrowed."},
                {"name": "r", "desc": "Annual interest rate."},
                {"name": "n", "desc": "Loan tenure in years."}
            ],
            "whenToUse": "Calculating fixed equated annual debt service installment.",
            "example": "P = INR 2,100M, r = 14%, n = 8 yrs &rarr; PMT = 2,100 * [0.14 * (1.14)^8] / [(1.14)^8 - 1] = INR 452.70M."
        },
        {
            "category": "LBO & Debt Financing",
            "name": "LBO Cash Sweep Principal Repayment",
            "latex": "\\text{Principal Repayment} = \\text{Net Income} + \\text{Depreciation} - \\text{CapEx} - \\Delta \\text{Working Capital}",
            "variables": [
                {"name": "Net Income", "desc": "Post-tax earnings after deducting interest expense."},
                {"name": "Depreciation", "desc": "Non-cash depreciation added back."},
                {"name": "CapEx", "desc": "Mandatory maintenance capital expenditure."}
            ],
            "whenToUse": "Determining how much debt is repaid each year under a 100% cash sweep covenant.",
            "example": "NI = 8.125M, Depr = 45M, CapEx = 50M &rarr; Principal Repayment = 8.125 + 45 - 50 = $3.125M."
        },
        {
            "category": "LBO & Debt Financing",
            "name": "Internal Rate of Return (IRR) - Single Bullet Cash Flow",
            "latex": "\\text{IRR} = \\left( \\frac{\\text{Exit Equity Proceeds}}{\\text{Initial Equity Invested}} \\right)^{\\frac{1}{n}} - 1",
            "variables": [
                {"name": "Exit Proceeds", "desc": "Terminal equity cash flow received at exit date."},
                {"name": "Initial Equity", "desc": "Equity check funded by sponsor at Year 0."},
                {"name": "n", "desc": "Holding period in years."}
            ],
            "whenToUse": "Evaluating private equity and venture capital annualized return.",
            "example": "Initial Equity = $125M, Exit Equity = $715.38M, n = 5 yrs &rarr; IRR = (715.38 / 125)^(0.20) - 1 = 41.75%."
        },
        {
            "category": "Venture Capital & Deal Structuring",
            "name": "VC Target Terminal Capital Required",
            "latex": "\\text{Target Terminal Wealth} = \\text{Investment Amount} \\times (1 + \\text{Target IRR})^n",
            "variables": [
                {"name": "Investment", "desc": "Dollar capital provided by venture capitalist today."},
                {"name": "Target IRR", "desc": "Required annual rate of return (e.g. 50%)."},
                {"name": "n", "desc": "Holding period in years."}
            ],
            "whenToUse": "First step of the Venture Capital Method to price equity rounds.",
            "example": "Investment = $2M, IRR = 50%, n = 5 yrs &rarr; Terminal Wealth = 2M * (1.50)^5 = $2M * 7.59375 = $15,187,500."
        },
        {
            "category": "Venture Capital & Deal Structuring",
            "name": "VC Required Ownership Stake %",
            "latex": "\\text{VC Stake } \\% = \\frac{\\text{Target Terminal Wealth Required}}{\\text{Estimated Firm Equity Value at Harvest}}",
            "variables": [
                {"name": "Harvest Equity Value", "desc": "(EBITDA_n * Exit Multiple) - Net Debt_n."}
            ],
            "whenToUse": "Determining the percentage of common equity the investor must acquire today.",
            "example": "Terminal Wealth = $15,187,500, Harvest Equity = $27,300,000 &rarr; VC Stake = 15,187,500 / 27,300,000 = 55.63% (~56%)."
        },
        {
            "category": "Venture Capital & Deal Structuring",
            "name": "Post-Money & Pre-Money Valuation",
            "latex": "\\text{Post-Money} = \\frac{\\text{Investment Amount}}{\\text{Investor Stake } \\%}, \\quad \\text{Pre-Money} = \\text{Post-Money} - \\text{Investment}",
            "variables": [
                {"name": "Post-Money", "desc": "Total value of the firm immediately after cash infusion."},
                {"name": "Pre-Money", "desc": "Value of the firm immediately prior to new capital."}
            ],
            "whenToUse": "Standard early-stage and growth equity financing pricing.",
            "example": "Investment = $2.0M, Stake% = 55.63% &rarr; Post-Money = $2M / 0.5563 = $3,571,428; Pre-Money = $3,571,428 - $2M = $1,571,428."
        },
        {
            "category": "Venture Capital & Deal Structuring",
            "name": "Broad-Based Weighted Average Anti-Dilution",
            "latex": "CP_2 = CP_1 \\times \\left[ \\frac{A + B}{A + C} \\right]",
            "variables": [
                {"name": "CP_2", "desc": "New adjusted conversion price per share."},
                {"name": "CP_1", "desc": "Original conversion price per share."},
                {"name": "A", "desc": "Total common shares outstanding prior to down round."},
                {"name": "B", "desc": "Shares that would have been purchased at CP_1 with the new capital."},
                {"name": "C", "desc": "Actual number of new shares issued in the down round."}
            ],
            "whenToUse": "Adjusting investor conversion price following a dilutive down round.",
            "example": "Protects investor without wiping out founders, weighting the repricing by the relative size of the down round."
        },
        {
            "category": "Risk & DuPont ROE Analysis",
            "name": "Degree of Operating Leverage (DOL)",
            "latex": "\\text{DOL} = \\frac{\\% \\Delta \\text{EBIT}}{\\% \\Delta \\text{Sales}} = \\frac{\\text{Sales} - \\text{Variable Costs}}{\\text{EBIT}} = \\frac{\\text{Contribution}}{\\text{EBIT}}",
            "variables": [
                {"name": "Contribution", "desc": "Sales minus Variable Costs."},
                {"name": "EBIT", "desc": "Operating profit after fixed operating costs."}
            ],
            "whenToUse": "Measuring sensitivity of operating income to percentage changes in unit sales.",
            "example": "Sales = 100, VC = 40, Fixed Cost = 40 &rarr; Contribution = 60, EBIT = 20 &rarr; DOL = 60 / 20 = 3.0x."
        },
        {
            "category": "Risk & DuPont ROE Analysis",
            "name": "Degree of Financial Leverage (DFL)",
            "latex": "\\text{DFL} = \\frac{\\% \\Delta \\text{EPS}}{\\% \\Delta \\text{EBIT}} = \\frac{\\text{EBIT}}{\\text{EBIT} - \\text{Interest}} = \\frac{\\text{EBIT}}{\\text{PBT}}",
            "variables": [
                {"name": "Interest", "desc": "Contractual annual debt interest expense."}
            ],
            "whenToUse": "Measuring sensitivity of EPS and net earnings to changes in EBIT.",
            "example": "EBIT = 20, Interest = 10 &rarr; DFL = 20 / (20 - 10) = 2.0x."
        },
        {
            "category": "Risk & DuPont ROE Analysis",
            "name": "Degree of Combined Leverage (DCL)",
            "latex": "\\text{DCL} = \\text{DOL} \\times \\text{DFL} = \\frac{\\text{Contribution}}{\\text{PBT}}",
            "variables": [
                {"name": "DCL", "desc": "Total risk multiplier of the firm."}
            ],
            "whenToUse": "Evaluating overall risk magnification from top-line sales to bottom-line EPS.",
            "example": "DOL = 3.0, DFL = 2.0 &rarr; DCL = 6.0x (a 10% change in sales changes EPS by 60%!)."
        },
        {
            "category": "Risk & DuPont ROE Analysis",
            "name": "5-Factor DuPont ROE Model",
            "latex": "\\text{ROE} = \\left( \\frac{\\text{PAT}}{\\text{PBT}} \\right) \\times \\left( \\frac{\\text{PBT}}{\\text{EBIT}} \\right) \\times \\left( \\frac{\\text{EBIT}}{\\text{Sales}} \\right) \\times \\left( \\frac{\\text{Sales}}{\\text{Assets}} \\right) \\times \\left( \\frac{\\text{Assets}}{\\text{Equity}} \\right)",
            "variables": [
                {"name": "PAT/PBT", "desc": "Tax Efficiency (1 - Tax Rate)."},
                {"name": "PBT/EBIT", "desc": "Interest Burden (reflects debt cost)."},
                {"name": "EBIT/Sales", "desc": "Operating Profit Margin."},
                {"name": "Sales/Assets", "desc": "Asset Turnover (capital utilization)."},
                {"name": "Assets/Equity", "desc": "Equity Multiplier (financial leverage)."}
            ],
            "whenToUse": "Diagnostic autopsy of corporate profitability and leverage quality.",
            "example": "Tax Eff = 0.711, Int Burden = 0.780, Op Margin = 0.1637, Asset Turnover = 1.344, Eq Multiplier = 1.650 &rarr; ROE = 20.12%."
        },
        {
            "category": "Capital Markets & Underwriting",
            "name": "Net Underwriting Devolvement",
            "latex": "\\text{Net Devolvement} = \\text{Gross Obligation} - \\text{Marked Subscriptions} - \\left( \\text{Direct Unmarked Subscriptions} \\times \\text{Commitment Ratio} \\right)",
            "variables": [
                {"name": "Gross Obligation", "desc": "Total shares underwritten."},
                {"name": "Marked Subscriptions", "desc": "Applications bearing underwriter's stamp."},
                {"name": "Commitment Ratio", "desc": "Underwriter's proportion of total gross underwriting."}
            ],
            "whenToUse": "Calculating legal share purchase obligation in an under-subscribed public issue.",
            "example": "Commitment = 50,000, Marked = 27,500, Unmarked = 14,200 * 50% = 7,100 &rarr; Devolvement = 50,000 - 27,500 - 7,100 = 15,400 shares."
        }
    ]

def get_glossary_terms():
    return [
        {
            "term": "Affirmative Rights",
            "category": "Deal Structuring",
            "definition": "Contractual veto rights granted to minority PE/VC investors requiring their explicit consent before the company can take major actions (e.g. M&A, capex over budget, altering capital structure, dividend payments).",
            "whyUsed": "Protects minority investors from being marginalized or having their capital squandered by majority promoter shareholders.",
            "example": "A VC holding 20% equity exercises affirmative rights to block the founder from acquiring an unrelated hotel business.",
            "courseContext": "Found in Module 11 and the 8-page Sample Term Sheet."
        },
        {
            "term": "ALOS (Average Length of Stay)",
            "category": "Healthcare Analysis",
            "definition": "The mean number of days an inpatient spends in a hospital bed from admission to discharge.",
            "whyUsed": "Measures clinical and operational efficiency. Shorter ALOS increases bed turnover, allowing the hospital to treat more patients and generate higher surgical revenues.",
            "example": "A tertiary hospital reduces ALOS from 5.5 days to 4.5 days via laparoscopic surgical techniques, increasing annual bed admissions by 22%.",
            "courseContext": "Found in Module 6 (Healthcare Valuation Framework)."
        },
        {
            "term": "Anergy",
            "category": "Corporate Restructuring",
            "definition": "Negative synergy (represented as 5 - 3 = 3), where a diversified conglomerate suffers from a conglomerate discount because underperforming or non-core divisions drag down the enterprise value.",
            "whyUsed": "Provides the primary financial justification for corporate divestitures, slump sales, and demergers.",
            "example": "GE divesting its healthcare and energy divisions eliminated conglomerate friction, unlocking independent valuations higher than the combined conglomerate.",
            "courseContext": "Found in Module 1, Module 4, and Corporate Restructuring Overview."
        },
        {
            "term": "Anti-Dilution Protection",
            "category": "Deal Structuring",
            "definition": "A contract clause protecting an investor's ownership value if the company later issues shares at a lower valuation than the investor paid (a down round).",
            "whyUsed": "Ensures the early investor does not suffer unfair economic loss when market conditions or company underperformance force a cheaper funding round.",
            "example": "Broad-based weighted average anti-dilution resets the investor's conversion price using a formula based on the relative size and price of the new round.",
            "courseContext": "Found in Module 11 and the 8-page Sample Term Sheet."
        },
        {
            "term": "ARPOB (Average Revenue Per Occupied Bed)",
            "category": "Healthcare Analysis",
            "definition": "Total hospital inpatient revenue divided by the total number of occupied bed days across a period.",
            "whyUsed": "The premier operational pricing metric in hospital valuation; reflects clinical specialty mix, procedural complexity, and patient realization.",
            "example": "A multi-specialty cardiac hospital generates an ARPOB of INR 50,000 per bed per day.",
            "courseContext": "Found in Module 6 (Healthcare Valuation Framework)."
        },
        {
            "term": "Bootstrapping Effect (P/E Bootstrapping)",
            "category": "M&A Mechanics",
            "definition": "The artificial increase in post-merger Earnings Per Share (EPS) that occurs when a high P/E acquirer purchases a low P/E target in an all-stock merger, even if zero economic synergy exists.",
            "whyUsed": "Often exploited by corporate managers to signal illusory profit growth to unsophisticated stock markets.",
            "example": "A tech firm trading at 30x P/E merges with a manufacturing firm at 10x P/E; post-merger combined EPS jumps automatically.",
            "courseContext": "Found in Module 2 and Case 1 (ABC-XYZ Share Swap)."
        },
        {
            "term": "BOT (Build-Operate-Transfer)",
            "category": "Project Finance",
            "definition": "A Public-Private Partnership (PPP) concession model where a private consortium finances, builds, and operates an infrastructure asset for a fixed tenure (e.g. 20-30 years) before transferring it back to the government.",
            "whyUsed": "Enables governments to mobilize private capital and execution expertise for public infrastructure without expanding sovereign national debt.",
            "example": "LMS Partners acquiring an operational 9-year BOT expressway asset with toll collection rights.",
            "courseContext": "Found in Module 8 and Case 3 (Road Asset)."
        },
        {
            "term": "Buildup LBO (Roll-up / Buy & Build)",
            "category": "Private Equity",
            "definition": "A private equity investment strategy of first buying a core platform company and subsequently acquiring smaller fragmented competitors (add-ons) to achieve scale economies and multiple arbitrage.",
            "whyUsed": "Dramatically expands sponsor equity IRR by buying small add-ons at low multiples (e.g. 3x) and exiting the unified business at the platform's higher multiple (e.g. 6x).",
            "example": "HNI Partners buying PGM at 5x EBITDA and adding Centex at 3x EBITDA, exiting the combined firm at 6x EBITDA for a 44.58% IRR.",
            "courseContext": "Found in Module 5 and Case 2 (Centex Buildup LBO)."
        },
        {
            "term": "Cash Sweep",
            "category": "Leveraged Buyouts",
            "definition": "A loan covenant mandating that 100% of all free cash flow generated by an LBO company (after essential capex, taxes, and interest) must be applied to repay senior debt principal.",
            "whyUsed": "Accelerates de-leveraging, protects lenders against default, and rapidly shifts enterprise value from debt to equity sponsors.",
            "example": "PGM sweeping $124M of operational cash flow over 5 years to cut debt from $375M down to $250.93M.",
            "courseContext": "Found in Module 5, Case 2, and Case 6."
        },
        {
            "term": "CCPS (Compulsorily Convertible Preference Shares)",
            "category": "Deal Structuring",
            "definition": "Hybrid financial instruments that pay a preferential dividend and legally MUST convert into ordinary common equity at a specified date or upon agreed milestones.",
            "whyUsed": "The standard investment instrument for PE/VC in India; provides downside seniority in liquidation while capturing full upside upon conversion without creating debt defaults.",
            "example": "YY, LP investing in a startup using CCPS that convert into common shares based on achieving audited revenue hurdles.",
            "courseContext": "Found in Module 11 and the 8-page Sample Term Sheet."
        },
        {
            "term": "Control Premium",
            "category": "Corporate Valuation",
            "definition": "The percentage markup above the prevailing market stock price that an acquirer pays to gain voting control (>50%) of a target company.",
            "whyUsed": "Stock market quotes reflect minority, non-controlling shares. Control allows the buyer to replace management, redirect cash flows, and extract synergies.",
            "example": "Repsol paying $44.78 per share for YPF when standalone market DCF indicated only $8.39 per share.",
            "courseContext": "Found in Module 3, Module 12, and Case 8 (Repsol YPF)."
        },
        {
            "term": "Demerger (Spinoff vs Split-up)",
            "category": "Corporate Restructuring",
            "definition": "A corporate contraction where an undertaking is transferred to another corporate entity. In a Spinoff, the parent remains alive and allots new subsidiary shares to existing shareholders. In a Split-up, the parent dissolves completely into multiple new companies.",
            "whyUsed": "Eliminates conglomerate discount, allows distinct capital structures, and lets investors value each pure-play business independently.",
            "example": "Reliance spinning off Jio Financial Services (Spinoff); Toshiba attempting a 3-way split (Split-up).",
            "courseContext": "Found in Module 1 and Module 4."
        },
        {
            "term": "Devolvement",
            "category": "Capital Markets",
            "definition": "The crystallization of an underwriter's legal liability to subscribe to and pay for unsold shares in an under-subscribed public issue or rights offering.",
            "whyUsed": "Guarantees that the issuing company raises the mandatory minimum capital even if capital markets reject the issue.",
            "example": "Underwriters X and Y having to purchase 15,400 and 8,100 shares respectively when ABC Ltd's issue was under-subscribed by 23,500 shares.",
            "courseContext": "Found in Module 7 and Case 4 (Devolvement Probs)."
        },
        {
            "term": "Drag-Along Rights",
            "category": "Deal Structuring",
            "definition": "A contractual right enabling a majority shareholder or institutional investor to compel minority shareholders to sell their shares to a third-party buyer on the same terms.",
            "whyUsed": "Prevents minority shareholders from blocking an attractive 100% acquisition or buyout of the company by an acquirer who refuses to deal with minority stub holders.",
            "example": "PE fund dragging minority founders into an acquisition approved by 75% of voting equity.",
            "courseContext": "Found in Module 11 and the 8-page Sample Term Sheet."
        },
        {
            "term": "DSCR (Debt Service Coverage Ratio)",
            "category": "Project Finance",
            "definition": "The ratio of cash flow available for debt service (PAT + Depr + Interest) to total mandatory debt service (Interest + Principal Repayment).",
            "whyUsed": "The core credit metric in project finance. Lenders require DSCR >= 1.3x to 1.5x before allowing cash distributions to equity sponsors.",
            "example": "A toll road with $10M cash flow and $6.67M total debt service has a healthy DSCR of 1.50x.",
            "courseContext": "Found in Module 8, Module 10, and Case 3."
        },
        {
            "term": "Equity Carve-Out",
            "category": "Corporate Restructuring",
            "definition": "The sale of a minority equity interest (e.g. 15%-25%) in a wholly owned subsidiary to public market investors through an IPO, while the parent retains majority control.",
            "whyUsed": "Raises substantial non-dilutive cash for the parent, establishes an observable public market valuation, and prepares the unit for future standalone independence.",
            "example": "Parent selling 20% of its tech subsidiary to raise cash for debt reduction.",
            "courseContext": "Found in Module 1 and Module 4."
        },
        {
            "term": "Equity Free Cash Flow (EFCF)",
            "category": "Leveraged Buyouts",
            "definition": "Cash flow available specifically to equity holders: Net Income + Depreciation - CapEx - Debt Principal Repayment.",
            "whyUsed": "In an LBO with a 100% cash sweep, EFCF is exactly $0 during operating years because every dollar is applied to pay off loans.",
            "example": "PGM having $0 EFCF in Years 1-4, followed by a $715M liquidity harvest at Year 5 exit.",
            "courseContext": "Found in Module 5 and Case 6."
        },
        {
            "term": "Equity Multiplier",
            "category": "Financial Analysis",
            "definition": "Total Assets divided by Total Shareholders' Equity (Factor 5 of the DuPont model); measures the total asset base supported by each dollar of equity.",
            "whyUsed": "Reveals whether a high ROE is generated by genuine operating efficiency or merely by loading up the balance sheet with dangerous debt.",
            "example": "Quality Paints' Equity Multiplier surging from 1.28 to 1.65, masking operational stagnation.",
            "courseContext": "Found in Module 10 and Case 7."
        },
        {
            "term": "ESOP Pool (Pre-Money Dilution)",
            "category": "Venture Capital",
            "definition": "A block of equity shares (typically 3% to 10%) reserved for future employee stock options, mandated by investors to be created prior to closing.",
            "whyUsed": "Aligns employee talent with growth; by creating it pre-money, 100% of the dilution falls on the founders, lowering effective pre-money valuation.",
            "example": "Creating a 3% ESOP pool on closing as mandated in the Sample Term Sheet.",
            "courseContext": "Found in Module 11 and Sample Term Sheet."
        },
        {
            "term": "FRICTO Analysis",
            "category": "Corporate Finance",
            "definition": "A systematic strategic framework for selecting deal financing: Flexibility, Risk, Income (EPS), Control, Timing, and Other strategic factors.",
            "whyUsed": "Prevents firms from choosing financing solely based on lowest interest rates by explicitly weighing bankruptcy risk and dilution.",
            "example": "Repsol evaluating 100% Debt vs 100% Equity vs Mixed financing to raise $13.4 billion for YPF.",
            "courseContext": "Found in Module 12 and Case 8 (Repsol YPF)."
        },
        {
            "term": "Inverted Yield Curve",
            "category": "Macroeconomics",
            "definition": "A macroeconomic condition where short-term interest rates are higher than long-term interest rates.",
            "whyUsed": "The most reliable historical predictor of an upcoming economic recession (within 12-18 months). Signals that central banks have overtightened monetary policy.",
            "example": "ABC and XYZ merging defensively in an economy where the yield curve is moving towards inversion.",
            "courseContext": "Found in Module 9 and Case 1."
        },
        {
            "term": "Liquidation Preference (1x / 2x Participating vs Non-Participating)",
            "category": "Deal Structuring",
            "definition": "A contract clause dictating that preferred investors receive their capital back (plus unpaid dividends) before common shareholders receive any proceeds in a sale or liquidation.",
            "whyUsed": "Protects investor downside in low-value exits. Participating preferred gives the investor their 1x/2x capital back AND a pro-rata share of remaining proceeds.",
            "example": "Sample Term Sheet granting a 2x Liquidation Preference on sale transactions.",
            "courseContext": "Found in Module 11 and Sample Term Sheet."
        },
        {
            "term": "Multiple Arbitrage",
            "category": "Private Equity",
            "definition": "Earning a capital gain by purchasing an asset at a lower valuation multiple and selling it as part of a larger, higher-multiple enterprise.",
            "whyUsed": "The primary return engine in Buildup LBOs, creating equity wealth without requiring operational improvement.",
            "example": "Acquiring Centex at 3.0x EBITDA and exiting as part of PGM at 6.0x EBITDA.",
            "courseContext": "Found in Module 5 and Case 2."
        },
        {
            "term": "Non-Recourse Debt",
            "category": "Project Finance",
            "definition": "Debt secured solely by the assets and cash flows of an independent Special Purpose Vehicle (SPV), with zero legal recourse to the parent sponsor's balance sheet.",
            "whyUsed": "Protects the parent company from insolvency if the specific project fails, enabling high leverage without damaging parent credit ratings.",
            "example": "LMS Partners raising 70% non-recourse debt to fund a toll road SPV.",
            "courseContext": "Found in Module 8 and Case 3."
        },
        {
            "term": "Pre-Money vs Post-Money Valuation",
            "category": "Venture Capital",
            "definition": "Pre-Money is company equity value immediately before new cash is invested. Post-Money is equity value immediately after investment: Post-Money = Pre-Money + Investment.",
            "whyUsed": "Determines exact percentage ownership granted to investors: Investor Stake % = Investment / Post-Money.",
            "example": "Futura.com receiving $2.0M investment for a 56% stake has a Post-Money valuation of $3.57M and a Pre-Money of $1.57M.",
            "courseContext": "Found in Module 11 and Case 9."
        },
        {
            "term": "Put Option upon Default",
            "category": "Deal Structuring",
            "definition": "A clause entitling an investor to compel the company or its founders to repurchase all investor shares at an agreed guaranteed return (e.g. 20% IRR) upon covenant breach or exit failure.",
            "whyUsed": "Provides ultimate legal enforcement teeth against promoter negligence, fraud, or failure to deliver an agreed IPO within 48-60 months.",
            "example": "Sample Term Sheet granting a Put Option at 20% IRR if IPO is not completed within 60 months.",
            "courseContext": "Found in Module 11 and Sample Term Sheet."
        },
        {
            "term": "Right of First Refusal (ROFR)",
            "category": "Deal Structuring",
            "definition": "A contract right giving existing shareholders the option to purchase shares offered by a selling shareholder on the exact terms of an external third-party offer.",
            "whyUsed": "Prevents undesirable third parties or competitors from entering the cap table without existing investor consent.",
            "example": "Founders receiving a buyout offer from a competitor must offer the shares to the PE investor under ROFR.",
            "courseContext": "Found in Module 11 and Sample Term Sheet."
        },
        {
            "term": "ROIC vs WACC Spread",
            "category": "Financial Analysis",
            "definition": "The difference between Return on Invested Capital (NOPAT / Invested Capital) and the Weighted Average Cost of Capital.",
            "whyUsed": "The definitive test of economic value creation. If ROIC > WACC, growth creates wealth; if ROIC < WACC, growth destroys shareholder value.",
            "example": "Quality Paints generating ROIC above WACC, but destroying value by investing cash in low-return financial assets.",
            "courseContext": "Found in Module 6 and Module 10."
        },
        {
            "term": "Slump Sale (Partial Sell-off)",
            "category": "Corporate Restructuring",
            "definition": "The transfer of one or more business undertakings for a lump-sum cash consideration without individual values being assigned to specific assets and liabilities.",
            "whyUsed": "Simplifies asset disposal, raises rapid cash to retire expensive corporate debt, and streamlines corporate focus.",
            "example": "Selling an underperforming fertilizer division to focus entirely on specialty chemicals.",
            "courseContext": "Found in Module 1 and Module 4."
        },
        {
            "term": "Special Purpose Vehicle (SPV)",
            "category": "Project Finance",
            "definition": "A legally independent corporate entity created solely to execute a specific project or hold specific assets, ring-fenced from parent liabilities.",
            "whyUsed": "Isolates project risk, facilitates non-recourse debt financing, and establishes clear contractual cash waterfalls.",
            "example": "Excel Home Appliances housing its solar power asset in an independent 100% SPV.",
            "courseContext": "Found in Module 5, Module 8, and Case 5."
        },
        {
            "term": "Sum-of-the-Parts (SOTP) Valuation",
            "category": "Corporate Valuation",
            "definition": "A valuation methodology that calculates the intrinsic equity value of each individual division, subsidiary, and joint venture separately and aggregates them.",
            "whyUsed": "Prevents diversified multi-business firms from being undervalued by a single generic P/E multiple or inappropriate consolidated WACC.",
            "example": "Valuing Excel Home Appliances by summing core manufacturing (Rs. 176.89/sh) with non-core subsidiaries (Rs. 46.85/sh) = Rs. 223.74/sh.",
            "courseContext": "Found in Module 3 and Case 5."
        },
        {
            "term": "Tag-Along Rights (Co-Sale)",
            "category": "Deal Structuring",
            "definition": "A contractual right allowing minority investors to participate in a share sale initiated by majority founders on the same pricing terms and conditions.",
            "whyUsed": "Prevents founders from selling their control stake to a hostile buyer at a premium while leaving minority investors stranded in an illiquid company.",
            "example": "If the founder sells 30% of their equity, the PE investor has the right to tag along pro-rata.",
            "courseContext": "Found in Module 11 and Sample Term Sheet."
        },
        {
            "term": "Takeover Vulnerability",
            "category": "M&A Strategy",
            "definition": "The likelihood that a firm becomes the target of a hostile or opportunistic acquisition because its market stock price trades below its intrinsic asset value due to bad management.",
            "whyUsed": "Signals an arbitrage opportunity for corporate raiders and strategic competitors to buy cheap and unlock trapped value.",
            "example": "Quality Paints trading at pre-2015 stock prices despite doubled revenues, making it an ideal acquisition target.",
            "courseContext": "Found in Module 1 and Case 7."
        },
        {
            "term": "Trust and Retention Account (TRA / Escrow)",
            "category": "Project Finance",
            "definition": "A legally binding bank escrow account mechanism that captures 100% of project revenues and disperses funds strictly according to a pre-agreed priority cash waterfall.",
            "whyUsed": "Ensures that project cash cannot be siphoned by promoters before statutory taxes, operational expenses, and debt service are fully satisfied.",
            "example": "Toll road revenues flowing directly into a bank TRA account to guarantee 8-year debt amortization.",
            "courseContext": "Found in Module 8 and Case 3."
        },
        {
            "term": "Yield Curve Inversion Spread",
            "category": "Macroeconomics",
            "definition": "The yield difference between 10-year benchmark government bonds and 2-year Treasury notes (or 3-month bills). A negative spread indicates yield inversion.",
            "whyUsed": "Warns corporate CFOs and PE sponsors to lock in long-term fixed-rate debt, cut high-risk cyclical exposures, and acquire defensive targets with stable cash flows.",
            "example": "US 10-Year yield trading 50 bps below 2-Year yield prior to recessions.",
            "courseContext": "Found in Module 9 and Case 1."
        }
    ]

