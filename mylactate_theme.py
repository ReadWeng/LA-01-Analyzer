# -*- coding: utf-8 -*-
"""
mylactate_theme.py
MyLACTATE® Cross-Platform Design System Tokens & Theme Helpers for fit_lactate_fire.
Source of Truth: DESIGN.md & design-tokens.json (v1.0.0)
"""


def _is_dark(theme: str) -> bool:
    return str(theme or "light").strip().lower() == "dark"


def get_tokens(theme: str = "light") -> dict:
    """Return semantic design tokens for Light (Warm Ceramic) or Dark (Clinical Navy)."""
    if _is_dark(theme):
        return {
            "theme": "dark",
            "canvas": "#0D1929",
            "canvas_alt": "#091320",
            "surface": "#132338",
            "surface_soft": "#101E30",
            "surface_elevated": "#192D47",
            "border": "#243A57",
            "border_strong": "#334E73",
            "ink_primary": "#F3EFEA",
            "ink_secondary": "#B9C5D4",
            "ink_muted": "#8394A9",
            "ink_inverse": "#13263D",
            "accent": "#D9923B",
            "accent_hover": "#E5A352",
            "accent_tint": "rgba(217, 146, 59, 0.16)",
            "navy": "#7CA1CC",
            "navy_tint": "rgba(124, 161, 204, 0.14)",
            "lcd_bezel": "#192D47",
            "lcd_bg": "#C6D0C5",
            "lcd_border": "#8F9C8E",
            "lcd_ink": "#13263D",
            "zone_1": "#52A38E",
            "zone_1_tint": "rgba(82, 163, 142, 0.16)",
            "zone_2": "#7CA1CC",
            "zone_2_tint": "rgba(124, 161, 204, 0.16)",
            "zone_3": "#D9923B",
            "zone_3_tint": "rgba(217, 146, 59, 0.16)",
            "zone_4": "#D86353",
            "zone_4_tint": "rgba(216, 99, 83, 0.16)",
            "glucose": "#B197C6",
            "glucose_tint": "rgba(177, 151, 198, 0.16)",
            "card_shadow": "0 8px 24px -8px rgba(5, 11, 20, 0.45)",
        }

    return {
        "theme": "light",
        "canvas": "#EFEAE4",
        "canvas_alt": "#E5DDD4",
        "surface": "#FFFFFF",
        "surface_soft": "#FAF8F5",
        "surface_elevated": "#FFFFFF",
        "border": "#D8D0C6",
        "border_strong": "#BFB5A8",
        "ink_primary": "#13263D",
        "ink_secondary": "#435368",
        "ink_muted": "#6E7A88",
        "ink_inverse": "#FAF8F5",
        "accent": "#C87D28",
        "accent_hover": "#B36D1E",
        "accent_tint": "#F8ECDD",
        "navy": "#13263D",
        "navy_tint": "#E5EAF0",
        "lcd_bezel": "#FFFFFF",
        "lcd_bg": "#C6D0C5",
        "lcd_border": "#AEB9AD",
        "lcd_ink": "#13263D",
        "zone_1": "#3A7D6C",
        "zone_1_tint": "#E4F0EC",
        "zone_2": "#13263D",
        "zone_2_tint": "#E5EAF0",
        "zone_3": "#C87D28",
        "zone_3_tint": "#F8ECDD",
        "zone_4": "#B84435",
        "zone_4_tint": "#F7E5E2",
        "glucose": "#6D597A",
        "glucose_tint": "#EFEAF2",
        "card_shadow": "0 4px 18px -4px rgba(19, 38, 61, 0.06), 0 1px 3px rgba(19, 38, 61, 0.04)",
    }


def get_chart_palette(theme: str = "light") -> dict:
    """Return calibrated Plotly / Chart.js colors and layout styling."""
    t = get_tokens(theme)
    dark = _is_dark(theme)
    return {
        "power": t["zone_2"],
        "power_raw": "rgba(124, 161, 204, 0.25)" if dark else "rgba(19, 38, 61, 0.22)",
        "hr": t["zone_4"],
        "core_temp": t["zone_3"],
        "lactate": t["zone_1"],
        "glucose": t["glucose"],
        "duration": t["zone_2"],
        "muted": t["ink_muted"],
        "font_family": "'Geist', 'Noto Sans TC', -apple-system, BlinkMacSystemFont, sans-serif",
        "mono_family": "'Geist Mono', 'Noto Sans TC', ui-monospace, SFMono-Regular, monospace",
        "font_color": t["ink_primary"],
        "tick_color": t["ink_secondary"],
        "axis_color": "#334E73" if dark else "#8F99A5",
        "grid_color": "rgba(124, 161, 204, 0.14)" if dark else "#E5DDD4",
        "vline_color": "rgba(217, 146, 59, 0.55)" if dark else "rgba(200, 125, 40, 0.55)",
        "plot_bgcolor": t["surface_soft"],
        "paper_bgcolor": t["surface"],
        "plotly_template": "plotly_dark" if dark else "plotly_white",
        "zone_band_1": "rgba(82, 163, 142, 0.11)" if dark else "rgba(58, 125, 108, 0.09)",
        "zone_band_2": "rgba(217, 146, 59, 0.11)" if dark else "rgba(200, 125, 40, 0.09)",
        "zone_band_3": "rgba(216, 99, 83, 0.11)" if dark else "rgba(184, 68, 53, 0.09)",
        "trend_ramp_start": "#4A627D" if dark else "#A6B2BE",
        "trend_ramp_end": "#8FAEC9" if dark else "#13263D",
        "trend_latest": t["accent"],
        "marker_outline": t["surface"] if dark else "#FFFFFF",
    }


def get_calendar_palette(theme: str = "light") -> dict:
    """Return calendar palette matching every key expected by activity_calendar.py."""
    t = get_tokens(theme)
    dark = _is_dark(theme)
    if not dark:
        return {
            "bg_nav": t["surface_soft"],
            "bd_nav": f"1px solid {t['border']}",
            "title_nav": t["ink_primary"],
            "btn_bg": t["surface"],
            "btn_bd": f"1px solid {t['border_strong']}",
            "btn_color": t["ink_primary"],
            "stat_bg": t["surface"],
            "stat_bd": f"1px solid {t['border']}",
            "stat_lbl": t["ink_muted"],
            "stat_fit": t["zone_1"],
            "stat_dur": t["ink_secondary"],
            "stat_la": t["navy"],
            "stat_unbound": t["accent"],
            "th_normal": t["ink_muted"],
            "th_weekend": t["zone_4"],
            "th_bd": f"1px solid {t['border']}",
            "cell_bg_normal": t["surface"],
            "cell_bd_normal": f"1px solid {t['border']}",
            "cell_num_normal": t["ink_secondary"],
            "cell_bg_today": t["accent_tint"],
            "cell_bd_today": f"2px solid {t['accent']}",
            "cell_num_today": "#965A16",
            "cell_bg_sel": t["navy_tint"],
            "cell_bd_sel": f"2px solid {t['navy']}",
            "cell_sh_sel": "box-shadow: 0 2px 6px rgba(19, 38, 61, 0.12);",
            "cell_num_sel": t["ink_primary"],
            "badge_fit_bg": t["zone_1_tint"],
            "badge_fit_col": t["zone_1"],
            "badge_la_bg": t["navy_tint"],
            "badge_la_col": t["navy"],
            "dot_empty": t["border_strong"],
            "legend_col": t["ink_muted"],
            "legend_today_bg": t["accent_tint"],
            "legend_today_bd": t["accent"],
            "legend_sel_bg": t["navy_tint"],
            "legend_sel_bd": t["navy"],
            "card_bg": t["surface"],
            "card_bd": f"1px solid {t['border']}",
            "card_sh": f"box-shadow: {t['card_shadow']};",
            "card_title": t["ink_primary"],
            "card_time": t["accent"],
            "card_meta": t["ink_muted"],
            "card_meta_bold": t["ink_primary"],
            "card_bound_la": t["zone_1"],
            "card_unbound_la": t["accent"],
        }

    return {
        "bg_nav": t["surface_soft"],
        "bd_nav": f"1px solid {t['border']}",
        "title_nav": t["ink_primary"],
        "btn_bg": t["surface"],
        "btn_bd": f"1px solid {t['border_strong']}",
        "btn_color": t["ink_primary"],
        "stat_bg": t["surface"],
        "stat_bd": f"1px solid {t['border']}",
        "stat_lbl": t["ink_muted"],
        "stat_fit": t["zone_1"],
        "stat_dur": t["ink_secondary"],
        "stat_la": t["navy"],
        "stat_unbound": t["accent"],
        "th_normal": t["ink_muted"],
        "th_weekend": t["zone_4"],
        "th_bd": f"1px solid {t['border']}",
        "cell_bg_normal": t["surface"],
        "cell_bd_normal": f"1px solid {t['border']}",
        "cell_num_normal": t["ink_secondary"],
        "cell_bg_today": t["accent_tint"],
        "cell_bd_today": f"1.5px solid {t['accent']}",
        "cell_num_today": t["accent"],
        "cell_bg_sel": t["navy_tint"],
        "cell_bd_sel": f"2px solid {t['navy']}",
        "cell_sh_sel": "box-shadow: 0 2px 8px rgba(124, 161, 204, 0.22);",
        "cell_num_sel": t["ink_primary"],
        "badge_fit_bg": t["zone_1_tint"],
        "badge_fit_col": t["zone_1"],
        "badge_la_bg": t["navy_tint"],
        "badge_la_col": t["navy"],
        "dot_empty": t["border_strong"],
        "legend_col": t["ink_muted"],
        "legend_today_bg": t["accent_tint"],
        "legend_today_bd": t["accent"],
        "legend_sel_bg": t["navy_tint"],
        "legend_sel_bd": t["navy"],
        "card_bg": t["surface"],
        "card_bd": f"1px solid {t['border']}",
        "card_sh": f"box-shadow: {t['card_shadow']};",
        "card_title": t["ink_primary"],
        "card_time": t["accent"],
        "card_meta": t["ink_muted"],
        "card_meta_bold": t["ink_primary"],
        "card_bound_la": t["zone_1"],
        "card_unbound_la": t["accent"],
    }


def get_streamlit_css(theme: str = "light") -> str:
    """Return global Streamlit CSS matching DESIGN.md without touching Google OAuth button styling."""
    t = get_tokens(theme)
    dark = _is_dark(theme)
    btn_text = "#FFFFFF" if not dark else "#0D1929"
    code_bg = t["surface_elevated"] if dark else t["surface_soft"]
    code_fg = t["accent"] if dark else t["zone_1"]
    alert_bg = t["surface_elevated"] if dark else t["surface"]

    return f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Geist+Mono:wght@400;500;600;700;800&family=Geist:wght@400;500;600;700;800&family=Noto+Sans+TC:wght@400;500;600;700;800&display=swap');

:root {{
    --ml-canvas: {t['canvas']};
    --ml-canvas-alt: {t['canvas_alt']};
    --ml-surface: {t['surface']};
    --ml-surface-soft: {t['surface_soft']};
    --ml-border: {t['border']};
    --ml-border-strong: {t['border_strong']};
    --ml-ink: {t['ink_primary']};
    --ml-ink-sec: {t['ink_secondary']};
    --ml-ink-muted: {t['ink_muted']};
    --ml-accent: {t['accent']};
    --ml-accent-hover: {t['accent_hover']};
    --ml-accent-tint: {t['accent_tint']};
    --ml-lcd-bg: {t['lcd_bg']};
    --ml-lcd-ink: {t['lcd_ink']};
    --ml-zone-1: {t['zone_1']};
    --ml-zone-2: {t['zone_2']};
    --ml-zone-3: {t['zone_3']};
    --ml-zone-4: {t['zone_4']};
}}

html, body, .stApp, [data-testid="stAppViewContainer"] {{
    background-color: {t['canvas']} !important;
    color: {t['ink_primary']} !important;
    font-family: 'Geist', 'Noto Sans TC', -apple-system, BlinkMacSystemFont, sans-serif !important;
    scrollbar-color: {t['border_strong']} transparent;
    scrollbar-width: thin;
}}

[data-testid="stHeader"] {{
    background-color: {t['canvas']} !important;
    border-bottom: 1px solid {t['border']};
    color: {t['ink_primary']} !important;
}}

[data-testid="stSidebar"] {{
    background-color: {t['surface_soft']} !important;
    border-right: 1px solid {t['border']} !important;
}}

[data-testid="stSidebar"] .stMarkdown,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p,
[data-testid="stSidebar"] [data-testid="stRadio"] label p,
[data-testid="stSidebar"] .stCaption {{
    color: {t['ink_primary']} !important;
}}

h1, h2, h3, h4, p, li, label, span {{
    font-family: 'Geist', 'Noto Sans TC', -apple-system, BlinkMacSystemFont, sans-serif;
}}

.stMarkdown, .stText, [data-testid="stMarkdownContainer"] p, [data-testid="stMarkdownContainer"] li {{
    color: {t['ink_primary']};
}}

/* Inline Code Badges */
code, .stMarkdown code {{
    background-color: {code_bg} !important;
    color: {code_fg} !important;
    border: 1px solid {t['border']} !important;
    padding: 2px 6px !important;
    border-radius: 5px !important;
    font-family: 'Geist Mono', 'Noto Sans TC', ui-monospace, monospace !important;
}}

/* Brand Title & Subtitle (Crisp Clinical Ink — No Neon Gradient) */
.title-container {{
    display: flex;
    align-items: center;
    gap: 12px;
    color: {t['ink_primary']};
    font-weight: 800;
    font-size: clamp(1.75rem, 2.8vw, 2.35rem);
    margin-bottom: 0.25rem;
    letter-spacing: -0.03em;
    line-height: 1.18;
    text-wrap: balance;
}}

.title-container h1 {{
    color: {t['ink_primary']} !important;
    font-weight: 800 !important;
    font-size: clamp(1.75rem, 2.8vw, 2.35rem) !important;
    letter-spacing: -0.03em !important;
    margin: 0 !important;
}}

.subtitle-text {{
    font-size: 1rem;
    color: {t['ink_secondary']};
    margin-bottom: 1.5rem;
    line-height: 1.6;
    text-wrap: pretty;
}}

/* Packaging-Aligned Metric Cards */
.metric-card {{
    background-color: {t['surface']};
    border-radius: 12px;
    padding: 16px 20px;
    border: 1px solid {t['border']};
    box-shadow: {t['card_shadow']};
    transition: border-color 160ms ease, transform 160ms cubic-bezier(0.2, 0.8, 0.2, 1);
    text-align: center;
    margin-bottom: 10px;
}}

.metric-card:hover {{
    border-color: {t['accent']};
    transform: translateY(-1px);
}}

.metric-label {{
    font-size: 0.75rem;
    color: {t['ink_muted']};
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 6px;
}}

.metric-value {{
    font-family: 'Geist Mono', 'Noto Sans TC', ui-monospace, monospace !important;
    font-variant-numeric: tabular-nums;
    font-size: 1.5rem;
    font-weight: 800;
    letter-spacing: -0.02em;
}}

/* Primary Buttons */
[data-testid="stBaseButton-primary"],
[data-testid="stBaseButton-primaryFormSubmit"],
.stButton > button[kind="primary"],
.stFormSubmitButton > button[kind="primaryFormSubmit"] {{
    background-color: {t['accent']} !important;
    border: 1px solid {t['accent']} !important;
    color: {btn_text} !important;
    border-radius: 9999px !important;
    min-height: 44px;
    font-weight: 700 !important;
    transition: background-color 160ms ease, transform 160ms cubic-bezier(0.2, 0.8, 0.2, 1);
}}

[data-testid="stBaseButton-primary"] p,
[data-testid="stBaseButton-primaryFormSubmit"] p {{
    color: {btn_text} !important;
}}

[data-testid="stBaseButton-primary"]:hover,
[data-testid="stBaseButton-primaryFormSubmit"]:hover,
.stButton > button[kind="primary"]:hover,
.stFormSubmitButton > button[kind="primaryFormSubmit"]:hover {{
    background-color: {t['accent_hover']} !important;
    border-color: {t['accent_hover']} !important;
}}

[data-testid="stBaseButton-primary"]:active,
[data-testid="stBaseButton-primaryFormSubmit"]:active {{
    transform: translateY(1px);
}}

/* Secondary / Form Submit / Download Buttons (preserving Google OAuth button) */
[data-testid="stBaseButton-secondary"],
[data-testid="stBaseButton-secondaryFormSubmit"],
.stDownloadButton > button {{
    background-color: {t['surface_elevated'] if dark else t['surface']} !important;
    border: 1px solid {t['border_strong']} !important;
    color: {t['ink_primary']} !important;
    border-radius: 12px !important;
    min-height: 42px;
    font-weight: 600 !important;
    transition: border-color 160ms ease, background-color 160ms ease;
}}

[data-testid="stBaseButton-secondary"] p,
[data-testid="stBaseButton-secondaryFormSubmit"] p,
.stDownloadButton > button p {{
    color: {t['ink_primary']} !important;
}}

[data-testid="stBaseButton-secondary"]:hover,
[data-testid="stBaseButton-secondaryFormSubmit"]:hover,
.stDownloadButton > button:hover {{
    border-color: {t['accent']} !important;
    background-color: {t['surface_soft']} !important;
}}

/* Preserve official Google Sign-In button contrast across Light and Dark modes */
div.st-key-google_login_btn button,
div.st-key-google_login_btn [data-testid="stBaseButton-secondary"] {{
    background-color: #FFFFFF !important;
    color: #3C4043 !important;
    border: 1px solid #DADCE0 !important;
    border-radius: 6px !important;
}}

div.st-key-google_login_btn button p,
div.st-key-google_login_btn [data-testid="stBaseButton-secondary"] p {{
    color: #3C4043 !important;
}}

/* Inputs & Password Eye Toggle */
[data-baseweb="input"],
[data-baseweb="base-input"],
[data-baseweb="input"] > div,
[data-baseweb="select"] > div,
[data-baseweb="textarea"] > div {{
    background-color: {t['surface']} !important;
    border-color: {t['border_strong']} !important;
    border-radius: 8px !important;
    color: {t['ink_primary']} !important;
}}

[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea {{
    background-color: transparent !important;
    color: {t['ink_primary']} !important;
}}

[data-baseweb="input"] button,
[data-testid="stTextInput"] button {{
    background-color: {t['surface']} !important;
    color: {t['ink_secondary']} !important;
    border: none !important;
}}

[data-baseweb="input"] button svg,
[data-testid="stTextInput"] button svg {{
    fill: {t['ink_secondary']} !important;
    color: {t['ink_secondary']} !important;
}}

/* File Uploader Dropzones */
[data-testid="stFileUploaderDropzone"] {{
    background-color: {t['surface']} !important;
    border: 1px dashed {t['border_strong']} !important;
    border-radius: 12px !important;
    color: {t['ink_primary']} !important;
}}

[data-testid="stFileUploaderDropzoneInstructions"] span,
[data-testid="stFileUploaderDropzoneInstructions"] small {{
    color: {t['ink_secondary']} !important;
}}

[data-testid="stFileUploaderDropzone"] button {{
    background-color: {t['surface_elevated'] if dark else t['surface_soft']} !important;
    color: {t['ink_primary']} !important;
    border: 1px solid {t['border_strong']} !important;
    border-radius: 8px !important;
}}

/* Expanders */
[data-testid="stExpander"] {{
    background-color: {t['surface']} !important;
    border: 1px solid {t['border']} !important;
    border-radius: 12px !important;
    overflow: hidden;
}}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary:hover {{
    background-color: {t['surface']} !important;
    color: {t['ink_primary']} !important;
}}

[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary span,
[data-testid="stExpander"] summary svg {{
    color: {t['ink_primary']} !important;
    fill: currentColor;
}}

/* Tabs */
[data-testid="stTabs"] button[role="tab"] {{
    color: {t['ink_secondary']} !important;
    font-weight: 600 !important;
}}

[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {{
    color: {t['accent']} !important;
}}

[data-testid="stTabs"] [data-baseweb="tab-highlight"] {{
    background-color: {t['accent']} !important;
}}

/* Alerts (Info / Warning / Success / Error) */
[data-testid="stAlert"] {{
    background-color: {alert_bg} !important;
    border: 1px solid {t['border_strong']} !important;
    border-left: 4px solid {t['accent']} !important;
    border-radius: 10px !important;
    color: {t['ink_primary']} !important;
}}

[data-testid="stAlert"] p,
[data-testid="stAlert"] li,
[data-testid="stAlert"] span,
[data-testid="stAlert"] strong {{
    color: {t['ink_primary']} !important;
}}

[data-testid="stDataFrame"],
[data-testid="stTable"] {{
    border-radius: 12px;
    border: 1px solid {t['border']};
    overflow: hidden;
}}

[data-testid="stDataFrame"] *,
[data-testid="stMetricValue"] {{
    font-variant-numeric: tabular-nums;
}}

hr {{
    border: 0;
    height: 1px;
    background: {t['border']};
    margin: 20px 0;
}}
</style>
"""
