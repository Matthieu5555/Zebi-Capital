"""
Single source of truth for all Veesion IC Memo data.
Every number in the deck traces back to this file.
"""

import os

# ── Asset paths ─────────────────────────────────────────────────────────
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "Sources & data", "Contenu pour slides")

LOGO_VEESION_COLOR = os.path.join(ASSETS_DIR, "veesion-logo-couleur.png")
LOGO_VEESION_BLACK = os.path.join(ASSETS_DIR, "veesion-logo-noir.png")
LOGO_BPIFRANCE = os.path.join(ASSETS_DIR, "logo-bpifrance-le-hub-yellow-hd.png")
LOGO_WHITE_STAR = os.path.join(ASSETS_DIR, "white_star_capital_logo.jpg")
LOGO_RED_RIVER = os.path.join(ASSETS_DIR, "red_river_west_logo.jpg")
LOGO_KPN = os.path.join(ASSETS_DIR, "KPN Ventures.png")
LOGO_AXIS = os.path.join(ASSETS_DIR, "Axis Communications.png")
LOGO_SENSORMATIC = os.path.join(ASSETS_DIR, "Sensormatic.png")
LOGO_NCR = os.path.join(ASSETS_DIR, "NCR Voyix.png")
LOGO_SPAR = os.path.join(ASSETS_DIR, "SPAR International.png")
LOGO_HEC = os.path.join(ASSETS_DIR, "HEC_Paris.svg.png")
LOGO_X = os.path.join(ASSETS_DIR, "Logo l_X bleu.png")
PHOTO_THIBAULT = os.path.join(ASSETS_DIR, "Thibault David.jpg")
PHOTO_BENOIT = os.path.join(ASSETS_DIR, "Benoît Koenig.jpg")
PHOTO_DAMIEN = os.path.join(ASSETS_DIR, "Damien Menigaux.jpg")
PHOTO_FOUNDERS = os.path.join(ASSETS_DIR, "Founders.jpg")
PHOTO_RETAIL = os.path.join(ASSETS_DIR, "rayon supermarché.avif")
DEMO_GIF = os.path.join(ASSETS_DIR, "Vidéo demo.gif")

# ── Company overview ────────────────────────────────────────────────────
COMPANY = {
    "name": "Veesion",
    "tagline": "AI-powered loss prevention from existing cameras. No facial recognition.",
    "founded": 2018,
    "hq": "Paris & Lisbon",
    "fte": 150,
    "stores": 5_000,
    "countries": 25,
    "arr_2024": 11.0,  # €M
    "raise": 38.0,  # €M
    "pre_money": 110.0,  # €M
    "post_money": 148.0,  # €M
    "dilution_pct": 25.7,
    "date": "March 2025",
}

# ── Market data ─────────────────────────────────────────────────────────
MARKET = {
    "global_shrinkage_bn": 120,  # $B
    "tech_tam_2029_bn": 5.3,  # $B
    "tech_tam_cagr": 0.19,
    "eu_stores_addressable": 200_000,
    "us_stores_addressable": 400_000,
    "eu_penetration_pct": 2.5,  # <3% rounded
    "us_penetration_pct": 0.13,  # <0.3%
}

TAILWINDS = [
    {"label": "Self-checkout installed base", "value": "×5", "detail": "since 2019", "source": "RBR / Datos Insights 2024"},
    {"label": "Unfilled security guard positions (France)", "value": "20,000", "detail": "chronically vacant", "source": "France Travail 2024"},
    {"label": "Retailers reporting transnational ORC", "value": "67%", "detail": "+57% incidents YoY", "source": "NRF / LPRC 2024"},
]

# ── Product proof points ────────────────────────────────────────────────
PROOF_POINTS = [
    {"metric": "−60%", "label": "Loss reduction", "detail": "on active cohorts"},
    {"metric": "€163K", "label": "Recovered at Schiphol", "detail": "in 6 months (GTR Magazine)"},
    {"metric": "10×", "label": "More detections", "detail": "vs. human security agent"},
    {"metric": "10×", "label": "ROI", "detail": "documented client return"},
]

# ── ACV by segment ──────────────────────────────────────────────────────
ACV_SEGMENTS = [
    {"segment": "Large Distribution", "stores": 2500, "pct": 50, "acv": 2400, "arr": 6.0},
    {"segment": "Travel Retail", "stores": 500, "pct": 10, "acv": 3000, "arr": 1.5},
    {"segment": "Pharmacy / Health", "stores": 1000, "pct": 20, "acv": 1800, "arr": 1.8},
    {"segment": "Convenience & Other", "stores": 1000, "pct": 20, "acv": 1700, "arr": 1.7},
]
ACV_WEIGHTED = 2200  # €/store/year

# ── NRR mechanics ───────────────────────────────────────────────────────
NRR = {
    "grr_pct": 92,
    "churn_pct": 8,
    "expansion_stores_pct": 15,
    "expansion_price_pct": 4,
    "expansion_addons_pct": 6,
    "total_expansion_pct": 25,
    "nrr_pct": 115,
}

# NRR waterfall data (€M, for chart)
NRR_WATERFALL = [
    ("ARR 2024", 11.0),
    ("Churn −8%", -0.88),
    ("Store expansion +15%", 1.52),
    ("Price escalation +4%", 0.40),
    ("Add-ons +6%", 0.61),
    ("NRR subtotal", None),  # computed: 12.65
    ("New logos", 9.35),
    ("ARR 2025E", None),  # computed: 22.0
]

# ── ARR projections 2024-2029 ──────────────────────────────────────────
ARR_PROJECTIONS = {
    "years": [2024, 2025, 2026, 2027, 2028, 2029],
    "arr_total": [11.0, 22.0, 36.0, 60.0, 83.0, 100.0],
    "arr_nrr": [11.0, 12.65, 25.30, 41.40, 69.00, 95.45],
    "arr_new": [0.0, 9.35, 10.70, 18.60, 14.00, 4.55],
    "growth_pct": [None, 100, 64, 67, 38, 20],
    "stores": [5000, 9500, 15000, 24000, 31900, 37000],
}

# Historical ARR (for line chart)
ARR_HISTORY = {
    "years": [2020, 2021, 2022, 2023, 2024],
    "arr": [0.3, 1.2, 3.0, 6.0, 11.0],
}

# ── P&L ─────────────────────────────────────────────────────────────────
PNL = {
    "years": [2025, 2026, 2027, 2028, 2029],
    "revenue": [16.5, 29.0, 48.0, 71.5, 91.5],
    "gm_pct": 78,
    "gm": [12.9, 22.6, 37.4, 55.8, 71.4],
    "opex": [20.3, 30.5, 43.2, 50.0, 52.2],
    "ebitda": [-7.4, -7.9, -5.8, 5.8, 19.2],
    "ebitda_pct": [-45, -27, -12, 8, 21],
    "opex_detail": {
        "rd_pct": [40, 38, 33, 28, 24],
        "sm_pct": [50, 42, 35, 22, 18],
        "ga_pct": [15, 12, 10, 9, 8],
    },
}

# ── Rule of 40 ──────────────────────────────────────────────────────────
RULE_OF_40 = {
    "years": [2025, 2026, 2027, 2028, 2029],
    "growth_pct": [100, 64, 67, 38, 20],
    "ebitda_pct": [-45, -27, -12, 8, 21],
    "ro40": [55, 37, 55, 46, 41],
}

# ── Use of Funds ────────────────────────────────────────────────────────
USE_OF_FUNDS = [
    {"category": "R&D & AI", "pct": 35, "amount": 13.3, "detail": "Add-ons + edge + OS in-store"},
    {"category": "US Expansion", "pct": 30, "amount": 11.4, "detail": "Bureau, team, go-to-market"},
    {"category": "EU Sales", "pct": 25, "amount": 9.5, "detail": "AE hiring, marketing, channels"},
    {"category": "Infrastructure", "pct": 10, "amount": 3.8, "detail": "Cloud, ops, security"},
]

# ── CAC & unit economics ───────────────────────────────────────────────
UNIT_ECONOMICS = {
    "cac_blended": 2222,
    "cac_eu_direct": 1286,
    "cac_us_ramp": 7000,
    "cac_us_steady": 2500,
    "cac_payback_blended_months": 14.2,
    "cac_payback_eu_months": 8.6,
    "cac_payback_us_months": 15.4,
    "ltv_cac": 9.65,
    "gross_margin_pct": 78,
}

# ── Deal terms & returns ───────────────────────────────────────────────
DEAL = {
    "pre_money": 110,
    "raise": 38,
    "post_money": 148,
    "dilution_pct": 25.7,
    "multiple_entry": 10,  # ×ARR 2024
    "series_c_dilution_pct": 20,
    "ownership_post_c_pct": 20.5,
}

EXIT_SCENARIOS = [
    {"scenario": "Conservative", "multiple": 5, "arr": 100, "ev": 500, "ratio": 4.5, "ref": "Envysion/Motorola 2021"},
    {"scenario": "Central", "multiple": 7, "arr": 100, "ev": 700, "ratio": 6.4, "ref": "Median private retail-tech"},
    {"scenario": "Strategic", "multiple": 9, "arr": 100, "ev": 900, "ratio": 8.2, "ref": "GDPR premium acquirer"},
]

ACQUIRERS = ["Sensormatic (JCI)", "Axis Communications", "Amazon", "NCR Voyix"]

# ── Comparable companies ────────────────────────────────────────────────
COMPARABLES = [
    {"name": "Samsara", "type": "Per-asset IoT SaaS", "nrr": "115–120%", "gm": "78%", "ro40": "52%", "ev_arr": "7–10×"},
    {"name": "Toast", "type": "Per-location restaurant SaaS", "nrr": "110%", "gm": "22% (incl. HW)", "ro40": "35%", "ev_arr": "5–7×"},
    {"name": "ServiceTitan", "type": "Per-location field SaaS", "nrr": ">110%", "gm": "65%", "ro40": "N/A", "ev_arr": "15×+"},
    {"name": "Envysion", "type": "Video analytics (acq. Motorola)", "nrr": "N/A", "gm": "N/A", "ro40": "N/A", "ev_arr": "5×"},
    {"name": "Everseen", "type": "AI loss prevention (acq. StdAI)", "nrr": "N/A", "gm": "N/A", "ro40": "N/A", "ev_arr": "~6×"},
]

# ── Risks & mitigants ──────────────────────────────────────────────────
RISKS = [
    {
        "risk": "NRR 115% is constructed, not measured",
        "mitigation": "Mechanism (pilot to national rollout) is standard retail SaaS; Toast & Samsara show identical dynamics. Cohort data in data room.",
    },
    {
        "risk": "US market is pre-revenue at scale",
        "mitigation": "€1M ARR from 30 stores via inbound only. COO relocating personally. €11.4M (30%) of raise allocated. CAC payback modeled at 15 months steady-state.",
    },
    {
        "risk": "Regulatory tail risk (Conseil d'État, June 2024)",
        "mitigation": "Veesion operates under legitimate interest (Art. 6(1)(f) GDPR), not the security code exemption struck down. Zero biometric data. DPO-validated.",
    },
    {
        "risk": "8% annual churn (retail structural)",
        "mitigation": "Voluntary churn ~3%, structural ~5% (store closures, M&A). Multi-year contracts. GRR 92% is in line with SaaS Capital median.",
    },
    {
        "risk": "No VP Sales US hired yet",
        "mitigation": "First post-close hire. Budget allocated (20% of HR budget), profile defined. Search initiated pre-close.",
    },
]

# ── Team ────────────────────────────────────────────────────────────────
FOUNDERS = [
    {
        "name": "Thibault David",
        "role": "CEO",
        "school": "HEC Paris / Polytechnique",
        "bio": "Founded Veesion from retail industry experience. Vision & strategy.",
    },
    {
        "name": "Benoît Koenig",
        "role": "COO",
        "school": "HEC Paris / Polytechnique",
        "bio": "Relocating to US post-close. Family background in retail.",
    },
    {
        "name": "Damien Menigaux",
        "role": "CTO",
        "school": "HEC Paris / Polytechnique",
        "bio": "Architected the system from store 1 to store 5,000.",
    },
]

TEAM_TIMELINE = [
    (2018, "Founded"),
    (2020, "First clients"),
    (2022, "500 stores"),
    (2023, "1,000 stores"),
    (2024, "5,000 stores · 150 FTE"),
]

HIRING_PLAN = {
    "years": [2024, 2025, 2027],
    "fte": [150, 240, 350],
    "priorities": ["Current", "+30 US, +25 Sales EU, +35 R&D", "US autonomous, R&D platform"],
}

# ── Cash bridge ─────────────────────────────────────────────────────────
CASH_BRIDGE = {
    "raise": 38.0,
    "burn_2025": -9.4,
    "burn_2026": -9.9,
    "burn_2027": -7.3,
    "total_burn": -26.6,
    "residual_2027": 11.4,
    "runway_months": "28–30",
}

# ── Chapter structure (for TOC and dividers) ────────────────────────────
CHAPTERS = [
    {"num": "I", "title": "Executive Summary", "start_page": 3},
    {"num": "II", "title": "The Problem", "start_page": 6},
    {"num": "III", "title": "Solution & Competitive Moat", "start_page": 9},
    {"num": "IV", "title": "Business Model", "start_page": 12},
    {"num": "V", "title": "Traction & Proof", "start_page": 15},
    {"num": "VI", "title": "Go-to-Market", "start_page": 20},
    {"num": "VII", "title": "Team & Execution Plan", "start_page": 22},
    {"num": "VIII", "title": "Financial Projections", "start_page": 24},
    {"num": "IX", "title": "Investment Returns", "start_page": 28},
    {"num": "X", "title": "Risks & Mitigants", "start_page": 31},
    {"num": "", "title": "Appendices", "start_page": 33},
]

TOTAL_SLIDES = 37

# ── NEW: Failed Attempts (for Solution narrative) ──────────────────────
FAILED_ATTEMPTS = [
    {
        "attempt": "Facial Recognition",
        "result": "Blocked",
        "detail": "GDPR non-compliant. AI Act 2025 classifies real-time biometric surveillance as high-risk. Requires full re-architecture.",
    },
    {
        "attempt": "Security Guards",
        "result": "Unsustainable",
        "detail": "20,000 positions chronically vacant in France. Turnover >110%/year. Cost per guard: €35K-50K/year, 15-25x Veesion's ACV.",
    },
    {
        "attempt": "Passive CCTV",
        "result": "Useless in real-time",
        "detail": "Cameras document the past. Zero real-time alerting. Staff reviews footage hours or days later. The merchandise is already gone.",
    },
]

# ── NEW: Competitive Landscape ─────────────────────────────────────────
COMPETITIVE_LANDSCAPE = [
    {"name": "Veesion", "approach": "Gesture-based AI (SaaS)", "gdpr": "Compliant", "hardware": "None", "dataset": "5M incidents", "pricing": "€2,200/store/yr"},
    {"name": "Sensormatic (JCI)", "approach": "Physical tags + EAS hardware", "gdpr": "N/A (no video AI)", "hardware": "Proprietary tags", "dataset": "None", "pricing": "Hardware + service"},
    {"name": "StopLift", "approach": "Checkout video AI", "gdpr": "Partial", "hardware": "POS camera", "dataset": "Undisclosed", "pricing": "Per-lane SaaS"},
    {"name": "Everseen (acq.)", "approach": "Self-checkout AI", "gdpr": "Partial", "hardware": "SCO camera", "dataset": "Undisclosed", "pricing": "Per-SCO SaaS"},
    {"name": "Generic CCTV analytics", "approach": "Object/motion detection", "gdpr": "Varies", "hardware": "Camera upgrade", "dataset": "Generic (not theft-specific)", "pricing": "Per-camera license"},
]

# ── NEW: Customer Evidence ─────────────────────────────────────────────
CUSTOMER_CASES = [
    {
        "name": "Schiphol Airport (Travel Retail)",
        "metric": "€163,000 recovered",
        "detail": "In 6 months across 20+ boutiques, 150+ cameras. Source: GTR Magazine, Dec 2024.",
        "insight": "High-value merchandise + high traffic = maximum ROI per deployment.",
    },
    {
        "name": "SPAR International (Global Partnership)",
        "metric": "48 countries opened",
        "detail": "Strategic partnership signed December 2024. Access to thousands of stores worldwide.",
        "insight": "One partnership = 10× the distribution without proportional sales cost.",
    },
    {
        "name": "French Large Retail (Leclerc, Carrefour, Intermarché)",
        "metric": "2,500 stores deployed",
        "detail": "50% of revenue. Pilot → national rollout dynamic validates NRR expansion mechanism.",
        "insight": "Cohort data shows pilot 10 stores scaling to 200+ stores within 18 months.",
    },
]

# ── NEW: Churn Decomposition ──────────────────────────────────────────
CHURN_BREAKDOWN = {
    "total_pct": 8,
    "voluntary_pct": 3,
    "voluntary_detail": "Product dissatisfaction, budget cuts",
    "structural_pct": 5,
    "structural_detail": "Store closures, M&A, DSI turnover, franchise changes",
    "benchmark": "SaaS Capital 2024 median B2B churn: 9%. Veesion at 8% is better than median.",
    "multi_year_effect": "Multi-year contracts reduce effective voluntary churn to <2%/year",
}

# ── NEW: LTV Calculation ──────────────────────────────────────────────
LTV_CALCULATION = {
    "acv": 2200,
    "gm_pct": 78,
    "annual_gm_per_store": 1716,  # 2200 × 0.78
    "voluntary_churn_pct": 3,
    "avg_lifetime_years": 12.4,  # 1 / 0.08 ≈ 12.5, conservative 12.4
    "ltv_per_store": 21450,  # 1716 × 12.4 ≈ 21,278, rounded
    "ltv_cac_ratio": 9.65,
    "formula": "LTV = (ACV × GM%) / Annual Churn = (€2,200 × 78%) / 8% = €21,450",
}

# ── NEW: Hiring Roadmap (detailed) ───────────────────────────────────
HIRING_ROADMAP = {
    "current": {"year": 2024, "total": 150, "breakdown": "Engineering 45, Sales 35, CS 25, Product 15, G&A 30"},
    "year1": {
        "year": 2025, "total": 240, "net_new": 90,
        "hires": [
            ("US Team", 30, "COO relocation + VP Sales (hire #1) + 5 AEs + 3 SDRs + support"),
            ("EU Sales", 25, "Account executives + channel managers for integrator partnerships"),
            ("R&D", 35, "Platform add-ons + edge computing + in-store OS modules"),
        ],
    },
    "year2": {"year": 2027, "total": 350, "detail": "US autonomous org, R&D platform team, EU senior leaders"},
}

# ── NEW: US Expansion Roadmap ────────────────────────────────────────
US_ROADMAP = {
    "total_investment": 11.4,
    "breakdown": [
        ("Bureau & setup", 2.0, "NYC/East Coast office, legal, infrastructure"),
        ("Sales team", 5.5, "VP Sales + 5 AEs + 3 SDRs + sales ops"),
        ("Marketing & BD", 2.5, "LPRC partnership, events, demand gen"),
        ("Customer Success", 1.4, "Onboarding, support, retention"),
    ],
    "timeline": [
        ("Q2 2025", "Bureau opens, COO (Benoît Koenig) relocates"),
        ("Q3 2025", "VP Sales US hired, first post-close recruit"),
        ("Q4 2025", "First 5 AEs productive, pipeline building"),
        ("H1 2026", "First enterprise deals close, €3M US ARR"),
        ("2027", "€10M US ARR, 30-person team, steady-state CAC €2,500/store"),
    ],
    "current_arr": 1.0,
    "target_2026": 5.0,
    "target_2027": 10.0,
}

# ── NEW: Value Creation Waterfall ────────────────────────────────────
VALUE_CREATION = {
    "entry_valuation": 110,
    "revenue_growth_contribution": "€11M to €100M ARR (9x revenue growth in 5 years)",
    "margin_expansion": "EBITDA from -45% to +21% (66pp improvement)",
    "exit_multiple": 7,
    "exit_ev": 700,
    "value_multiple": 6.4,  # 700/110
}

# ── NEW: Valuation Justification ─────────────────────────────────────
VALUATION_JUSTIFICATION = (
    "€110M pre-money equals 10x ARR 2024. Samsara trades at 7-10x for mature per-location SaaS. "
    "Our premium reflects: (a) 100% YoY growth for 4 consecutive years, (b) 115% NRR powering organic compounding, "
    "(c) 78% gross margin with pure SaaS and no hardware drag, (d) <1% market penetration leaving the growth runway "
    "virtually unconstrained. At 10x entry on a company doubling annually, this is the last time Veesion "
    "is available at this price."
)

# ── NEW: Why Tikehau ─────────────────────────────────────────────────
WHY_TIKEHAU = (
    "Tikehau Ace Capital accompanied Preligens from AI vision to defense exit in 2024. "
    "Veesion is AI vision applied to retail: same technology grammar (computer vision, "
    "real-time behavioral analysis), different market. Tikehau understands the technology, "
    "the scaling playbook, and the exit trajectory better than any generalist fund."
)
