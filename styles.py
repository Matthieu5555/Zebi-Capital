"""
Design system constants — Tikehau Capital inspired.
Used by both charts.py (matplotlib) and generate_deck.py (python-pptx).
"""

from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor

# ── Colors (hex for matplotlib, RGBColor for python-pptx) ──────────────

# Primary palette
NAVY = "#1B2A4A"
NAVY_RGB = RGBColor(0x1B, 0x2A, 0x4A)

WHITE = "#FFFFFF"
WHITE_RGB = RGBColor(0xFF, 0xFF, 0xFF)

ACCENT_BLUE = "#0077C8"
ACCENT_BLUE_RGB = RGBColor(0x00, 0x77, 0xC8)

ACCENT_GREEN = "#00B27E"
ACCENT_GREEN_RGB = RGBColor(0x00, 0xB2, 0x7E)

ACCENT_RED = "#E63946"
ACCENT_RED_RGB = RGBColor(0xE6, 0x39, 0x46)

LIGHT_GRAY = "#F5F6F8"
LIGHT_GRAY_RGB = RGBColor(0xF5, 0xF6, 0xF8)

MEDIUM_GRAY = "#D1D5DB"
MEDIUM_GRAY_RGB = RGBColor(0xD1, 0xD5, 0xDB)

DARK_TEXT = "#1D1D1F"
DARK_TEXT_RGB = RGBColor(0x1D, 0x1D, 0x1F)

MUTED_TEXT = "#6B7280"
MUTED_TEXT_RGB = RGBColor(0x6B, 0x72, 0x80)

# Slide-specific colors (were hardcoded inline)
LIGHT_BLUE_RGB = RGBColor(0xB0, 0xC4, 0xDE)   # Cover tagline, secondary text on dark bg
SLATE_RGB = RGBColor(0x88, 0x99, 0xAA)          # Cover metrics, divider page nums
HIGHLIGHT_BG_RGB = RGBColor(0xEB, 0xF5, 0xFF)   # Veesion row / emphasis backgrounds
ERROR_BG_RGB = RGBColor(0xFE, 0xF2, 0xF2)       # Failed-attempt cards
COVER_FOOTER_RGB = RGBColor(0x55, 0x66, 0x77)   # Cover confidential text

# Chart-specific colors
CHART_NAVY = NAVY
CHART_BLUE = ACCENT_BLUE
CHART_GREEN = ACCENT_GREEN
CHART_RED = ACCENT_RED
CHART_LIGHT = "#B0C4DE"  # Light steel blue for secondary series
CHART_GRAY = "#9CA3AF"

# Categorical palette for charts (ordered)
PALETTE = [NAVY, ACCENT_BLUE, ACCENT_GREEN, "#F59E0B", ACCENT_RED, CHART_LIGHT]

# ── Typography ──────────────────────────────────────────────────────────
FONT_FAMILY = "Calibri"
FONT_FALLBACK = "Arial"

# For matplotlib
MPL_FONT = {"family": "sans-serif", "sans-serif": ["Calibri", "Arial", "Helvetica Neue"]}

# python-pptx sizes
TITLE_SIZE = Pt(24)
SUBTITLE_SIZE = Pt(16)
BODY_SIZE = Pt(14)
SMALL_SIZE = Pt(11)
TINY_SIZE = Pt(9)
METRIC_SIZE = Pt(40)
DIVIDER_TITLE_SIZE = Pt(36)
DIVIDER_NUM_SIZE = Pt(72)
FOOTER_SIZE = Pt(8)
PAGE_NUM_SIZE = Pt(9)

# ── Slide dimensions (16:9) ─────────────────────────────────────────────
SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

# Content area margins
MARGIN_LEFT = Inches(0.75)
MARGIN_RIGHT = Inches(0.75)
MARGIN_TOP = Inches(1.2)  # Below title
MARGIN_BOTTOM = Inches(0.7)  # Above footer

# Title bar
TITLE_TOP = Inches(0.35)
TITLE_LEFT = MARGIN_LEFT
TITLE_WIDTH = Inches(11.5)
TITLE_HEIGHT = Inches(0.65)

# Footer bar
FOOTER_TOP = Inches(7.0)
FOOTER_LEFT = MARGIN_LEFT
FOOTER_WIDTH = Inches(8.0)
FOOTER_HEIGHT = Inches(0.3)

PAGE_NUM_LEFT = Inches(12.2)
PAGE_NUM_TOP = Inches(7.0)
PAGE_NUM_WIDTH = Inches(0.8)
PAGE_NUM_HEIGHT = Inches(0.3)

# Accent line under title
ACCENT_LINE_TOP = Inches(1.0)
ACCENT_LINE_LEFT = MARGIN_LEFT
ACCENT_LINE_WIDTH = Inches(2.0)
ACCENT_LINE_HEIGHT = Inches(0.03)

# Content area (respects margins on both sides)
CONTENT_TOP = MARGIN_TOP
CONTENT_LEFT = MARGIN_LEFT
CONTENT_RIGHT_EDGE = SLIDE_WIDTH - MARGIN_RIGHT  # = ~12.583"
FULL_CONTENT_WIDTH = CONTENT_RIGHT_EDGE - CONTENT_LEFT  # = ~11.833"
CONTENT_WIDTH = FULL_CONTENT_WIDTH  # alias
CONTENT_HEIGHT = Inches(5.5)

# Two-panel layout gap
PANEL_GAP = Inches(0.4)

# Chart image positioning (typical)
CHART_LEFT = MARGIN_LEFT
CHART_TOP = Inches(1.5)
CHART_WIDTH = Inches(7.5)
CHART_HEIGHT = Inches(5.0)

# Right-side panel (for tables next to charts)
PANEL_LEFT = Inches(8.5)
PANEL_TOP = Inches(1.5)
PANEL_WIDTH = Inches(4.2)

# Subtitle / bridge line (bottom of content slides)
SUBTITLE_TOP = Inches(6.5)
SUBTITLE_LEFT = MARGIN_LEFT
SUBTITLE_WIDTH = FULL_CONTENT_WIDTH

# ── Chart export settings ───────────────────────────────────────────────
CHART_DPI = 200
CHART_FIG_WIDTH = 10  # inches
CHART_FIG_HEIGHT = 6  # inches
CHART_BG = "white"

# ── Footer text ─────────────────────────────────────────────────────────
CONFIDENTIAL_TEXT = "CONFIDENTIAL — Prepared for Tikehau Ace Capital Investment Committee"
