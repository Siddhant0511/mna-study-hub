# generator/build_all.py
# -*- coding: utf-8 -*-
import json
import os
import sys

from gen_theory import get_theory_modules
from gen_cases import get_cases
from gen_glossary_formulas import get_theory_in_practice, get_formula_book, get_glossary_terms
from gen_quiz_recap_checklist import get_revision_recap, get_quiz_questions, get_source_audit_checklist

def build():
    print("Building complete course dataset...")
    
    course_overview = {
        "title": "Corporate Restructuring, Mergers & Acquisitions",
        "code": "M&A Masterclass",
        "institution": "Advanced Corporate Finance & Restructuring Curriculum",
        "description": "A comprehensive, interactive, master's-level learning platform covering corporate expansion, corporate contraction, leveraged buyouts, project financing, deal structuring, valuation modeling, and real-world case studies.",
        "stats": {
            "theoryModules": 13,
            "caseStudies": 10,
            "interactiveCalculators": 10,
            "formulas": 19,
            "glossaryTerms": 36,
            "quizQuestions": 15,
            "sourceFilesAudited": 35
        },
        "learningObjectives": [
            "Master the strategic drivers of corporate combinations, economies of scale/scope, and the 2+2=5 synergy principle.",
            "Understand contraction mechanisms: slump sales, demergers (spinoffs vs split-ups), and equity carve-outs governed by the 5-3=3 anergy principle.",
            "Conduct standalone and consolidated Sum-of-the-Parts (SOTP) discounted cash flow valuations.",
            "Structure and model Leveraged Buyouts (LBOs), 100% cash sweep de-leveraging, interest tax shields, and Buildup LBO multiple arbitrage.",
            "Distinguish between full-recourse Corporate Financing and non-recourse Project Financing SPV cash waterfalls.",
            "Diagnose macroeconomic yield curve movements (Normal, Flat, Inverted) and negative interest rates to design acquisition and debt financing strategies.",
            "Perform advanced 5-factor DuPont ROE autopsies to uncover operational vs financial leverage and identify takeover targets.",
            "Navigate complex venture capital and private equity term sheets: CCPS, pre/post-money valuation, affirmative veto rights, tag/drag rights, anti-dilution, and default put options.",
            "Solve real-world financial models from Excel spreadsheets down to the exact decimal point."
        ]
    }
    
    data = {
        "courseOverview": course_overview,
        "theoryModules": get_theory_modules(),
        "caseStudies": get_cases(),
        "theoryInPractice": get_theory_in_practice(),
        "formulaBook": get_formula_book(),
        "glossaryTerms": get_glossary_terms(),
        "revisionRecap": get_revision_recap(),
        "quizQuestions": get_quiz_questions(),
        "sourceChecklist": get_source_audit_checklist()
    }
    
    os.makedirs("js", exist_ok=True)
    out_path = os.path.join("js", "data.js")
    
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("// Complete M&A Course Data Bundle\n")
        f.write("const COURSE_DATA = ")
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write(";\n")
        
    print(f"Successfully generated {out_path} ({os.path.getsize(out_path):,} bytes)!")

if __name__ == "__main__":
    build()

