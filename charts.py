"""
All matplotlib chart generation functions.
Each function saves a PNG to charts/ and returns the file path.

Style: clean, institutional-grade visuals — no matplotlib defaults visible.
figsize for each chart matches the exact embed dimensions in generate_deck.py
so there is zero distortion when placed on slides.
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.patheffects as pe
import numpy as np

from styles import (
    NAVY, ACCENT_BLUE, ACCENT_GREEN, ACCENT_RED, CHART_LIGHT, CHART_GRAY,
    MEDIUM_GRAY, MUTED_TEXT, LIGHT_GRAY, PALETTE, CHART_DPI,
    MPL_FONT, CHART_BG,
)

# ── Matplotlib global config — institutional clean ────────────────────
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Calibri", "Arial", "Helvetica Neue", "DejaVu Sans"],
    "font.size": 11,
    "axes.facecolor": CHART_BG,
    "figure.facecolor": CHART_BG,
    "axes.edgecolor": "#E0E0E0",
    "axes.labelcolor": NAVY,
    "text.color": NAVY,
    "xtick.color": MUTED_TEXT,
    "ytick.color": MUTED_TEXT,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "axes.grid": False,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.left": False,
    "axes.linewidth": 0.6,
    "legend.framealpha": 0.95,
    "legend.edgecolor": "#E0E0E0",
    "legend.fontsize": 10,
})

CHARTS_DIR = os.path.join(os.path.dirname(__file__), "charts")
os.makedirs(CHARTS_DIR, exist_ok=True)


def _save(fig, name):
    path = os.path.join(CHARTS_DIR, f"{name}.png")
    fig.savefig(path, dpi=CHART_DPI, bbox_inches="tight", facecolor=CHART_BG, pad_inches=0.25)
    plt.close(fig)
    return path


def _clean_axes(ax, show_left_spine=False, show_bottom_spine=True):
    """Strip axes to minimum — IB style."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(show_left_spine)
    ax.spines["bottom"].set_visible(show_bottom_spine)
    if show_bottom_spine:
        ax.spines["bottom"].set_color("#D0D0D0")
        ax.spines["bottom"].set_linewidth(0.5)
    if show_left_spine:
        ax.spines["left"].set_color("#D0D0D0")
        ax.spines["left"].set_linewidth(0.5)


# ═══════════════════════════════════════════════════════════════════════
# 1. DONUT — TAM ($120B shrinkage vs $5.3B tech)
# ═══════════════════════════════════════════════════════════════════════
def chart_donut_tam():
    fig, ax = plt.subplots(figsize=(6, 6))
    sizes = [5.3, 114.7]
    colors = [ACCENT_BLUE, "#E8ECF0"]
    wedges, _ = ax.pie(
        sizes, colors=colors, startangle=90, counterclock=False,
        wedgeprops=dict(width=0.30, edgecolor="white", linewidth=2.5),
    )
    ax.text(0, 0.10, "$5.3B", ha="center", va="center", fontsize=30, fontweight="bold", color=NAVY)
    ax.text(0, -0.12, "Tech-addressable\nmarket by 2029", ha="center", va="center",
            fontsize=12, color=MUTED_TEXT, linespacing=1.4)
    ax.text(0, -0.38, "19% CAGR", ha="center", va="center",
            fontsize=11, color=ACCENT_BLUE, fontweight="bold")
    ax.set_title("$120B Global Retail Shrinkage", fontsize=15, fontweight="bold", color=NAVY, pad=18)
    ax.text(0, -1.30, "Source: MarketsandMarkets / Grand View Research 2024",
            ha="center", fontsize=8, color=MUTED_TEXT, style="italic")
    return _save(fig, "donut_tam")


# ═══════════════════════════════════════════════════════════════════════
# 2. HORIZONTAL BARS — 3 Structural Tailwinds
# ═══════════════════════════════════════════════════════════════════════
def chart_trends_bars():
    fig, axes = plt.subplots(3, 1, figsize=(12, 5), gridspec_kw={"hspace": 0.9})

    items = [
        ("Self-checkout installed base multiplied ×5 since 2019", 85, "×5", "RBR / Datos Insights 2024"),
        ("20,000 unfilled security guard positions in France", 70, "20,000", "France Travail 2024"),
        ("67% of retailers report transnational organized crime", 67, "67%", "NRF / LPRC 2024"),
    ]
    colors = [ACCENT_BLUE, ACCENT_RED, NAVY]

    for ax, (label, fill_pct, display, source), color in zip(axes, items, colors):
        bar_h = 0.45
        # Background bar
        ax.barh([0], [100], color="#ECEEF1", height=bar_h, zorder=2)
        # Foreground bar — rounded look via FancyBboxPatch-style alpha
        ax.barh([0], [fill_pct], color=color, height=bar_h, zorder=3, alpha=0.92)
        # Value label — inside bar, slightly left of center for readability
        ax.text(fill_pct * 0.48, 0, display,
                va="center", ha="center",
                fontsize=16, fontweight="bold", color="white", zorder=4,
                path_effects=[pe.withStroke(linewidth=1, foreground=color)])
        ax.set_xlim(0, 100)
        ax.set_yticks([])
        ax.set_xticks([])
        _clean_axes(ax, show_bottom_spine=False)
        ax.set_title(label, fontsize=10.5, fontweight="bold", color=NAVY, loc="left", pad=6)
        ax.text(100, -0.45, source, fontsize=7.5, color=MUTED_TEXT, ha="right", va="top", style="italic")

    fig.suptitle("Three Structural Tailwinds", fontsize=14, fontweight="bold", color=NAVY, y=0.99)
    return _save(fig, "trends_bars")


# ═══════════════════════════════════════════════════════════════════════
# 3. WATERFALL — Gross Margin
# ═══════════════════════════════════════════════════════════════════════
def chart_gm_waterfall():
    fig, ax = plt.subplots(figsize=(7, 5))

    categories = ["Revenue\n(€2,200 ACV)", "COGS\n(−22%)", "Gross Profit"]
    values = [100, -22, 78]
    bottoms = [0, 78, 0]
    colors = [NAVY, ACCENT_RED, ACCENT_GREEN]

    bars = ax.bar(categories, [100, 22, 78], bottom=bottoms, color=colors,
                  width=0.45, edgecolor="white", linewidth=1, alpha=0.90)

    # Connector lines
    ax.plot([0.23, 0.77], [100, 100], color="#C0C0C0", linewidth=0.8, linestyle="--")
    ax.plot([1.23, 1.77], [78, 78], color="#C0C0C0", linewidth=0.8, linestyle="--")

    # Labels
    ax.text(0, 103, "100%", ha="center", va="bottom", fontsize=14, fontweight="bold", color=NAVY)
    ax.text(1, 89, "−22%", ha="center", va="center", fontsize=13, fontweight="bold", color="white")
    ax.text(2, 81, "78%", ha="center", va="bottom", fontsize=18, fontweight="bold", color=ACCENT_GREEN)

    ax.set_ylim(0, 115)
    ax.set_yticks([])
    _clean_axes(ax, show_bottom_spine=True)
    ax.set_title("Gross Margin Waterfall", fontsize=14, fontweight="bold", color=NAVY, pad=15)
    ax.text(2, -9, "Comparable: Samsara 78% GM non-GAAP FY2025",
            fontsize=8, color=MUTED_TEXT, ha="center", style="italic")
    return _save(fig, "gm_waterfall")


# ═══════════════════════════════════════════════════════════════════════
# 4. LINE CHART — ARR History 2020-2024
# ═══════════════════════════════════════════════════════════════════════
def chart_arr_history():
    fig, ax = plt.subplots(figsize=(12, 5.5))

    years = [2020, 2021, 2022, 2023, 2024]
    arr = [0.3, 1.2, 3.0, 6.0, 11.0]

    # Gradient fill
    ax.fill_between(years, arr, alpha=0.06, color=ACCENT_BLUE)
    ax.plot(years, arr, color=ACCENT_BLUE, linewidth=2.5, marker="o",
            markersize=8, markerfacecolor="white", markeredgecolor=ACCENT_BLUE,
            markeredgewidth=2.5, zorder=5)

    for y, a in zip(years, arr):
        label = f"€{a:.0f}M" if a >= 1 else f"€{a:.1f}M"
        ax.annotate(label, (y, a), textcoords="offset points", xytext=(0, 14),
                    ha="center", fontsize=12, fontweight="bold", color=NAVY)

    # Growth annotations
    for i in range(1, len(arr)):
        growth = (arr[i] / arr[i-1] - 1) * 100
        mid_y = (arr[i] + arr[i-1]) / 2
        mid_x = (years[i] + years[i-1]) / 2
        ax.text(mid_x, mid_y * 0.55, f"+{growth:.0f}%", ha="center",
                fontsize=8.5, color=ACCENT_GREEN, fontweight="bold")

    ax.set_xlim(2019.5, 2024.5)
    ax.set_ylim(0, 14)
    ax.set_xticks(years)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"€{x:.0f}M"))
    _clean_axes(ax, show_left_spine=True, show_bottom_spine=True)
    ax.set_title("ARR Trajectory — 4 Consecutive Years of Triple-Digit Growth",
                 fontsize=13, fontweight="bold", color=NAVY, pad=15)

    ax.annotate("5,000 stores\n25 countries", xy=(2024, 11), xytext=(2023.0, 12.5),
                fontsize=9, color=NAVY, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color="#B0B0B0", lw=1),
                bbox=dict(boxstyle="round,pad=0.4", facecolor=LIGHT_GRAY, edgecolor="#D0D0D0", linewidth=0.5))
    return _save(fig, "arr_history")


# ═══════════════════════════════════════════════════════════════════════
# 5. WATERFALL — NRR Decomposition
# ═══════════════════════════════════════════════════════════════════════
def chart_nrr_waterfall():
    fig, ax = plt.subplots(figsize=(10, 6))

    labels = ["ARR\n2024", "Churn\n−8%", "Store\nexpansion\n+15%", "Price\nescalation\n+4%",
              "Add-ons\n+6%", "NRR\nsubtotal", "New\nlogos", "ARR\n2025E"]
    values = [11.0, -0.88, 1.52, 0.40, 0.61, 0, 9.35, 0]

    cumulative = 11.0
    bottoms = []
    heights = []
    colors_list = []

    # Bar 0: ARR 2024
    bottoms.append(0); heights.append(11.0); colors_list.append(NAVY)

    # Bar 1: Churn
    cumulative += values[1]
    bottoms.append(cumulative); heights.append(abs(values[1])); colors_list.append(ACCENT_RED)

    # Bar 2-4: Expansion
    for i in [2, 3, 4]:
        bottoms.append(cumulative); heights.append(values[i]); cumulative += values[i]
        colors_list.append(ACCENT_GREEN)

    # Bar 5: NRR subtotal
    bottoms.append(0); heights.append(cumulative); colors_list.append(ACCENT_BLUE)

    # Bar 6: New logos
    bottoms.append(cumulative); heights.append(values[6]); cumulative += values[6]
    colors_list.append(CHART_LIGHT)

    # Bar 7: Total ARR 2025E
    bottoms.append(0); heights.append(cumulative); colors_list.append(NAVY)

    x = np.arange(len(labels))
    ax.bar(x, heights, bottom=bottoms, color=colors_list, width=0.55,
           edgecolor="white", linewidth=1, zorder=3, alpha=0.90)

    # Value labels
    for i, (b, h) in enumerate(zip(bottoms, heights)):
        if i == 0: text = "€11.0M"
        elif i == 1: text = "−€0.9M"
        elif i == 5: text = f"€{heights[5]:.1f}M"
        elif i == 6: text = f"+€{values[6]:.1f}M"
        elif i == 7: text = "€22.0M"
        else: text = f"+€{values[i]:.1f}M"

        y_pos = b + h + 0.25
        fontsize = 11 if i in [0, 5, 7] else 9
        weight = "bold" if i in [0, 5, 7] else "normal"
        ax.text(i, y_pos, text, ha="center", va="bottom", fontsize=fontsize,
                fontweight=weight, color=NAVY)

    # Connector lines
    for i in range(len(labels) - 1):
        if i in [4, 6]: continue
        top_current = bottoms[i] + heights[i]
        ax.plot([i + 0.28, i + 0.72], [top_current, top_current],
                color="#C8C8C8", linewidth=0.6, linestyle="--", zorder=2)

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylim(0, 25)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"€{v:.0f}M"))
    _clean_axes(ax, show_left_spine=True, show_bottom_spine=True)
    ax.set_title("NRR Bridge: How €11M Becomes €22M", fontsize=14, fontweight="bold", color=NAVY, pad=15)

    ax.annotate("€2.5M organic growth\nfrom existing clients alone",
                xy=(5, 12.65), xytext=(5.5, 17), fontsize=9, color=ACCENT_BLUE, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=ACCENT_BLUE, lw=1),
                bbox=dict(boxstyle="round,pad=0.4", facecolor="#EBF5FF",
                          edgecolor=ACCENT_BLUE, alpha=0.8, linewidth=0.5))
    return _save(fig, "nrr_waterfall")


# ═══════════════════════════════════════════════════════════════════════
# 6. STACKED BAR — ARR 2024-2029 (THE central chart)
# ═══════════════════════════════════════════════════════════════════════
def chart_arr_stacked():
    fig, ax = plt.subplots(figsize=(12, 6))

    years = [2024, 2025, 2026, 2027, 2028, 2029]
    arr_nrr = [11.0, 12.65, 25.30, 41.40, 69.00, 95.45]
    arr_new = [0.0, 9.35, 10.70, 18.60, 14.00, 4.55]
    arr_total = [11.0, 22.0, 36.0, 60.0, 83.0, 100.0]

    x = np.arange(len(years))
    width = 0.50

    ax.bar(x, arr_nrr, width, label="Organic (NRR — existing clients)",
           color=NAVY, edgecolor="white", linewidth=0.8, zorder=3, alpha=0.92)
    ax.bar(x, arr_new, width, bottom=arr_nrr, label="New logos",
           color=CHART_LIGHT, edgecolor="white", linewidth=0.8, zorder=3, alpha=0.85)

    # Total labels
    for i, total in enumerate(arr_total):
        ax.text(i, total + 1.2, f"€{total:.0f}M", ha="center", va="bottom",
                fontsize=12, fontweight="bold", color=NAVY)

    # Growth labels
    growths = [None, "+100%", "+64%", "+67%", "+38%", "+20%"]
    for i, g in enumerate(growths):
        if g:
            ax.text(i, arr_total[i] + 5, g, ha="center",
                    fontsize=8.5, color=ACCENT_GREEN, fontweight="bold")

    # 2029 annotation
    ax.annotate(f"€95M from\nexisting clients", xy=(5, 95.45), xytext=(3.8, 88),
                fontsize=9, color=NAVY, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=NAVY, lw=1),
                bbox=dict(boxstyle="round,pad=0.4", facecolor=LIGHT_GRAY,
                          edgecolor="#D0D0D0", linewidth=0.5))

    ax.set_xticks(x)
    ax.set_xticklabels([str(y) for y in years], fontsize=11)
    ax.set_ylim(0, 115)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"€{v:.0f}M"))
    _clean_axes(ax, show_left_spine=True, show_bottom_spine=True)
    ax.legend(loc="upper left", fontsize=10, frameon=True, facecolor="white",
              edgecolor="#E0E0E0", borderpad=0.8)
    ax.set_title("ARR Projection — Bottom-Up by Geography, ACV €2,200, NRR 115%",
                 fontsize=13, fontweight="bold", color=NAVY, pad=15)
    return _save(fig, "arr_stacked")


# ═══════════════════════════════════════════════════════════════════════
# 7. BAR CHART — Rule of 40
# ═══════════════════════════════════════════════════════════════════════
def chart_rule_of_40():
    fig, ax = plt.subplots(figsize=(8, 5))

    years = [2025, 2026, 2027, 2028, 2029]
    ro40 = [55, 37, 55, 46, 41]
    colors = [ACCENT_GREEN if v >= 40 else ACCENT_RED for v in ro40]

    x = np.arange(len(years))
    ax.bar(x, ro40, color=colors, width=0.45, edgecolor="white", linewidth=0.8,
           zorder=3, alpha=0.88)

    # Reference line
    ax.axhline(y=40, color=NAVY, linewidth=1, linestyle="--", zorder=2, alpha=0.5)
    ax.text(len(years) - 0.5, 41.2, "Rule of 40 threshold",
            fontsize=8, color=NAVY, ha="right", fontweight="bold", alpha=0.7)

    # Value labels
    for i, v in enumerate(ro40):
        ax.text(i, v + 1.2, f"{v}%", ha="center", va="bottom",
                fontsize=12, fontweight="bold", color=NAVY)

    # Annotations
    ax.annotate("Peak US\ninvestment", xy=(1, 37), xytext=(1, 24),
                fontsize=8, color=ACCENT_RED, ha="center",
                arrowprops=dict(arrowstyle="->", color=ACCENT_RED, lw=0.8))
    ax.annotate("Recovery:\nUS productive", xy=(2, 55), xytext=(2.8, 63),
                fontsize=8, color=ACCENT_GREEN, ha="center",
                arrowprops=dict(arrowstyle="->", color=ACCENT_GREEN, lw=0.8))

    ax.set_xticks(x)
    ax.set_xticklabels([str(y) for y in years], fontsize=11)
    ax.set_ylim(0, 72)
    ax.yaxis.set_major_formatter(mticker.PercentFormatter())
    _clean_axes(ax, show_left_spine=True, show_bottom_spine=True)
    ax.set_title("Rule of 40 Trajectory — Growth + EBITDA Margin",
                 fontsize=13, fontweight="bold", color=NAVY, pad=15)
    ax.text(len(years) - 1, -5, "Samsara in comparable phase: 52%",
            fontsize=8, color=MUTED_TEXT, ha="right", style="italic")
    return _save(fig, "rule_of_40")


# ═══════════════════════════════════════════════════════════════════════
# 8. PIE — Use of Funds
# ═══════════════════════════════════════════════════════════════════════
def chart_uof_pie():
    fig, ax = plt.subplots(figsize=(7, 7))

    labels = ["R&D & AI\n€13.3M", "US Expansion\n€11.4M", "EU Sales\n€9.5M", "Infrastructure\n€3.8M"]
    sizes = [35, 30, 25, 10]
    colors = [NAVY, ACCENT_BLUE, ACCENT_GREEN, CHART_GRAY]
    explode = (0.02, 0.02, 0.02, 0.02)

    wedges, texts, autotexts = ax.pie(
        sizes, labels=labels, colors=colors, explode=explode,
        autopct="%1.0f%%", startangle=90, counterclock=False,
        wedgeprops=dict(edgecolor="white", linewidth=2.5),
        textprops=dict(fontsize=11, color=NAVY),
        pctdistance=0.62,
    )
    for t in autotexts:
        t.set_fontsize(13)
        t.set_fontweight("bold")
        t.set_color("white")

    ax.set_title("Use of Funds — €38M", fontsize=14, fontweight="bold", color=NAVY, pad=18)
    return _save(fig, "uof_pie")


# ═══════════════════════════════════════════════════════════════════════
# 9. HORIZONTAL FLOW — Exit Valuation
# ═══════════════════════════════════════════════════════════════════════
def chart_exit_waterfall():
    fig, ax = plt.subplots(figsize=(12, 3.5))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 3)
    ax.axis("off")

    elements = [
        (0.2, "€100M", "ARR 2029E", NAVY, 1.6),
        (2.3, "×7", "Exit multiple", ACCENT_BLUE, 1.2),
        (4.2, "€700M", "Enterprise Value", ACCENT_BLUE, 1.8),
        (6.7, "÷ €110M", "Entry valuation", CHART_GRAY, 1.4),
        (8.8, "6.4×", "Value creation", ACCENT_GREEN, 1.5),
    ]

    box_bot = 0.55
    box_h = 1.6
    for x_pos, value, label, color, width in elements:
        rect = plt.Rectangle((x_pos, box_bot), width, box_h, linewidth=0,
                              facecolor=color, alpha=0.08, zorder=2)
        ax.add_patch(rect)
        rect_b = plt.Rectangle((x_pos, box_bot), width, box_h, linewidth=1.5,
                                edgecolor=color, facecolor="none", alpha=0.6, zorder=3)
        ax.add_patch(rect_b)
        fontsize = 20 if value in ("€700M", "6.4×") else 17
        ax.text(x_pos + width / 2, box_bot + box_h * 0.62, value, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=color, zorder=4)
        ax.text(x_pos + width / 2, box_bot + box_h * 0.25, label, ha="center", va="center",
                fontsize=9, color=MUTED_TEXT, zorder=4)

    arrow_props = dict(arrowstyle="->", color="#C0C0C0", lw=1.5)
    for x1, x2 in [(1.85, 2.25), (3.55, 4.15), (6.05, 6.65), (8.15, 8.75)]:
        mid_y = box_bot + box_h / 2
        ax.annotate("", xy=(x2, mid_y), xytext=(x1, mid_y), arrowprops=arrow_props)

    ax.set_title("Exit Valuation — Central Case", fontsize=14, fontweight="bold",
                 color=NAVY, pad=10, loc="left")
    ax.text(5.5, 0.15, "Based on median private retail-tech transactions (Envysion 5×, Everseen 6×, Samsara 7–10×)",
            ha="center", fontsize=8, color=MUTED_TEXT, style="italic")
    return _save(fig, "exit_waterfall")


# ═══════════════════════════════════════════════════════════════════════
# 10. BAR — SAM Penetration
# ═══════════════════════════════════════════════════════════════════════
def chart_sam_penetration():
    fig, ax = plt.subplots(figsize=(9, 4))

    categories = ["Europe\n200,000+ stores", "United States\n400,000 stores"]
    pct_current = [2.5, 0.13]
    stores_current = ["5,000", "~500"]

    y = np.arange(len(categories))
    bar_h = 0.40

    # Full bar at 100%
    ax.barh(y, [100, 100], color="#ECEEF1", height=bar_h, zorder=2)
    # Current penetration
    visual_pct = [max(p, 4) for p in pct_current]
    ax.barh(y, visual_pct, color=ACCENT_BLUE, height=bar_h, zorder=3, alpha=0.88)

    # Labels
    for i, (p, stores) in enumerate(zip(pct_current, stores_current)):
        label = f"<{p:.0f}%" if p >= 1 else f"<{p:.1f}%"
        ax.text(max(p, 4) + 2, i, f"{label} penetration  ·  {stores} stores deployed",
                va="center", ha="left", fontsize=12, fontweight="bold", color=NAVY, zorder=4)
        ax.text(95, i, f"{100-p:.0f}% untapped" if p >= 1 else f">{99}% untapped",
                va="center", ha="right", fontsize=10, color=MUTED_TEXT, zorder=4)

    ax.set_yticks(y)
    ax.set_yticklabels(categories, fontsize=11, fontweight="bold", color=NAVY)
    ax.set_xlim(0, 105)
    ax.set_xticks([])
    _clean_axes(ax, show_bottom_spine=False)
    ax.invert_yaxis()
    ax.set_title("Market Penetration — The Growth Is Ahead",
                 fontsize=14, fontweight="bold", color=NAVY, pad=18)
    return _save(fig, "sam_penetration")


# ═══════════════════════════════════════════════════════════════════════
# 11. DONUT — Vertical Mix (donut instead of pie for consistency)
# ═══════════════════════════════════════════════════════════════════════
def chart_vertical_mix():
    fig, ax = plt.subplots(figsize=(5, 5))  # square, scaled down on embed

    labels = ["Distribution", "Pharmacy", "Convenience", "Travel"]
    sizes = [50, 20, 20, 10]
    colors = [NAVY, ACCENT_BLUE, ACCENT_GREEN, CHART_LIGHT]

    wedges, texts, autotexts = ax.pie(
        sizes, labels=labels, colors=colors,
        autopct="%1.0f%%", startangle=90, counterclock=False,
        wedgeprops=dict(width=0.40, edgecolor="white", linewidth=2.5),
        textprops=dict(fontsize=10, color=NAVY),
        pctdistance=0.78,
    )
    for t in autotexts:
        t.set_fontsize(12)
        t.set_fontweight("bold")
        t.set_color("white")

    ax.set_title("Revenue by Vertical — No Client >5% ARR",
                 fontsize=13, fontweight="bold", color=NAVY, pad=15)
    return _save(fig, "vertical_mix")


# ═══════════════════════════════════════════════════════════════════════
# Generate all charts
# ═══════════════════════════════════════════════════════════════════════
def generate_all():
    """Generate all charts and return dict of {name: path}."""
    charts = {}
    funcs = [
        ("donut_tam", chart_donut_tam),
        ("trends_bars", chart_trends_bars),
        ("gm_waterfall", chart_gm_waterfall),
        ("arr_history", chart_arr_history),
        ("nrr_waterfall", chart_nrr_waterfall),
        ("arr_stacked", chart_arr_stacked),
        ("rule_of_40", chart_rule_of_40),
        ("uof_pie", chart_uof_pie),
        ("exit_waterfall", chart_exit_waterfall),
        ("sam_penetration", chart_sam_penetration),
        ("vertical_mix", chart_vertical_mix),
    ]
    for name, func in funcs:
        print(f"  Generating {name}...")
        charts[name] = func()
    return charts


if __name__ == "__main__":
    print("Generating all charts...")
    paths = generate_all()
    for name, path in paths.items():
        print(f"  ✓ {name}: {path}")
    print("Done.")
