"""
Veesion Series B — IC Memo Deck Generator (v2 — narrative overhaul)
Produces: output/Veesion_IC_Memo.pptx (37 slides, Tikehau Capital style)

Key principle: every slide EARNS the next one.
Every content slide has a subtitle that bridges to what follows.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml
from lxml.etree import SubElement as LxmlSubElement

import data
import styles as S
import charts

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "Veesion_IC_Memo.pptx")


# ════════════════════════════════════════════════════════════════════════
# HELPERS
# ════════════════════════════════════════════════════════════════════════

def set_slide_bg(slide, color_rgb):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color_rgb

def add_textbox(slide, left, top, width, height, text, font_size=S.BODY_SIZE,
                font_color=S.DARK_TEXT_RGB, bold=False, alignment=PP_ALIGN.LEFT,
                font_name=S.FONT_FAMILY):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = font_size
    p.font.color.rgb = font_color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    p.space_after = Pt(0)
    p.space_before = Pt(0)
    return txBox, tf

def add_para(tf, text, font_size=S.BODY_SIZE, font_color=S.DARK_TEXT_RGB,
             bold=False, alignment=PP_ALIGN.LEFT, space_before=Pt(4)):
    p = tf.add_paragraph()
    p.text = text
    p.font.size = font_size
    p.font.color.rgb = font_color
    p.font.bold = bold
    p.font.name = S.FONT_FAMILY
    p.alignment = alignment
    p.space_before = space_before
    p.space_after = Pt(2)
    return p

def add_footer(slide, page_num):
    add_textbox(slide, S.FOOTER_LEFT, S.FOOTER_TOP, S.FOOTER_WIDTH, S.FOOTER_HEIGHT,
                S.CONFIDENTIAL_TEXT, font_size=S.FOOTER_SIZE, font_color=S.MUTED_TEXT_RGB)
    add_textbox(slide, S.PAGE_NUM_LEFT, S.PAGE_NUM_TOP, S.PAGE_NUM_WIDTH, S.PAGE_NUM_HEIGHT,
                f"{page_num} / {data.TOTAL_SLIDES}", font_size=S.PAGE_NUM_SIZE,
                font_color=S.MUTED_TEXT_RGB, alignment=PP_ALIGN.RIGHT)

def add_accent_line(slide):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, S.ACCENT_LINE_LEFT, S.ACCENT_LINE_TOP,
                                   S.ACCENT_LINE_WIDTH, S.ACCENT_LINE_HEIGHT)
    shape.fill.solid()
    shape.fill.fore_color.rgb = S.ACCENT_BLUE_RGB
    shape.line.fill.background()

def title_slide(slide, title, page_num, subtitle=None):
    """Standard content slide: title + accent line + footer + optional bridge subtitle."""
    add_textbox(slide, S.TITLE_LEFT, S.TITLE_TOP, S.TITLE_WIDTH, S.TITLE_HEIGHT,
                title, font_size=S.TITLE_SIZE, font_color=S.NAVY_RGB, bold=True)
    add_accent_line(slide)
    add_footer(slide, page_num)
    if subtitle:
        add_textbox(slide, S.SUBTITLE_LEFT, S.SUBTITLE_TOP, S.SUBTITLE_WIDTH, Inches(0.4),
                    subtitle, font_size=S.TINY_SIZE, font_color=S.ACCENT_BLUE_RGB, bold=True)

def add_image(slide, path, left, top, width=None, height=None):
    if os.path.exists(path):
        kw = {"left": left, "top": top}
        if width: kw["width"] = width
        if height: kw["height"] = height
        slide.shapes.add_picture(path, **kw)

def make_table(slide, rows, cols, left, top, width, height):
    return slide.shapes.add_table(rows, cols, left, top, width, height).table

def _set_cell_border(cl, color="D1D5DB", width="6350"):
    """Set thin, subtle borders on a cell. width 6350 EMU = 0.5pt."""
    tc = cl._tc
    tcPr = tc.get_or_add_tcPr()
    for edge in ['a:lnL', 'a:lnR', 'a:lnT', 'a:lnB']:
        ln = parse_xml(
            f'<{edge} w="{width}" cap="flat" cmpd="sng" algn="ctr" '
            f'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
            f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill>'
            f'</{edge}>'
        )
        tcPr.append(ln)

def cell(tbl, r, c, text, size=S.SMALL_SIZE, bold=False, bg=None, fc=S.DARK_TEXT_RGB, align=PP_ALIGN.LEFT):
    cl = tbl.cell(r, c)
    cl.text = ""
    cl.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = cl.text_frame.paragraphs[0]
    p.text = str(text)
    p.font.size = size
    p.font.name = S.FONT_FAMILY
    p.font.bold = bold
    p.font.color.rgb = fc
    p.alignment = align
    p.space_before = Pt(2)
    p.space_after = Pt(2)
    _set_cell_border(cl, color="D1D5DB")
    if bg:
        cl.fill.solid()
        cl.fill.fore_color.rgb = bg
    cl.margin_left = Inches(0.08)
    cl.margin_right = Inches(0.08)
    cl.margin_top = Inches(0.04)
    cl.margin_bottom = Inches(0.04)

def new_slide(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])

def center_cards(n, card_w, gap):
    """Return list of x-positions (EMU) that center n cards horizontally on the slide."""
    total = n * card_w + (n - 1) * gap
    x_start = (S.SLIDE_WIDTH - total) / 2
    return [int(x_start + i * (card_w + gap)) for i in range(n)]

def two_panel(chart_ratio=0.55):
    """Return (chart_left, chart_width, panel_left, panel_width) for a standard two-panel layout."""
    usable = S.FULL_CONTENT_WIDTH
    chart_w = int(usable * chart_ratio)
    panel_w = int(usable * (1 - chart_ratio) - S.PANEL_GAP)
    panel_l = S.MARGIN_LEFT + chart_w + S.PANEL_GAP
    return (S.MARGIN_LEFT, chart_w, panel_l, panel_w)

def card(slide, left, top, w, h, value, label, detail=None, value_size=Pt(36)):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = S.LIGHT_GRAY_RGB
    shape.line.fill.background()
    add_textbox(slide, left+Inches(0.1), top+Inches(0.2), w-Inches(0.2), Inches(0.6),
                value, font_size=value_size, font_color=S.NAVY_RGB, bold=True, alignment=PP_ALIGN.CENTER)
    add_textbox(slide, left+Inches(0.1), top+Inches(0.85), w-Inches(0.2), Inches(0.35),
                label, font_size=Pt(13), font_color=S.ACCENT_BLUE_RGB, bold=True, alignment=PP_ALIGN.CENTER)
    if detail:
        add_textbox(slide, left+Inches(0.1), top+Inches(1.2), w-Inches(0.2), Inches(0.3),
                    detail, font_size=S.TINY_SIZE, font_color=S.MUTED_TEXT_RGB, alignment=PP_ALIGN.CENTER)


# ════════════════════════════════════════════════════════════════════════
# SLIDE BUILDERS
# ════════════════════════════════════════════════════════════════════════

def S01_cover(prs):
    slide = new_slide(prs)
    set_slide_bg(slide, S.NAVY_RGB)
    # Center text block: use full content width, centered
    cw = S.FULL_CONTENT_WIDTH
    cl = S.MARGIN_LEFT
    add_textbox(slide, cl, Inches(0.8), cw, Inches(1.2),
                "VEESION", font_size=Pt(64), font_color=S.WHITE_RGB, bold=True, alignment=PP_ALIGN.CENTER)
    add_textbox(slide, cl, Inches(2.1), cw, Inches(0.8),
                "AI-powered loss prevention from existing cameras\nNo facial recognition  ·  No hardware  ·  GDPR compliant",
                font_size=Pt(17), font_color=S.LIGHT_BLUE_RGB, alignment=PP_ALIGN.CENTER)
    # Centered separator line
    line_w = Inches(2.9)
    line_x = int((S.SLIDE_WIDTH - line_w) / 2)
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, line_x, Inches(3.2), line_w, Inches(0.025))
    shape.fill.solid(); shape.fill.fore_color.rgb = S.ACCENT_BLUE_RGB; shape.line.fill.background()
    add_textbox(slide, cl, Inches(3.5), cw, Inches(0.7),
                "Series B  ·  €38M  ·  March 2025", font_size=Pt(26), font_color=S.ACCENT_BLUE_RGB,
                bold=True, alignment=PP_ALIGN.CENTER)
    add_textbox(slide, cl, Inches(4.3), cw, Inches(0.5),
                "€11M ARR    ·    5,000 stores    ·    25 countries    ·    100% YoY ×4",
                font_size=Pt(14), font_color=S.SLATE_RGB, alignment=PP_ALIGN.CENTER)
    # Investor logo cards — centered
    logos = [data.LOGO_WHITE_STAR, data.LOGO_RED_RIVER, data.LOGO_BPIFRANCE, data.LOGO_KPN]
    card_w = Inches(2.0)
    xs = center_cards(len(logos), card_w, Inches(0.5))
    for i, logo in enumerate(logos):
        x = xs[i]
        c = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(5.1), card_w, Inches(0.7))
        c.fill.solid(); c.fill.fore_color.rgb = S.WHITE_RGB; c.line.fill.background()
        add_image(slide, logo, x + Inches(0.25), Inches(5.2), height=Inches(0.5))
    add_textbox(slide, cl, Inches(6.6), cw, Inches(0.3),
                "CONFIDENTIAL — Prepared for Tikehau Ace Capital Investment Committee",
                font_size=S.FOOTER_SIZE, font_color=S.COVER_FOOTER_RGB, alignment=PP_ALIGN.CENTER)

def S02_toc(prs):
    slide = new_slide(prs)
    title_slide(slide, "Table of Contents", 2)
    top = Inches(1.5)
    toc_left = S.MARGIN_LEFT
    toc_width = S.FULL_CONTENT_WIDTH
    pg_width = Inches(1.5)
    title_width = toc_width - pg_width - Inches(0.2)
    pg_left = toc_left + title_width + Inches(0.2)
    for ch in data.CHAPTERS:
        num, ttl, pg = ch["num"], ch["title"], ch["start_page"]
        display = f"{num}.   {ttl}" if num else f"        {ttl}"
        add_textbox(slide, toc_left, top, title_width, Inches(0.38), display,
                    font_size=Pt(15), font_color=S.NAVY_RGB, bold=bool(num))
        add_textbox(slide, pg_left, top, pg_width, Inches(0.38), str(pg),
                    font_size=Pt(15), font_color=S.MUTED_TEXT_RGB, alignment=PP_ALIGN.RIGHT)
        s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, toc_left, top+Inches(0.38), toc_width, Inches(0.005))
        s.fill.solid(); s.fill.fore_color.rgb = S.LIGHT_GRAY_RGB; s.line.fill.background()
        top += Inches(0.48)

def divider(prs, num, title, page):
    slide = new_slide(prs)
    set_slide_bg(slide, S.NAVY_RGB)
    dl = S.MARGIN_LEFT
    if num:
        add_textbox(slide, dl, Inches(2.0), Inches(3.0), Inches(1.5), num,
                    font_size=S.DIVIDER_NUM_SIZE, font_color=S.ACCENT_BLUE_RGB, bold=True)
    lt = Inches(3.6) if num else Inches(3.2)
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, dl, lt, Inches(2.5), Inches(0.03))
    s.fill.solid(); s.fill.fore_color.rgb = S.ACCENT_BLUE_RGB; s.line.fill.background()
    add_textbox(slide, dl, lt+Inches(0.3), S.FULL_CONTENT_WIDTH, Inches(1.0), title,
                font_size=S.DIVIDER_TITLE_SIZE, font_color=S.WHITE_RGB, bold=True)
    add_textbox(slide, S.PAGE_NUM_LEFT, S.FOOTER_TOP, S.PAGE_NUM_WIDTH, S.PAGE_NUM_HEIGHT,
                f"{page} / {data.TOTAL_SLIDES}", font_size=S.PAGE_NUM_SIZE,
                font_color=S.SLATE_RGB, alignment=PP_ALIGN.RIGHT)

# ── Ch I: Executive Summary ───────────────────────────────────────────
def S04_highlights(prs, p):
    slide = new_slide(prs)
    title_slide(slide, "Investment Highlights", p,
                subtitle="Four years of 100% growth. Proven unit economics. A regulatory moat that widens every year.")
    metrics = [
        ("€11M", "ARR 2024", "Recurring, per-store SaaS"),
        ("100%×4", "YoY Growth", "Four consecutive years"),
        ("5,000", "Stores · 25 Countries", "Inbound-driven, no intl office"),
        ("115%", "Net Revenue Retention", "Organic compounding engine"),
        ("78%", "Gross Margin", "Pure SaaS, zero hardware"),
        ("14 mo", "CAC Payback", "9.65× LTV/CAC blended"),
    ]
    card_w = Inches(3.6)
    card_h = Inches(2.2)
    gap = Inches(0.3)
    xs = center_cards(3, card_w, gap)
    for i, (val, lab, det) in enumerate(metrics):
        col, row = i % 3, i // 3
        card(slide, xs[col], Inches(1.6) + row * (card_h + Inches(0.3)),
             card_w, card_h, val, lab, det)

def S05_thesis(prs, p):
    slide = new_slide(prs)
    title_slide(slide, "Investment Thesis: Five Reasons to Invest Now", p,
                subtitle="It starts with a $120B problem that no one has solved.")
    bullets = [
        ("1. Market Timing", "$120B structural problem accelerating. Self-checkout ×5, security labor crisis, organized crime +57%. Tech-addressable market: $5.3B by 2029 (19% CAGR). Veesion at <1% penetration."),
        ("2. Regulatory Moat", "The only gesture-based architecture on the market. GDPR and AI Act compliant by design. Competitors using facial recognition must rebuild from scratch. 5M labeled theft incidents form a non-replicable dataset."),
        ("3. Proven Unit Economics", "78% GM, 115% NRR, 14-month CAC payback, 9.65× LTV/CAC. Per-location expansion identical to Samsara (115% NRR) and Toast (110% NRR)."),
        ("4. Scaling Inflection", "5,000 stores across 25 countries with zero international sales office. €1M US ARR from inbound alone. €38M funds the execution machine to reach 37,000 stores by 2029."),
        ("5. Why Tikehau", data.WHY_TIKEHAU),
    ]
    top = Inches(1.5)
    for title_text, body in bullets:
        _, tf = add_textbox(slide, S.MARGIN_LEFT, top, S.FULL_CONTENT_WIDTH, Inches(0.35),
                            title_text, font_size=Pt(14), font_color=S.NAVY_RGB, bold=True)
        add_para(tf, body, font_size=Pt(11), font_color=S.DARK_TEXT_RGB, space_before=Pt(2))
        top += Inches(0.95)

# ── Ch II: The Problem ────────────────────────────────────────────────
def S07_market_pain(prs, cp, p):
    slide = new_slide(prs)
    title_slide(slide, "$120B Disappears Every Year. Cameras See Everything, Understand Nothing.", p,
                subtitle="The problem is accelerating. Three structural forces are making it worse.")
    cl, cw, pl, pw = two_panel(0.47)
    add_image(slide, cp["donut_tam"], cl, Inches(1.4), width=cw)
    top = Inches(1.6)
    add_textbox(slide, pl, top, pw, Inches(0.4), "The Problem at a Glance",
                font_size=Pt(16), font_color=S.NAVY_RGB, bold=True)
    for val, desc in [("$120B", "lost annually in global retail shrinkage"),
                      ("$5.3B", "tech-addressable market by 2029 (19% CAGR)"),
                      ("<1%", "Veesion's current market penetration"),
                      ("€5B", "shrinkage in France alone")]:
        top += Inches(0.6)
        _, tf = add_textbox(slide, pl, top, pw, Inches(0.35), val,
                            font_size=Pt(20), font_color=S.ACCENT_BLUE_RGB, bold=True)
        add_para(tf, desc, font_size=S.TINY_SIZE, font_color=S.MUTED_TEXT_RGB, space_before=Pt(1))

def S08_tailwinds(prs, cp, p):
    slide = new_slide(prs)
    title_slide(slide, "Three Structural Tailwinds Converge. Unprecedented Demand.", p,
                subtitle="The industry tried to solve this. Every attempt failed.")
    add_image(slide, cp["trends_bars"], S.MARGIN_LEFT, Inches(1.2), width=S.FULL_CONTENT_WIDTH)
    add_textbox(slide, S.MARGIN_LEFT, Inches(5.8), S.FULL_CONTENT_WIDTH, Inches(0.5),
                "These three forces hit retail simultaneously: fewer humans in stores, more organized theft, "
                "and a security workforce that cannot be recruited at any price. The cameras are there, "
                "tens of millions of them worldwide. They just need intelligence.",
                font_size=S.SMALL_SIZE, font_color=S.DARK_TEXT_RGB)

# ── Ch III: Solution & Competitive Moat ──────────────────────────────
def S10_solution(prs, p):
    slide = new_slide(prs)
    title_slide(slide, "Three Failed Attempts. And Why Veesion Works.", p,
                subtitle="This architecture creates a regulatory moat that widens over time.")
    ml = S.MARGIN_LEFT
    fw = S.FULL_CONTENT_WIDTH
    # Failed attempts (top section)
    add_textbox(slide, ml, Inches(1.3), fw, Inches(0.35),
                "What the industry tried, and why it failed:", font_size=Pt(14), font_color=S.NAVY_RGB, bold=True)
    fa_card_w = Inches(3.7)
    fa_xs = center_cards(len(data.FAILED_ATTEMPTS), fa_card_w, Inches(0.25))
    for i, fa in enumerate(data.FAILED_ATTEMPTS):
        left = fa_xs[i]
        s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(1.7), fa_card_w, Inches(1.5))
        s.fill.solid(); s.fill.fore_color.rgb = S.ERROR_BG_RGB; s.line.fill.background()
        add_textbox(slide, left+Inches(0.1), Inches(1.8), fa_card_w-Inches(0.2), Inches(0.3),
                    f"✗  {fa['attempt']}: {fa['result']}", font_size=Pt(12),
                    font_color=S.ACCENT_RED_RGB, bold=True)
        add_textbox(slide, left+Inches(0.1), Inches(2.15), fa_card_w-Inches(0.2), Inches(0.9),
                    fa["detail"], font_size=S.TINY_SIZE, font_color=S.DARK_TEXT_RGB)
    # Veesion solution (bottom section)
    add_textbox(slide, ml, Inches(3.5), fw, Inches(0.35),
                "Veesion's fourth path: gesture-based AI", font_size=Pt(14), font_color=S.ACCENT_GREEN_RGB, bold=True)
    # Flow boxes — centered
    flow_box_w = Inches(3.2)
    flow_gap = Inches(0.55)
    flow_xs = center_cards(3, flow_box_w, flow_gap)
    flow_data = [
        ("Existing CCTV\nCamera", S.MUTED_TEXT_RGB),
        ("Veesion AI\nGesture Analysis", S.NAVY_RGB),
        ("Real-time Alert\nManager's Phone", S.ACCENT_GREEN_RGB),
    ]
    for i, (text, color) in enumerate(flow_data):
        left = flow_xs[i]
        s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(3.9), flow_box_w, Inches(0.9))
        s.fill.solid(); s.fill.fore_color.rgb = S.LIGHT_GRAY_RGB
        s.line.color.rgb = color; s.line.width = Pt(2)
        add_textbox(slide, left+Inches(0.1), Inches(4.0), flow_box_w-Inches(0.2), Inches(0.7),
                    text, font_size=Pt(12), font_color=color, bold=True, alignment=PP_ALIGN.CENTER)
    # Arrows between flow boxes
    for i in range(2):
        arrow_x = flow_xs[i] + flow_box_w
        arrow_w = flow_xs[i+1] - arrow_x
        add_textbox(slide, arrow_x, Inches(4.0), arrow_w, Inches(0.7), "→",
                    font_size=Pt(24), font_color=S.ACCENT_BLUE_RGB, bold=True, alignment=PP_ALIGN.CENTER)
    # Key stats
    add_textbox(slide, ml, Inches(5.1), fw, Inches(0.35),
                "Trained on 5M real theft incidents + 500M normal shopping sequences  ·  Deploy in 30 minutes via RTSP  ·  Zero biometric data  ·  Zero hardware",
                font_size=S.TINY_SIZE, font_color=S.DARK_TEXT_RGB)
    # Proof points row — evenly spaced
    pp_count = len(data.PROOF_POINTS)
    pp_item_w = int(fw / pp_count)
    for i, pp in enumerate(data.PROOF_POINTS):
        left = ml + i * pp_item_w
        add_textbox(slide, left, Inches(5.6), Inches(1.0), Inches(0.4),
                    pp["metric"], font_size=Pt(20), font_color=S.NAVY_RGB, bold=True)
        add_textbox(slide, left+Inches(1.05), Inches(5.6), pp_item_w-Inches(1.05), Inches(0.4),
                    f"{pp['label']}: {pp['detail']}", font_size=S.TINY_SIZE, font_color=S.MUTED_TEXT_RGB)

def S11_moat(prs, p):
    slide = new_slide(prs)
    title_slide(slide, "A Regulatory Moat That Widens Over Time", p,
                subtitle="This moat translates into 78% gross margin SaaS with maximum switching cost.")
    ml = S.MARGIN_LEFT
    fw = S.FULL_CONTENT_WIDTH
    # Two boxes side by side using two_panel
    bl, bw, br, brw = two_panel(0.47)
    pad = Inches(0.15)
    # AI Act box
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, bl, Inches(1.3), bw, Inches(2.0))
    s.fill.solid(); s.fill.fore_color.rgb = S.HIGHLIGHT_BG_RGB
    s.line.color.rgb = S.ACCENT_BLUE_RGB; s.line.width = Pt(1)
    add_textbox(slide, bl+pad, Inches(1.4), bw-2*pad, Inches(0.35),
                "EU AI Act 2025: Veesion's Structural Advantage", font_size=Pt(14),
                font_color=S.ACCENT_BLUE_RGB, bold=True)
    add_textbox(slide, bl+pad, Inches(1.8), bw-2*pad, Inches(1.3),
                "Real-time biometric surveillance in public spaces is classified HIGH RISK. "
                "Competitors using facial recognition must rebuild their entire stack. "
                "Veesion uses zero biometric data (Article 9 GDPR). Compliant by design, "
                "requiring zero changes. This advantage is permanent and widens "
                "as regulation tightens.", font_size=S.SMALL_SIZE, font_color=S.DARK_TEXT_RGB)
    # Dataset moat
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, br, Inches(1.3), brw, Inches(2.0))
    s.fill.solid(); s.fill.fore_color.rgb = S.LIGHT_GRAY_RGB; s.line.fill.background()
    add_textbox(slide, br+pad, Inches(1.4), brw-2*pad, Inches(0.35),
                "Dataset Moat: 6 Years of Non-Replicable Data", font_size=Pt(14),
                font_color=S.NAVY_RGB, bold=True)
    add_textbox(slide, br+pad, Inches(1.8), brw-2*pad, Inches(1.3),
                "5 million labeled theft incidents + 500 million normal shopping sequences. "
                "Collected over 6 years across 5,000 stores in 25 countries. A new entrant starting "
                "today would need 3-5 years of deployments to approach this dataset. By then, "
                "Veesion's data advantage will have doubled. This is not a software moat. It is a data moat.",
                font_size=S.SMALL_SIZE, font_color=S.DARK_TEXT_RGB)
    # Competitive landscape table
    add_textbox(slide, ml, Inches(3.5), Inches(5.0), Inches(0.35),
                "Competitive Landscape", font_size=Pt(14), font_color=S.NAVY_RGB, bold=True)
    cl = data.COMPETITIVE_LANDSCAPE
    tbl = make_table(slide, len(cl)+1, 5, ml, Inches(3.9), fw, Inches(2.5))
    headers = ["Company", "Approach", "GDPR Compliant", "Hardware Required", "Theft-Specific Dataset"]
    for j, h in enumerate(headers):
        cell(tbl, 0, j, h, size=S.TINY_SIZE, bold=True, bg=S.NAVY_RGB, fc=S.WHITE_RGB, align=PP_ALIGN.CENTER)
    for i, comp in enumerate(cl):
        is_veesion = comp["name"] == "Veesion"
        bg = S.HIGHLIGHT_BG_RGB if is_veesion else (S.LIGHT_GRAY_RGB if i%2==0 else None)
        vals = [comp["name"], comp["approach"], comp["gdpr"], comp["hardware"], comp["dataset"]]
        for j, v in enumerate(vals):
            cell(tbl, i+1, j, v, size=S.TINY_SIZE, bold=is_veesion, bg=bg,
                 fc=S.NAVY_RGB if is_veesion else S.DARK_TEXT_RGB,
                 align=PP_ALIGN.CENTER if j > 0 else PP_ALIGN.LEFT)

# ── Ch IV: Business Model ────────────────────────────────────────────
def S13_gm(prs, cp, p):
    slide = new_slide(prs)
    title_slide(slide, "78% Gross Margin SaaS. The Client Can't Leave.", p,
                subtitle="This model produces 14-month CAC payback and 9.65x LTV/CAC.")
    cl, cw, pl, pw = two_panel(0.50)
    add_image(slide, cp["gm_waterfall"], cl, Inches(1.2), width=cw)
    # ACV table
    add_textbox(slide, pl, Inches(1.4), pw, Inches(0.35),
                "ACV by Segment (2024)", font_size=Pt(13), font_color=S.NAVY_RGB, bold=True)
    tbl = make_table(slide, 5, 3, pl, Inches(1.8), pw, Inches(2.2))
    for j, h in enumerate(["Segment", "ACV/store", "ARR"]):
        cell(tbl, 0, j, h, size=S.TINY_SIZE, bold=True, bg=S.NAVY_RGB, fc=S.WHITE_RGB, align=PP_ALIGN.CENTER)
    for i, seg in enumerate(data.ACV_SEGMENTS):
        bg = S.LIGHT_GRAY_RGB if i%2==0 else None
        cell(tbl, i+1, 0, seg["segment"], size=S.TINY_SIZE, bg=bg)
        cell(tbl, i+1, 1, f"€{seg['acv']:,}", size=S.TINY_SIZE, align=PP_ALIGN.CENTER, bg=bg)
        cell(tbl, i+1, 2, f"€{seg['arr']:.1f}M", size=S.TINY_SIZE, align=PP_ALIGN.CENTER, bg=bg)
    # Switching cost callout
    add_textbox(slide, pl, Inches(4.2), pw, Inches(0.35),
                "Why clients can't leave:", font_size=Pt(12), font_color=S.NAVY_RGB, bold=True)
    add_textbox(slide, pl, Inches(4.6), pw, Inches(1.5),
                "After 18 months, each store has accumulated hundreds of thousands of gesture labels "
                "calibrated to its specific layout. Leaving means losing 18 months "
                "of calibration. This is the structural switching cost that produces our 92% GRR.",
                font_size=S.TINY_SIZE, font_color=S.DARK_TEXT_RGB)

def S14_unit_econ(prs, p):
    slide = new_slide(prs)
    title_slide(slide, "Unit Economics: 14-Month Payback, 9.65× LTV/CAC", p,
                subtitle="Validated by 4 years of actual customer data.")
    cl, cw, pl, pw = two_panel(0.60)
    # CAC table
    tbl = make_table(slide, 5, 4, cl, Inches(1.4), cw, Inches(2.5))
    for j, h in enumerate(["Channel", "CAC/Store", "Payback", "LTV/CAC"]):
        cell(tbl, 0, j, h, size=S.SMALL_SIZE, bold=True, bg=S.NAVY_RGB, fc=S.WHITE_RGB, align=PP_ALIGN.CENTER)
    rows = [("EU Direct Sales", "€1,286", "8.6 months", "16.7×"),
            ("US (2025 ramp year)", "€7,000", "43 months *", "3.1×"),
            ("US (2027 steady-state)", "€2,500", "15.4 months", "8.6×"),
            ("Blended (2026 representative)", "€2,222", "14.2 months", "9.65×")]
    for i, (ch, cac, pb, ltv) in enumerate(rows):
        bg = S.LIGHT_GRAY_RGB if i%2==0 else None
        bl = i==3
        cell(tbl, i+1, 0, ch, size=S.SMALL_SIZE, bold=bl, bg=bg)
        cell(tbl, i+1, 1, cac, size=S.SMALL_SIZE, align=PP_ALIGN.CENTER, bold=bl, bg=bg)
        fc_pb = S.ACCENT_GREEN_RGB if "8.6" in pb or "14.2" in pb or "15.4" in pb else S.ACCENT_RED_RGB
        cell(tbl, i+1, 2, pb, size=S.SMALL_SIZE, align=PP_ALIGN.CENTER, bold=bl, bg=bg, fc=fc_pb)
        cell(tbl, i+1, 3, ltv, size=S.SMALL_SIZE, align=PP_ALIGN.CENTER, bold=bl, bg=bg)
    # LTV formula
    add_textbox(slide, cl, Inches(4.1), cw, Inches(0.35),
                f"LTV formula: {data.LTV_CALCULATION['formula']}", font_size=S.SMALL_SIZE,
                font_color=S.NAVY_RGB, bold=True)
    add_textbox(slide, cl, Inches(4.5), cw, Inches(0.3),
                "* US 2025 CAC reflects infrastructure investment (bureau, team, COO relocation), not steady-state.",
                font_size=S.TINY_SIZE, font_color=S.MUTED_TEXT_RGB)
    # Churn decomposition (right panel)
    add_textbox(slide, pl, Inches(1.5), pw, Inches(0.35),
                "Churn Decomposition", font_size=Pt(14), font_color=S.NAVY_RGB, bold=True)
    cb = data.CHURN_BREAKDOWN
    add_textbox(slide, pl, Inches(1.9), pw, Inches(0.3),
                f"Total annual churn: {cb['total_pct']}%", font_size=Pt(13), font_color=S.ACCENT_RED_RGB, bold=True)
    _, tf = add_textbox(slide, pl, Inches(2.3), pw, Inches(0.35),
                f"Voluntary: {cb['voluntary_pct']}%", font_size=Pt(12), font_color=S.DARK_TEXT_RGB, bold=True)
    add_para(tf, cb['voluntary_detail'], font_size=S.TINY_SIZE, font_color=S.MUTED_TEXT_RGB, space_before=Pt(1))
    _, tf = add_textbox(slide, pl, Inches(2.9), pw, Inches(0.35),
                f"Structural: {cb['structural_pct']}%", font_size=Pt(12), font_color=S.DARK_TEXT_RGB, bold=True)
    add_para(tf, cb['structural_detail'], font_size=S.TINY_SIZE, font_color=S.MUTED_TEXT_RGB, space_before=Pt(1))
    add_textbox(slide, pl, Inches(3.7), pw, Inches(1.5),
                cb['benchmark'] + "\n\n" + cb['multi_year_effect'],
                font_size=S.TINY_SIZE, font_color=S.MUTED_TEXT_RGB)
    # Big LTV/CAC
    add_textbox(slide, pl, Inches(5.0), pw, Inches(0.6),
                "9.65×", font_size=Pt(44), font_color=S.NAVY_RGB, bold=True, alignment=PP_ALIGN.CENTER)
    add_textbox(slide, pl, Inches(5.8), pw, Inches(0.4),
                "LTV / CAC (blended)", font_size=Pt(12), font_color=S.ACCENT_BLUE_RGB, bold=True, alignment=PP_ALIGN.CENTER)

# ── Ch V: Traction & Proof ───────────────────────────────────────────
def S16_arr_growth(prs, cp, p):
    slide = new_slide(prs)
    title_slide(slide, "Four Consecutive Years of Triple-Digit Growth", p,
                subtitle="The question is not whether we grow. It's whether the customer evidence proves product-market fit.")
    add_image(slide, cp["arr_history"], S.MARGIN_LEFT, Inches(1.1), width=S.FULL_CONTENT_WIDTH)

def S17_customer_evidence(prs, p):
    """NEW SLIDE: Customer evidence — Schiphol, SPAR, and 5,000 stories."""
    slide = new_slide(prs)
    title_slide(slide, "Customer Evidence: Schiphol, SPAR, and 5,000 Deployments", p,
                subtitle="This customer quality produces 115% NRR. The metric that changes everything.")
    case_card_w = Inches(3.9)
    case_xs = center_cards(len(data.CUSTOMER_CASES), case_card_w, Inches(0.2))
    for i, case in enumerate(data.CUSTOMER_CASES):
        left = case_xs[i]
        pad = Inches(0.15)
        inner_w = case_card_w - 2 * pad
        s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(1.4), case_card_w, Inches(3.5))
        s.fill.solid(); s.fill.fore_color.rgb = S.LIGHT_GRAY_RGB; s.line.fill.background()
        add_textbox(slide, left+pad, Inches(1.5), inner_w, Inches(0.35),
                    case["name"], font_size=Pt(13), font_color=S.NAVY_RGB, bold=True)
        add_textbox(slide, left+pad, Inches(1.9), inner_w, Inches(0.5),
                    case["metric"], font_size=Pt(22), font_color=S.ACCENT_BLUE_RGB, bold=True)
        add_textbox(slide, left+pad, Inches(2.5), inner_w, Inches(0.8),
                    case["detail"], font_size=S.TINY_SIZE, font_color=S.DARK_TEXT_RGB)
        add_textbox(slide, left+pad, Inches(3.5), inner_w, Inches(1.0),
                    f"Insight: {case['insight']}", font_size=S.TINY_SIZE, font_color=S.ACCENT_BLUE_RGB, bold=True)
    # Bottom stats
    add_textbox(slide, S.MARGIN_LEFT, Inches(5.2), S.FULL_CONTENT_WIDTH, Inches(0.8),
                "No single client represents >5% of ARR  ·  4 verticals (distribution 50%, pharmacy 20%, travel retail 10%, convenience 20%)  ·  "
                "25 countries  ·  ROI documented at 10× cost of solution across active cohorts  ·  100,000+ gesture detections per month on active network",
                font_size=S.SMALL_SIZE, font_color=S.DARK_TEXT_RGB)

def S18_nrr(prs, cp, p):
    slide = new_slide(prs)
    title_slide(slide, "NRR 115%: The Metric That Changes Everything", p,
                subtitle="Combined with best-in-class unit economics, this business compounds on itself.")
    cl, cw, pl, pw = two_panel(0.68)
    add_image(slide, cp["nrr_waterfall"], cl, Inches(1.2), width=cw)
    top = Inches(1.5)
    add_textbox(slide, pl, top, pw, Inches(0.8),
                "Even if we never sign\nanother customer, ARR\ngrows 15% per year.", font_size=Pt(14),
                font_color=S.NAVY_RGB, bold=True)
    top += Inches(1.0)
    for val, lab, det in [("+15%", "Store expansion", "Pilot to national rollout"),
                          ("+4%", "Price escalation", "SYNTEC-indexed annual"),
                          ("+6%", "Add-on adoption", "Analytics, ERP integration")]:
        add_textbox(slide, pl, top, pw, Inches(0.3), f"{val}  {lab}",
                    font_size=Pt(12), font_color=S.ACCENT_BLUE_RGB, bold=True)
        add_textbox(slide, pl, top+Inches(0.3), pw, Inches(0.2), det,
                    font_size=S.TINY_SIZE, font_color=S.MUTED_TEXT_RGB)
        top += Inches(0.65)
    add_textbox(slide, pl, top+Inches(0.3), pw, Inches(0.8),
                "Comparable NRR:\nSamsara 115–120%\nToast 110%\nServiceTitan >110%",
                font_size=S.TINY_SIZE, font_color=S.MUTED_TEXT_RGB)

def S19_benchmarks(prs, cp, p):
    slide = new_slide(prs)
    title_slide(slide, "Rule of 40: 55%. Best-in-Class for a Company in Growth Mode.", p,
                subtitle="The product works. The economics work. The market is there. Now it needs execution.")
    cl, cw, pl, pw = two_panel(0.58)
    add_image(slide, cp["rule_of_40"], cl, Inches(1.2), width=cw)
    # Peer table (compact)
    tbl = make_table(slide, 5, 4, pl, Inches(1.5), pw, Inches(2.8))
    for j, h in enumerate(["", "NRR", "GM", "Ro40"]):
        cell(tbl, 0, j, h, size=S.TINY_SIZE, bold=True, bg=S.NAVY_RGB, fc=S.WHITE_RGB, align=PP_ALIGN.CENTER)
    for i, (name, nrr, gm, ro) in enumerate([("Veesion", "115%", "78%", "55%"),
                                              ("Samsara", "115%", "78%", "52%"),
                                              ("Toast", "110%", "22%*", "35%"),
                                              ("ServiceTitan", ">110%", "65%", "N/A")]):
        bg = S.HIGHLIGHT_BG_RGB if i==0 else (S.LIGHT_GRAY_RGB if i%2==1 else None)
        bl = i==0
        cell(tbl, i+1, 0, name, size=S.TINY_SIZE, bold=bl, bg=bg, fc=S.NAVY_RGB if bl else S.DARK_TEXT_RGB)
        cell(tbl, i+1, 1, nrr, size=S.TINY_SIZE, align=PP_ALIGN.CENTER, bold=bl, bg=bg)
        cell(tbl, i+1, 2, gm, size=S.TINY_SIZE, align=PP_ALIGN.CENTER, bold=bl, bg=bg)
        cell(tbl, i+1, 3, ro, size=S.TINY_SIZE, align=PP_ALIGN.CENTER, bold=bl, bg=bg)
    add_textbox(slide, pl, Inches(4.5), pw, Inches(0.3),
                "* Toast GM includes hardware; SaaS-only ~60%", font_size=S.TINY_SIZE, font_color=S.MUTED_TEXT_RGB)

# ── Ch VI: Go-to-Market (merged into 1 dense slide) ─────────────────
def S21_gtm(prs, cp, p):
    slide = new_slide(prs)
    title_slide(slide, "<3% Penetration EU, <0.3% US. Execution Is the Only Constraint.", p,
                subtitle="The market exists. The product works. Now we need the team to scale.")
    cl, cw, pl, pw = two_panel(0.60)
    add_image(slide, cp["sam_penetration"], cl, Inches(1.2), width=cw)
    # Right panel
    top = Inches(1.4)
    for val, desc in [("€1M", "US ARR with zero local presence"),
                      ("SPAR", "Global partnership (48 countries, Dec 2024)"),
                      ("60%", "Revenue from international markets"),
                      ("0%", "Client concentration >5% ARR")]:
        add_textbox(slide, pl, top, pw, Inches(0.3), val,
                    font_size=Pt(16), font_color=S.ACCENT_BLUE_RGB, bold=True)
        add_textbox(slide, pl, top+Inches(0.3), pw, Inches(0.2), desc,
                    font_size=S.TINY_SIZE, font_color=S.MUTED_TEXT_RGB)
        top += Inches(0.65)
    # Vertical mix + buyer persona
    add_image(slide, cp["vertical_mix"], pl, Inches(4.0), width=Inches(2.5))
    add_textbox(slide, cl, Inches(5.0), cw, Inches(0.3),
                "Buyer: Director Loss Prevention (ROI champion)  ·  Co-signer: CIO/DSI  ·  Cycle: 60–90 days (integrator) / 4–6 months (enterprise)",
                font_size=S.TINY_SIZE, font_color=S.DARK_TEXT_RGB)
    add_textbox(slide, cl, Inches(5.4), cw, Inches(0.3),
                "Channels: direct enterprise sales + CCTV integrator partnerships (Bosch, Axis). CAC payback 14 months blended.",
                font_size=S.TINY_SIZE, font_color=S.DARK_TEXT_RGB)

# ── Ch VII: Team & Execution ─────────────────────────────────────────
def S23_team(prs, p):
    slide = new_slide(prs)
    title_slide(slide, "The Team That Built 5,000. The Plan to Build 50,000.", p,
                subtitle="Same team, fresh capital, proven playbook.")
    ml = S.MARGIN_LEFT
    fw = S.FULL_CONTENT_WIDTH
    # Founders — centered cards
    photo_size = Inches(1.4)
    card_w = Inches(3.4)
    card_gap = Inches(0.3)
    founder_xs = center_cards(3, card_w, card_gap)
    for i, founder in enumerate(data.FOUNDERS):
        left = founder_xs[i]
        photo = [data.PHOTO_THIBAULT, data.PHOTO_BENOIT, data.PHOTO_DAMIEN][i]
        # Center photo within card: (card_w - photo_size) / 2
        photo_offset = int((card_w - photo_size) / 2)
        add_image(slide, photo, left + photo_offset, Inches(1.3), width=photo_size, height=photo_size)
        add_textbox(slide, left, Inches(2.8), card_w, Inches(0.3), founder["name"],
                    font_size=Pt(14), font_color=S.NAVY_RGB, bold=True, alignment=PP_ALIGN.CENTER)
        add_textbox(slide, left, Inches(3.1), card_w, Inches(0.25),
                    f"{founder['role']} · {founder['school']}", font_size=S.TINY_SIZE,
                    font_color=S.ACCENT_BLUE_RGB, bold=True, alignment=PP_ALIGN.CENTER)
        add_textbox(slide, left, Inches(3.4), card_w, Inches(0.4), founder["bio"],
                    font_size=S.TINY_SIZE, font_color=S.DARK_TEXT_RGB, alignment=PP_ALIGN.CENTER)
    # Hiring roadmap — left half, using two_panel for bottom section
    hl, hw, rl, rw = two_panel(0.50)
    add_textbox(slide, hl, Inches(4.1), hw, Inches(0.3),
                "Hiring Roadmap: 150 to 240 FTE (+90 in 12 months)", font_size=Pt(13),
                font_color=S.NAVY_RGB, bold=True)
    hr = data.HIRING_ROADMAP["year1"]["hires"]
    top = Inches(4.5)
    for team, count, detail in hr:
        add_textbox(slide, hl, top, hw, Inches(0.3),
                    f"+{count}  {team}: {detail}", font_size=S.TINY_SIZE, font_color=S.DARK_TEXT_RGB)
        top += Inches(0.3)
    add_textbox(slide, hl, top+Inches(0.1), hw, Inches(0.3),
                "VP Sales US = hire #1 post-close. Budget allocated, profile defined, search initiated.",
                font_size=S.TINY_SIZE, font_color=S.ACCENT_RED_RGB, bold=True)
    # Investor logos — right half
    add_textbox(slide, rl, Inches(4.1), rw, Inches(0.3), "Backed by:",
                font_size=S.TINY_SIZE, font_color=S.MUTED_TEXT_RGB)
    for i, logo in enumerate([data.LOGO_BPIFRANCE, data.LOGO_WHITE_STAR, data.LOGO_RED_RIVER, data.LOGO_KPN]):
        add_image(slide, logo, rl + Inches(i * 1.5), Inches(4.4), height=Inches(0.4))
    # Advisory
    add_textbox(slide, rl, Inches(5.0), rw, Inches(0.6),
                "Advisory board (post-close): EU Loss Prevention director, US SaaS operator (1K+ store scaling), "
                "Computer vision expert. Conversations engaged.",
                font_size=S.TINY_SIZE, font_color=S.MUTED_TEXT_RGB)

# ── Ch VIII: Financials ──────────────────────────────────────────────
def S25_arr_projection(prs, cp, p):
    slide = new_slide(prs)
    title_slide(slide, "ARR €11M to €100M: Bottom-Up by Geography, ACV €2,200, NRR 115%", p,
                subtitle="5,000 stores today, 37,000 by 2029. By 2029, 95% of ARR comes from existing clients expanding.")
    add_image(slide, cp["arr_stacked"], S.MARGIN_LEFT, Inches(1.1), width=S.FULL_CONTENT_WIDTH)

def S26_pnl(prs, cp, p):
    slide = new_slide(prs)
    title_slide(slide, "Path to Profitability: Why 2028 Is the Inflection Point", p,
                subtitle="The operating leverage is clear. Here is how we deploy the €38M.")
    cl, cw, pl, pw = two_panel(0.68)
    tbl = make_table(slide, 6, 6, cl, Inches(1.3), cw, Inches(3.2))
    for j, h in enumerate(["€M"] + [f"{y}E" for y in data.PNL["years"]]):
        cell(tbl, 0, j, h, size=S.SMALL_SIZE, bold=True, bg=S.NAVY_RGB, fc=S.WHITE_RGB, align=PP_ALIGN.CENTER)
    rows_data = [("Revenue", data.PNL["revenue"]), ("Gross Profit (78%)", data.PNL["gm"]),
                 ("S&M %", [f"{x}%" for x in data.PNL["opex_detail"]["sm_pct"]]),
                 ("R&D %", [f"{x}%" for x in data.PNL["opex_detail"]["rd_pct"]]),
                 ("EBITDA", data.PNL["ebitda"])]
    for i, (label, vals) in enumerate(rows_data):
        bg = S.LIGHT_GRAY_RGB if i%2==0 else None
        cell(tbl, i+1, 0, label, size=S.SMALL_SIZE, bold=True, bg=bg)
        for j, v in enumerate(vals):
            is_ebitda = "EBITDA" in label
            if isinstance(v, str): disp = v
            elif is_ebitda: disp = f"€{v:+.1f}M"
            else: disp = f"€{v:.1f}M"
            fc = S.ACCENT_GREEN_RGB if is_ebitda and isinstance(v, (int,float)) and v>0 else \
                 S.ACCENT_RED_RGB if is_ebitda and isinstance(v, (int,float)) and v<0 else S.DARK_TEXT_RGB
            cell(tbl, i+1, j+1, disp, size=S.SMALL_SIZE, align=PP_ALIGN.CENTER, bg=bg, fc=fc, bold=is_ebitda)
    # Inflection narrative
    add_textbox(slide, cl, Inches(4.7), cw, Inches(1.5),
                "Why profitability arrives in 2028:\n"
                "S&M drops from 50% to 22% as core markets mature and NRR reduces dependence on new logos.\n"
                "R&D drops from 40% to 28% as platform stabilizes post add-ons launch.\n"
                "Operating leverage drives the inflection, not margin expansion.\n"
                f"Cash runway: €38M covers {data.CASH_BRIDGE['runway_months']} months with "
                f"€{data.CASH_BRIDGE['residual_2027']:.1f}M residual end-2027. Series C from position of strength.",
                font_size=S.TINY_SIZE, font_color=S.DARK_TEXT_RGB)
    # Rule of 40 (small)
    add_image(slide, cp["rule_of_40"], pl, Inches(1.2), width=pw)

def S27_uof(prs, cp, p):
    slide = new_slide(prs)
    title_slide(slide, "€38M Deployed Across Four Bets. One Outcome: Category Leadership.", p,
                subtitle="This capital produces €100M ARR by 2029.")
    cl, cw, pl, pw = two_panel(0.45)
    add_image(slide, cp["uof_pie"], cl, Inches(1.1), width=cw)
    # Causal links (right panel)
    top = Inches(1.5)
    items = [
        ("R&D & AI: 35% (€13.3M)", "Platform add-ons drive NRR expansion (+6% add-on adoption).\nEdge computing pushes GM from 78% to 82%.\nIn-store OS modules expand TAM beyond theft prevention.", S.NAVY_RGB),
        ("US Expansion: 30% (€11.4M)", "Bureau + 30 hires targeting €10M US ARR by 2027.\nCOO relocates personally. VP Sales is hire #1.\nCAC steady-state: €2,500/store (15-month payback).", S.ACCENT_BLUE_RGB),
        ("EU Sales: 25% (€9.5M)", "25 additional AEs deepen penetration from 3% to 7%.\nIntegrator channel expansion (Bosch, Axis).\nSPAR partnership activation across 48 countries.", S.ACCENT_GREEN_RGB),
        ("Infrastructure: 10% (€3.8M)", "Cloud scaling, security, compliance.\nFoundation for 37,000 stores by 2029.", S.MUTED_TEXT_RGB),
    ]
    for title_text, body, color in items:
        _, tf = add_textbox(slide, pl, top, pw, Inches(0.3), title_text,
                            font_size=Pt(12), font_color=color, bold=True)
        add_para(tf, body, font_size=S.TINY_SIZE, font_color=S.DARK_TEXT_RGB, space_before=Pt(2))
        top += Inches(1.2)

# ── Ch IX: Returns ───────────────────────────────────────────────────
def S29_deal_terms(prs, cp, p):
    slide = new_slide(prs)
    title_slide(slide, "€110M Pre-Money: 10× ARR for a Company Doubling Every Year", p,
                subtitle="Here is what this valuation produces in value creation.")
    deal_card_w = Inches(2.9)
    deal_xs = center_cards(4, deal_card_w, Inches(0.2))
    for i, (val, lab) in enumerate([("€110M", "Pre-money"), ("€38M", "Raise"),
                                     ("€148M", "Post-money"), ("25.7%", "Dilution")]):
        card(slide, deal_xs[i], Inches(1.4), deal_card_w, Inches(1.3), val, lab, value_size=Pt(28))
    # Valuation justification
    ml = S.MARGIN_LEFT
    fw = S.FULL_CONTENT_WIDTH
    add_textbox(slide, ml, Inches(3.0), fw, Inches(1.2),
                data.VALUATION_JUSTIFICATION, font_size=S.SMALL_SIZE, font_color=S.DARK_TEXT_RGB)
    # Exit waterfall
    add_image(slide, cp["exit_waterfall"], ml, Inches(4.2), width=fw)

def S30_exit(prs, p):
    slide = new_slide(prs)
    title_slide(slide, "Value Creation: €110M to €700M in Five Years", p,
                subtitle="The central case is achievable. Here is what could prevent it.")
    ml = S.MARGIN_LEFT
    fw = S.FULL_CONTENT_WIDTH
    # Sensitivity table
    tbl = make_table(slide, 4, 6, ml, Inches(1.4), fw, Inches(2.2))
    for j, h in enumerate(["Scenario", "Exit Multiple", "ARR 2029E", "Enterprise Value", "EV / Entry", "Reference"]):
        cell(tbl, 0, j, h, size=S.SMALL_SIZE, bold=True, bg=S.NAVY_RGB, fc=S.WHITE_RGB, align=PP_ALIGN.CENTER)
    for i, sc in enumerate(data.EXIT_SCENARIOS):
        is_c = sc["scenario"]=="Central"
        bg = S.HIGHLIGHT_BG_RGB if is_c else (S.LIGHT_GRAY_RGB if i%2==0 else None)
        cell(tbl, i+1, 0, sc["scenario"], size=S.SMALL_SIZE, bold=is_c, bg=bg)
        cell(tbl, i+1, 1, f"×{sc['multiple']}", size=S.SMALL_SIZE, align=PP_ALIGN.CENTER, bold=is_c, bg=bg)
        cell(tbl, i+1, 2, f"€{sc['arr']}M", size=S.SMALL_SIZE, align=PP_ALIGN.CENTER, bg=bg)
        cell(tbl, i+1, 3, f"€{sc['ev']}M", size=S.SMALL_SIZE, align=PP_ALIGN.CENTER, bold=is_c, bg=bg, fc=S.NAVY_RGB if is_c else S.DARK_TEXT_RGB)
        cell(tbl, i+1, 4, f"{sc['ratio']}×", size=S.SMALL_SIZE, align=PP_ALIGN.CENTER, bold=is_c, bg=bg, fc=S.ACCENT_GREEN_RGB)
        cell(tbl, i+1, 5, sc["ref"], size=S.TINY_SIZE, bg=bg, fc=S.MUTED_TEXT_RGB)
    # Named acquirers
    add_textbox(slide, ml, Inches(3.9), fw, Inches(0.3),
                "Named Strategic Acquirers:", font_size=Pt(13), font_color=S.NAVY_RGB, bold=True)
    acq_logos = [(data.LOGO_SENSORMATIC, "Sensormatic (JCI)"), (data.LOGO_AXIS, "Axis"),
                 (None, "Amazon"), (data.LOGO_NCR, "NCR Voyix")]
    acq_card_w = Inches(2.5)
    acq_xs = center_cards(len(acq_logos), acq_card_w, Inches(0.3))
    for i, (logo, name) in enumerate(acq_logos):
        left = acq_xs[i]
        if logo: add_image(slide, logo, left, Inches(4.3), height=Inches(0.5))
        add_textbox(slide, left, Inches(4.9), acq_card_w, Inches(0.25), name,
                    font_size=S.TINY_SIZE, font_color=S.DARK_TEXT_RGB, alignment=PP_ALIGN.CENTER)
    # Why Tikehau close
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, ml, Inches(5.4), fw, Inches(0.9))
    s.fill.solid(); s.fill.fore_color.rgb = S.HIGHLIGHT_BG_RGB
    s.line.color.rgb = S.ACCENT_BLUE_RGB; s.line.width = Pt(1)
    pad = Inches(0.15)
    add_textbox(slide, ml+pad, Inches(5.5), fw-2*pad, Inches(0.7),
                f"Why Tikehau: {data.WHY_TIKEHAU}", font_size=S.SMALL_SIZE, font_color=S.NAVY_RGB, bold=True)

# ── Ch X: Risks ──────────────────────────────────────────────────────
def S32_risks(prs, p):
    slide = new_slide(prs)
    title_slide(slide, "Five Risks, Five Answers. Ranked by Materiality.", p)
    # Reorder: US execution (#1), NRR (#2), Regulatory (#3), Churn (#4), VP Sales (#5)
    ml = S.MARGIN_LEFT
    fw = S.FULL_CONTENT_WIDTH
    ordered_risks = [data.RISKS[1], data.RISKS[0], data.RISKS[2], data.RISKS[3], data.RISKS[4]]
    tbl = make_table(slide, 6, 3, ml, Inches(1.3), fw, Inches(5.0))
    cell(tbl, 0, 0, "#", size=S.SMALL_SIZE, bold=True, bg=S.NAVY_RGB, fc=S.WHITE_RGB, align=PP_ALIGN.CENTER)
    cell(tbl, 0, 1, "Risk", size=S.SMALL_SIZE, bold=True, bg=S.NAVY_RGB, fc=S.WHITE_RGB)
    cell(tbl, 0, 2, "Mitigation", size=S.SMALL_SIZE, bold=True, bg=S.NAVY_RGB, fc=S.WHITE_RGB)
    tbl.columns[0].width = Inches(0.5)
    tbl.columns[1].width = Inches(3.5)
    tbl.columns[2].width = Inches(8.3)
    for i, risk in enumerate(ordered_risks):
        bg = S.LIGHT_GRAY_RGB if i%2==0 else None
        cell(tbl, i+1, 0, str(i+1), size=S.SMALL_SIZE, bold=True, bg=bg, fc=S.ACCENT_RED_RGB, align=PP_ALIGN.CENTER)
        cell(tbl, i+1, 1, risk["risk"], size=S.SMALL_SIZE, bold=True, bg=bg, fc=S.DARK_TEXT_RGB)
        cell(tbl, i+1, 2, risk["mitigation"], size=S.TINY_SIZE, bg=bg)

# ── Appendices ───────────────────────────────────────────────────────
def S34_appendix_pnl(prs, p):
    slide = new_slide(prs)
    title_slide(slide, "Appendix A: Detailed P&L 2024–2029", p)
    years = [2024] + data.PNL["years"]
    tbl = make_table(slide, 9, 7, S.MARGIN_LEFT, Inches(1.3), S.FULL_CONTENT_WIDTH, Inches(5.0))
    headers = ["€M", "2024A"] + [f"{y}E" for y in data.PNL["years"]]
    for j, h in enumerate(headers):
        cell(tbl, 0, j, h, size=S.TINY_SIZE, bold=True, bg=S.NAVY_RGB, fc=S.WHITE_RGB, align=PP_ALIGN.CENTER)
    arr = data.ARR_PROJECTIONS["arr_total"]
    rev = [11.0] + data.PNL["revenue"]
    gm = [11.0*0.78] + data.PNL["gm"]
    labels = ["ARR (end)", "Revenue", "Gross Profit (78%)", "R&D %", "S&M %", "G&A %", "Total OpEx", "EBITDA"]
    for i, label in enumerate(labels):
        bg = S.LIGHT_GRAY_RGB if i%2==0 else None
        cell(tbl, i+1, 0, label, size=S.TINY_SIZE, bold=True, bg=bg)
        for j in range(6):
            val = ""
            if i==0: val = f"€{arr[j]:.0f}M"
            elif i==1: val = f"€{rev[j]:.1f}M"
            elif i==2: val = f"€{gm[j]:.1f}M"
            elif i==3 and j>0: val = f"{data.PNL['opex_detail']['rd_pct'][j-1]}%"
            elif i==4 and j>0: val = f"{data.PNL['opex_detail']['sm_pct'][j-1]}%"
            elif i==5 and j>0: val = f"{data.PNL['opex_detail']['ga_pct'][j-1]}%"
            elif i==6 and j>0: val = f"−€{data.PNL['opex'][j-1]:.1f}M"
            elif i==7: val = "N/A" if j==0 else f"€{data.PNL['ebitda'][j-1]:+.1f}M"
            fc = S.DARK_TEXT_RGB
            if i==7 and j>0:
                e = data.PNL["ebitda"][j-1]
                fc = S.ACCENT_GREEN_RGB if e>0 else S.ACCENT_RED_RGB
            cell(tbl, i+1, j+1, val, size=S.TINY_SIZE, align=PP_ALIGN.CENTER, bg=bg, fc=fc)

def S35_appendix_comps(prs, p):
    slide = new_slide(prs)
    title_slide(slide, "Appendix B: Comparable Company Analysis", p)
    tbl = make_table(slide, 7, 6, S.MARGIN_LEFT, Inches(1.3), S.FULL_CONTENT_WIDTH, Inches(4.5))
    for j, h in enumerate(["Company", "Type", "NRR", "Gross Margin", "Rule of 40", "EV/ARR"]):
        cell(tbl, 0, j, h, size=S.SMALL_SIZE, bold=True, bg=S.NAVY_RGB, fc=S.WHITE_RGB, align=PP_ALIGN.CENTER)
    veesion = ["Veesion", "Per-store loss prevention SaaS", "115%", "78%", "55%", "10× (entry)"]
    for j, v in enumerate(veesion):
        cell(tbl, 1, j, v, size=S.SMALL_SIZE, bold=True, bg=S.HIGHLIGHT_BG_RGB, fc=S.NAVY_RGB,
             align=PP_ALIGN.CENTER if j>0 else PP_ALIGN.LEFT)
    for i, comp in enumerate(data.COMPARABLES):
        bg = S.LIGHT_GRAY_RGB if i%2==0 else None
        for j, v in enumerate([comp["name"], comp["type"], comp["nrr"], comp["gm"], comp["ro40"], comp["ev_arr"]]):
            cell(tbl, i+2, j, v, size=S.SMALL_SIZE, bg=bg, align=PP_ALIGN.CENTER if j>0 else PP_ALIGN.LEFT)

def S36_appendix_competitive(prs, p):
    """NEW: Competitive Landscape Matrix."""
    slide = new_slide(prs)
    title_slide(slide, "Appendix C: Competitive Landscape", p)
    cl = data.COMPETITIVE_LANDSCAPE
    tbl = make_table(slide, len(cl)+1, 6, S.MARGIN_LEFT, Inches(1.3), S.FULL_CONTENT_WIDTH, Inches(3.5))
    for j, h in enumerate(["Company", "Approach", "GDPR", "Hardware", "Dataset", "Pricing"]):
        cell(tbl, 0, j, h, size=S.SMALL_SIZE, bold=True, bg=S.NAVY_RGB, fc=S.WHITE_RGB, align=PP_ALIGN.CENTER)
    for i, comp in enumerate(cl):
        is_v = comp["name"]=="Veesion"
        bg = S.HIGHLIGHT_BG_RGB if is_v else (S.LIGHT_GRAY_RGB if i%2==0 else None)
        vals = [comp["name"], comp["approach"], comp["gdpr"], comp["hardware"], comp["dataset"], comp["pricing"]]
        for j, v in enumerate(vals):
            cell(tbl, i+1, j, v, size=S.TINY_SIZE, bold=is_v, bg=bg,
                 fc=S.NAVY_RGB if is_v else S.DARK_TEXT_RGB,
                 align=PP_ALIGN.CENTER if j>0 else PP_ALIGN.LEFT)
    add_textbox(slide, S.MARGIN_LEFT, Inches(5.0), S.FULL_CONTENT_WIDTH, Inches(1.0),
                "Sensormatic and hardware players operate in physical loss prevention, a fundamentally "
                "different category. Software competitors (StopLift, Everseen) are narrow (checkout-only) and have been "
                "acquired. Generic CCTV analytics lack theft-specific training data. Veesion is the only full-store, "
                "gesture-based, GDPR-compliant solution with a 5M-incident dataset moat.",
                font_size=S.SMALL_SIZE, font_color=S.DARK_TEXT_RGB)

def S37_appendix_us(prs, p):
    """NEW: US Expansion Roadmap."""
    slide = new_slide(prs)
    title_slide(slide, "Appendix D: US Expansion Roadmap", p)
    cl, cw, pl, pw = two_panel(0.50)
    # Budget breakdown
    tbl = make_table(slide, 5, 3, cl, Inches(1.3), cw, Inches(2.5))
    for j, h in enumerate(["Category", "Amount (€M)", "Detail"]):
        cell(tbl, 0, j, h, size=S.SMALL_SIZE, bold=True, bg=S.NAVY_RGB, fc=S.WHITE_RGB, align=PP_ALIGN.CENTER)
    for i, (cat, amt, det) in enumerate(data.US_ROADMAP["breakdown"]):
        bg = S.LIGHT_GRAY_RGB if i%2==0 else None
        cell(tbl, i+1, 0, cat, size=S.SMALL_SIZE, bg=bg)
        cell(tbl, i+1, 1, f"€{amt:.1f}M", size=S.SMALL_SIZE, align=PP_ALIGN.CENTER, bg=bg, bold=True)
        cell(tbl, i+1, 2, det, size=S.TINY_SIZE, bg=bg)
    # Timeline
    add_textbox(slide, pl, Inches(1.3), pw, Inches(0.3),
                "Timeline & Milestones", font_size=Pt(14), font_color=S.NAVY_RGB, bold=True)
    top = Inches(1.7)
    for date, milestone in data.US_ROADMAP["timeline"]:
        _, tf = add_textbox(slide, pl, top, pw, Inches(0.3), date,
                            font_size=Pt(11), font_color=S.ACCENT_BLUE_RGB, bold=True)
        add_para(tf, milestone, font_size=S.TINY_SIZE, font_color=S.DARK_TEXT_RGB, space_before=Pt(1))
        top += Inches(0.5)
    # ARR targets
    add_textbox(slide, S.MARGIN_LEFT, Inches(4.2), S.FULL_CONTENT_WIDTH, Inches(0.8),
                f"Current US ARR: €{data.US_ROADMAP['current_arr']:.0f}M (30 stores, inbound only, zero local presence)\n"
                f"Target 2026: €{data.US_ROADMAP['target_2026']:.0f}M  ·  Target 2027: €{data.US_ROADMAP['target_2027']:.0f}M  ·  "
                "Steady-state CAC: €2,500/store  ·  Payback: 15 months  ·  400,000 addressable US stores",
                font_size=S.SMALL_SIZE, font_color=S.DARK_TEXT_RGB)


# ════════════════════════════════════════════════════════════════════════
# MAIN
# ════════════════════════════════════════════════════════════════════════
def main():
    print("=" * 60)
    print("Veesion IC Memo Deck v2 — Narrative Overhaul")
    print("=" * 60)

    print("\n[1/3] Generating charts...")
    cp = charts.generate_all()

    print("\n[2/3] Building 37 slides...")
    prs = Presentation()
    prs.slide_width = S.SLIDE_WIDTH
    prs.slide_height = S.SLIDE_HEIGHT

    p = 1
    def log(n, t): print(f"  {n:2d}. {t}")

    # Cover & TOC
    log(p, "Cover"); S01_cover(prs); p += 1
    log(p, "TOC"); S02_toc(prs); p += 1

    # Ch I: Executive Summary
    log(p, "Divider — Executive Summary"); divider(prs, "I", "Executive Summary", p); p += 1
    log(p, "Investment Highlights"); S04_highlights(prs, p); p += 1
    log(p, "Investment Thesis"); S05_thesis(prs, p); p += 1

    # Ch II: The Problem
    log(p, "Divider — The Problem"); divider(prs, "II", "The Problem", p); p += 1
    log(p, "Market Pain"); S07_market_pain(prs, cp, p); p += 1
    log(p, "Tailwinds"); S08_tailwinds(prs, cp, p); p += 1

    # Ch III: Solution & Moat
    log(p, "Divider — Solution & Competitive Moat"); divider(prs, "III", "Solution & Competitive Moat", p); p += 1
    log(p, "Failed Attempts + Solution"); S10_solution(prs, p); p += 1
    log(p, "Regulatory Moat + Competitive Landscape"); S11_moat(prs, p); p += 1

    # Ch IV: Business Model
    log(p, "Divider — Business Model"); divider(prs, "IV", "Business Model", p); p += 1
    log(p, "Gross Margin + Switching Cost"); S13_gm(prs, cp, p); p += 1
    log(p, "Unit Economics + Churn Decomposition"); S14_unit_econ(prs, p); p += 1

    # Ch V: Traction & Proof
    log(p, "Divider — Traction & Proof"); divider(prs, "V", "Traction & Proof", p); p += 1
    log(p, "ARR Growth History"); S16_arr_growth(prs, cp, p); p += 1
    log(p, "Customer Evidence (NEW)"); S17_customer_evidence(prs, p); p += 1
    log(p, "NRR 115%"); S18_nrr(prs, cp, p); p += 1
    log(p, "Rule of 40 + Benchmarks"); S19_benchmarks(prs, cp, p); p += 1

    # Ch VI: Go-to-Market
    log(p, "Divider — Go-to-Market"); divider(prs, "VI", "Go-to-Market", p); p += 1
    log(p, "GTM (merged)"); S21_gtm(prs, cp, p); p += 1

    # Ch VII: Team
    log(p, "Divider — Team & Execution"); divider(prs, "VII", "Team & Execution Plan", p); p += 1
    log(p, "Team + Hiring Plan"); S23_team(prs, p); p += 1

    # Ch VIII: Financials
    log(p, "Divider — Financial Projections"); divider(prs, "VIII", "Financial Projections", p); p += 1
    log(p, "ARR Projection"); S25_arr_projection(prs, cp, p); p += 1
    log(p, "P&L + Profitability Path"); S26_pnl(prs, cp, p); p += 1
    log(p, "Use of Funds (causal)"); S27_uof(prs, cp, p); p += 1

    # Ch IX: Returns
    log(p, "Divider — Investment Returns"); divider(prs, "IX", "Investment Returns", p); p += 1
    log(p, "Deal Terms + Valuation"); S29_deal_terms(prs, cp, p); p += 1
    log(p, "Exit Scenarios + Why Tikehau"); S30_exit(prs, p); p += 1

    # Ch X: Risks
    log(p, "Divider — Risks & Mitigants"); divider(prs, "X", "What Could Go Wrong, And Our Answer", p); p += 1
    log(p, "Risks (ranked)"); S32_risks(prs, p); p += 1

    # Appendices
    log(p, "Divider — Appendices"); divider(prs, "", "Appendices", p); p += 1
    log(p, "Appendix A: P&L"); S34_appendix_pnl(prs, p); p += 1
    log(p, "Appendix B: Comps"); S35_appendix_comps(prs, p); p += 1
    log(p, "Appendix C: Competitive Landscape (NEW)"); S36_appendix_competitive(prs, p); p += 1
    log(p, "Appendix D: US Roadmap (NEW)"); S37_appendix_us(prs, p)

    print(f"\n[3/3] Saving to {OUTPUT_PATH}...")
    prs.save(OUTPUT_PATH)
    print(f"\n{'='*60}")
    print(f"Done! {p} slides generated.")
    print(f"  Output: {OUTPUT_PATH}")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
