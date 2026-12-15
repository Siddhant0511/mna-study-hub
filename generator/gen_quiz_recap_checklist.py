# generator/gen_quiz_recap_checklist.py
# -*- coding: utf-8 -*-

def get_revision_recap():
    return [
        {
            "id": "recap_1",
            "title": "Corporate Restructuring: Expansion vs Contraction",
            "points": [
                "Corporate restructuring encompasses Expansion (M&A, Takeovers, Plant purchases), Contraction (Slump Sales, Spinoffs, Split-ups, Carve-outs), and Capital/Ownership restructuring (LBOs, Going Private, Privatisation).",
                "Synergy drives expansion: Value(A+B) > Value(A) + Value(B), represented as 2 + 2 = 5.",
                "Anergy drives contraction: In conglomerates, an underperforming unit drags down total value; divesting it unlocks hidden worth, represented as 5 - 3 = 3.",
                "Spinoff vs Carve-out: A Spinoff gives shares to existing shareholders and raises zero cash for the parent. A Carve-out sells shares in an IPO/strategic sale to new investors, generating direct cash proceeds while retaining parent control."
            ]
        },
        {
            "id": "recap_2",
            "title": "Corporate Valuation & SOTP Cheat Sheet",
            "points": [
                "Enterprise Value (EV) belongs to all capital providers. Equity Value belongs strictly to common shareholders after adjusting for Net Debt.",
                "Always calculate FCFF as: EBIT*(1 - Tax) + Depreciation - CapEx - Delta Working Capital.",
                "Constant Growth Terminal Value: FCFF_n*(1 + g) / (WACC - g). Ensure WACC > g, otherwise the formula mathematically breaks down.",
                "In Sum of the Parts (SOTP), value each subsidiary, associate, and joint venture net of its own external debt liabilities before multiplying by the parent ownership percentage. Never double-deduct subsidiary debt from parent equity!"
            ]
        },
        {
            "id": "recap_3",
            "title": "Leveraged Buyouts (LBOs) & Multiple Arbitrage",
            "points": [
                "LBO Maxim: 'Debt spurs management to perform, whereas equity lulls management to relax and take things easy.'",
                "Value Creation Levers: (1) Cash sweep debt paydown, (2) EBITDA growth, (3) Multiple expansion, (4) Interest tax shields.",
                "Buildup LBO: Buy a large platform at e.g. 5.0x EBITDA, acquire small fragmented add-ons at 3.0x EBITDA with 100% debt, and exit the unified firm at 6.0x EBITDA. The multiple arbitrage expands sponsor equity IRR without requiring additional equity checks.",
                "Cash Sweep Mechanics: Principal Repaid = Net Income + Depreciation - CapEx. If EFCF is $0, all cash is applied to senior loan reduction."
            ]
        },
        {
            "id": "recap_4",
            "title": "Project Finance vs Corporate Finance",
            "points": [
                "Corporate Finance = Full balance sheet recourse to parent; cash is mobile across projects; debt consumes parent corporate borrowing capacity.",
                "Project Finance = Non-recourse debt housed in a bankruptcy-remote Special Purpose Vehicle (SPV); lenders look solely to project cash flows; cash is ring-fenced in a Trust & Retention Account (TRA) escrow waterfall.",
                "Financial Leverage Effect: In an infrastructure asset earning 19.56% Project IRR, financing with 70% debt at 14% magnifies the Sponsor Equity IRR to 29.72%!",
                "Essential Concession Protections: Minimum Revenue Guarantee (MRG), annual inflation-indexed toll escalations, and non-compete bypass clauses."
            ]
        },
        {
            "id": "recap_5",
            "title": "Yield Curves & Macroeconomic Strategy",
            "points": [
                "Upward Sloping Yield Curve = Economic expansion. Target cyclical companies with underutilized capacity; finance with short-term/floating debt and equity.",
                "Flat Yield Curve = Transition/uncertainty. Target non-cyclical defensive companies with recurring cash flows (healthcare, staples, utilities); finance with medium-term debt.",
                "Inverted Yield Curve = Impending recession. Target recession-resilient firms whose stock prices have over-corrected; lock in long-term fixed-rate debt.",
                "Negative Interest Rates: Designed to penalize cash hoarding and spur capex, but subject to diminishing returns once rates fall below 1% (Liquidity Trap)."
            ]
        },
        {
            "id": "recap_6",
            "title": "5-Factor DuPont ROE Diagnostic",
            "points": [
                "ROE = Tax Efficiency (PAT/PBT) * Interest Burden (PBT/EBIT) * Operating Margin (EBIT/Sales) * Asset Turnover (Sales/Assets) * Equity Multiplier (Assets/Equity).",
                "A rising ROE is NOT always positive: If ROE rises only because Equity Multiplier increases while Interest Burden collapses, financial risk has spiked dangerously.",
                "Capital Hoarding Diagnostic: Compare the CAGR of Net Fixed Assets against the CAGR of Non-Core Financial Investments. Hoarding liquid assets in a booming industry destroys shareholder value and invites hostile takeovers."
            ]
        },
        {
            "id": "recap_7",
            "title": "Deal Structuring & Term Sheet Golden Rules",
            "points": [
                "VC Method: Target Terminal Wealth = Investment * (1 + Target IRR)^n. Required Stake % = Terminal Wealth / Forecast Harvest Equity Value.",
                "Post-Money = Investment / Stake %; Pre-Money = Post-Money - Investment.",
                "Affirmative Rights grant veto power to minority investors over mergers, asset sales, capex over budget by >5%, and business plan changes.",
                "Anti-Dilution: Broad-Based Weighted Average adjusts conversion price via CP2 = CP1 * (A + B) / (A + C). Full ratchet completely resets price to the new round.",
                "Default Put Option: Obligates promoters to buy back investor shares at an agreed guaranteed IRR (e.g. 20%) upon covenant breach or failure to exit."
            ]
        },
        {
            "id": "recap_8",
            "title": "Top 10 Exam Mistakes to Avoid",
            "points": [
                "1. DO NOT invert the Share Swap Ratio: Swap Ratio = Target Price / Acquirer Price. (If Target is $10 and Acquirer is $20, ratio is 0.50, meaning 1 Acquirer share for 2 Target shares).",
                "2. DO NOT use Book Value for swap ratios when DCF cash flows are provided. Book values ignore future earnings.",
                "3. In Project IRR, NEVER subtract interest or debt principal repayments. Project IRR evaluates the asset 100% unlevered.",
                "4. In Equity IRR, ALWAYS subtract debt interest before taxes and subtract debt principal repayments from cash flows.",
                "5. In Underwriter Devolvement, ALWAYS allocate direct unmarked subscriptions in the ratio of Gross Underwriting Commitments, NOT marked subscriptions received.",
                "6. In SOTP, remember to deduct each subsidiary's debt from its EV before applying the ownership percentage.",
                "7. In LBO debt schedules, calculate interest in Year t on the BEGINNING loan balance (Ending balance of Year t-1), not ending balance.",
                "8. When modeling asset sales in M&A, remember that selling an asset generates cash, but FOREVER reduces future operating EBIT.",
                "9. In Post-Money calculations, do not divide investment by Pre-Money. Post-Money = Investment / Ownership %.",
                "10. FRICTO framework: Always consider Flexibility, Risk, Income, Control, Timing, and Other before declaring 100% debt optimal."
            ]
        }
    ]

def get_quiz_questions():
    return [
        {
            "id": "q1",
            "type": "conceptual",
            "category": "Corporate Restructuring",
            "question": "What is the primary structural difference between a corporate Spinoff and an Equity Carve-out?",
            "options": [
                "A Spinoff generates substantial cash for the parent company, whereas a Carve-out does not.",
                "A Spinoff distributes shares of the newly created entity to existing parent shareholders on a pro-rata basis with zero cash raised, whereas a Carve-out sells shares to external investors, raising cash for the parent while retaining parent control.",
                "In a Spinoff, the parent company is completely liquidated, whereas in a Carve-out, the parent survives.",
                "A Spinoff requires approval from bondholders, whereas an Equity Carve-out only requires board approval."
            ],
            "correctIndex": 1,
            "explanation": "Correct! In a spinoff, shares of the new company are distributed pro-rata to existing parent shareholders; no new shares are sold to the public and no cash is raised. In an equity carve-out, the parent sells a minority stake (e.g. 20%) in an IPO to new investors, generating direct cash proceeds while retaining controlling ownership.",
            "whyOthersWrong": "Option A reverses the cash flow reality. Option C confuses a Spinoff with a Split-up (in a Split-up, the parent dissolves; in a Spinoff, the parent survives). Option D is legally incorrect."
        },
        {
            "id": "q2",
            "type": "numerical",
            "category": "Share Swap Ratio",
            "question": "Acquirer firm A has an intrinsic value of $40 per share with 100M shares outstanding. Target firm T has an intrinsic value of $20 per share with 50M shares outstanding. If the merger is based purely on intrinsic DCF values with zero synergy, what is the fair share swap ratio, and how many new shares will firm A issue?",
            "options": [
                "Swap ratio = 2.0; Firm A issues 100M new shares.",
                "Swap ratio = 0.50; Firm A issues 25M new shares.",
                "Swap ratio = 0.50; Firm A issues 50M new shares.",
                "Swap ratio = 1.0; Firm A issues 50M new shares."
            ],
            "correctIndex": 1,
            "explanation": "Correct! Swap Ratio = Target Price / Acquirer Price = $20 / $40 = 0.50. For every 1 share of Target, Firm A issues 0.50 shares. Total new shares issued = 0.50 * 50M Target shares = 25.0 Million shares.",
            "whyOthersWrong": "Option A mistakenly calculates Acquirer Price / Target Price ($40/$20 = 2.0). Option C incorrectly multiplies the swap ratio by Acquirer shares instead of Target shares. Option D ignores the valuation difference."
        },
        {
            "id": "q3",
            "type": "conceptual",
            "category": "Leveraged Buyouts",
            "question": "Which of the following best encapsulates the 'disciplining role of debt' in Leveraged Buyouts (LBOs)?",
            "options": [
                "High debt lowers the cost of equity by reducing corporate tax burdens.",
                "High debt compels suppliers to provide longer payment terms and discounts.",
                "Contractual debt service eliminates management complacency, forcing managers to eliminate wasteful overhead, optimize working capital, and maximize cash flow.",
                "High debt guarantees an investment-grade credit rating by demonstrating borrowing capacity."
            ],
            "correctIndex": 2,
            "explanation": "Correct! As emphasized in the professor's notes: 'Debt spurs management to perform, whereas equity lulls management to relax and take things easy.' Heavy fixed interest and principal commitments leave zero room for operational slack.",
            "whyOthersWrong": "Option A is wrong because debt increases financial risk, raising the cost of equity. Option B is incorrect; suppliers often tighten credit terms for highly levered firms. Option D is completely false; heavy LBO debt results in sub-investment grade (junk) ratings."
        },
        {
            "id": "q4",
            "type": "numerical",
            "category": "Venture Capital Valuation",
            "question": "A venture capitalist invests $2.0 million today in an early-stage company, requiring a 50% annual return (IRR) over a 5-year investment horizon. If the firm is expected to have an equity value of $27.3 million at Year 5 exit, what percentage equity stake must the VC demand today?",
            "options": [
                "25.0%",
                "40.0%",
                "55.6% (approx 56%)",
                "73.3%"
            ],
            "correctIndex": 2,
            "explanation": "Correct! Terminal Capital Required = $2,000,000 * (1 + 0.50)^5 = $2,000,000 * 7.59375 = $15,187,500. Required Stake % = Terminal Capital Required / Total Harvest Equity Value = $15,187,500 / $27,300,000 = 55.63% (~56%).",
            "whyOthersWrong": "Option A calculates $2M / $8M. Option B calculates a simple interest return. Option D divides $20M by $27.3M."
        },
        {
            "id": "q5",
            "type": "numerical",
            "category": "Venture Capital Valuation",
            "question": "Based on the transaction in Question 4 (VC invests $2.0 million for a 55.63% equity stake), what are the Post-Money and Pre-Money valuations of the company today?",
            "options": [
                "Post-Money = $3.57 million; Pre-Money = $1.57 million.",
                "Post-Money = $5.00 million; Pre-Money = $3.00 million.",
                "Post-Money = $2.00 million; Pre-Money = $0.00 million.",
                "Post-Money = $4.44 million; Pre-Money = $2.44 million."
            ],
            "correctIndex": 0,
            "explanation": "Correct! Post-Money Valuation = Investment / Stake % = $2,000,000 / 0.5563 = $3,571,428 (~$3.57M). Pre-Money Valuation = Post-Money - Investment = $3,571,428 - $2,000,000 = $1,571,428 (~$1.57M).",
            "whyOthersWrong": "Option B and D use arbitrary round numbers. Option C incorrectly assumes zero pre-money value."
        },
        {
            "id": "q6",
            "type": "conceptual",
            "category": "Project Finance",
            "question": "Why does a 70% debt-financed road project yield an Equity IRR of 29.72% when the unlevered Project IRR is only 19.56%?",
            "options": [
                "Because depreciation is added back to equity cash flows twice.",
                "Because positive financial leverage magnifies equity returns: the project earns 19.56% on total capital while debt costs only 14% pre-tax (10.5% post-tax), transferring surplus return to equity.",
                "Because toll rates are guaranteed to increase by 50% every year.",
                "Because the government pays all interest costs during the concession period."
            ],
            "correctIndex": 1,
            "explanation": "Correct! When an asset generates a return on capital (19.56%) that exceeds the after-tax cost of debt (14% * [1 - 0.25] = 10.5%), the excess operating return accrues entirely to the equity holders, generating substantial positive financial leverage.",
            "whyOthersWrong": "Option A is an accounting impossibility. Option C contradicts the case assumptions. Option D is factually untrue in standard commercial concessions."
        },
        {
            "id": "q7",
            "type": "numerical",
            "category": "Capital Markets",
            "question": "An issue of 100,000 shares is underwritten equally by Underwriter X (50,000) and Underwriter Y (50,000). Total valid subscriptions received are 76,500 shares. Marked applications are: X = 27,500; Y = 34,800. Direct unmarked subscriptions received are 14,200. What is the net devolvement obligation for Underwriter X?",
            "options": [
                "8,100 shares",
                "15,400 shares",
                "22,500 shares",
                "23,500 shares"
            ],
            "correctIndex": 1,
            "explanation": "Correct! Direct unmarked applications (14,200) are credited 50:50 based on gross underwriting commitments = 7,100 shares each. Net Devolvement for X = Gross Obligation (50,000) - Marked Applications (27,500) - Allocated Unmarked Applications (7,100) = 15,400 shares!",
            "whyOthersWrong": "Option A is Underwriter Y's devolvement (50,000 - 34,800 - 7,100 = 8,100). Option C forgets to allocate unmarked applications. Option D is the total issue under-subscription (100,000 - 76,500 = 23,500)."
        },
        {
            "id": "q8",
            "type": "conceptual",
            "category": "Financial Analysis",
            "question": "In the 5-Factor DuPont model, an analyst observes that Quality Paints' ROE rose from 13.97% to 20.12%, yet its stock price plummeted. What was the underlying cause revealed by the DuPont decomposition?",
            "options": [
                "Operating profit margins collapsed to zero due to price wars.",
                "The ROE increase was driven solely by financial leverage (Equity Multiplier rose from 1.28 to 1.65), while Interest Burden deteriorated severely and management hoarded cash in low-yield financial investments.",
                "The corporate tax rate increased from 20% to 50%.",
                "Sales turnover tripled due to aggressive retail expansion."
            ],
            "correctIndex": 1,
            "explanation": "Correct! The 5-factor breakdown showed that the ROE surge was an illusion created by taking on massive debt (debt rose 35.5% CAGR, interest surged +315%), lowering the Interest Burden ratio from 0.88 to 0.78, while management misallocated capital into financial investments (38.7% CAGR) rather than core factories.",
            "whyOthersWrong": "Option A is incorrect; operating margins actually held steady. Option C is wrong; tax efficiency remained stable around 71%. Option D is false; asset turnover was stagnant."
        },
        {
            "id": "q9",
            "type": "conceptual",
            "category": "Macroeconomics & Yield Curves",
            "question": "When the yield curve becomes inverted, what is the recommended corporate M&A and financing strategy?",
            "options": [
                "Acquire high-beta cyclical companies with high debt, financed with floating-rate short-term debt.",
                "Halt all corporate acquisitions and invest 100% of corporate cash in speculative commodities.",
                "Target recession-resilient companies with predictable recurring cash flows (e.g. utilities, healthcare) whose valuations have over-corrected, and lock in long-term fixed-rate debt.",
                "Issue high-coupon convertible bonds to fund aggressive greenfield factory construction."
            ],
            "correctIndex": 2,
            "explanation": "Correct! An inverted yield curve warns of an approaching recession. Acquirers should seek defensive targets with steady non-cyclical cash flows and lock in long-term fixed rates before corporate credit spreads blow out.",
            "whyOthersWrong": "Option A is suicidal in a recession. Option B is speculative gambling. Option D misallocates capital into greenfield capacity during an economic downturn."
        },
        {
            "id": "q10",
            "type": "numerical",
            "category": "Corporate Valuation & SOTP",
            "question": "Excel Home Appliances has a standalone core equity value of Rs. 17,689 Cr with 100 Cr shares. It holds a 51% stake in a subsidiary with EV of Rs. 5,000 Cr and Debt of Rs. 1,500 Cr, and a 100% stake in an SPV with EV of Rs. 3,000 Cr and Debt of Rs. 2,100 Cr. What is the value contributed per share by these two investments combined?",
            "options": [
                "Rs. 26.85 per share",
                "Rs. 46.85 per share",
                "Rs. 80.00 per share",
                "Rs. 17.85 per share"
            ],
            "correctIndex": 0,
            "explanation": "Correct! Subsidiary Equity Value = 5,000 - 1,500 = 3,500 Cr; Excel's 51% share = 3,500 * 51% = Rs. 1,785 Cr. SPV Equity Value = 3,000 - 2,100 = 900 Cr; Excel's 100% share = Rs. 900 Cr. Total Value = 1,785 + 900 = Rs. 2,685 Cr. Per share contribution = 2,685 Cr / 100 Cr shares = Rs. 26.85 per share!",
            "whyOthersWrong": "Option B is the total of ALL four non-core investments in Case 5 (including associate and JV). Option C forgets to deduct subsidiary and SPV debt. Option D only includes the subsidiary."
        },
        {
            "id": "q11",
            "type": "conceptual",
            "category": "Deal Structuring & Term Sheets",
            "question": "What is the key difference between Broad-Based Weighted Average Anti-Dilution and Full Ratchet Anti-Dilution?",
            "options": [
                "Full Ratchet adjusts the conversion price based on the relative size of the down round, whereas Weighted Average cuts it immediately to zero.",
                "Full Ratchet resets the investor's conversion price completely down to the new lower price regardless of how few shares were issued, whereas Weighted Average reprices proportionally based on the number and price of new shares issued.",
                "Weighted Average is only available to debt lenders, while Full Ratchet is for common equity.",
                "There is no difference; they are legally identical terms."
            ],
            "correctIndex": 1,
            "explanation": "Correct! Full Ratchet is severe and punitive to founders: if even a single share is issued at $1, an investor who entered at $10 has their conversion price slashed to $1. Broad-Based Weighted Average cushions the adjustment based on the relative dilution of the new capital.",
            "whyOthersWrong": "Option A reverses the definitions. Option C and D are completely incorrect."
        },
        {
            "id": "q12",
            "type": "numerical",
            "category": "Leveraged Buyouts",
            "question": "In a Buildup LBO, Platform PGM has Year 5 EBITDA of $161.05M, and Add-on Centex has Year 5 EBITDA of $19.33M. If the combined company is exited at a multiple of 6.0x EBITDA and has $292.53M in ending debt, what is the combined ending equity value?",
            "options": [
                "$715.38 million",
                "$789.74 million",
                "$966.31 million",
                "$1,082.26 million"
            ],
            "correctIndex": 1,
            "explanation": "Correct! Combined Year 5 EBITDA = 161.05M + 19.33M = $180.38M. Combined Firm Value = 6.0 * $180.38M = $1,082.26M. Ending Equity Value = Firm Value ($1,082.26M) - Remaining Debt ($292.53M) = $789.74 Million!",
            "whyOthersWrong": "Option A is the ending equity of PGM standalone without Centex ($715.38M). Option C is PGM standalone firm value. Option D is combined firm value before deducting ending debt."
        },
        {
            "id": "q13",
            "type": "conceptual",
            "category": "Cross-Border M&A",
            "question": "How did Repsol financially justify offering $44.78 per share for Argentine national oil company YPF when YPF's standalone DCF valuation was only $8.39 per share?",
            "options": [
                "By assuming oil prices would quadruple within 6 months.",
                "By borrowing 100% of the funds from the Spanish government without interest.",
                "By rigorously modeling and quantifying $11.1 billion in net synergies ($31.45 per share) across cost reductions, capex rationalization, asset divestitures, and tax shields, bringing true intrinsic value to $39.84 per share.",
                "By acquiring YPF through an unlisted shell company to bypass international accounting standards."
            ],
            "correctIndex": 2,
            "explanation": "Correct! Repsol's financial advisors quantified $11.101 billion in present value of synergies: $5.21B cost cuts, $3.75B capex savings, $1.92B asset sales, and $651M goodwill tax shield. Adding $31.45 in synergy per share to the $8.39 standalone value proved YPF was worth $39.84 to Repsol.",
            "whyOthersWrong": "Options A, B, and D are factually and historically incorrect."
        },
        {
            "id": "q14",
            "type": "numerical",
            "category": "Divestitures & LBOs",
            "question": "In the Wavell Corporation Management Buyout, an insurance company provides $100,000 in equity co-investment with an agreed buyout provision after 5 years yielding 40% per annum. What is the mandatory repurchase price Wavell must pay at Year 5?",
            "options": [
                "$300,000",
                "$537,824",
                "$700,000",
                "$1,000,000"
            ],
            "correctIndex": 1,
            "explanation": "Correct! Future Value = Initial Investment * (1 + Annual Yield)^n = $100,000 * (1 + 0.40)^5 = $100,000 * 5.37824 = $537,824.00.",
            "whyOthersWrong": "Option A calculates simple interest ($100k + 5 * $40k = $300k). Options C and D are arbitrary figures."
        },
        {
            "id": "q15",
            "type": "conceptual",
            "category": "Healthcare Analysis",
            "question": "In a hospital financial valuation, why is a secular reduction in Average Length of Stay (ALOS) from 5.5 days to 4.5 days considered highly value-accretive?",
            "options": [
                "Because doctors can be paid 20% lower salaries.",
                "Because shorter ALOS increases bed turnover velocity, allowing the hospital to admit more high-margin surgical inpatients per bed per year without incurring heavy capex to build new physical bed capacity.",
                "Because patients pay a flat admission fee regardless of stay duration.",
                "Because hospitals receive government subsidies for discharging patients early."
            ],
            "correctIndex": 1,
            "explanation": "Correct! Bed capacity is fixed. If ALOS decreases from 5.5 to 4.5 days, each bed can accommodate ~81 patients per year instead of ~66 patients (+22% capacity increase). In super-specialty surgery, the bulk of revenue is billed in the first 48 hours.",
            "whyOthersWrong": "Options A, C, and D reflect incorrect clinical and healthcare business practices."
        }
    ]

def get_source_audit_checklist():
    return [
        {"filename": "Corporate restructuring overviewn (5).ppt / .pptx", "type": "Theory Notes", "status": "Covered 100%", "mappedTo": "Module 1, 2, 3, 4, 5"},
        {"filename": "Economic and Industry analysis.pptx", "type": "Theory Notes", "status": "Covered 100%", "mappedTo": "Module 6 (EIC Framework)"},
        {"filename": "EIC - Health care - Example - Hospital Revenue analysis.pptx", "type": "Theory Notes", "status": "Covered 100%", "mappedTo": "Module 6 (Healthcare & Hospital Valuation)"},
        {"filename": "Financial Institutions as Participantsn.pptx", "type": "Theory Notes", "status": "Covered 100%", "mappedTo": "Module 7 (Financial Institutions)"},
        {"filename": "Project Financing by Project.docx", "type": "Theory Notes", "status": "Covered 100%", "mappedTo": "Module 8 (Project Finance)"},
        {"filename": "Structure in Corporate Finance - recourse (1).docx", "type": "Theory Notes", "status": "Covered 100%", "mappedTo": "Module 8 (Recourse vs Non-Recourse)"},
        {"filename": "Yield curve acquisition and financing.pptx", "type": "Theory Notes", "status": "Covered 100%", "mappedTo": "Module 9 (Yield Curves & M&A)"},
        {"filename": "Yield curve movement and negative interest ratesnw.docx", "type": "Theory Notes", "status": "Covered 100%", "mappedTo": "Module 9 (Negative Interest Rates)"},
        {"filename": "Analysis some areas.docx", "type": "Theory Notes", "status": "Covered 100%", "mappedTo": "Module 10 (Risk, Leverage & DuPont)"},
        {"filename": "Sample term sheet.pdf (8 Pages)", "type": "Theory Notes", "status": "Covered 100%", "mappedTo": "Module 11 (Deal Structuring & Term Sheets)"},
        {"filename": "ELON MUSK’S TWITTER DEAL LBO.pdf", "type": "HBS Landmark Case", "status": "Covered 100%", "mappedTo": "Module 12.1 (Twitter LBO)"},
        {"filename": "PALAMON CAPITAL PARTNERS TEAMSYSTEM.pdf", "type": "HBS Landmark Case", "status": "Covered 100%", "mappedTo": "Module 12.2 (Palamon TeamSystem)"},
        {"filename": "POWER FINANCE CORPORATION SYNERGIES.pdf", "type": "HBS Landmark Case", "status": "Covered 100%", "mappedTo": "Module 12.3 (PFC & REC Synergies)"},
        {"filename": "STRUCTURING REPSOL’S ACQUISITION OF YPF.pdf", "type": "HBS Landmark Case", "status": "Covered 100%", "mappedTo": "Module 12.4 & Case 8"},
        {"filename": "M&A Project Guidelinesn.docx", "type": "Course Framework", "status": "Covered 100%", "mappedTo": "Module 13 (M&A Project Guidelines)"},
        {"filename": "ABC XYZ Merger.docx", "type": "Case Study Text", "status": "Covered 100%", "mappedTo": "Case 1 (ABC-XYZ Share Swap)"},
        {"filename": "ABC XYZ Share swap calculation.xlsx", "type": "Excel Solution", "status": "Covered 100%", "mappedTo": "Case 1 (Full mathematical derivation)"},
        {"filename": "ABC XYZ Share swap.xlsx", "type": "Excel Template", "status": "Covered 100%", "mappedTo": "Case 1 (Input audit)"},
        {"filename": "BUILDUP LBO CENTEX (2).docx", "type": "Case Study Text", "status": "Covered 100%", "mappedTo": "Case 2 (Centex Buildup LBO)"},
        {"filename": "BuildUP LBO with Platform and Add on Company.xls", "type": "Excel Solution (5 Sheets)", "status": "Covered 100%", "mappedTo": "Case 2 (All 5 sheets modeled)"},
        {"filename": "Case let Purchase of an existing road assetn.docx", "type": "Case Study Text", "status": "Covered 100%", "mappedTo": "Case 3 (Road Asset Concession)"},
        {"filename": "Equity IRR for the road asset.xls", "type": "Excel Solution (2 Sheets)", "status": "Covered 100%", "mappedTo": "Case 3 (Amortization & Equity IRR)"},
        {"filename": "Project IRR of a road asset comp (2).xls", "type": "Excel Solution", "status": "Covered 100%", "mappedTo": "Case 3 (Project IRR model)"},
        {"filename": "Devolvement Probsn.doc / .docx", "type": "Case Study & Solution", "status": "Covered 100%", "mappedTo": "Case 4 (Underwriter Devolvement)"},
        {"filename": "Excel Electronic appliances stand alone and consolidatednw.docx", "type": "Case Study Text", "status": "Covered 100%", "mappedTo": "Case 5 (Excel Appliances)"},
        {"filename": "Excel home appliances stand alone valuation with stock price.xlsx", "type": "Excel Solution", "status": "Covered 100%", "mappedTo": "Case 5 (7-Year DCF & SOTP)"},
        {"filename": "LBO PMG Purchase (1).doc / .docx", "type": "Case Study Text", "status": "Covered 100%", "mappedTo": "Case 6 (LBO PMG Purchase)"},
        {"filename": "LBO Valuation PGM with alternate options (1).xls", "type": "Excel Solution (2 Sheets)", "status": "Covered 100%", "mappedTo": "Case 6 (Levered vs Unlevered)"},
        {"filename": "Quality paints target of acquisition.docx", "type": "Case Study Text", "status": "Covered 100%", "mappedTo": "Case 7 (Quality Paints Target)"},
        {"filename": "Quality analysis with comments.xlsx", "type": "Excel Solution (2 Sheets)", "status": "Covered 100%", "mappedTo": "Case 7 (Comments & 5-Factor DuPont)"},
        {"filename": "Quality Paints template .xlsx", "type": "Excel Template", "status": "Covered 100%", "mappedTo": "Case 7 (Input verification)"},
        {"filename": "Repsol YPF Independent valuation without synergy (1).xlsx", "type": "Excel Solution (3 Sheets)", "status": "Covered 100%", "mappedTo": "Case 8 (Standalone DCF)"},
        {"filename": "Repsol YPF Acquisition with synergy.xlsx", "type": "Excel Solution (4 Sheets)", "status": "Covered 100%", "mappedTo": "Case 8 (Synergy DCF & Balance Sheet)"},
        {"filename": "Structuring a Deal Venture Capital valuation and stake dilution.doc / .docx", "type": "Case Study & Solution", "status": "Covered 100%", "mappedTo": "Case 9 (Futura.com VC Deal)"},
        {"filename": "Wavell (1).doc / .docx", "type": "Case Study & Solution", "status": "Covered 100%", "mappedTo": "Case 10 (Wavell Glassware MBO)"}
    ]

